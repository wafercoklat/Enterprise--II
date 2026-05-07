from odoo import models, api

class CoreAP_PurchaseOrder(models.Model):
    _inherit = 'ap.purchase.invoice'
    
    @api.depends(
        'item_ids.amount',
        'extra_charges_items.amount',  # pastikan field amount ada di extra charges
        'tax', 'pph', 'pph_22', 'discount',
    )
    def _compute_amounts(self):
        for rec in self:
            # Subtotal dari items + extra charges
            subtotal = sum(rec.item_ids.mapped('amount'))
            extra = sum(rec.extra_charges_items.mapped('amount'))
            amount_total = subtotal + extra

            amount_discount = amount_total * (rec.discount / 100)
            amount_after_discount = amount_total - amount_discount

            amount_tax = amount_after_discount * (rec.tax / 100)
            amount_pph = amount_after_discount * (rec.pph / 100)
            amount_pph22 = amount_after_discount * (rec.pph_22 / 100)

            net_total = amount_after_discount + amount_tax - amount_pph - amount_pph22

            rec.amount_total = amount_total
            rec.amount_discount = amount_discount
            rec.amount_tax = amount_tax
            rec.amount_pph = amount_pph
            rec.amount_pph22 = amount_pph22
            rec.net_total = net_total
            
            
    @api.onchange('validated', 'void')
    def _compute_is_readonly(self):
        for rec in self:
            rec.is_readonly = bool(
                 rec.validated or rec.void or rec.state == 'posted'
            )
            
class CoreAP_PurchaseOrder(models.Model):
    _inherit = 'ap.purchase.invoice.items'
    
    @api.depends('price', 'qty', 'discount')
    def _compute_amount(self):
        for line in self:
            subtotal = line.price * line.qty
            line.amount = subtotal - (subtotal * line.discount / 100)