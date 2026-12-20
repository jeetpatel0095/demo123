from odoo import api, fields, models
from odoo.exceptions import ValidationError


class SalesHistory(models.Model):
    _name = "stocksense.sales.history"
    _description = "Daily Product Demand Observation"
    _rec_name = "product_id"
    _order = "date desc, id desc"
    _check_company_auto = True

    product_id = fields.Many2one("product.product", required=True, check_company=True, index=True)
    company_id = fields.Many2one("res.company", required=True, default=lambda self: self.env.company, index=True)
    date = fields.Date(required=True, index=True)
    quantity = fields.Float(required=True, help="Demand in the product's stock UoM. Enter zero for days without demand.")

    _unique_observation = models.Constraint(
        "UNIQUE(company_id, product_id, date)", "Only one observation per product, company and date."
    )

    @api.constrains("quantity")
    def _check_quantity(self):
        for record in self:
            if record.quantity < 0:
                raise ValidationError("Demand cannot be negative.")
