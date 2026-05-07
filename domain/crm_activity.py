from odoo import models, fields

class CRM_Activity(models.Model):
    _name = 'crms.activity'
    _description = 'CRM Activity'
    _order = 'sort_key desc'
    _inherit = ['bs.rule.app', 'bs.sequence.app']
    _rec_name = 'number'
    _rec_names_search = ['number']

    number = fields.Char(readonly=True, copy=False)
    subject = fields.Char(string='Subject', required=True)
    date = fields.Date(default=fields.Date.context_today, required=True, string='Date')
    disabled = fields.Boolean(default=False, string='Disabled')
    account_id = fields.Many2one('crms.account', string='Customer', required=True)
    reminder = fields.Date(string='Reminder')
    from_date = fields.Date(string='From')
    to_date = fields.Date(string='To')
    check_in = fields.Date(string='Check-In Time')
    meeting_venue = fields.Char(string='Meeting Venue')
    location = fields.Char(string='Location')
    purpose = fields.Char(string='Tujuan Visit')
    sort_key = fields.Char(compute='_compute_sort_key', store=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('created', 'Created'),
        ('modified', 'Modified'),
    ], default='draft', tracking=True)

class CRM_Task(models.Model):
    _name = 'crms.task'
    _description = 'CRM Task'
    _order = 'sort_key desc'
    _inherit = ['bs.rule.app', 'bs.sequence.app']
    _rec_name = 'number'
    _rec_names_search = ['number']

    number = fields.Char(readonly=True, copy=False)
    subject = fields.Char(string='Subject', required=True)
    date = fields.Date(default=fields.Date.context_today, required=True, string='Date')
    account_id = fields.Many2one('crms.account', string='Customer', required=True)
    contact_id = fields.Many2one('crms.contact', string='Contact', required=True)
    status_id = fields.Many2one('crms.status', string='Status', required=True)
    description = fields.Text(string='Description')
    vertical_industry = fields.Many2one('crms.industry', string='Vertical Industry')
    business_unit = fields.Char(string='Business Unit')
    competitor_assumption = fields.Char(string='Competitor Assumption')
    intencity_id = fields.Many2one('crms.intensity', string='Intensity')
    estimation_value = fields.Char(string='Estimation Value')
    periode_id = fields.Many2one('crms.periode', string='Periode')
    priority_id = fields.Many2one('crms.priority', string='Priority')
    notes = fields.Char(string='Notes')
    amount = fields.Float(string='Amount')
    sort_key = fields.Char(compute='_compute_sort_key', store=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('created', 'Created'),
        ('modified', 'Modified'),
    ], default='draft', tracking=True)
