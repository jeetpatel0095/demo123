# Synthetic sample data
The CSV contains 84 consecutive days of fictional demand for one product.
It contains no customer information and is not evidence of real-world accuracy.
The Odoo-shell generator creates equivalent recent demo history using a fixed seed.
For real use, derive demand from authorized native Odoo transactions, deduplicate
returns, align UoMs, account for stockout-censored demand and include zero-demand days.
