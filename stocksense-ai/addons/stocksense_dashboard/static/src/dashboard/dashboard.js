/** @odoo-module **/
import { Component, onWillStart, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class StockSenseDashboard extends Component {
    static template = "stocksense_dashboard.Dashboard";
    static props = ["*"];
    setup() {
        this.orm = useService("orm");
        this.state = useState({ forecasts: 0, shortages: 0, recommendations: 0, error: false });
        onWillStart(async () => {
            try {
                const [forecasts, shortages, recommendations] = await Promise.all([
                    this.orm.searchCount("stocksense.demand.forecast", [["state", "=", "ready"]]),
                    this.orm.searchCount("stocksense.inventory.risk", [["risk_level", "=", "high"]]),
                    this.orm.searchCount("stocksense.purchase.recommendation", []),
                ]);
                Object.assign(this.state, { forecasts, shortages, recommendations });
            } catch {
                this.state.error = true;
            }
        });
    }
}
registry.category("actions").add("stocksense.dashboard", StockSenseDashboard);
