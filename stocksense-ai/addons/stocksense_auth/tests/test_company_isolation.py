from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestStockSenseCompanyIsolation(TransactionCase):
    def test_security_event_company_is_current_company(self):
        event = self.env["stocksense.security.event"].create({
            "event_type": "login_success",
            "outcome": "success",
            "detail": "Company test",
        })
        self.assertEqual(event.company_id, self.env.company)
