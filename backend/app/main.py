import csv, io, uuid
from datetime import datetime
from decimal import Decimal
from fastapi import Depends, FastAPI, File, HTTPException, Request, UploadFile
from fastapi.responses import StreamingResponse
from sqlalchemy import select, text
from sqlalchemy.ext.asyncio import AsyncSession
from .audit import write_audit
from .config import settings
from .db import get_db
from .imports import parse_payment_workbook
from .reconciliation import compare_payment_rows
from .models import Approval, AuditEvent, BatchStatus, ImportBatch, ImportRow, Membership, Payment, Role, Unit
from .security import Principal, current_principal

app=FastAPI(title="THUE_TNCN_HCSN Platform API",version="0.2.0",docs_url="/docs")
@app.middleware("http")
async def trace_middleware(request: Request,call_next):
    trace=request.headers.get("X-Trace-ID") or str(uuid.uuid4())
    request.state.trace_id=trace
    response=await call_next(request); response.headers["X-Trace-ID"]=trace
    return response

async def unit_access(unit_id: str,principal: Principal,db: AsyncSession,allowed: set[Role]|None=None):
    try: uid=uuid.UUID(unit_id)
    except ValueError as exc: raise HTTPException(400,"Invalid unit id") from exc
    membership=await db.scalar(select(Membership).join(Unit,Unit.id==Membership.unit_id).where(Membership.unit_id==uid,
        Unit.active.is_(True),Membership.user_id==principal.user.id,Membership.active.is_(True)))
    if membership is None or (allowed is not None and membership.role not in allowed):
        raise HTTPException(403,"Unit access denied")
    await db.execute(text("SELECT set_config('app.current_unit_id', :unit_id, true)"),{"unit_id":str(uid)})
    return membership

@app.get("/health/live")
async def live(): return {"status":"alive"}
@app.get("/health/ready")
async def ready(db: AsyncSession=Depends(get_db)):
    await db.execute(text("SELECT 1")); return {"status":"ready","database":"connected"}
@app.get("/v1/me")
async def me(principal: Principal=Depends(current_principal)):
    return {"id":str(principal.user.id),"email":principal.user.email,"display_name":principal.user.display_name}
@app.get("/v1/units")
async def list_units(principal: Principal=Depends(current_principal),db: AsyncSession=Depends(get_db)):
    memberships=(await db.scalars(select(Membership).join(Unit,Unit.id==Membership.unit_id).where(Membership.user_id==principal.user.id,Membership.active.is_(True),Unit.active.is_(True)))).all()
    return [{"unit_id":str(m.unit_id),"role":m.role.value} for m in memberships]

@app.post("/v1/units/{unit_id}/imports/payments")
async def upload_payments(unit_id: str,request: Request,file: UploadFile=File(...),
    principal: Principal=Depends(current_principal),db: AsyncSession=Depends(get_db)):
    await unit_access(unit_id,principal,db,{Role.UNIT_ADMIN,Role.ACCOUNTANT})
    if not file.filename or not file.filename.lower().endswith(".xlsx"): raise HTTPException(415,"Only .xlsx files are accepted")
    raw=await file.read(settings.max_upload_bytes+1)
    parsed,file_hash=parse_payment_workbook(raw)
    prior=await db.scalar(select(ImportBatch).where(ImportBatch.unit_id==uuid.UUID(unit_id),ImportBatch.file_sha256==file_hash))
    if prior is not None: raise HTTPException(409,"This exact workbook has already been imported for this unit")
    batch=ImportBatch(unit_id=uuid.UUID(unit_id),uploaded_by=principal.user.id,file_name=file.filename[:255],
        file_sha256=file_hash,file_size=len(raw),row_count=len(parsed),status=BatchStatus.PENDING_REVIEW)
    db.add(batch); await db.flush()
    for item in parsed:
        db.add(ImportRow(batch_id=batch.id,row_number=item["row_number"],payload=item["payload"],row_sha256=item["row_sha256"]))
    await write_audit(db,unit_id=batch.unit_id,actor_id=principal.user.id,action="IMPORT_UPLOADED",
        entity_type="ImportBatch",entity_id=str(batch.id),trace_id=request.state.trace_id,
        event_data={"sha256":file_hash,"rows":len(parsed)})
    await db.commit()
    return {"batch_id":str(batch.id),"status":batch.status.value,"rows":len(parsed),"sha256":file_hash,"review_required":True}

