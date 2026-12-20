from odoo import http
from odoo.http import request


class StockSenseWebsite(http.Controller):
    @http.route("/stocksense", type="http", auth="public", website=True, methods=["GET"])
    def landing_page(self):
        return request.render("stocksense_website.landing_page")
