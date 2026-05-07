from odoo import models, fields

class CRM_Account(models.Model):
    _name = 'crms.account'
    _description = 'CRM account'
    _inherit = 'bs.rule.app'
    _rec_name = 'name'

    name = fields.Char(string='Customer Name')
    nib = fields.Char(string='NIB')
    npwp = fields.Char(string='NPWP')
    address = fields.Text(string='Address')
    village = fields.Char(string='Village')
    sub_district = fields.Char(string='Sub District')
    regency = fields.Char(string='Regency')
    city = fields.Char(string='City')
    postal_code = fields.Char(string='Postal Code')
    type_industry = fields.Char(string='Type of Industry')
    nib2 = fields.Char(string='NIB II')
    npwp2 = fields.Char(string='NPWP II')
    address2 = fields.Text(string='Address II')
    village2 = fields.Char(string='Village II')
    sub_district2 = fields.Char(string='Sub District II')
    regency2 = fields.Char(string='Regency II')
    city2 = fields.Char(string='City II')
    postal_code2 = fields.Char(string='Postal Code II')
    type_industry2 = fields.Char(string='Type of Industry II')
    disabled = fields.Boolean(string='Disabled',default=False)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('created', 'Created'),
    ], default='draft', tracking=True) 
    
    lead_id = fields.Many2one('crms.lead', string='Lead', ondelete='cascade')
    lead_number = fields.Char(related='lead_id.number', string='Lead Number')
    contact_ids = fields.One2many('crms.contact', 'account_id', ondelete='cascade', string='Contacts')
    contact_name = fields.Char(related='contact_ids.name', string='Contact Person')
    
    contact_ids = fields.One2many('crms.contact', 'account_id', string='Contacts')
    crm_activity_ids = fields.One2many('crms.activity', 'account_id', string='Activities')
    task_ids = fields.One2many('crms.task', 'account_id', string='Tasks')
    inquiry_ids = fields.One2many('crms.inquiry', 'account_id', string='Inquiries')
    quotation_ids = fields.One2many('crms.quotation', 'account_id', string='Quotations')
    