from odoo.tests import HttpCase, tagged


@tagged("post_install", "-at_install")
class TestStockSenseAuthentication(HttpCase):
    def test_public_auth_routes_are_available(self):
        for route in (
            "/stocksense/login",
            "/stocksense/register",
            "/stocksense/forgot-password",
        ):
            response = self.url_open(route)
            self.assertEqual(response.status_code, 200)

    def test_account_route_requires_authentication(self):
        response = self.url_open("/stocksense/account", allow_redirects=False)
        self.assertIn(response.status_code, (303, 401, 403))
