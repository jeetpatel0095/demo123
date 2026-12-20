from odoo import fields, models


class StockSenseSecurityEvent(models.Model):
    _name = "stocksense.security.event"
    _description = "StockSense Security Audit Event"
    _order = "create_date desc, id desc"

    event_type = fields.Selection([
        ("login_success", "Successful Login"),
        ("login_failure", "Failed Login"),
        ("password_change", "Password Change"),
        ("password_reset", "Password Reset"),
        ("email_verification", "Email Verification"),
        ("oauth_link", "OAuth Account Link"),
        ("permission_change", "Permission Change"),
        ("sensitive_action", "Sensitive Action"),
    ], required=True, index=True)
    outcome = fields.Selection([("success", "Success"), ("failure", "Failure")], required=True)
    detail = fields.Char(required=True)
    ip_address = fields.Char(readonly=True)
    user_id = fields.Many2one("res.users", default=lambda self: self.env.user, readonly=True, index=True)
    company_id = fields.Many2one(
        "res.company",
        default=lambda self: self.env.company,
        readonly=True,
        index=True,
    )
