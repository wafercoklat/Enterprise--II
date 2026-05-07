from odoo import models, fields

class IC_ItemCategory(models.Model):
    _name = 'ic.item.category'
    _description = 'Item Category'
    _inherit = 'bs.rule.app'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True)
    disabled = fields.Boolean(default=False, string='Disabled')

class IC_ItemType(models.Model):
    _name = 'ic.item.type'
    _description = 'Item Type'
    _inherit = 'bs.rule.app'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True)
    disabled = fields.Boolean(default=False, string='Disabled')

class IC_Items(models.Model):
    _name = 'ic.item'
    _inherit = ['bs.rule.app', 'bs.sequence.app']
    _description = 'Items'
    _sequence_code = 'ic.item'
    _sequence_type_field = 'category_id'
    
    name = fields.Char(string='Name', copy=False, required=True)
    code = fields.Char(string='Code', copy=False)
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)
    category_id = fields.Many2one('ic.item.category', string='Category')
    type = fields.Many2one('ic.item.type', string='Type')
    
    uom_id1 = fields.Many2one('ic.uom', string='UOM 1')
    uom_id2 = fields.Many2one('ic.uom', string='UOM 2')
    uom_id3 = fields.Many2one('ic.uom', string='UOM 3')
    uom_id4 = fields.Many2one('ic.uom', string='UOM 4')
    auto_convert = fields.Boolean(string='Auto Convert', default=False)
    use_size = fields.Boolean(string='Use Size', default=False)
    sales_account_id = fields.Many2one('ac.account', string='Sales Account')
    service_account_id = fields.Many2one('ac.account', string='Service Account')
    sales_return_account_id = fields.Many2one('ac.account', string='Sales Return Account')
    sales_discount_account_id = fields.Many2one('ac.account', string='Sales Discount Account')
    purchase_account_id = fields.Many2one('ac.account', string='Purchase Account')
    purchase_return_account_id = fields.Many2one('ac.account', string='Purchase Return Account')
    purchase_discount_account_id = fields.Many2one('ac.account', string='Purchase Discount Account')
    usage_account_id = fields.Many2one('ac.account', string='Usage Account')
    usage_return_account_id = fields.Many2one('ac.account', string='Usage Return Account')
    inventory_beginning_account_id = fields.Many2one('ac.account', string='Inventory Beginning Account')
    inventory_ending_account_id = fields.Many2one('ac.account', string='Inventory Ending Account')
    cog_account_id = fields.Many2one('ac.account', string='COG Account')
    
    default_receiving_warehouse_id = fields.Many2one('ic.warehouse', string='Default Receiving Warehouse')
    # for_customer_id = fields.Many2one('ar.customer', string='For Customer')
    # default_customer_id = fields.Many2one('ar.customer', string='Default Customer')
    # direct_use_account_id = fields.Many2one('ac.account', string='Direct Use Account')
    
    is_crm = fields.Boolean(string='Is CRM', default=False)
    is_stockable = fields.Boolean(string='Is Stockable', default=False)
    is_consumable = fields.Boolean(string='Is Consumable', default=False)
    is_service = fields.Boolean(string='Is Service', default=False)
    is_assembly = fields.Boolean(string='Is Assembly', default=False)
    
    disabled = fields.Boolean(string='Disabled', default=False)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('created', 'Created'),
        ('validate', 'Validated'),
        ('disabled', 'Disabled'),
    ], default='draft', tracking=True)
