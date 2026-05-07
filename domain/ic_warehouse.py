from odoo import models, fields

class IC_Warehouse(models.Model):
    _name = 'ic.warehouse'
    _description = 'Warehouse'
    _inherit = ['bs.rule.app', 'bs.sequence.app']
    
    name = fields.Char(required=True, string='Name')
    code = fields.Char(required=True, string='Code')
    sequence = fields.Integer(required=True, default=0, string='Sequence')
    disabled = fields.Boolean(default=False, string='Disabled')