from odoo import models, api

class CoreMT_Address(models.Model):
    _inherit = "mt.address"
    _description = "Core MT Address"

    @api.depends('billing_npwp', 'billing_address')
    def _compute_display_name(self):
        for rec in self:
            if rec.billing_address:
                rec.display_name = f"{rec.billing_npwp} - {rec.billing_address or ''}"
            else:
                rec.display_name = rec.billing_address