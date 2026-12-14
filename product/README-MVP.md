# THUE_TNCN_HCSN — Commercial MVP preview

Version 0.1.0. Status: interactive UI prototype; NOT production and NOT legal approval.

## Included modules
1. Dashboard and metrics.
2. Individual profile registry (internal IDs only; no citizen-ID field).
3. Actual-payment register (payment date, income category, gross amount, user-entered withholding and source evidence).
4. Withholding control and reconciliation view.
5. Quarterly preparation checklist: 05/KK-TNCN and 05-1/PBT-KK-TNCN identity only.
6. Annual preparation checklist: 05/QTT-TNCN and appendices identity only.
7. Document workspace and CSV export.

## Limits
- Synthetic sample records only; stored in browser localStorage.
- No backend database, login, RBAC, tenant isolation, encryption, backup, audit log or approval workflow.
- No tax calculation, exemption determination, official field mapping, XML generation or eTax submission.
- Do not enter real taxpayer data or use this build to prepare or submit declarations.

## Standalone browser preview
Open `preview/index.html` directly in a browser. This is a local demo with browser-only storage; it is not hosted and must not receive real personal data.

## Apps Script Web App deployment
1. Create a standalone Apps Script project in the authorized Google account.
2. Set its Script ID in a local .clasp.json (never commit tokens or credentials).
3. Install clasp and authenticate locally; push files from apps-script/.
4. In Apps Script choose Deploy → New deployment → Web app.
5. Keep access restricted to the owner for the first preview.
6. Test only with synthetic data. Do not widen access before security and privacy review.

No Google account token or Apps Script project ID is stored in this repository. A live deployment URL cannot be created from GitHub alone.

## Google Sites
New Google Sites cannot be created/edited through the deprecated Classic Sites API. After the Web App is deployed, create a New Google Site manually and embed/link the Web App URL. See sites/GOOGLE-SITES-PUBLISH-GUIDE.md.

## Visual
Navy / warm gold / white; responsive dashboard; CSS perspective cards and 3D preview toggle.

## Production release requirements
Approved legal rules and form schemas; independently validated calculation engine; authentication and unit-level RBAC; secure persistence; encryption; audit trail; backup/restore; privacy and security review; end-to-end QA; independent legal, accounting and technical sign-off.
