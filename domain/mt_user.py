from odoo import models, fields, api

class MT_Users(models.Model):
    _inherit = 'res.users'
    _description = 'MT Users'
    
    branch_id = fields.Many2one('ic.branch', string='Branch', domain="[('company_id', '=', company_id)]")
    allowed_group_ids = fields.Many2many('res.groups', compute='_compute_allowed_groups')
