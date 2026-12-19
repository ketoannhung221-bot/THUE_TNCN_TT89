from collections import defaultdict
from decimal import Decimal


def _base_key(employee_id, payment_date, income_type, source_ref):
    return (str(employee_id), str(payment_date), str(income_type), str(source_ref))


def compare_payment_rows(source_rows, ledger_rows):
    """Compare source and ledger rows without arbitrarily pairing duplicate keys.

    Exact amounts are matched within each base-key group. A one-to-one unmatched
    pair is reported as an amount mismatch. Multiple unmatched candidates on
    both sides are reported as AMBIGUOUS and require human review.
    """
    source_by_base = defaultdict(list)
    ledger_by_base = defaultdict(list)

    for source in source_rows:
        row = source["payload"]
        key = _base_key(
            row["employee_internal_id"],
            row["payment_date"],
            row["income_type"],
            row["source_document_ref"],
        )
        amounts = (
            Decimal(row["gross_income_vnd"]),
            Decimal(row["withholding_tax_vnd"]),
        )
        source_by_base[key].append({"row_number": source["row_number"], "amounts": amounts})

    for item in ledger_rows:
        key = _base_key(
            item.employee_internal_id,
            item.payment_date.isoformat(),
            item.income_type,
            item.source_document_ref,
        )
        amounts = (
            Decimal(item.gross_income_vnd),
            Decimal(item.withholding_tax_vnd),
        )
        ledger_by_base[key].append({"item": item, "amounts": amounts})

    matched = []
    amount_mismatches = []
    missing_in_database = []
    missing_in_source = []
    ambiguous = []

    all_keys = sorted(set(source_by_base) | set(ledger_by_base))
    for key in all_keys:
        source_candidates = sorted(
            source_by_base.get(key, []),
            key=lambda row: (int(row["row_number"]), row["amounts"]),
        )
        ledger_candidates = sorted(
            ledger_by_base.get(key, []),
            key=lambda row: str(row["item"].id),
        )

        # Match exact amount pairs first. This is a multiset comparison.
        remaining_ledger = list(ledger_candidates)
        remaining_source = []
        for source in source_candidates:
            exact_index = next(
                (
                    index
                    for index, candidate in enumerate(remaining_ledger)
                    if candidate["amounts"] == source["amounts"]
                ),
                None,
            )
            if exact_index is None:
                remaining_source.append(source)
            else:
                ledger_match = remaining_ledger.pop(exact_index)
                matched.append(
                    {
                        "source_row": source["row_number"],
                        "payment_id": str(ledger_match["item"].id),
                        "match_method": "EXACT_BASE_KEY_AND_AMOUNTS",
                    }
                )

        if len(remaining_source) == 1 and len(remaining_ledger) == 1:
            source = remaining_source[0]
            ledger = remaining_ledger[0]
            item = ledger["item"]
            amount_mismatches.append(
                {
                    "source_row": source["row_number"],
                    "payment_id": str(item.id),
                    "employee_internal_id": key[0],
                    "payment_date": key[1],
                    "income_type": key[2],
                    "source_document_ref": key[3],
                    "source_gross_income_vnd": str(source["amounts"][0]),
                    "ledger_gross_income_vnd": str(ledger["amounts"][0]),
                    "source_withholding_tax_vnd": str(source["amounts"][1]),
                    "ledger_withholding_tax_vnd": str(ledger["amounts"][1]),
                }
            )
        elif remaining_source and remaining_ledger:
            ambiguous.append(
                {
                    "employee_internal_id": key[0],
                    "payment_date": key[1],
                    "income_type": key[2],
                    "source_document_ref": key[3],
                    "source_rows": [
                        {
                            "row_number": row["row_number"],
                            "gross_income_vnd": str(row["amounts"][0]),
                            "withholding_tax_vnd": str(row["amounts"][1]),
                        }
                        for row in remaining_source
                    ],
                    "ledger_rows": [
                        {
                            "payment_id": str(row["item"].id),
                            "gross_income_vnd": str(row["amounts"][0]),
                            "withholding_tax_vnd": str(row["amounts"][1]),
                        }
                        for row in remaining_ledger
                    ],
                    "reason": "MULTIPLE_UNMATCHED_ROWS_SHARE_THE_SAME_BASE_KEY",
                }
            )
        elif remaining_source:
            for row in remaining_source:
                missing_in_database.append(
                    {
                        "source_row": row["row_number"],
                        "employee_internal_id": key[0],
                        "payment_date": key[1],
                        "income_type": key[2],
                        "source_document_ref": key[3],
                    }
                )
        elif remaining_ledger:
            for row in remaining_ledger:
                item = row["item"]
                missing_in_source.append(
                    {
                        "payment_id": str(item.id),
                        "employee_internal_id": item.employee_internal_id,
                        "payment_date": item.payment_date.isoformat(),
                        "income_type": item.income_type,
                        "source_document_ref": item.source_document_ref,
                    }
                )

    return {
        "matched_count": len(matched),
        "amount_mismatch_count": len(amount_mismatches),
        "missing_in_database_count": len(missing_in_database),
        "missing_in_source_count": len(missing_in_source),
        "ambiguous_group_count": len(ambiguous),
        "ambiguous_source_row_count": sum(len(group["source_rows"]) for group in ambiguous),
        "ambiguous_ledger_row_count": sum(len(group["ledger_rows"]) for group in ambiguous),
        "matched": matched,
        "amount_mismatches": amount_mismatches,
        "missing_in_database": missing_in_database,
        "missing_in_source": missing_in_source,
        "ambiguous": ambiguous,
    }
