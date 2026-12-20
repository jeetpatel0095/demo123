from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestStockSenseAccessControl(TransactionCase):
    def test_security_event_user_cannot_modify(self):
        user = self.env["res.users"].with_context(no_reset_password=True).create({
            "name": "Security Test User",
            "login": "stocksense_security_test",
            "group_ids": [(6, 0, [self.env.ref("base.group_user").id])],
        })
        event = self.env["stocksense.security.event"].create({
            "event_type": "login_success",
            "outcome": "success",
            "detail": "Test event",
        })
        with self.assertRaises(Exception):
            event.with_user(user).write({"detail": "modified"})
