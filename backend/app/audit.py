import hashlib, json, uuid
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from .models import AuditEvent
async def write_audit(db: AsyncSession, *, unit_id: uuid.UUID|None, actor_id: uuid.UUID|None,
    action: str, entity_type: str, entity_id: str, trace_id: str, event_data: dict):
    key=str(unit_id or "global")
    await db.execute(text("SELECT pg_advisory_xact_lock(hashtext(:key))"),{"key":key})
    previous=await db.scalar(text("SELECT event_hash FROM audit_events WHERE unit_id IS NOT DISTINCT FROM :unit_id ORDER BY created_at DESC,id DESC LIMIT 1"),{"unit_id":unit_id}) or "0"*64
    payload={"unit_id":str(unit_id) if unit_id else None,"actor_id":str(actor_id) if actor_id else None,
        "action":action,"entity_type":entity_type,"entity_id":entity_id,"trace_id":trace_id,
        "event_data":event_data,"previous_hash":previous}
    digest=hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
    event=AuditEvent(unit_id=unit_id,actor_id=actor_id,action=action,entity_type=entity_type,
        entity_id=entity_id,trace_id=trace_id,event_data=event_data,previous_hash=previous,event_hash=digest)
    db.add(event); await db.flush(); return event
