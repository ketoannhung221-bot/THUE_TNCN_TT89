from collections import defaultdict
from decimal import Decimal

def _base_key(employee_id, payment_date, income_type, source_ref):
    return (str(employee_id), str(payment_date), str(income_type), str(source_ref))

def compare_payment_rows(source_rows, ledger_rows):
    """Compare independently supplied source rows with approved unit ledger rows."""
    ledger_by_base = defaultdict(list)
    for item in ledger_rows:
        key = _base_key(item.employee_internal_id, item.payment_date.isoformat(),
                        item.income_type, item.source_document_ref)
        ledger_by_base[key].append(item)

    matched = []
    amount_mismatches = []
    missing_in_database = []
    for source in source_rows:
        row = source["payload"]
        key = _base_key(row["employee_internal_id"], row["payment_date"],
                        row["income_type"], row["source_document_ref"])
        candidates = ledger_by_base.get(key, [])
        source_amounts = (Decimal(row["gross_income_vnd"]), Decimal(row["withholding_tax_vnd"]))
        exact_index = next((i for i, item in enumerate(candidates)
            if (Decimal(item.gross_income_vnd), Decimal(item.withholding_tax_vnd)) == source_amounts), None)
        if exact_index is not None:
            item = candidates.pop(exact_index)
            matched.append({"source_row": source["row_number"], "payment_id": str(item.id)})
        elif candidates:
            item = candidates.pop(0)
            amount_mismatches.append({
                "source_row": source["row_number"], "payment_id": str(item.id),
                "employee_internal_id": key[0], "payment_date": key[1], "source_document_ref": key[3],
                "source_gross_income_vnd": str(source_amounts[0]), "ledger_gross_income_vnd": str(item.gross_income_vnd),
                "source_withholding_tax_vnd": str(source_amounts[1]), "ledger_withholding_tax_vnd": str(item.withholding_tax_vnd),
            })
        else:
            missing_in_database.append({"source_row": source["row_number"], "employee_internal_id": key[0],
                "payment_date": key[1], "source_document_ref": key[3]})

    missing_in_source = []
    for candidates in ledger_by_base.values():
        for item in candidates:
            missing_in_source.append({"payment_id": str(item.id),
                "employee_internal_id": item.employee_internal_id,
                "payment_date": item.payment_date.isoformat(),
                "source_document_ref": item.source_document_ref})

    return {
        "matched_count": len(matched),
        "amount_mismatch_count": len(amount_mismatches),
        "missing_in_database_count": len(missing_in_database),
        "missing_in_source_count": len(missing_in_source),
        "matched": matched,
        "amount_mismatches": amount_mismatches,
        "missing_in_database": missing_in_database,
        "missing_in_source": missing_in_source,
    }
