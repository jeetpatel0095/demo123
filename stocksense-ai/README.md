# StockSense AI
**Predict smarter. Stock better.**

An interview-oriented starter for extending Odoo 19 Community with
historical-demand ML and inventory planning. Python, PostgreSQL, Odoo ORM,
QWeb, OWL, scikit-learn and Docker Compose.

**Status:** development starter, not a deployed or production-tested ERP.
See [implementation status](docs/roadmap.md) and [architecture](docs/architecture.md).

## Modules

| Add-on | Responsibility |
|---|---|
| stocksense_core | Shared groups, root menu and product extension |
| stocksense_forecasting | Daily observations, forecast computation and results |
| stocksense_inventory | Manual inventory snapshot and shortage calculation |
| stocksense_procurement | Purchase recommendation planning records |
| stocksense_dashboard | OWL live record counts |
| stocksense_website | Public QWeb landing page |
| stocksense_suite | Meta-module that installs the full suite |

The standalone ML library lives in `ml_engine/src/stocksense_ml/`.
Native Odoo sales, stock and purchases remain the system of record.

## Get started (local Docker, Windows PowerShell or Linux/macOS)

Install Docker Desktop (or Docker Engine with Compose), unzip the archive,
open a terminal in its root, copy the environment template and replace both
passwords with strong independent values.

```sh
# Linux/macOS
cp .env.example .env
# PowerShell alternative: Copy-Item .env.example .env
docker compose up --build -d
docker compose logs -f odoo
```

1. Open http://localhost:8069 and create a database named `stocksense`.
   Use the master password from your .env file and set your own admin login.
2. Enable developer mode, open Apps, update the Apps List and search
   "StockSense AI: Complete Suite". Install the suite.
3. In Settings > Users & Companies > Users, assign the StockSense Manager
   group to your demonstration user (and native Odoo permissions as needed).
4. Open the StockSense AI menu. The public landing page is
   http://localhost:8069/stocksense.
5. Load synthetic history using the shell command below, or enter at least
   28 consecutive daily demand records from the History screen.
   Stop the web service for the shell import to avoid concurrent changes.

```sh
# Linux/macOS/Git Bash
docker compose stop odoo
cat scripts/load_demo_data.py | docker compose run --rm -T odoo odoo shell -d stocksense
docker compose up -d odoo
```
PowerShell equivalent: `Get-Content -Raw scripts/load_demo_data.py | docker compose run --rm -T odoo odoo shell -d stocksense`.

6. Create a Demand Forecast for Wireless Keyboard (Demo), enter a 30-day
   horizon and click Generate Forecast. The as-of date is the last observed
   demand date; forecasts are for subsequent days, not necessarily today.
7. Create an Inventory Risk linked to the ready forecast. Enter on-hand,
   incoming and safety stock in the same UoM. Then create a Purchase
   Recommendation linked to that risk. Review the dashboard.

## Local ML tests (no Odoo required)

```sh
python -m venv .venv
# Activate the virtual environment for your shell.
python -m pip install -r requirements-dev.txt
PYTHONPATH=ml_engine/src python -m unittest discover -s ml_engine/tests -v
python scripts/validate_repository.py
ruff check addons ml_engine scripts
```

## Odoo integration tests (requires Docker and an installed suite)

Use a disposable fresh database, not your working database. The command
requires database credentials supplied by the compose service and the
official Odoo entrypoint. It initializes Odoo and attempts the included tests.

```sh
docker compose stop odoo
docker compose run --rm odoo odoo -d stocksense_test -i stocksense_suite --test-enable --stop-after-init --http-port=8070
docker compose up -d odoo
```

## Forecast approach and limitations

Ridge regression uses trend and weekday indicators. The last seven days
are held out chronologically; compare MAE with a seven-day mean baseline,
select the better method and refit on all observations. This is a simple
starter, not a guarantee of future accuracy. No future covariates, lead-time
optimization or independent final test set are included. Sales may underestimate
true demand during stockouts. Safety stock, incoming and on-hand are manually
entered; recommendations do not automatically create RFQs or purchase orders.
The synthetic data is not business evidence.

## Documentation
- [Architecture](docs/architecture.md)
- [Implemented vs planned](docs/roadmap.md)
- [Interview demo](docs/interview_demo.md)
- [Security notes](SECURITY.md)
- Official Odoo 19 developer docs: https://www.odoo.com/documentation/19.0/developer.html
- Official Odoo container: https://hub.docker.com/_/odoo

## Validation status

See [validation report](docs/validation_report.md) for checks actually run
during archive creation. Odoo installation, PostgreSQL, OWL rendering and Docker
startup need verification on your machine. The project is deliberately not
filled with empty files for future features.
