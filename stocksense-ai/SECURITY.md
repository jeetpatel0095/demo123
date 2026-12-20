# Security notes
This is a local development starter, not production-ready. Never expose
the Odoo database manager or PostgreSQL publicly. Replace example passwords,
restrict network access, use TLS, backups and least-privilege roles.
Analytics models have global company rules and analyst/manager ACLs.
These rules need multi-company and RPC testing before production.
Managers can edit analytics records: they are planning data, not immutable
audits. Keep model artifacts trusted; do not deserialize untrusted files.
Do not put personal/customer data or credentials in Git.
