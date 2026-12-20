# Implementation status and roadmap

| Capability | Status in starter |
|---|---|
| Dated daily demand records and forecast persistence | Coded; Odoo runtime unverified |
| Ridge regression with weekday and trend features | Implemented and unit-testable independently |
| Chronological holdout and seven-day mean baseline | Implemented and unit-testable independently |
| Shortage and replenishment calculation | Implemented; uses manual snapshots |
| Product opt-in field and company-scoped ACLs | Starter implementation; security audit pending |
| Purchase recommendation records | Coded; no RFQ automation |
| OWL overview and QWeb public route | Coded; browser/runtime unverified |
| Automated native sales history extraction | Planned |
| Warehouse-specific live stock, reservations, receipts | Planned |
| Seasonal/festival event model, XGBoost | Planned |
| Supplier delay classifier and scoring | Planned |
| Dead-stock model and anomaly detection | Planned |
| Dynamic safety stock optimization | Planned |
| SHAP and persistent model registry | Planned |
| Cron scheduling and draft-RFQ wizard | Planned |
| Customer portal and production deployment | Planned |

Next priorities:
1. Install and run Odoo tests; add company isolation and negative permission tests.
2. Implement reliable history aggregation and warehouse-aware snapshots.
3. Add lead-time demand, supplier MOQ, UoM rounding and pending-order deduplication.
4. Generate native draft RFQs under purchase-user permissions after explicit review.
5. Add walk-forward evaluation with seasonal features and monitor forecast degradation.
