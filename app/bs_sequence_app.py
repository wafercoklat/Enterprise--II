from odoo import models, api, _
import logging

_logger = logging.getLogger(__name__)

class BS_Sequence(models.AbstractModel):
    _name = 'bs.sequence.app'
    _description = 'Re-Useable Sequence'
    
    def action_confirm(self):
        try:
            self.number = self.env['mt.sequence'].get_next_by_model(
                model_name= self._name,
                field_name='number',
                date=self.date,
                branch_id=self.branch_id.id,
            )
            self.state = 'created'
        except Exception as e:
            _logger.error(
                "BS-001 : Failed to generate number for %s by user %s: %s",
                self._name, self.env.user.login, str(e)
            )
    
    def _compute_sort_key(self):
        roman_month = {
            'I': '01', 'II': '02', 'III': '03', 'IV': '04',
            'V': '05', 'VI': '06', 'VII': '07', 'VIII': '08',
            'IX': '09', 'X': '10', 'XI': '11', 'XII': '12',
        }

        for rec in self:
            rec.sort_key = '0000000000'

            if not rec.number:
                continue

            parts = rec.number.split('/')
            if len(parts) < 4:
                continue

            seq = parts[-4]
            month = parts[-2]
            year = parts[-1]

            if not seq.isdigit() or not year.isdigit():
                continue

            month_num = roman_month.get(month)
            if not month_num:
                continue

            rec.sort_key = f"{year.zfill(2)}{month_num}{seq.zfill(6)}"
            
    # @api.onchange('validated', 'void')
    # def _compute_is_readonly(self):
    #     for rec in self:
    #         rec.is_readonly = bool(
    #              rec.validated or rec.void or rec.state == 'posted'
    #         )
            
            
# class BS_SequenceCounterCore(models.Model):
#     _inherit = 'mt.sequence.counter'

#     def action_reset(self):
#         if not self.env.user.has_group('base.group_system'):
#             raise UserError('Hanya admin yang bisa reset counter.')
#         self.last_number = 0