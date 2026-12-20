{
    "name": "StockSense AI: Authentication and Security",
    "version": "19.0.1.0.0",
    "summary": "Secure native Odoo authentication and security auditing",
    "category": "Productivity/Discuss",
    "author": "StockSense AI Contributors",
    "license": "LGPL-3",
    "depends": ["stocksense_core", "auth_signup", "auth_oauth", "auth_totp", "portal", "website"],
    "data": [
        "security/auth_groups.xml",
        "security/auth_rules.xml",
        "security/ir.model.access.csv",
        "views/login_templates.xml",
        "views/signup_templates.xml",
        "views/account_security_views.xml",
        "views/security_event_views.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "stocksense_auth/static/src/js/auth.js",
            "stocksense_auth/static/src/scss/auth.scss",
        ],
    },
    "installable": True,
    "application": False,
}
