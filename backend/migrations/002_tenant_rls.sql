ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE users FORCE ROW LEVEL SECURITY;
CREATE POLICY user_identity_scope ON users
  USING (google_sub = NULLIF(current_setting('app.google_sub', true), ''))
  WITH CHECK (google_sub = NULLIF(current_setting('app.google_sub', true), ''));

-- Enable PostgreSQL row-level security as a second isolation layer.
-- API must set app.current_user_id after identity lookup and app.current_unit_id
-- only after checking an active membership for that user.
ALTER TABLE memberships ENABLE ROW LEVEL SECURITY;
ALTER TABLE memberships FORCE ROW LEVEL SECURITY;
CREATE POLICY membership_self_scope ON memberships
  USING (user_id = NULLIF(current_setting('app.current_user_id', true), '')::uuid)
  WITH CHECK (user_id = NULLIF(current_setting('app.current_user_id', true), '')::uuid);

ALTER TABLE units ENABLE ROW LEVEL SECURITY;
ALTER TABLE units FORCE ROW LEVEL SECURITY;
CREATE POLICY unit_membership_scope ON units
  USING (id IN (
    SELECT unit_id FROM memberships
    WHERE user_id = NULLIF(current_setting('app.current_user_id', true), '')::uuid
      AND active = true
  ));

ALTER TABLE import_batches ENABLE ROW LEVEL SECURITY;
ALTER TABLE import_batches FORCE ROW LEVEL SECURITY;
CREATE POLICY import_batch_unit_scope ON import_batches
  USING (unit_id = NULLIF(current_setting('app.current_unit_id', true), '')::uuid)
  WITH CHECK (unit_id = NULLIF(current_setting('app.current_unit_id', true), '')::uuid);

ALTER TABLE import_rows ENABLE ROW LEVEL SECURITY;
ALTER TABLE import_rows FORCE ROW LEVEL SECURITY;
CREATE POLICY import_row_unit_scope ON import_rows
  USING (EXISTS (
    SELECT 1 FROM import_batches b
    WHERE b.id = import_rows.batch_id
      AND b.unit_id = NULLIF(current_setting('app.current_unit_id', true), '')::uuid
  ))
  WITH CHECK (EXISTS (
    SELECT 1 FROM import_batches b
    WHERE b.id = import_rows.batch_id
      AND b.unit_id = NULLIF(current_setting('app.current_unit_id', true), '')::uuid
  ));

ALTER TABLE payments ENABLE ROW LEVEL SECURITY;
ALTER TABLE payments FORCE ROW LEVEL SECURITY;
CREATE POLICY payment_unit_scope ON payments
  USING (unit_id = NULLIF(current_setting('app.current_unit_id', true), '')::uuid)
  WITH CHECK (unit_id = NULLIF(current_setting('app.current_unit_id', true), '')::uuid);

ALTER TABLE approvals ENABLE ROW LEVEL SECURITY;
ALTER TABLE approvals FORCE ROW LEVEL SECURITY;
CREATE POLICY approval_unit_scope ON approvals
  USING (unit_id = NULLIF(current_setting('app.current_unit_id', true), '')::uuid)
  WITH CHECK (unit_id = NULLIF(current_setting('app.current_unit_id', true), '')::uuid);

ALTER TABLE audit_events ENABLE ROW LEVEL SECURITY;
ALTER TABLE audit_events FORCE ROW LEVEL SECURITY;
CREATE POLICY audit_unit_scope ON audit_events
  USING (unit_id = NULLIF(current_setting('app.current_unit_id', true), '')::uuid)
  WITH CHECK (unit_id = NULLIF(current_setting('app.current_unit_id', true), '')::uuid);
