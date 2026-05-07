from odoo import models, fields

class CRM_Contact(models.Model):
    _name = 'crms.contact'
    _description = 'CRM Contact' 
    _rec_name = 'name'

    name = fields.Char(string='PIC Name', required=True)
    phone = fields.Char()
    mobile = fields.Char()
    email = fields.Char()
    secondary_email = fields.Char()
    lead_id = fields.Many2one('crms.lead','contact_id')
    disabled = fields.Boolean(string='Disabled', default=False)
    account_id = fields.Many2one('crms.account', string='Customer',ondelete='cascade')
