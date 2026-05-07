from odoo import models, fields

class MT_Branch(models.Model):
    _name = 'mt.branch'
    _description = 'Branch'
    _rec_name = 'name'

    name = fields.Char(required=True, string='Name')
    code = fields.Char(required=True, string='Code')
    company_id = fields.Many2one('res.company', required=True, default=lambda self: self.env.company)
    disabled = fields.Boolean(default=False, string='Disabled')
    