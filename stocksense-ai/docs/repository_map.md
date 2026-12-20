# Repository map

Generated from the starter archive.

```text
stocksense-ai/
├── .github/
│   └── workflows/
│       └── ci.yml
├── LICENSES/
│   └── GPL-3.0.txt
├── addons/
│   ├── stocksense_core/
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── product_template.py
│   │   ├── security/
│   │   │   └── stocksense_groups.xml
│   │   ├── views/
│   │   │   └── stocksense_menus.xml
│   │   ├── __init__.py
│   │   └── __manifest__.py
│   ├── stocksense_dashboard/
│   │   ├── static/
│   │   │   └── src/
│   │   │       └── dashboard/
│   │   │           ├── dashboard.js
│   │   │           ├── dashboard.scss
│   │   │           └── dashboard.xml
│   │   ├── views/
│   │   │   └── dashboard_actions.xml
│   │   ├── __init__.py
│   │   └── __manifest__.py
│   ├── stocksense_forecasting/
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── demand_forecast.py
│   │   │   └── sales_history.py
│   │   ├── security/
│   │   │   ├── company_rules.xml
│   │   │   └── ir.model.access.csv
│   │   ├── tests/
│   │   │   ├── __init__.py
│   │   │   └── test_demand_forecast.py
│   │   ├── views/
│   │   │   ├── demand_forecast_views.xml
│   │   │   └── sales_history_views.xml
│   │   ├── __init__.py
│   │   └── __manifest__.py
│   ├── stocksense_inventory/
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── inventory_risk.py
│   │   ├── security/
│   │   │   ├── company_rules.xml
│   │   │   └── ir.model.access.csv
│   │   ├── tests/
│   │   │   ├── __init__.py
│   │   │   └── test_inventory_risk.py
│   │   ├── views/
│   │   │   └── inventory_risk_views.xml
│   │   ├── __init__.py
│   │   └── __manifest__.py
│   ├── stocksense_procurement/
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── purchase_recommendation.py
│   │   ├── security/
│   │   │   ├── company_rules.xml
│   │   │   └── ir.model.access.csv
│   │   ├── views/
│   │   │   └── purchase_recommendation_views.xml
│   │   ├── __init__.py
│   │   └── __manifest__.py
│   ├── stocksense_suite/
│   │   ├── __init__.py
│   │   └── __manifest__.py
│   └── stocksense_website/
│       ├── controllers/
│       │   ├── __init__.py
│       │   └── website.py
│       ├── static/
│       │   └── src/
│       │       └── scss/
│       │           └── website.scss
│       ├── tests/
│       │   ├── __init__.py
│       │   └── test_website_routes.py
│       ├── views/
│       │   └── website_templates.xml
│       ├── __init__.py
│       └── __manifest__.py
├── config/
│   └── odoo.conf.example
├── data/
│   ├── sample/
│   │   └── daily_demand.csv
│   └── README.md
├── docs/
│   ├── architecture.md
│   ├── interview_demo.md
│   ├── roadmap.md
│   └── validation_report.md
├── ml_engine/
│   ├── src/
│   │   └── stocksense_ml/
│   │       ├── __init__.py
│   │       ├── forecasting.py
│   │       └── optimization.py
│   ├── tests/
│   │   ├── test_forecasting.py
│   │   └── test_optimization.py
│   └── pyproject.toml
├── scripts/
│   ├── load_demo_data.py
│   └── validate_repository.py
├── .dockerignore
├── .editorconfig
├── .env.example
├── .gitignore
├── CHANGELOG.md
├── Dockerfile
├── LICENSE
├── Makefile
├── README.md
├── SECURITY.md
├── compose.yaml
├── pyproject.toml
├── requirements-dev.txt
└── requirements.txt
```
