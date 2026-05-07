from odoo import models, fields

class AC_BankAccount(models.Model):
    _name = 'ac.bank.account'
    _description = 'Bank Account'
    _order = 'code'
    _rec_name = 'code'
    _inherit = 'bs.rule.app'

    name = fields.Char(string='Name', required=True)
    code = fields.Char(string='Code', required=True)
    account_no = fields.Char(string='Account Number')
    account_owner = fields.Char(string='Account Owner')

    account_type = fields.Selection(
        [
            ('cash', 'Cash'),
            ('bank', 'Bank'),
        ],
        string='Account Type',
        required=True,
    )

    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        required=True
    )

    is_outstanding = fields.Boolean(string='Is Outstanding', default=False)

    address = fields.Char(string='Address')
    phone = fields.Char(string='Phone')
    fax = fields.Char(string='Fax')
    email = fields.Char(string='Email')
    website = fields.Char(string='Website')

    adm_fee = fields.Monetary(
        string='Admin Fee',
        currency_field='currency_id',
        default=0.0
    )

    account_id = fields.Many2one(
        'ac.account',
        string='GL Account',
        required=True
    )

    clearing_account_id = fields.Many2one(
        'ac.account',
        string='Clearing Account'
    )

    transit_account_id = fields.Many2one(
        'ac.account',
        string='Transit Account'
    )

    ebanking_provider_code = fields.Char(string='E-Banking Provider Code')
    ebanking_metadata = fields.Text(string='E-Banking Metadata')

    disabled = fields.Boolean(string='Disabled', default=False)
