from odoo import models, fields

class CRM_InquiryType(models.Model):
    _name = "crms.inquiry.type"
    _description = "CRM Inquiry Type"
    _inherit = 'bs.rule.app'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True)
    disabled = fields.Boolean(default=True)
    
class CRM_InquiryService(models.Model):
    _name = "crms.inquiry.service"
    _description = "CRM Inquiry Service"
    _inherit = 'bs.rule.app'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True)
    disabled = fields.Boolean(default=True)
    
class CRM_InquiryServiceType(models.Model):
    _name = "crms.inquiry.service.type"
    _description = "CRM Inquiry Service Type"
    _inherit = 'bs.rule.app'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True)
    disabled = fields.Boolean(default=True)
    
class CRM_InquiryIncoterm(models.Model):
    _name = "crms.inquiry.incoterm"
    _description = "CRM Incoterm"
    _inherit = 'bs.rule.app'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True)
    disabled = fields.Boolean(default=True)
    
class CRM_Inquiry(models.Model):
    _name = "crms.inquiry"
    _description = "Inquiry"
    _order = "sort_key desc"
    _inherit = ["bs.rule.app", "bs.sequence.app", "crms.inquiry.app"]
    _rec_name = "number"
    _rec_names_search = ["number"]

    number = fields.Char(readonly=True, copy=False)
    date = fields.Date(default=fields.Date.context_today, required=True, string="Date")
    cost_center_id = fields.Many2one("mt.cost.center", string="Cost Center")
    disabled = fields.Boolean(default=False, string="Disabled")

    currency_id = fields.Many2one('res.currency', required=True, default=lambda self: self.env.company.currency_id, string='Currency')
    subject = fields.Char(string="Subject", required=True)
    rate = fields.Float(string="Rate", default=1.0)
    account_id = fields.Many2one("crms.account", string="Customer")
    contact_id = fields.Many2one("crms.contact", string="Contact")
    contact_email = fields.Char(related='contact_id.email', string="Mail To")
    type_id = fields.Many2many(
        "crms.inquiry.type", 
        "rel_type_id_inquiry",
        "inquiry_id",
        "type_id",
        string="Inquiry Type",
    )
    transportation_id = fields.Many2many(
        "crms.transportation.mode", 
        "rel_transportation_id_inquiry",
        "inquiry_id",
        "transportation_id",
        string="Transportation Mode"
    )
    date_shipment = fields.Date(default=fields.Date.context_today, required=True, string="Date Shipment")
    incoterms_id = fields.Many2one("crms.inquiry.incoterm", string="Incoterms")
    shipper = fields.Char(string="Shipper / Consignee")
    qty = fields.Char(string="Qty / Volume")
    detail_address = fields.Text(
        string="Port / Point Of Loading / Destination (Detail Address)"
    )
    stage = fields.Many2one("crms.stage", string="Stage", default=lambda self: 1)
    urutan = fields.Integer(related="stage.urutan", string="Urutan Stage")
    cargo = fields.Char(string="Cargo Commodity / Type / HS Code")
    cargo_weight = fields.Char(string="Cargo Weight (KG) / Volume / Packaging")
    cargo_status = fields.Char(string="Status Cargo")
    service_id = fields.Many2one(
        "crms.inquiry.service",
    )
    service_type_id = fields.Many2one(
        "crms.inquiry.service.type",
    )
    
    bussines_unit_id = fields.Many2one(
        "crms.business.unit", string="Business Unit",
    )
    remark = fields.Text(string="Remark")
    deal_date = fields.Date(string="Deal Date")
    cargo_packaging = fields.Char(string="Cargo Packaging")
    origin = fields.Char(string="Origin (Kelurahan, Kota)")
    destination = fields.Char(string="Destination (Kelurahan, Kota)")
    qty = fields.Float(string="Qty (KG)")
    estimation = fields.Float(string="Estimation Tariff")
    costing_procurement = fields.Float(string="Costing Procurement")
    
    quotation_id = fields.One2many("crms.quotation", "inquiry_id", string="Quotation")
    quotation_no = fields.Char(related='quotation_id.number', string="Number")
    quotation_date = fields.Date(related='quotation_id.date', string="Date")
    quotation_subject = fields.Char(related='quotation_id.subject', string="Quotation No")
    quotation_attention = fields.Char(related='quotation_id.attention', string="Attention")
    display_name = fields.Char(string="display", compute="_compute_display_name", store=True)
    # task_id = fields.One2many('crms.task', 'account_id', ondelete='cascade', string='Task')

    validated = fields.Boolean(string="Validated", default=False)
    validated_by = fields.Many2one('res.users', string="Validated By", readonly=True)
    validated_date = fields.Datetime(string="Validated Date", readonly=True)
    void = fields.Boolean(string="Void", default=False)
    void_by = fields.Many2one('res.users', string="Void By", readonly=True)
    void_date = fields.Datetime(string="Void Date", readonly=True)        
    is_readonly = fields.Boolean(string="Is Readonly", compute="_compute_is_readonly")
    
    sort_key = fields.Char(compute='_compute_sort_key', store=True)
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('created', 'Created'),
        ('modified', 'Modified'),
        ('Won', 'Won'),
        ('Lost', 'Lost'),
    ], default='draft', tracking=True)
