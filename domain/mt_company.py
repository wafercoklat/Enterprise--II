from odoo import models, fields

class MT_Company(models.Model):
    _inherit = 'res.company'
    
    code = fields.Char(string='Company Code', size=10)