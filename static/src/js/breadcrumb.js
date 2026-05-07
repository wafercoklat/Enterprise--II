/** @odoo-module **/

import { Component } from "@odoo/owl";
import { patch } from "@web/core/utils/patch";
import { Breadcrumbs } from "@web/webclient/breadcrumbs/breadcrumbs";

patch(Breadcrumbs.prototype, {
    get breadcrumbClass() {
        return "ic-breadcrumb";
    }
});