@app.get("/v1/units/{unit_id}/imports/{batch_id}")
async def get_import(unit_id: str,batch_id: str,principal: Principal=Depends(current_principal),db: AsyncSession=Depends(get_db)):
    await unit_access(unit_id,principal,db)
    try: bid=uuid.UUID(batch_id)
    except ValueError as exc: raise HTTPException(400,"Invalid batch id") from exc
    batch=await db.scalar(select(ImportBatch).where(ImportBatch.id==bid,ImportBatch.unit_id==uuid.UUID(unit_id)))
    if batch is None: raise HTTPException(404,"Import batch not found")
    rows=(await db.scalars(select(ImportRow).where(ImportRow.batch_id==bid).order_by(ImportRow.row_number))).all()
    return {"batch_id":str(batch.id),"status":batch.status.value,"row_count":batch.row_count,
        "rows":[{"row_number":r.row_number,"valid":r.valid,"error":r.error,"data":r.payload} for r in rows]}

@app.post("/v1/units/{unit_id}/imports/{batch_id}/decision")
async def decide_import(unit_id: str,batch_id: str,request: Request,decision: str,
    principal: Principal=Depends(current_principal),db: AsyncSession=Depends(get_db)):
    await unit_access(unit_id,principal,db,{Role.UNIT_ADMIN,Role.REVIEWER})
    try: uid,bid=uuid.UUID(unit_id),uuid.UUID(batch_id)
    except ValueError as exc: raise HTTPException(400,"Invalid unit or batch id") from exc
    batch=await db.scalar(select(ImportBatch).where(ImportBatch.id==bid,ImportBatch.unit_id==uid).with_for_update())
    if batch is None: raise HTTPException(404,"Import batch not found")
    if batch.status!=BatchStatus.PENDING_REVIEW: raise HTTPException(409,"Batch is not awaiting review")
    if batch.uploaded_by==principal.user.id: raise HTTPException(409,"Maker-checker rule: uploader cannot approve own batch")
    if decision not in {"APPROVE","REJECT"}: raise HTTPException(422,"Decision must be APPROVE or REJECT")
    rows=(await db.scalars(select(ImportRow).where(ImportRow.batch_id==bid).order_by(ImportRow.row_number))).all()
    if decision=="APPROVE":
        for row in rows:
            p=row.payload
            db.add(Payment(unit_id=uid,source_batch_id=bid,source_row_sha256=row.row_sha256,
                employee_internal_id=p["employee_internal_id"],payment_date=datetime.fromisoformat(p["payment_date"]).date(),
                income_type=p["income_type"],gross_income_vnd=Decimal(p["gross_income_vnd"]),
                withholding_tax_vnd=Decimal(p["withholding_tax_vnd"]),source_document_ref=p["source_document_ref"]))
        batch.status=BatchStatus.APPROVED
    else: batch.status=BatchStatus.REJECTED
    db.add(Approval(unit_id=uid,batch_id=bid,actor_id=principal.user.id,decision=decision))
    await write_audit(db,unit_id=uid,actor_id=principal.user.id,action="IMPORT_"+decision,
        entity_type="ImportBatch",entity_id=str(bid),trace_id=request.state.trace_id,
        event_data={"row_count":batch.row_count,"uploader":str(batch.uploaded_by)})
    await db.commit()
    return {"batch_id":str(bid),"status":batch.status.value}

