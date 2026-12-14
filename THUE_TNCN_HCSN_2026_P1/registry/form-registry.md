# Form Registry — preliminary
**Status:** VERIFIED_PARTIAL / NOT APPROVED

## Forms confirmed by official Tax Service Portal listing
| Form | Purpose stated by portal | Status |
|---|---|---|
| 05/QTT-TNCN | Annual PIT finalization return for organization/person paying salary and wages | Form ID confirmed; field schema pending |
| 05-1/BK-QTT-TNCN | Detailed list of persons under progressive tax schedule | Form ID confirmed; field schema pending |
| 05-2/BK-QTT-TNCN | Detailed list of persons under flat tax rates | Form ID confirmed; field schema pending |
| 05-3/BK-QTT-TNCN | Detailed list of dependents | Form ID confirmed; field schema pending |

## Transition
The portal says the four forms use TT80/2021 templates from 01/07/2026 until the implementation timeline under Article 99(2) TT89/2026. GDT's 29/11/2026 notice says HTKK 5.8.6 supports the 05/QTT-TNCN return under TT89 from 28/11/2026. This supports a transition milestone for the main return, but does not by itself prove the precise version and field-level schema of all appendices or eTax channels.

## Not yet verified
- All field names, codes, data types, length/precision.
- Required/optional/conditional fields.
- Aggregation and reconciliation rules between return and appendices.
- Whether 05/KK-TNCN requires appendices for this organization category and which version applies.
- XML schema and upload validation behavior.
- Correction form and amended-return field mapping.

## Prohibited assumption
Do not map columns based on form titles or prior-year templates. Obtain official TT89 appendix files and current HTKK/eTax schemas first.
