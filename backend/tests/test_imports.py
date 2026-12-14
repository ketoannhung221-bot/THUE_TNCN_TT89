from datetime import date
from io import BytesIO
from openpyxl import Workbook
from fastapi import HTTPException
import pytest
from app.imports import HEADERS,parse_payment_workbook

def make_book(headers=HEADERS,row=None):
    wb=Workbook(); ws=wb.active; ws.append(list(headers))
    ws.append(row or [date(2026,10,1),"EMP-001","Salary",1000000,0,"PAY-001"])
    stream=BytesIO(); wb.save(stream); return stream.getvalue()

def test_valid_workbook_parses_and_hashes():
    rows,digest=parse_payment_workbook(make_book())
    assert len(digest)==64 and rows[0]["payload"]["employee_internal_id"]=="EMP-001"
    assert rows[0]["payload"]["gross_income_vnd"]=="1000000"

def test_rejects_unapproved_headers():
    with pytest.raises(HTTPException) as exc: parse_payment_workbook(make_book(headers=("name","amount")))
    assert exc.value.status_code==422

def test_rejects_formula_cells():
    with pytest.raises(HTTPException) as exc:
        parse_payment_workbook(make_book(row=[date(2026,10,1),"EMP-001","Salary","=1+1",0,"PAY-001"]))
    assert exc.value.status_code==422

def test_identical_rows_keep_distinct_source_positions():
    wb=Workbook(); ws=wb.active; ws.append(list(HEADERS))
    row=[date(2026,10,1),"EMP-001","Salary",1000000,0,"PAY-001"]
    ws.append(row); ws.append(row)
    stream=BytesIO(); wb.save(stream)
    rows,_=parse_payment_workbook(stream.getvalue())
    assert len(rows)==2 and rows[0]["row_sha256"]!=rows[1]["row_sha256"]

def test_rejects_negative_amounts():
    with pytest.raises(HTTPException) as exc:
        parse_payment_workbook(make_book(row=[date(2026,10,1),"EMP-001","Salary",-1,0,"PAY-001"]))
    assert exc.value.status_code==422
