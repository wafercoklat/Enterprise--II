from odoo import models, _
from odoo.exceptions import UserError
import logging

_logger = logging.getLogger(__name__)

class APP_CrmsQuotation(models.AbstractModel):
    _name = 'crms.quotation.app'

    