# StockSense AI Threat Model

## Assets

- User credentials and reset links
- Google OAuth configuration
- Company inventory, supplier and purchase records
- ML observations and model artifacts
- PostgreSQL data and backups
- Security audit events

## Trust boundaries

- Public website and authentication endpoints
- Authenticated Odoo web/RPC boundary
- PostgreSQL network
- Container and reverse-proxy boundary
- External Google authorization endpoint

## Primary threats and controls

- Credential attacks: native Odoo password hashing, reset links, account lockout or rate limiting at the proxy, CSRF tokens, strong-password validation.
- Account enumeration: password recovery responses must remain generic.
- OAuth takeover: use native `auth_oauth`, exact HTTPS callback URLs, verified email and account-link review.
- Broken access control: Odoo ACLs and record rules, server-side checks, company-scoped records.
- Session attacks: native signed Odoo sessions, HttpOnly/SameSite cookies, password-change invalidation and TLS termination.
- RFQ misuse: purchase-manager permissions and explicit approval are required; server methods must not use `sudo()` to bypass authorization.
- Confidential ML data: validate datasets, restrict training routes and do not serve business records publicly.
- Database exposure: PostgreSQL is not published by Compose and should remain isolated behind the application network.

## Residual risks

- Odoo Community has no Enterprise-only 2FA or session UI guarantee; native `auth_totp` can be enabled but privileged-account policy and recovery require operational validation.
- Google OAuth requires a real provider registration and secrets.
- Rate limiting, WAF controls and malware scanning require a production reverse proxy or service.
- Container and dependency findings must be reviewed continuously.
