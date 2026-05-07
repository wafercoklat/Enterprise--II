from odoo import models, fields

class AP_PurchaseReturnType(models.Model):
    _name = 'ap.purchase.return.type'
    _description = 'Purchase Type'

    name = fields.Char(required=True, string='Purchase Type Name')
    code = fields.Char(string='Code')
    description = fields.Text(string='Description')

class AP_PurchaseReturn(models.Model):
    _name = 'ap.purchase.return'
    _description = 'Purchase Return'
    _order = 'sort_key desc'
    _inherit = ['bs.rule.app', 'bs.sequence.app']
    _rec_name = 'number'
    _rec_names_search = ['number']
    
    number = fields.Char(readonly=True, copy=False)
    date = fields.Date(default=fields.Date.context_today, required=True)
    expected_date = fields.Date(string='Expected Date', default=fields.Date.context_today)
    currency_id = fields.Many2one('res.currency', required=True, default=lambda self: self.env.company.currency_id, string='Currency')
    rate = fields.Float(default=1.0, string='Exchange Rate')
    cost_center_id = fields.Many2one('bu.costcenter', string='Cost Center')
    remark = fields.Text(string='Remark')
    ref = fields.Char(string='References')
    payment_term = fields.Char(string='Payment Term')
    terms = fields.Integer(default=0, string='Terms')
    terms_date = fields.Date(compute='_compute_terms_date', string='Terms Date')
    
    type_id = fields.Many2one('ap.purchase.return.type', string='Type')
    vendor_id = fields.Many2one('ap.suppliers', string='Vendor', required=True)
    is_confidential = fields.Boolean(string='Is Confidential', default=False)
    dont_post_to_gl = fields.Boolean(string='Dont Post To GL', default=False)
    is_cash = fields.Boolean(string='Cash', default=False)
    is_exclude = fields.Boolean(string='Exclude', default=False)
    is_readonly = fields.Boolean(string='Is Readonly', compute='_compute_is_readonly')
    
    item_ids = fields.One2many(
        'ap.purchase.return.items',
        'purchase_invoice_id',
        string='Purchase Return Items',
    )
    extra_charges_items = fields.One2many(
        'ap.purchase.return.extra.charges',
        'purchase_invoice_id',
        string='Extra Charge',
    ) 
    additional_items = fields.One2many(
        'ap.purchase.return.additional',
        'purchase_invoice_id',
        string='Additional',
    )
    journal_ids = fields.Many2many(
        'ac.journal',
        'ac_journal_ap_purchase_return',
        'purchase_invoice_id',
        'journal_id',
        string='Journals'
    )
    
    is_used_in_payment = fields.Boolean(default=False)
    payment_id = fields.Integer()
     
    attachment_ids = fields.Many2many('ir.attachment', string='PDF Files')
    pdf_filename = fields.Char(string='Filename')
    
    tax = fields.Float(default=0.0)
    pph = fields.Float(default=0.0)
    pph_22 = fields.Float(default=0.0)
    discount = fields.Float(default=0.0)
    amount_total = fields.Float(store=True)
    amount_tax = fields.Float(store=True)
    amount_pph = fields.Float(store=True)
    amount_pph22 = fields.Float(store=True)
    amount_discount = fields.Float(store=True)
    net_total = fields.Float(store=True)
    
    ui_amount_total = fields.Float(compute='_onchange_amounts', string='Total', store=False)
    ui_amount_tax = fields.Float(compute='_onchange_amounts', string='PPN', store=False)
    ui_amount_pph = fields.Float(compute='_onchange_amounts', string='PPh', store=False)
    ui_amount_pph22 = fields.Float(compute='_onchange_amounts', string='PPh22', store=False)
    ui_amount_discount = fields.Float(compute='_onchange_amounts', string='Discount', store=False)
    ui_net_total = fields.Float(compute='_onchange_amounts', string='NetTotal', store=False)
    
    sort_key = fields.Char(compute='_compute_sort_key', store=True)
    is_readonly = fields.Boolean(
        string='Is Readonly',
        compute='_compute_is_readonly',
    )
    
    validated = fields.Boolean(string='Validated', default=False)
    validated_by = fields.Many2one('res.users', string='Validated By', readonly=True)
    validated_date = fields.Datetime(string='Validated Date', readonly=True)

    void = fields.Boolean(string='Void', default=False)
    void_by = fields.Many2one('res.users', string='Void By', readonly=True)
    void_date = fields.Datetime(string='Void Date', readonly=True)    
     
    state = fields.Selection([
        ('draft', 'Draft'),
        ('created', 'Created'),
        ('validated', 'Validated'),
        ('void', 'Void'),
        ('closed', 'Closed'),
        ('posted', 'Posted'),
    ], default='draft', tracking=True)
    
    
