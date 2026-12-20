# Architecture

```mermaid
flowchart TD
    Website[Public QWeb website]
    Dashboard[OWL dashboard] --> Procurement[Purchase recommendations]
    Procurement --> Inventory[Inventory risk assessments]
    Inventory --> Forecast[Demand forecasting and history]
    Forecast --> Core[Core permissions and product extension]
    Forecast --> ML[Independent stocksense_ml Python package]
    Inventory --> ML
    Core --> Native[Native Odoo stock, sales and purchase]
    Native --> DB[(PostgreSQL)]
    Forecast --> DB
    Inventory --> DB
    Procurement --> DB
```

Each analytics record belongs to a company; Odoo ORM manages persistence.
The ML package knows nothing about the ORM, database credentials or web server.
History is currently entered explicitly, not extracted automatically.
The dashboard uses the current user's ORM permissions; the public website
does not query business records. Purchase recommendations are planning records,
not confirmed orders. The suite meta-module installs the seven add-ons together.
