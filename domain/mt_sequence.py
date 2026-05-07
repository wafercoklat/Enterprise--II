from odoo import models, fields

class MT_SequenceType(models.Model):
    _name = 'mt.sequence.type'
    _description = 'Sequence Type'
    _rec_name = 'name'

    name = fields.Char(required=True, string='Name')
    code = fields.Char(required=True, string='Code')


class MT_SequenceRegistry(models.Model):
    _name = 'mt.sequence.registry'
    _description = 'Sequence Registry'
    _rec_name = 'name'

    name = fields.Char(required=True, string='Name')
    model = fields.Char(required=True, string='Model')
    field_name = fields.Char(required=True, string='Field Name')
    sequence_id = fields.Many2one('mt.sequence', required=True,
                      string='Sequence', ondelete='restrict')

    _sql_constraints = [
        ('unique_model_field', 'UNIQUE(model, field_name)',
         'Model dan field ini sudah terdaftar.')
    ]

class MT_Sequence(models.Model):
    _name = 'mt.sequence'
    _description = 'Sequence'
    _inherit = 'bs.rule.app'
    _rec_name = 'name'

    name = fields.Char(required=True, string='Name')
    code = fields.Char(required=True, string='Code')
    prefix = fields.Char(string='Prefix')

    use_type = fields.Boolean(default=False, string='Use Type')
    type_id = fields.Many2one('mt.sequence.type', string='Type')
    use_branch = fields.Boolean(default=False, string='Use Branch')
    padding = fields.Integer(default=5, string='Digits')
    reset_period = fields.Selection([
        ('monthly', 'Monthly'),
        ('yearly', 'Yearly'),
    ], required=True, default='yearly', string='Reset Period')

    disabled = fields.Boolean(default=False)
    counter_ids = fields.One2many('mt.sequence.counter', 'sequence_id', string='Counters')
    preview = fields.Char(string='Preview', compute='_compute_preview')
    registry_ids = fields.One2many('mt.sequence.registry', 'sequence_id', string='Used By')


class MT_SequenceCounter(models.Model):
    _name = 'mt.sequence.counter'
    _description = 'Sequence Counter'
    _rec_name = 'sequence_id'

    sequence_id = fields.Many2one('mt.sequence', required=True, ondelete='cascade', string='Sequence')
    branch_id = fields.Many2one('mt.branch', string='Branch')
    year = fields.Char(required=True, string='Year')
    month = fields.Char(string='Month')
    last_number = fields.Integer(default=0, string='Last Number')
    current_preview = fields.Char(string='Current Number',
                          compute='_compute_current_preview')

    _sql_constraints = [
        ('unique_counter',
         'UNIQUE(sequence_id, branch_id, year, month)',
         'Counter untuk kombinasi ini sudah ada.')
    ]