class AP_PurchaseReturnItems(models.Model):
    _name = 'ap.purchase.return.items'
    _description = 'Purchase Return Items'
    
    purchase_invoice_id = fields.Many2one('ap.purchase.return', string='Purchase Return',ondelete='cascade')
    item_id = fields.Many2one('ic.items', string='Item')
    uom_id = fields.Many2one('ic.uom', string='Unit of Measure')
    warehouse_id = fields.Many2one('ic.warehouse', string='Warehouse')
    price = fields.Float(string='Price', default=0.0)
    qty = fields.Float(string='Quantity', default=1.0)
    note = fields.Text(string='Notes')
    discount = fields.Float(string='Discount', default='0.0')
    amount = fields.Float(compute='_compute_amount', store=True)
    purchase_order_item_id = fields.Many2one('ap.purchase.order.items')
    
class AP_PurchaseReturnExtraCharges(models.Model):
    _name = 'ap.purchase.return.extra.charges'
    _description = 'Purchase Return Extra Charge'
    
    purchase_invoice_id = fields.Many2one('ap.purchase.return', string='Purchase Return', ondelete='cascade')
    
    tax_currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id, string='Currency')
    tax_rate = fields.Float(default=1.0)
    tax_value = fields.Float(default=0.0)
    tax_total = fields.Float(defauly=1.0)
    tax_vendor_id = fields.Many2one('ap.suppliers', string='Vendor')
    tax_remarks = fields.Text()
    tax_extra_info = fields.Char()
    
    clearance_currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id, string='Currency')
    clearance_rate = fields.Float(default=1.0)
    clearance_value = fields.Float(default=0.0)
    clearance_total = fields.Float(defauly=1.0)
    clearance_vendor_id = fields.Many2one('ap.suppliers', string='Vendor')
    clearance_remarks = fields.Text()
    clearance_extra_info = fields.Char()
    
    other_currency_id = fields.Many2one('res.currency', default=lambda self: self.env.company.currency_id, string='Currency')
    other_rate = fields.Float(default=1.0)
    other_value = fields.Float(default=0.0)
    other_total = fields.Float(defauly=1.0)
    other_vendor_id = fields.Many2one('ap.suppliers', string='Vendor')
    other_remarks = fields.Text()
    other_extra_info = fields.Char()

class AP_PurchaseReturnAdditional(models.Model):
    _name = 'ap.purchase.return.additional'
    _description = 'Purchase Return Additional'
    
    purchase_invoice_id = fields.Many2one('ap.purchase.return', string='Purchase Return', ondelete='cascade')
    tax_invoice_no = fields.Char(string='Tax Invoice')
    tax_invoice_date = fields.Date()
    transport_mode = fields.Char()
    shipping_currency = fields.Many2one('res.currency', required=True, default=lambda self: self.env.company.currency_id, string='Currency')
    shipping_rate = fields.Float(default=1.0)
    is_transit = fields.Boolean(default=False)
    arrive_date = fields.Date()
    eta_date = fields.Date()
    cash_purchase_tag = fields.Char()
    vehicle_no = fields.Char()
    
    
