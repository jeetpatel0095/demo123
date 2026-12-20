from odoo import fields, models


class ResUsers(models.Model):
    _inherit = "res.users"

    stocksense_internal_approval = fields.Boolean(
        default=False,
        help="Internal employee accounts require administrator approval before granting internal access.",
    )
    stocksense_totp_required = fields.Boolean(
        default=False,
        help="Require TOTP reauthentication for privileged StockSense operations.",
    )
