from odoo import api, fields, models
from odoo.exceptions import AccessError, ValidationError

from stocksense_ml.forecasting import forecast_daily


class DemandForecast(models.Model):
    _name = "stocksense.demand.forecast"
    _description = "Demand Forecast"
    _rec_name = "product_id"
    _order = "id desc"
    _check_company_auto = True

    product_id = fields.Many2one("product.product", required=True, check_company=True)
    company_id = fields.Many2one("res.company", required=True, default=lambda self: self.env.company, index=True)
    horizon_days = fields.Integer(default=30, required=True)
    as_of_date = fields.Date(readonly=True)
    predicted_quantity = fields.Float(readonly=True)
    validation_mae = fields.Float(readonly=True, string="Holdout MAE (units/day)")
    baseline_mae = fields.Float(readonly=True, string="Baseline MAE (units/day)")
    model_name = fields.Char(readonly=True)
    state = fields.Selection([("draft", "Draft"), ("ready", "Ready")], default="draft", required=True, readonly=True)

    @api.constrains("horizon_days")
    def _check_horizon(self):
        if any(not 1 <= record.horizon_days <= 90 for record in self):
            raise ValidationError("Forecast horizon must be 1–90 days.")

    def action_generate_forecast(self):
        self.ensure_one()
        if not self.env.user.has_group("stocksense_core.group_stocksense_manager"):
            raise AccessError("Only StockSense managers can run forecasts.")
        observations = self.env["stocksense.sales.history"].search([
            ("product_id", "=", self.product_id.id),
            ("company_id", "=", self.company_id.id),
        ], order="date asc")
        try:
            result = forecast_daily([(row.date, row.quantity) for row in observations], self.horizon_days)
        except ValueError as exc:
            raise ValidationError(str(exc)) from exc
        self.write({
            "as_of_date": result.as_of_date,
            "predicted_quantity": result.total,
            "validation_mae": result.validation_mae,
            "baseline_mae": result.baseline_mae,
            "model_name": result.model_name,
            "state": "ready",
        })
