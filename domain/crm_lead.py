from odoo import models, fields

class CRM_Lead(models.Model):
    _name = "crms.lead"
    _description = "CRM Lead"
    _order = 'sort_key desc'
    _inherit = ['bs.rule.app', 'bs.sequence.app' , 'crms.lead.app']
    _rec_name = 'number'
    _rec_names_search = ['number']

    number = fields.Char(readonly=True, copy=False)
    date = fields.Date(default=fields.Date.context_today, required=True, string="Date")
    cost_center_id = fields.Many2one("bu.costcenter", string="Cost Center")
    disabled = fields.Boolean(default=False, string="Disabled")
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('created', 'Created'),
        ('converted', 'Converted'),
    ], default='draft', tracking=True) 
    target_goal = fields.Monetary()
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id.id)
    approach_date = fields.Date()
    leadstatus_id = fields.Many2one("crms.lead.status", string="Lead Status")
    leadsource_id = fields.Many2one("crms.lead.source", string="Lead Source")

    account_id = fields.Many2one('crms.account', string='Account')
    account_name = fields.Char(string="Account Name")
    account_nib = fields.Char(string="NIB")
    account_npwp = fields.Char(string="NPWP")
    account_address = fields.Text(string="Address")
    account_village = fields.Char(string="Village")
    account_sub_district = fields.Char(string="Sub District")
    account_regency = fields.Char(string="Regency")
    account_city = fields.Char(string="City")
    account_postal_code = fields.Char(string="Postal Code")
    account_type_industry = fields.Char(string="Type of Industry")
    account_nib2 = fields.Char(string="NIB II")
    account_npwp2 = fields.Char(string="NPWP II")
    account_address2 = fields.Text(string="Address II")
    account_village2 = fields.Char(string="Village II")
    account_sub_district2 = fields.Char(string="Sub District II")
    account_regency2 = fields.Char(string="Regency II")
    account_city2 = fields.Char(string="City II")
    account_postal_code2 = fields.Char(string="Postal Code II")
    account_type_industry2 = fields.Char(string="Type of Industry II")
    account_disabled = fields.Boolean(string="Disabled",default=False)

    contact_id = fields.One2many('crms.contact', 'lead_id', string='Contact')
    contact_pic_name = fields.Char(string="PIC Name", required=True)
    contact_phone = fields.Char()
    contact_mobile = fields.Char()
    contact_email = fields.Char()
    contact_secondary_email = fields.Char()
    
    is_readonly = fields.Boolean(string='Is Readonly')
    sort_key = fields.Char(compute='_compute_sort_key', store=True)

class CRM_LeadSource(models.Model):
    _name = "crms.lead.source"
    _description = "CRM Lead Source"
    _inherit = 'bs.rule.app'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True)
    active = fields.Boolean(default=True)

class CRM_LeadStatus(models.Model):
    _name = "crms.lead.status"
    _description = "CRM Lead Status"
    _inherit = 'bs.rule.app'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True)
    active = fields.Boolean(default=True)

class CRM_LeadType(models.Model):
    _name = "crms.lead.type"
    _description = "CRM Lead Type"
    _inherit = 'bs.rule.app'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True)
    code = fields.Char(required=True)
    active = fields.Boolean(default=True)
