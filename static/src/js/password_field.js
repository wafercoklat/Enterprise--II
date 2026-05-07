/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component, useState } from "@odoo/owl";
import { standardFieldProps } from "@web/views/fields/standard_field_props";

export class PasswordField extends Component {
    static template = "apps.PasswordField";
    static props = { ...standardFieldProps };

    setup() {
        this.state = useState({ show: false });
    }

    get value() {
        return this.props.record.data[this.props.name] || '';
    }

    onInput(ev) {
        this.props.record.update({ [this.props.name]: ev.target.value });
    }

    toggleShow() {
        this.state.show = !this.state.show;
    }
}

registry.category("fields").add("ic_password", PasswordField);