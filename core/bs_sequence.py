from odoo import models, api
from odoo.exceptions import UserError
from datetime import datetime

class BS_SequenceCore(models.Model):
    _inherit = 'mt.sequence'
    
    @api.depends('prefix', 'use_type', 'type_id', 'use_branch', 'reset_period', 'padding', 'company_id', 'branch_id')
    def _compute_preview(self):
        for rec in self:
            parts = []
            if rec.prefix:
                parts.append(rec.prefix)
            if rec.use_type and rec.type_id:
                parts.append(rec.type_id.name)
            parts.append('1'.zfill(rec.padding))
            parts.append(rec.company_id.code or 'COMP')
            if rec.use_branch:
                parts.append(rec.branch_id.code or 'BRANCH')
            if rec.reset_period == 'monthly':
                parts.append('MM')
            parts.append('YYYY')
            rec.preview = '/'.join(parts)

    def _build_number(self, number, date, branch_id=None):
        parts = []
        if self.prefix:
            parts.append(self.prefix)
        if self.use_type and self.type_id:
            parts.append(self.type_id.name)
        parts.append(number)
        parts.append(self.company_id.code or '')
        if self.use_branch and branch_id:
            branch = self.env['mt.branch'].browse(branch_id)
            parts.append(branch.code or '')
        if self.reset_period == 'monthly':
            parts.append(str(date.month).zfill(2))
        parts.append(str(date.year))
        return '/'.join(parts)

    def get_next_number(self, date=None, branch_id=None):
        self.ensure_one()
        date = date or datetime.now()
        year = str(date.year)
        month = str(date.month).zfill(2) if self.reset_period == 'monthly' else False
        branch_id = branch_id or (self.branch_id.id if self.use_branch else False)

        counter = self.env['mt.sequence.counter'].search([
            ('sequence_id', '=', self.id),
            ('branch_id', '=', branch_id or False),
            ('year', '=', year),
            ('month', '=', month or False),
        ], limit=1)

        if not counter:
            counter = self.env['mt.sequence.counter'].create({
                'sequence_id': self.id,
                'branch_id': branch_id or False,
                'year': year,
                'month': month or False,
                'last_number': 0,
            })

        counter.last_number += 1
        number = str(counter.last_number)
        if len(number) <= self.padding:
            number = number.zfill(self.padding)

        return self._build_number(number, date, branch_id)

    @api.model
    def get_next_by_model(self, model_name, field_name='number', date=None, branch_id=None):
        registry = self.env['mt.sequence.registry'].search([
            ('model', '=', model_name),
            ('field_name', '=', field_name),
        ], limit=1)

        if not registry:
            raise UserError(
                f'Sequence untuk model \'{model_name}\' '
                f'field \'{field_name}\' belum terdaftar.'
            )

        return registry.sequence_id.get_next_number(
            date=date, branch_id=branch_id
        )

class BS_SequenceCounterCore(models.Model):
    _inherit = 'mt.sequence.counter'
    
    @api.depends('last_number', 'sequence_id', 'branch_id', 'year', 'month')
    def _compute_current_preview(self):
        for rec in self:
            if not rec.sequence_id:
                rec.current_preview = ''
                continue
            number = str(rec.last_number).zfill(rec.sequence_id.padding)
            date = datetime(
                int(rec.year),
                int(rec.month) if rec.month else 1,
                1
            )
            rec.current_preview = rec.sequence_id._build_number(
                number, date, rec.branch_id.id
            )