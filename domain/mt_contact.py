from odoo import models, fields

class MT_Contact(models.Model):
    _name = 'mt.contact'
    _inherit = ['bs.rule.app', 'bs.sequence.app']
    _description = 'Detail Contact'
    _rec_name = 'name'
    
    name = fields.Char(string='Name', required=True)
    phone = fields.Char(string='Phone', required=True)
    secondphone = fields.Char(string='Second Phone', required=True)
    mail = fields.Char(string='Mail', required=True)
    customer_id = fields.Many2one('ar.customer', ondelete='cascade', string='Customer', default=None)
    supplier_id = fields.Many2one('ap.supplier', ondelete='cascade', string='Supplier', default=None)
    disabled = fields.Boolean(default=False, string='Disabled')