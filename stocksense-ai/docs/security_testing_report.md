# Security Testing Report

## Executed checks

- Repository static validation
- Ruff lint
- Standalone ML unit tests
- Docker image build
- Odoo HTTP database-selector probe

## Security checks to execute

The environment should run:

```sh
bandit -r addons ml_engine scripts -lll
pip-audit -r requirements.txt
gitleaks detect --source .
docker compose run --rm odoo odoo -d stocksense_test -i stocksense_suite,stocksense_auth --test-enable --stop-after-init
```

Run OWASP ZAP only against an explicitly authorized local instance.

## Known remaining work

- Live Odoo module-install and HttpCase results
- Google provider end-to-end verification with real credentials
- Native 2FA enrollment and recovery testing
- Login and API rate limiting
- Active-session management
- Cross-company and direct-RPC authorization tests
- Malware scanning and encrypted backup validation
- Container and application security-scan findings
