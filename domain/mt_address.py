from odoo import models, fields, api

class MT_Address(models.Model):
    _name = 'mt.address'
    _inherit = ['bs.rule.app', 'bs.sequence.app']
    _description = 'Detail Address'
    _rec_name = 'display_name'
    _rec_names_search = 'display_name'

    billing_branch = fields.Char(string='Branch', required=True)
    billing_address = fields.Text('Address', required=True)
    billing_npwp = fields.Char(string='NPWP', required=True)
    billing_city = fields.Char(string='City')
    billing_state = fields.Char(string='State')
    billing_phone = fields.Char(string='Phone')
    billing_mail = fields.Char(string='Mail')
    billing_country = fields.Char(string='Billing Country')
    billing_zipcode = fields.Char(string='Billing Zip Code')
    
    fp_address_line1 = fields.Char(string='FP Address Line 1')
    fp_address_line2 = fields.Char(string='FP Address Line 2')
    fp_city = fields.Char(string='FP City')
    fp_state = fields.Char(string='FP State')
    fp_country = fields.Char(string='FP Country')
    fp_zipcode = fields.Char(string='FP Zip Code')
    
    main_address = fields.Boolean(string='Main Address', required=True)

    customer_area_id = fields.Many2one('loc.area', string='Customer Area')
    customer_id = fields.Many2one('ar.customer', ondelete='cascade', string='Customer', default=None)
    supplier_id = fields.Many2one('ap.supplier', ondelete='cascade', string='Supplier', default=None)
    disabled = fields.Boolean(default=False, string='Disabled')
    createdby = fields.Many2one('res.users', string='Created By', default=lambda self: self.env.user, readonly=True)
    
    display_name = fields.Char(
        compute='_compute_display_name',
        store=True
    )