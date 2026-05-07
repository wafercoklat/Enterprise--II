from odoo import models, fields, api
from odoo.exceptions import ValidationError

class BS_Rules(models.AbstractModel):
    _name = "bs.rule.app"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _description = "Base Rule Re-Useable"

    company_id = fields.Many2one(
        'res.company',
        required=True,
        default=lambda self: self.env.company
    )
    branch_id = fields.Many2one(
        'mt.branch',
        string='Branch',
        required=True,
        domain="[('company_id', '=', company_id)]",
        default=lambda self: self._default_branch_id(),  # ✅ ganti ini
    )

    @api.model
    def _default_branch_id(self):
        """Safe default: cek kolom branch_id di res_users sudah ada sebelum akses."""
        try:
            self.env.cr.execute("""
                SELECT 1 FROM information_schema.columns
                WHERE table_name = 'res_users'
                AND column_name = 'branch_id'
            """)
            if self.env.cr.fetchone():
                return self.env.user.branch_id
        except Exception:
            pass
        return False

    @api.model
    def _search(self, domain, offset=0, limit=None, order=None):
        try:
            if not self.env.user.has_group('base.group_system'):
                branch = self.env.user.branch_id
                if branch:
                    domain = [('branch_id', '=', branch.id)] + list(domain)
        except Exception:
            pass
        return super()._search(domain, offset=offset, limit=limit, order=order)

    @api.model_create_multi
    def create(self, vals_list):
        try:
            branch = self.env.user.branch_id
        except Exception:
            branch = False

        for vals in vals_list:
            if 'branch_id' not in vals and branch:
                vals['branch_id'] = branch.id
        return super().create(vals_list)

    def write(self, vals):
        if 'branch_id' in vals:
            if not self.env.user.has_group('base.group_system'):
                raise ValidationError(   # ✅ fix: pakai import ValidationError, bukan models.ValidationError
                    "Tidak bisa pindah branch setelah data dibuat."
                )
        return super().write(vals)