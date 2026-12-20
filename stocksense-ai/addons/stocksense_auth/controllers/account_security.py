import logging
import re

from odoo import http
from odoo.exceptions import AccessDenied, UserError, ValidationError
from odoo.http import request

_logger = logging.getLogger(__name__)


class StockSenseAccountSecurity(http.Controller):
    @http.route("/stocksense/login", type="http", auth="public", website=True, methods=["GET"])
    def login(self, **kwargs):
        return request.render("stocksense_auth.login_page", {"redirect": kwargs.get("redirect", "/web")})

    @http.route("/stocksense/register", type="http", auth="public", website=True, methods=["GET"])
    def register(self, **kwargs):
        return request.render("stocksense_auth.signup_page")

    @http.route("/stocksense/forgot-password", type="http", auth="public", website=True, methods=["GET"])
    def forgot_password(self):
        return request.render("stocksense_auth.forgot_password_page")

    @http.route("/stocksense/account", type="http", auth="user", website=True, methods=["GET"])
    def account(self):
        return request.render("stocksense_auth.account_security_page")

    @http.route(
        "/stocksense/security/change-password",
        type="http",
        auth="user",
        methods=["POST"],
        website=True,
        csrf=True,
    )
    def change_password(self, old_password=None, new_password=None, confirm_password=None, **kwargs):
        if not isinstance(old_password, str) or not isinstance(new_password, str):
            raise UserError("Password fields are required.")
        if new_password != confirm_password:
            raise ValidationError("New password and confirmation do not match.")
        if len(new_password) < 12 or not re.search(r"[A-Za-z]", new_password) or not re.search(r"\d", new_password):
            raise ValidationError("Use at least 12 characters with a letter and a number.")
        try:
            request.env.user.change_password(old_password, new_password)
        except (AccessDenied, UserError) as exc:
            request.env["stocksense.security.event"].create({
                "event_type": "password_change",
                "outcome": "failure",
                "detail": "Password change rejected.",
                "ip_address": request.httprequest.remote_addr,
            })
            raise ValidationError("The current password is incorrect or the change was rejected.") from exc

        request.env["stocksense.security.event"].create({
            "event_type": "password_change",
            "outcome": "success",
            "detail": "Password changed successfully.",
            "ip_address": request.httprequest.remote_addr,
        })
        request.session.invalidate()
        return request.redirect("/web/login?message=Password%20changed.%20Please%20sign%20in%20again.")
