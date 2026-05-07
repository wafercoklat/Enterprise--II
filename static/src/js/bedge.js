/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component } from "@odoo/owl";
import { standardFieldProps } from "@web/views/fields/standard_field_props";

export class CodeBadgeField extends Component {
    static template = "apps.CodeBadgeField";
    static props = { ...standardFieldProps };
}

registry.category("fields").add("ic_code_badge", CodeBadgeField);