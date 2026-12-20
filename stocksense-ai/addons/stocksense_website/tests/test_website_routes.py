from odoo.tests import HttpCase, tagged


@tagged("post_install", "-at_install")
class TestWebsiteRoutes(HttpCase):
    def test_landing_page(self):
        result = self.url_open("/stocksense")
        self.assertEqual(result.status_code, 200)
        self.assertIn("StockSense AI", result.text)
