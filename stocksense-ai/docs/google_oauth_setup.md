# Google OAuth 2.0 Setup

## Google Cloud Console

1. Create or select a project.
2. Configure OAuth consent and add the approved support email and domains.
3. Create an OAuth 2.0 Web application client.
4. Add only exact callbacks for each environment, for example:
   - Development: `http://localhost:8069/auth_ocean/callback`
   - Production: `https://stocksense.example.com/auth_ocean/callback`
5. Store the client ID and secret in protected environment variables or the secret manager.

## Odoo provider configuration

In Odoo, enable Developer Mode and configure Authentication Providers with the Google client ID, secret and exact callback. Use the native provider implementation and do not place the client secret in JavaScript or source control.

Odoo `auth_oauth` validates provider responses as designed. Before production use, verify the provider issuer, audience, verified-email status and exact callback against the current Odoo 19 module behavior.

## Account linking

Only link a Google identity after provider-email verification and an explicit, secure match or sign-in flow. Never link by email without verification. Rejected, expired and duplicated authentication attempts must not create or modify internal employee accounts.
