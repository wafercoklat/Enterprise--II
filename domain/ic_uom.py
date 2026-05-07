from odoo import models, fields

class IC_UOM(models.Model):
    _name = 'ic.uom'
    _description = 'UOM'
    _inherit = ['bs.rule.app', 'bs.sequence.app']
    _rec_name = 'code'
    _rec_names_search = ['code']

    name = fields.Char(required=True, string='Name')
    code = fields.Char(required=True, string='Code')
    decimals = fields.Integer(required=True, default=3, string='Decimal')
    disabled = fields.Boolean(default=False, string='Disabled')