# Security Architecture

## Components

```mermaid
flowchart LR
    Browser -->|HTTPS| Nginx
    Nginx -->|Trusted proxy| Odoo
    Odoo -->|ORM only| PostgreSQL
    Odoo -->|Native OAuth| Google
    Odoo --> AuthModels[ACLs and Record Rules]
    Odoo --> Audit[Security Event Log]
```

PostgreSQL is attached to the internal Docker network and is not published to host ports. Odoo uses a runtime-only configuration and environment variables for database and master passwords.

## Authentication

The custom pages reuse native Odoo `/web/login`, `/web/signup`, `/web/reset_password`, `auth_oauth` and `auth_totp` routes. Public signups create portal users through native signup. Internal employee accounts are created by administrators rather than public signup.

## Authorization

StockSense groups supplement native Odoo Inventory and Purchase groups. Sensitive model methods enforce group checks in addition to ACLs and record rules.

## Headers and transport

The supplied Nginx configuration enables HTTPS redirection, HSTS, CSP, frame protection, MIME sniffing protection and Referrer/Permissions policies. Replace placeholder certificates and tune CSP after browser testing.
