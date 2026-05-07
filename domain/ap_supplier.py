from odoo import models, fields

class AP_SupplierType(models.Model):
    _name = 'ap.supplier.type'
    _description = 'Supplier Type'
    _rec_name = 'name'

    name = fields.Char(required=True)
    code = fields.Char(required=True)
    disabled = fields.Boolean(default=False, string='Disabled')

class AP_Supplier(models.Model):
    _name = 'ap.supplier'
    _description = 'Detail Supplier'
    _inherit = ['bs.rule.app', 'bs.sequence.app']
    _rec_name = 'name'
    _rec_names_search = ['name']
    
    name = fields.Char(string='Name')
    type_id = fields.Many2one('ap.supplier.type',string='Supplier Type',  required=True)
    credit_limit = fields.Float(string='Credit Limit')
    phone = fields.Char(string='Phone')
    fax = fields.Char(string='Fax')
    email = fields.Char(string='Email')
    website = fields.Char(string='Website')
    npwp = fields.Char(string='NPWP')
    bank_name = fields.Char(string='Bank Name')
    bank_account_owner = fields.Char(string='Bank Account Owner')
    bank_account_no = fields.Char(string='Bank Account No')
    bank_accounts = fields.Text(string='Bank Accounts')
    payable_account_id = fields.Many2one('ac.account', string='Payable Account')
    payable_department = fields.Char(string='Payable Department')
    return_account_id = fields.Many2one('ac.account', string='Return Account')
    return_department = fields.Char(string='Return Department')
    require_po = fields.Boolean(string='Require PO', default=False)
    contact_ids = fields.One2many('mt.contact', 'supplier_id', string='Contacts')
    address_ids = fields.One2many('mt.address', 'supplier_id', string='Address')