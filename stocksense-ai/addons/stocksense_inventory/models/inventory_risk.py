from odoo import api, fields, models
from odoo.exceptions import ValidationError
from stocksense_ml.optimization import recommended_quantity


class InventoryRisk(models.Model):
    _name = "stocksense.inventory.risk"
    _description = "Inventory Risk Assessment"
    _rec_name = "forecast_id"
    _check_company_auto = True

    company_id = fields.Many2one("res.company", required=True, default=lambda self: self.env.company, index=True)
    forecast_id = fields.Many2one("stocksense.demand.forecast", required=True, check_company=True)
    product_id = fields.Many2one(related="forecast_id.product_id", store=True)
    on_hand = fields.Float(required=True, help="Manual snapshot of usable inventory in stock UoM.")
    incoming = fields.Float(help="Expected usable receipts within the forecast horizon.")
    safety_stock = fields.Float(help="Manually configured buffer in stock UoM.")
    suggested_quantity = fields.Float(compute="_compute_risk", store=True)
    risk_level = fields.Selection([("unknown", "No Forecast"), ("low", "Covered"), ("high", "Shortage Risk")], compute="_compute_risk", store=True)

    @api.constrains("on_hand", "incoming", "safety_stock")
    def _check_nonnegative(self):
        for record in self:
            if min(record.on_hand, record.incoming, record.safety_stock) < 0:
                raise ValidationError("Inventory quantities must be nonnegative.")

    @api.depends("forecast_id.state", "forecast_id.predicted_quantity", "on_hand", "incoming", "safety_stock")
    def _compute_risk(self):
        for record in self:
            if record.forecast_id.state != "ready":
                record.suggested_quantity = 0
                record.risk_level = "unknown"
                continue
            qty = recommended_quantity(record.forecast_id.predicted_quantity, record.safety_stock, record.on_hand, record.incoming)
            record.suggested_quantity = qty
            record.risk_level = "high" if qty > 0 else "low"
