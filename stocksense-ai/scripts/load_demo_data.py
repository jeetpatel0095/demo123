"""Run via Odoo shell with env available; creates synthetic per-day observations.
Usage: cat scripts/load_demo_data.py | docker compose run --rm -T odoo odoo shell -d stocksense
Run only on a demo database.
"""
from datetime import date, timedelta

# The self-contained generator avoids host paths inside the Odoo container.
from random import Random

random = Random(42)
product = env["product.product"].search([("default_code", "=", "SS-DEMO-001")], limit=1)  # noqa: F821
if not product:
    product = env["product.product"].create({  # noqa: F821
        "name": "Wireless Keyboard (Demo)", "default_code": "SS-DEMO-001",
        "stocksense_enabled": True,
    })
history = env["stocksense.sales.history"]  # noqa: F821
start = date.today() - timedelta(days=84)
rows = []
for i in range(84):
    day = start + timedelta(days=i)
    if not history.search_count([("product_id", "=", product.id), ("company_id", "=", env.company.id), ("date", "=", day)]):  # noqa: F821
        qty = max(0, round(15 + i * 0.25 + (5 if day.weekday() < 5 else -3) + random.gauss(0, 2)))
        rows.append({"product_id": product.id, "date": day, "quantity": qty, "company_id": env.company.id})  # noqa: F821
if rows:
    history.create(rows)
env.cr.commit()  # noqa: F821
print(f"Loaded {len(rows)} new synthetic daily demand rows for {product.display_name}.")
