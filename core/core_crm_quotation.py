from odoo import models, api

class CoreCRM_Quotation(models.Model):
    _inherit = 'crms.quotation'
    
    # Onchange
    @api.depends('line_ids.price', 'line_ids.qty')
    def _onchange_amounts(self):
        for rec in self:
            rec.ui_net_total = sum(rec.line_ids.mapped('price'))
            
    # Compute
    def _compute_is_readonly(self):
        for rec in self:
            rec.is_readonly = bool(
                 rec.state == 'closed'
            )