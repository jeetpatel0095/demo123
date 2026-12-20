from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    stocksense_enabled = fields.Boolean(
        string="Enable StockSense", default=False,
        help="Opt this product into future automated forecasting workflows.",
    )
