import { registry } from "@web/core/registry";

registry.category("actions").add("inquiry_print_popup", (env, action) => {
    const url = action.params.url;
    window.open(url, "inquiry_print", "width=1100,height=800,scrollbars=yes,resizable=yes,toolbar=no,menubar=no");
});