@app.get("/v1/units/{unit_id}/payments/export.csv")
async def export_payments(unit_id: str,request: Request,principal: Principal=Depends(current_principal),db: AsyncSession=Depends(get_db)):
    await unit_access(unit_id,principal,db)
    rows=(await db.scalars(select(Payment).where(Payment.unit_id==uuid.UUID(unit_id)).order_by(Payment.payment_date,Payment.id))).all()
    output=io.StringIO(); writer=csv.writer(output)
    writer.writerow(["payment_date","employee_internal_id","income_type","gross_income_vnd","withholding_tax_vnd","source_document_ref"])
    for p in rows:
        values=[p.payment_date.isoformat(),p.employee_internal_id,p.income_type,str(p.gross_income_vnd),str(p.withholding_tax_vnd),p.source_document_ref]
        writer.writerow(["'"+v if isinstance(v,str) and v and (v[0] in "=+-@" or ord(v[0]) in (9,13)) else v for v in values])
    await write_audit(db,unit_id=uuid.UUID(unit_id),actor_id=principal.user.id,action="PAYMENTS_EXPORTED",
        entity_type="PaymentExport",entity_id=unit_id,trace_id=request.state.trace_id,event_data={"rows":len(rows),"format":"csv"})
    await db.commit()
    return StreamingResponse(iter([output.getvalue()]),media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition":"attachment; filename=payments-export.csv"})

@app.post("/v1/units/{unit_id}/reconciliation/payments")
async def reconcile_payments(unit_id: str,request: Request,file: UploadFile=File(...),
    principal: Principal=Depends(current_principal),db: AsyncSession=Depends(get_db)):
    await unit_access(unit_id,principal,db,{Role.UNIT_ADMIN,Role.ACCOUNTANT,Role.REVIEWER})
    if not file.filename or not file.filename.lower().endswith(".xlsx"):
        raise HTTPException(415,"Only .xlsx files are accepted")
    raw=await file.read(settings.max_upload_bytes+1)
    source_rows,source_hash=parse_payment_workbook(raw)
    ledger_rows=(await db.scalars(select(Payment).where(Payment.unit_id==uuid.UUID(unit_id)).order_by(Payment.payment_date,Payment.id))).all()
    report=compare_payment_rows(source_rows,ledger_rows)
    await write_audit(db,unit_id=uuid.UUID(unit_id),actor_id=principal.user.id,
        action="PAYMENTS_RECONCILED",entity_type="PaymentReconciliation",entity_id=source_hash,
        trace_id=request.state.trace_id,event_data={"source_sha256":source_hash,
        "source_rows":len(source_rows),"ledger_rows":len(ledger_rows),
        "matched":report["matched_count"],"amount_mismatches":report["amount_mismatch_count"],
        "missing_in_database":report["missing_in_database_count"],
        "missing_in_source":report["missing_in_source_count"],"ambiguous_groups":report["ambiguous_group_count"],"ambiguous_source_rows":report["ambiguous_source_row_count"],"ambiguous_ledger_rows":report["ambiguous_ledger_row_count"]})
    await db.commit()
    return {"source_sha256":source_hash,"ledger_rows":len(ledger_rows),**report}

@app.get("/v1/units/{unit_id}/audit")
async def audit_log(unit_id: str,principal: Principal=Depends(current_principal),db: AsyncSession=Depends(get_db)):
    await unit_access(unit_id,principal,db,{Role.UNIT_ADMIN,Role.REVIEWER})
    rows=(await db.scalars(select(AuditEvent).where(AuditEvent.unit_id==uuid.UUID(unit_id))
        .order_by(AuditEvent.created_at.desc()).limit(200))).all()
    return [{"created_at":e.created_at.isoformat(),"actor_id":str(e.actor_id),"action":e.action,
        "entity_type":e.entity_type,"entity_id":e.entity_id,"trace_id":e.trace_id,
        "previous_hash":e.previous_hash,"event_hash":e.event_hash} for e in rows]
