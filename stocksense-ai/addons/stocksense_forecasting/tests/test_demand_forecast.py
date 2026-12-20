from datetime import date, timedelta

from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestDemandForecast(TransactionCase):
    def setUp(self):
        super().setUp()
        self.product = self.env["product.product"].create({"name": "Forecast Test Product"})
        self.forecast = self.env["stocksense.demand.forecast"].create({
            "product_id": self.product.id, "horizon_days": 7,
        })

    def test_forecast_horizon(self):
        with self.assertRaises(ValidationError), self.env.cr.savepoint():
            self.forecast.horizon_days = 91

    def test_history_validation(self):
        with self.assertRaises(ValidationError), self.env.cr.savepoint():
            self.env["stocksense.sales.history"].create({
                "product_id": self.product.id, "date": date(2025, 1, 1), "quantity": -1,
            })

    def test_generate_forecast(self):
        self.env["stocksense.sales.history"].create([
            {"product_id": self.product.id, "date": date(2025, 1, 1) + timedelta(days=i), "quantity": 5}
            for i in range(28)
        ])
        # Test fixture uses a privileged manager; no bypass inside production code.
        manager = self.env["res.users"].with_context(no_reset_password=True).create({
            "name": "Forecast Manager", "login": "stocksense_test_manager",
            "group_ids": [(6, 0, [self.env.ref("stocksense_core.group_stocksense_manager").id])],
            "company_id": self.env.company.id,
            "company_ids": [(6, 0, [self.env.company.id])],
        })
        self.forecast.with_user(manager).action_generate_forecast()
        self.assertEqual(self.forecast.state, "ready")
        self.assertAlmostEqual(self.forecast.predicted_quantity, 35)
