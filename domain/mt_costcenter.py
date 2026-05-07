from odoo import models, fields

class MT_CostCenter(models.Model):
    _name = 'mt.cost.center'
    _description = 'Cost Center'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True)
    disabled = fields.Boolean(default=False)