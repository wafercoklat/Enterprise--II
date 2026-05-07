from odoo import http
from odoo.http import request

class CrmsInquiryHandler(http.Controller):
    @http.route('/inquiry/preview/<int:inquiry_id>', type='http', auth='user')
    def preview_inquiry(self, inquiry_id):
        inquiry = request.env['crms.inquiry'].sudo().browse(inquiry_id)
        if not inquiry.exists():
            return request.not_found()
        
        values = {
            'o': inquiry,
            'company': request.env.company,
        }
        return request.render(
            'apps.inquiry_print_preview_page',
            values,
        )