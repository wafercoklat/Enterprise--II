/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component } from "@odoo/owl";
import { standardFieldProps } from "@web/views/fields/standard_field_props";

export class ToggleField extends Component {
    static template = "apps.ToggleField";
    static props = { ...standardFieldProps };

    get isOn() {
        return this.props.record.data[this.props.name];
    }

    async toggle() {
        if (this.props.readonly) return;
        await this.props.record.update({
            [this.props.name]: !this.isOn,
        });
    }
}

registry.category("fields").add("ic_toggle", ToggleField);