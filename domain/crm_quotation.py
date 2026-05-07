from odoo import models, fields

class CRM_Quotation(models.Model):
    _name = 'crms.quotation'
    _description = 'CRM Quotation'
    _order = 'sort_key desc'
    _inherit = ['bs.rule.app', 'bs.sequence.app']
    _rec_name = 'number'
    _rec_names_search = ['number']

    number = fields.Char(readonly=True, copy=False)
    subject = fields.Char(string='Subject', required=True)
    date = fields.Date(default=fields.Date.context_today, required=True, string='Date')
    cost_center_id = fields.Many2one('mt.cost.center', string='Cost Center')
    disabled = fields.Boolean(default=False, string='Disabled')
    currency_id = fields.Many2one('res.currency', required=True, default=lambda self: self.env.company.currency_id, string='Currency')
    rate = fields.Float(string='Exchange Rate', default=1.0)

    inquiry_id = fields.Many2one('crms.inquiry', string='Inqury No', required=True, domain=[('stage', '=', 4)])
    marketing_name = fields.Char(related='inquiry_id.create_uid.name', string='Marketing Name')
    iqnuiry_subject = fields.Char(related='inquiry_id.subject', string='Inquiry Subject')
    account_id = fields.Many2one('crms.account', string='Account', related='inquiry_id.account_id', store=True, readonly=True)
    account_name = fields.Char(
        related='inquiry_id.account_id.name',
        string='Account Name',
        store=True,
        readonly=True,
    )
    contact_name = fields.Char(
        related='inquiry_id.contact_id.name',
        string='Contact Name',
        store=True,
        readonly=True,
    )

    attention = fields.Char(string='Attention')
    cargo1 = fields.Char(string='Cargo1')
    loading = fields.Char(string='Loading')
    unloading = fields.Char(string='Unloading')

    line_ids = fields.One2many(
        'crms.quotation.item',
        'quotation_id',
    )

    additional_ids = fields.One2many(
        'crms.quotation.additional',
        'quotation_id',
    )

    term_title = fields.Char(string='Term Title')
    term_detail = fields.Text(string='Term Detail')
    validity = fields.Char(string='Validity')
    payterm = fields.Char(string='Payment Term')
    
    rate_include = fields.Text(string='Rate Include')
    rate_exclude = fields.Text(string='Rate Exclude')

    net_total = fields.Float(store=True)
    ui_net_total = fields.Float(
        compute='_onchange_amounts', string='NetTotal', store=False
    )

    is_readonly = fields.Boolean(
        string='Is Readonly',
        compute='_compute_is_readonly',
    )

    display_name = fields.Char(string='display', compute='_compute_display_name', store=True)
    remark = fields.Text(string='Note')
    # task_id = fields.One2many('crms.task', 'account_id', ondelete='cascade', string='Task')
    sort_key = fields.Char(compute='_compute_sort_key', store=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('created', 'Created'),
        ('teams', 'Sent Teams'),
        ('mail', 'Sent Mail'),
        ('ascend', 'Genereted Ascend'),
        ('closed', 'Closed'),
    ], default='draft', tracking=True)

class CRM_QuotationItem(models.Model):
    _name = 'crms.quotation.item'
    _description = 'Quotation Item'

    quotation_id = fields.Many2one('crms.quotation',ondelete='cascade', string='Quotation No')
    
    product_id = fields.Many2one('ic.item', string='Product', domain=[('is_crm', '=', True)], required=True)
    price = fields.Float(string='Price', default=0.0)
    qty = fields.Float(string='Quantity', default=1.0)
    remark = fields.Text(string='Note')
    amount = fields.Float(compute='_compute_amount', store=True)

class CRM_QuotationType(models.Model):
    _name = 'crms.quotation.type'
    _description = 'CRM Quotation Type'

    name = fields.Char(required=True)
    disabled = fields.Boolean(default=True)


class CRM_QuotationAdditional(models.Model):
    _name = 'crms.quotation.additional'
    _description = 'Quotation Additional'

    quotation_id = fields.Many2one(
        'crms.quotation', ondelete='cascade', string='Quotation No'
    )

    type = fields.Selection(
        [('additional1', 'Additional1'), ('additional2', 'Additional2')],
        string='Type',
        ondelete={'additional1': 'cascade', 'additional2': 'cascade'},
    )
    title = fields.Char(string='Title')
    item_name = fields.Char(string='Item Name')
    price = fields.Float(string='Price')
