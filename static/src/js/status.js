/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component } from "@odoo/owl";
import { standardFieldProps } from "@web/views/fields/standard_field_props";

export class StatusIndicator extends Component {
    static template = "apps.StatusIndicator";
    static props = { ...standardFieldProps };

    get isDisabled() {
        return this.props.record.data[this.props.name];
    }
}

registry.category("fields").add("ic_status_indicator", StatusIndicator);