from odoo import models, api

class CoreCRM_Inquiry(models.Model):
    _inherit = 'crms.inquiry'

    # Onchange
            
    # Compute
    def _compute_is_readonly(self):
        for rec in self:
            rec.is_readonly = bool(
                 rec.state == 'Won' or rec.state == 'Lost'
            )