from odoo import models, _
from odoo.exceptions import UserError
import logging

_logger = logging.getLogger(__name__)

class APP_CrmsLead(models.AbstractModel):
    _name = 'crms.lead.app'
    
    def action_convert(self):
        self.ensure_one()

        if self.state == 'converted':
            raise UserError(_("Lead ini sudah dikonversi."))

        try:
            account = self.env['crms.account'].create({
                'name':           self.account_name,
                'nib':            self.account_nib,
                'npwp':           self.account_npwp,
                'address':        self.account_address,
                'village':        self.account_village,
                'sub_district':   self.account_sub_district,
                'regency':        self.account_regency,
                'city':           self.account_city,
                'postal_code':    self.account_postal_code,
                'type_industry':  self.account_type_industry,
                'nib2':           self.account_nib2,
                'npwp2':          self.account_npwp2,
                'address2':       self.account_address2,
                'village2':       self.account_village2,
                'sub_district2':  self.account_sub_district2,
                'regency2':       self.account_regency2,
                'city2':          self.account_city2,
                'postal_code2':   self.account_postal_code2,
                'type_industry2': self.account_type_industry2,
                'disabled':       self.account_disabled,
                'lead_id':        self.id,
            })

            self.env['crms.contact'].create({
                'name':            self.contact_pic_name,
                'phone':           self.contact_phone,
                'mobile':          self.contact_mobile,
                'email':           self.contact_email,
                'secondary_email': self.contact_secondary_email,
                'lead_id':         self.id,
                'account_id':      account.id,
            })

            self.write({
                'account_id': account.id,
                'state':      'converted',
            })

            _logger.info(
                "Lead %s converted to Account %s by user %s",
                self.number, account.name, self.env.user.login
            )

        except Exception as e:
            _logger.error(
                "CRMSLEAD-01 : Failed to convert Lead %s by user %s: %s",
                self.number, self.env.user.login, str(e)
            )
            raise

        return {
            'type': 'ir.actions.client',
            'tag':  'display_notification',
            'params': {
                'title':   _("Berhasil"),
                'message': _("Lead berhasil dikonversi ke Account dan Contact."),
                'type':    'success',
                'sticky':  False,
                'next': {
                    'type':      'ir.actions.act_window',
                    'res_model': 'crms.lead',
                    'res_id':    self.id,
                    'views': [(False, 'form')],
                    'view_mode': 'form',
                    'target':    'current',
                },
            },
        }