from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestInventoryRisk(TransactionCase):
    def test_shortage_calculation(self):
        product = self.env["product.product"].create({"name": "Risk Test Product"})
        forecast = self.env["stocksense.demand.forecast"].create({
            "product_id": product.id, "state": "ready", "predicted_quantity": 200,
        })
        risk = self.env["stocksense.inventory.risk"].create({
            "forecast_id": forecast.id, "on_hand": 50, "incoming": 10, "safety_stock": 20,
        })
        self.assertEqual(risk.risk_level, "high")
        self.assertAlmostEqual(risk.suggested_quantity, 160)
