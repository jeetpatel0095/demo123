# Interview walkthrough (5 minutes)

1. Explain why native stock projections and historical-demand ML are different.
2. Open StockSense AI, show daily demand records and create a forecast.
3. Explain chronological holdout, baseline and the selected model's MAE.
4. Create an inventory risk record with sample on-hand and incoming quantities.
5. Review a purchase recommendation, then show the dashboard.
6. Open the public page at /stocksense.
7. Walk through module dependencies, independent Python library, ACLs and tests.
8. Be honest: RFQ automation, live history ingestion and deployment testing remain future work.

Example with a ready forecast of 200 units, stock 50, expected receipts 10,
and safety buffer 20: suggested quantity = 160 units. This is a planning
recommendation, not an automatic purchase order.
