from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from uuid import uuid4
from app.reconciliation import compare_payment_rows

@dataclass
class LedgerRow:
    id: object
    employee_internal_id: str
    payment_date: date
    income_type: str
    gross_income_vnd: Decimal
    withholding_tax_vnd: Decimal
    source_document_ref: str

def source(row_number, gross, withheld=0, employee="EMP-01", ref="DOC-01"):
    return {"row_number":row_number,"payload":{
        "employee_internal_id":employee,"payment_date":"2026-10-01","income_type":"Salary",
        "gross_income_vnd":str(gross),"withholding_tax_vnd":str(withheld),
        "source_document_ref":ref}}

def ledger(gross, withheld=0, employee="EMP-01", ref="DOC-01"):
    return LedgerRow(uuid4(),employee,date(2026,10,1),"Salary",Decimal(str(gross)),
        Decimal(str(withheld)),ref)

def test_exact_rows_are_matched():
    result=compare_payment_rows([source(2,1000,50)],[ledger(1000,50)])
    assert result["matched_count"]==1
    assert result["amount_mismatch_count"]==0

def test_same_source_key_with_different_amount_is_mismatch():
    result=compare_payment_rows([source(2,1000,50)],[ledger(900,40)])
    assert result["amount_mismatch_count"]==1
    assert result["amount_mismatches"][0]["source_gross_income_vnd"]=="1000"

def test_unmatched_source_and_ledger_rows_are_separated():
    result=compare_payment_rows([source(2,1000,50,employee="EMP-A")],
        [ledger(900,40,employee="EMP-B")])
    assert result["missing_in_database_count"]==1
    assert result["missing_in_source_count"]==1

def test_duplicate_base_key_with_multiple_unmatched_candidates_is_ambiguous():
    result = compare_payment_rows(
        [source(2, 1000, 50), source(3, 1100, 55)],
        [ledger(900, 40), ledger(950, 45)],
    )
    assert result["matched_count"] == 0
    assert result["amount_mismatch_count"] == 0
    assert result["ambiguous_group_count"] == 1
    assert result["ambiguous_source_row_count"] == 2
    assert result["ambiguous_ledger_row_count"] == 2
    assert result["missing_in_database_count"] == 0
    assert result["missing_in_source_count"] == 0


def test_duplicate_exact_amounts_are_matched_as_a_multiset():
    result = compare_payment_rows(
        [source(2, 1000, 50), source(3, 1000, 50)],
        [ledger(1000, 50), ledger(1000, 50)],
    )
    assert result["matched_count"] == 2
    assert result["ambiguous_group_count"] == 0
    assert result["amount_mismatch_count"] == 0


def test_one_remaining_candidate_pair_is_reported_as_amount_mismatch():
    result = compare_payment_rows(
        [source(2, 1000, 50)],
        [ledger(900, 40)],
    )
    assert result["amount_mismatch_count"] == 1
    assert result["ambiguous_group_count"] == 0

