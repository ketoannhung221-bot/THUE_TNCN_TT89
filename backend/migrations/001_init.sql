CREATE EXTENSION IF NOT EXISTS pgcrypto;
CREATE TYPE membership_role AS ENUM ('UNIT_ADMIN','ACCOUNTANT','REVIEWER','VIEWER');
CREATE TYPE batch_status AS ENUM ('PENDING_REVIEW','APPROVED','REJECTED');
CREATE TABLE units (id uuid PRIMARY KEY DEFAULT gen_random_uuid(),code varchar(40) UNIQUE NOT NULL,name varchar(200) NOT NULL,active boolean NOT NULL DEFAULT true);
CREATE TABLE users (id uuid PRIMARY KEY DEFAULT gen_random_uuid(),google_sub varchar(255) UNIQUE NOT NULL,email varchar(320) UNIQUE NOT NULL,display_name varchar(200) NOT NULL,active boolean NOT NULL DEFAULT true);
CREATE TABLE memberships (id uuid PRIMARY KEY DEFAULT gen_random_uuid(),unit_id uuid NOT NULL REFERENCES units(id) ON DELETE RESTRICT,user_id uuid NOT NULL REFERENCES users(id) ON DELETE RESTRICT,role membership_role NOT NULL,active boolean NOT NULL DEFAULT true,CONSTRAINT uq_membership_unit_user UNIQUE(unit_id,user_id));
CREATE INDEX ix_memberships_user ON memberships(user_id);
CREATE TABLE import_batches (id uuid PRIMARY KEY DEFAULT gen_random_uuid(),unit_id uuid NOT NULL REFERENCES units(id) ON DELETE RESTRICT,uploaded_by uuid NOT NULL REFERENCES users(id) ON DELETE RESTRICT,file_name varchar(255) NOT NULL,file_sha256 char(64) NOT NULL,file_size integer NOT NULL CHECK(file_size>0),row_count integer NOT NULL CHECK(row_count>0),status batch_status NOT NULL DEFAULT 'PENDING_REVIEW',created_at timestamptz NOT NULL DEFAULT now(),CONSTRAINT uq_import_batch_file_per_unit UNIQUE(unit_id,file_sha256));
CREATE INDEX ix_import_batches_unit ON import_batches(unit_id);
CREATE TABLE import_rows (id uuid PRIMARY KEY DEFAULT gen_random_uuid(),batch_id uuid NOT NULL REFERENCES import_batches(id) ON DELETE RESTRICT,row_number integer NOT NULL,payload jsonb NOT NULL,row_sha256 char(64) NOT NULL,valid boolean NOT NULL DEFAULT true,error text,UNIQUE(batch_id,row_number));
CREATE INDEX ix_import_rows_batch ON import_rows(batch_id);
CREATE TABLE payments (id uuid PRIMARY KEY DEFAULT gen_random_uuid(),unit_id uuid NOT NULL REFERENCES units(id) ON DELETE RESTRICT,source_batch_id uuid NOT NULL REFERENCES import_batches(id) ON DELETE RESTRICT,source_row_sha256 char(64) NOT NULL,employee_internal_id varchar(80) NOT NULL,payment_date date NOT NULL,income_type varchar(80) NOT NULL,gross_income_vnd numeric(20,2) NOT NULL CHECK(gross_income_vnd>=0),withholding_tax_vnd numeric(20,2) NOT NULL CHECK(withholding_tax_vnd>=0),source_document_ref varchar(255) NOT NULL,created_at timestamptz NOT NULL DEFAULT now(),UNIQUE(unit_id,source_row_sha256));
CREATE INDEX ix_payments_unit_date ON payments(unit_id,payment_date);
CREATE TABLE approvals (id uuid PRIMARY KEY DEFAULT gen_random_uuid(),unit_id uuid NOT NULL REFERENCES units(id) ON DELETE RESTRICT,batch_id uuid NOT NULL REFERENCES import_batches(id) ON DELETE RESTRICT,actor_id uuid NOT NULL REFERENCES users(id) ON DELETE RESTRICT,decision varchar(20) NOT NULL CHECK(decision IN ('APPROVE','REJECT')),comment text,created_at timestamptz NOT NULL DEFAULT now());
CREATE TABLE audit_events (id uuid PRIMARY KEY DEFAULT gen_random_uuid(),unit_id uuid,actor_id uuid,action varchar(100) NOT NULL,entity_type varchar(80) NOT NULL,entity_id varchar(80) NOT NULL,trace_id varchar(80) NOT NULL,event_data jsonb NOT NULL,previous_hash char(64) NOT NULL,event_hash char(64) UNIQUE NOT NULL,created_at timestamptz NOT NULL DEFAULT now());
CREATE INDEX ix_audit_unit_created ON audit_events(unit_id,created_at DESC);
CREATE FUNCTION deny_audit_mutation() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN RAISE EXCEPTION 'audit_events is append-only'; END; $$;
CREATE TRIGGER audit_events_no_update_delete BEFORE UPDATE OR DELETE ON audit_events FOR EACH ROW EXECUTE FUNCTION deny_audit_mutation();
-- Production app role must not own tables and must have no UPDATE/DELETE/DDL grants on audit_events.
