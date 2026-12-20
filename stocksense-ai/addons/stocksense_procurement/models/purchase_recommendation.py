from odoo import fields, models


class PurchaseRecommendation(models.Model):
    _name = "stocksense.purchase.recommendation"
    _description = "Purchase Recommendation (Planning Only)"
    _rec_name = "risk_id"
    _check_company_auto = True

    company_id = fields.Many2one("res.company", required=True, default=lambda self: self.env.company, index=True)
    risk_id = fields.Many2one("stocksense.inventory.risk", required=True, check_company=True)
    product_id = fields.Many2one(related="risk_id.product_id", store=True)
    suggested_quantity = fields.Float(related="risk_id.suggested_quantity", store=True)
    supplier_id = fields.Many2one("res.partner", check_company=True)
    notes = fields.Text(help="Record the buyer's review. No RFQ is created by this starter.")
