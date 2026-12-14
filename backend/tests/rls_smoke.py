import asyncio
import asyncpg

DSN = "postgresql://tncn:ci-password@localhost:5432/tncn"
U1, U2 = "00000000-0000-4000-8000-000000000001", "00000000-0000-4000-8000-000000000002"
A1, A2 = "00000000-0000-4000-8000-000000000011", "00000000-0000-4000-8000-000000000012"
B1, B2 = "00000000-0000-4000-8000-000000000021", "00000000-0000-4000-8000-000000000022"

async def main():
    conn = await asyncpg.connect(DSN)
    tx = conn.transaction()
    await tx.start()
    try:
        await conn.execute("CREATE ROLE tncn_rls_test NOLOGIN")
        await conn.execute("GRANT USAGE ON SCHEMA public TO tncn_rls_test")
        await conn.execute("GRANT SELECT ON units,memberships,import_batches,import_rows,payments,approvals,audit_events TO tncn_rls_test")
        await conn.execute("INSERT INTO units(id,code,name) VALUES($1,$2,$3),($4,$5,$6)", U1,"RLS-A","RLS A",U2,"RLS-B","RLS B")
        await conn.execute("INSERT INTO users(id,google_sub,email,display_name) VALUES($1,$2,$3,$4),($5,$6,$7,$8)", A1,"sub-a","a@example.invalid","A",A2,"sub-b","b@example.invalid","B")
        await conn.execute("INSERT INTO memberships(unit_id,user_id,role) VALUES($1,$2,'ACCOUNTANT'),($3,$4,'ACCOUNTANT')",U1,A1,U2,A2)
        await conn.execute("INSERT INTO import_batches(id,unit_id,uploaded_by,file_name,file_sha256,file_size,row_count) VALUES($1,$2,$3,'a.xlsx',repeat('a',64),1,1),($4,$5,$6,'b.xlsx',repeat('b',64),1,1)",B1,U1,A1,B2,U2,A2)
        await conn.execute("INSERT INTO payments(unit_id,source_batch_id,source_row_sha256,employee_internal_id,payment_date,income_type,gross_income_vnd,withholding_tax_vnd,source_document_ref) VALUES($1,$2,repeat('1',64),'EMP-A','2026-10-01','DEMO',100,0,'A'),($3,$4,repeat('2',64),'EMP-B','2026-10-01','DEMO',200,0,'B')",U1,B1,U2,B2)
        await conn.execute("SET LOCAL ROLE tncn_rls_test")
        await conn.execute("SELECT set_config('app.current_user_id',$1,true)",A1)
        units = await conn.fetch("SELECT id FROM units")
        memberships = await conn.fetch("SELECT unit_id FROM memberships")
        assert [str(row["id"]) for row in units] == [U1], units
        assert [str(row["unit_id"]) for row in memberships] == [U1], memberships
        await conn.execute("SELECT set_config('app.current_unit_id',$1,true)",U1)
        payments = await conn.fetch("SELECT unit_id,employee_internal_id FROM payments")
        assert len(payments) == 1 and payments[0]["employee_internal_id"] == "EMP-A", payments
    finally:
        await tx.rollback()
        await conn.close()

asyncio.run(main())
