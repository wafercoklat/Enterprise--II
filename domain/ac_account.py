from odoo import models, fields

class AC_Accounts(models.Model):
    _name = 'ac.account'
    _inherit = 'bs.rule.app'
    _description = 'Account'
    _rec_name = 'name'
    
    code = fields.Char(string='Code', required=True)
    name = fields.Char(string='Name', required=True)
    parent_id = fields.Many2one('ac.account', string='Parent Account')
    category_id = fields.Char(string='Category')
    currency_id = fields.Many2one('res.currency', string='Currency')
    is_debit = fields.Boolean(string='Is Debit', default=False)
    type_id = fields.Many2one('ac.account.type', string='Account Type')
    remarks = fields.Char(string='Remarks')
    require_cost_center = fields.Char(string='Require Cost Center')
    allow_all_cost_centers = fields.Boolean(string='Allow All Cost Centers', default=False)
    security_code = fields.Char(string='Security Code')
    acc_group = fields.Char(string='Account Group')
    plant_type = fields.Char(string='Plant Type')
    cf_id = fields.Integer(string='CF ID')
    consol_group_id = fields.Integer(string='Consolidation Group ID')
    aflags = fields.Char(string='A Flags')
    target_code = fields.Char(string='Target Code')
    control_budget = fields.Boolean(string='Control Budget', default=False)
    budget_group = fields.Char(string='Budget Group')
    opex_group = fields.Char(string='OPEX Group')
    disabled = fields.Boolean(default=False, string='Disabled')
    
    def name_get(self):
        result = []
        for record in self:
            if record.code and record.name:
                name = f'{record.code} - {record.name}'
            elif record.code:
                name = record.code
            elif record.name:
                name = record.name
            else:
                name = ''
            result.append((record.id, name))
        return result