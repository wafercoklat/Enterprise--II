from odoo import models, _
from odoo.exceptions import UserError
import logging

_logger = logging.getLogger(__name__)

class APP_CrmsInquiry(models.AbstractModel):
    _name = 'crms.inquiry.app'

    # def action_print(self):
    #     return {
    #         'type': 'ir.actions.act_url',
    #         'url': '/inquiry/preview/%d' % self.id,
    #         'target': 'new', 
    #     }
    
    def action_print(self):
        return {
            'type': 'ir.actions.client',
            'tag': 'inquiry_print_popup',
            'params': {
                'url': '/inquiry/preview/%d' % self.id,
            },
        }