from odoo import models, fields, api

class AP_PurchaseOrderType(models.Model):
    _name = 'ap.purchase.order.type'
    _description = 'Purchase Type'

    name = fields.Char(required=True, string='Purchase Type Name')
    code = fields.Char(string='Code')
    description = fields.Text(string='Description')


class AP_PurchaseOrder(models.Model):
    _name = 'ap.purchase.order'
    _description = 'Purchase Order'
    _order = 'sort_key desc'
    _inherit = ['bs.rule.app', 'bs.sequence.app']
    _rec_name = 'number'
    _rec_names_search = 'number'

    number = fields.Char(readonly=True, copy=False)
    date = fields.Date(default=fields.Date.context_today, required=True)
    expected_date = fields.Date(string='Expected Date', default=fields.Date.context_today)
    currency_id = fields.Many2one('res.currency', required=True,default=lambda self: self.env.company.currency_id,string='Currency')
    rate = fields.Float(default=1.0, string='Exchange Rate')
    # cost_center_id = fields.Many2one('bu.costcenter', string='Cost Center')
    remark = fields.Text(string='Remark')
    ref = fields.Char(string='References')
    payment_term = fields.Char(string='Payment Term')
    terms = fields.Integer(default=0, string='Terms')
    # terms_date = fields.Date(compute='_compute_terms_date', string='Terms Date')
    type_id = fields.Many2one('ap.purchase.order.type', string='Type')
    vendor_id = fields.Many2one('ap.suppliers', string='Vendor', required=True)
    is_allow_partial_shipment = fields.Boolean(string='Allow Partial Shipment', default=False)
    # shipper_id = fields.Many2one('ap.shippers', string='Shipper')
    deliver_to_origin = fields.Many2one('ic.warehouse', string='Origin')
    deliver_to_destination = fields.Many2one('ic.warehouse', string='Destination')
    # sales_order_no = fields.Many2one('ar.sales.orders', string='Sales Order')

    item_ids = fields.One2many('ap.purchase.order.items', 'purchase_order_id',string='Purchase Order Items')
    extra_charges_items = fields.One2many('ap.purchase.order.extra.charges', 'purchase_order_id',string='Extra Charge')

    attachment_ids = fields.Many2many('ir.attachment', string='PDF Files')
    pdf_filename = fields.Char(string='Filename')

    # --- Rate / percentage inputs ---
    tax = fields.Float(default=0.0, string='Tax (%)')
    pph = fields.Float(default=0.0, string='PPh (%)')
    pph_22 = fields.Float(default=0.0, string='PPh 22 (%)')
    discount = fields.Float(default=0.0, string='Discount (%)')

    # --- Computed & stored amounts (auto-kalkulasi, tampil langsung di view) ---
    amount_total = fields.Float(compute='_compute_amounts', store=True, string='Total')
    amount_tax = fields.Float(compute='_compute_amounts', store=True, string='PPN')
    amount_pph = fields.Float(compute='_compute_amounts', store=True, string='PPh')
    amount_pph22 = fields.Float(compute='_compute_amounts', store=True, string='PPh 22')
    amount_discount = fields.Float(compute='_compute_amounts', store=True, string='Discount')
    net_total = fields.Float(compute='_compute_amounts', store=True, string='Net Total')

    sort_key = fields.Char(compute='_compute_sort_key', store=True)
    is_readonly = fields.Boolean(string='Is Readonly', compute='_compute_is_readonly')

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
    ], default='draft', tracking=True)


class AP_PurchaseOrderItems(models.Model):
    _name = 'ap.purchase.order.items'
    _description = 'Purchase Order Items'

    purchase_order_id = fields.Many2one('ap.purchase.order', string='Purchase Order', required=True)
    item_id = fields.Many2one('ic.items', string='Item')
    uom_id = fields.Many2one('ic.uom', string='Unit of Measure')
    warehouse_id = fields.Many2one('ic.warehouse', string='Warehouse')
    price = fields.Float(string='Price', default=0.0)
    qty = fields.Float(string='Quantity', default=1.0)
    qty_realize = fields.Float(string='Qty Realize', default=0.0)
    note = fields.Text(string='Notes')
    discount = fields.Float(string='Discount', default=0.0)
    amount = fields.Float(compute='_compute_amount', store=True, string='Amount')
    # purchase_request_item_id = fields.Many2one(
    #     'ap.purchase.request.items',
    #     string='Purchase Request Item',
    #     ondelete='set null',   # ← jangan cascade kalau opsional
    # )

class AP_PurchaseOrderExtraCharges(models.Model):
    _name = 'ap.purchase.order.extra.charges'
    _description = 'Purchase Order Extra Charge'

    purchase_order_id = fields.Many2one('ap.purchase.order', string='Purchase Order', required=True)
    # Tambahkan field amount jika belum ada, agar bisa di-sum di parent
    amount = fields.Float(string='Amount', default=0.0)