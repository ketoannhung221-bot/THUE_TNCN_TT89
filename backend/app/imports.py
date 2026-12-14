from datetime import date, datetime
from decimal import Decimal, InvalidOperation
import hashlib, io, json, zipfile
from openpyxl import load_workbook
from fastapi import HTTPException
from .config import settings
HEADERS=("payment_date","employee_internal_id","income_type","gross_income_vnd","withholding_tax_vnd","source_document_ref")
def parse_payment_workbook(raw: bytes):
    if not raw or len(raw)>settings.max_upload_bytes: raise HTTPException(413,"File is empty or exceeds upload limit")
    digest=hashlib.sha256(raw).hexdigest()
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            members=archive.infolist()
            expanded=sum(item.file_size for item in members)
            if len(members)>1000 or expanded>50*1024*1024:
                raise HTTPException(413,"Workbook archive exceeds safe expansion limits")
            if not {"[Content_Types].xml","xl/workbook.xml"}.issubset(set(archive.namelist())):
                raise HTTPException(422,"Uploaded file is not a valid XLSX workbook")
            if any(item.file_size/max(item.compress_size,1)>100 for item in members):
                raise HTTPException(413,"Workbook compression ratio exceeds safe limit")
        book=load_workbook(io.BytesIO(raw),read_only=True,data_only=False,keep_links=False); sheet=book.active
        headers=tuple(str(c.value or "").strip() for c in next(sheet.iter_rows(min_row=1,max_row=1)))
        if headers!=HEADERS: raise HTTPException(422,{"message":"Template headers do not match","expected":HEADERS})
        rows=[]; seen_hashes=set()
        for row_no,cells in enumerate(sheet.iter_rows(min_row=2),start=2):
            if all(c.value is None for c in cells): continue
            if row_no>settings.max_import_rows+1: raise HTTPException(413,"Import exceeds row limit")
            if any(c.data_type=="f" for c in cells): raise HTTPException(422,{"row":row_no,"message":"Formula cells are not accepted"})
            if len(cells)<len(HEADERS): raise HTTPException(422,{"row":row_no,"message":"Missing columns"})
            try:
                raw_date,employee,income_type,gross,withheld,source=[c.value for c in cells[:len(HEADERS)]]
                if isinstance(raw_date,datetime): raw_date=raw_date.date()
                if not isinstance(raw_date,date): raw_date=date.fromisoformat(str(raw_date))
                if not employee or not income_type or not source: raise ValueError("Required value missing")
                gross_d,withheld_d=Decimal(str(gross)),Decimal(str(withheld))
                if not gross_d.is_finite() or not withheld_d.is_finite() or gross_d<0 or withheld_d<0: raise ValueError("Amounts must be finite and non-negative")
                payload={"payment_date":raw_date.isoformat(),"employee_internal_id":str(employee).strip(),
                    "income_type":str(income_type).strip(),"gross_income_vnd":str(gross_d),
                    "withholding_tax_vnd":str(withheld_d),"source_document_ref":str(source).strip()}
                row_hash=hashlib.sha256(json.dumps(payload,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
                if row_hash in seen_hashes: raise ValueError("Duplicate data row")
                seen_hashes.add(row_hash)
                rows.append({"row_number":row_no,"payload":payload,"row_sha256":row_hash})
            except (ValueError,TypeError,InvalidOperation) as exc:
                raise HTTPException(422,{"row":row_no,"message":str(exc)}) from exc
        if not rows: raise HTTPException(422,"Workbook contains no data rows")
        book.close()
        return rows,digest
    except HTTPException: raise
    except Exception as exc: raise HTTPException(422,"Unable to read Excel workbook") from exc
