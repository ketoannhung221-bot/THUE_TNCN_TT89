import enum, uuid
from datetime import date, datetime, timezone
from decimal import Decimal
from sqlalchemy import Boolean, Date, DateTime, Enum, ForeignKey, Integer, Numeric, String, Text, UniqueConstraint, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
class Base(DeclarativeBase): pass
def now_utc(): return datetime.now(timezone.utc)
class Role(str, enum.Enum):
    UNIT_ADMIN="UNIT_ADMIN"; ACCOUNTANT="ACCOUNTANT"; REVIEWER="REVIEWER"; VIEWER="VIEWER"
class BatchStatus(str, enum.Enum):
    PENDING_REVIEW="PENDING_REVIEW"; APPROVED="APPROVED"; REJECTED="REJECTED"
class Unit(Base):
    __tablename__="units"
    id: Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    code: Mapped[str]=mapped_column(String(40),unique=True)
    name: Mapped[str]=mapped_column(String(200))
    active: Mapped[bool]=mapped_column(Boolean,default=True)
class User(Base):
    __tablename__="users"
    id: Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    google_sub: Mapped[str]=mapped_column(String(255),unique=True,index=True)
    email: Mapped[str]=mapped_column(String(320),unique=True)
    display_name: Mapped[str]=mapped_column(String(200))
    active: Mapped[bool]=mapped_column(Boolean,default=True)
class Membership(Base):
    __tablename__="memberships"
    __table_args__=(UniqueConstraint("unit_id","user_id",name="uq_membership_unit_user"),)
    id: Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    unit_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("units.id",ondelete="RESTRICT"),index=True)
    user_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("users.id",ondelete="RESTRICT"),index=True)
    role: Mapped[Role]=mapped_column(Enum(Role,name="membership_role"))
    active: Mapped[bool]=mapped_column(Boolean,default=True)
class ImportBatch(Base):
    __tablename__="import_batches"
    __table_args__=(UniqueConstraint("unit_id","file_sha256",name="uq_import_batch_file_per_unit"),)
    id: Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    unit_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("units.id",ondelete="RESTRICT"),index=True)
    uploaded_by: Mapped[uuid.UUID]=mapped_column(ForeignKey("users.id",ondelete="RESTRICT"))
    file_name: Mapped[str]=mapped_column(String(255))
    file_sha256: Mapped[str]=mapped_column(String(64))
    file_size: Mapped[int]=mapped_column(Integer)
    row_count: Mapped[int]=mapped_column(Integer)
    status: Mapped[BatchStatus]=mapped_column(Enum(BatchStatus,name="batch_status"),default=BatchStatus.PENDING_REVIEW)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now_utc)
class ImportRow(Base):
    __tablename__="import_rows"
    id: Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    batch_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("import_batches.id",ondelete="RESTRICT"),index=True)
    row_number: Mapped[int]=mapped_column(Integer)
    payload: Mapped[dict]=mapped_column(JSON)
    row_sha256: Mapped[str]=mapped_column(String(64))
    valid: Mapped[bool]=mapped_column(Boolean,default=True)
    error: Mapped[str|None]=mapped_column(Text,nullable=True)
class Payment(Base):
    __tablename__="payments"
    __table_args__=(UniqueConstraint("unit_id","source_row_sha256",name="uq_payment_source_row"),)
    id: Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    unit_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("units.id",ondelete="RESTRICT"),index=True)
    source_batch_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("import_batches.id",ondelete="RESTRICT"))
    source_row_sha256: Mapped[str]=mapped_column(String(64))
    employee_internal_id: Mapped[str]=mapped_column(String(80))
    payment_date: Mapped[date]=mapped_column(Date)
    income_type: Mapped[str]=mapped_column(String(80))
    gross_income_vnd: Mapped[Decimal]=mapped_column(Numeric(20,2))
    withholding_tax_vnd: Mapped[Decimal]=mapped_column(Numeric(20,2))
    source_document_ref: Mapped[str]=mapped_column(String(255))
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now_utc)
class Approval(Base):
    __tablename__="approvals"
    id: Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    unit_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("units.id",ondelete="RESTRICT"),index=True)
    batch_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("import_batches.id",ondelete="RESTRICT"),index=True)
    actor_id: Mapped[uuid.UUID]=mapped_column(ForeignKey("users.id",ondelete="RESTRICT"))
    decision: Mapped[str]=mapped_column(String(20))
    comment: Mapped[str|None]=mapped_column(Text,nullable=True)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now_utc)
class AuditEvent(Base):
    __tablename__="audit_events"
    id: Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    unit_id: Mapped[uuid.UUID|None]=mapped_column(UUID(as_uuid=True),nullable=True,index=True)
    actor_id: Mapped[uuid.UUID|None]=mapped_column(UUID(as_uuid=True),nullable=True)
    action: Mapped[str]=mapped_column(String(100))
    entity_type: Mapped[str]=mapped_column(String(80))
    entity_id: Mapped[str]=mapped_column(String(80))
    trace_id: Mapped[str]=mapped_column(String(80))
    event_data: Mapped[dict]=mapped_column(JSON)
    previous_hash: Mapped[str]=mapped_column(String(64))
    event_hash: Mapped[str]=mapped_column(String(64),unique=True)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now_utc)
