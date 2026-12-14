DO $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'tncn_app') THEN
    CREATE ROLE tncn_app LOGIN PASSWORD 'local-app-dev-only' NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT NOBYPASSRLS;
  END IF;
END
$$;
GRANT CONNECT ON DATABASE tncn TO tncn_app;
GRANT USAGE ON SCHEMA public TO tncn_app;
GRANT SELECT ON users, units, memberships TO tncn_app;
GRANT SELECT, INSERT, UPDATE ON import_batches TO tncn_app;
GRANT SELECT, INSERT ON import_rows, payments, approvals, audit_events TO tncn_app;
REVOKE UPDATE, DELETE, TRUNCATE, REFERENCES, TRIGGER ON audit_events FROM tncn_app;
REVOKE CREATE ON SCHEMA public FROM tncn_app;
