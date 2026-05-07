from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

class CoreMT_User(models.Model):
    _inherit = 'res.users'

    branch_id = fields.Many2one('mt.branch', string='Branch')

    allowed_group_ids = fields.Many2many(
        'res.groups',
        compute='_compute_allowed_groups',
    )

    @api.depends('groups_id')
    def _compute_allowed_groups(self):
        allowed_xmlids = [
            'apps.group_user',
            'apps.group_validator',
            'apps.group_admin',
            'apps.group_branch_admin',
        ]
        is_branch_admin = self.env.user.has_group('apps.group_branch_admin')
        is_global_admin = self.env.user.has_group('base.group_system')

        group_ids = []
        for xmlid in allowed_xmlids:
            try:
                group = self.env.ref(xmlid)
                if is_branch_admin and not is_global_admin:
                    if xmlid == 'apps.group_branch_admin':
                        continue
                group_ids.append(group.id)
            except Exception:
                pass

        for user in self:
            user.allowed_group_ids = [(6, 0, group_ids)]

    @api.model_create_multi
    def create(self, vals_list):
        current_user = self.env.user
        is_branch_admin = current_user.has_group('apps.group_branch_admin')
        is_global_admin = current_user.has_group('base.group_system')

        for vals in vals_list:
            if is_branch_admin and not is_global_admin:
                new_groups = vals.get('groups_id', [])
                branch_admin_group = self.env.ref(
                    'apps.group_branch_admin', raise_if_not_found=False
                )
                is_creating_branch_admin = branch_admin_group and any(
                    branch_admin_group.id in (cmd[2] if isinstance(cmd[2], list) else [cmd[1]])
                    for cmd in new_groups
                    if isinstance(cmd, (list, tuple)) and cmd[0] in (4, 6)
                )

                if is_creating_branch_admin:
                    raise UserError("Branch Admin tidak bisa membuat Branch Admin lain.")

                vals.setdefault('company_id', current_user.company_id.id)
                vals.setdefault('company_ids', [(6, 0, [current_user.company_id.id])])
                vals.setdefault('branch_id', current_user.branch_id.id)

        return super().create(vals_list)

    def write(self, vals):
        current_user = self.env.user
        is_branch_admin = current_user.has_group('apps.group_branch_admin')
        is_global_admin = current_user.has_group('base.group_system')

        if is_branch_admin and not is_global_admin:
            vals.pop('company_id', None)
            vals.pop('company_ids', None)
            for user in self:
                if user.branch_id and user.branch_id != current_user.branch_id:
                    raise UserError("Tidak bisa mengubah user dari branch lain.")

        return super().write(vals)

    @api.model
    def _search(self, domain, offset=0, limit=None, order=None):
        try:
            self.env.cr.execute("""
                SELECT column_name 
                FROM information_schema.columns 
                WHERE table_name = 'res_users' 
                AND column_name = 'branch_id'
            """)
            column_exists = self.env.cr.fetchone()
        except Exception:
            column_exists = False

        if column_exists:
            try:
                user = self.env['res.users'].sudo().browse(self.env.uid)
                company_id = user.company_id.id
                branch_id = user.branch_id.id

                # ✅ Cek group via sudo untuk hindari rekursi
                is_branch_admin = self.env.user.has_group('apps.group_branch_admin')
                is_global_admin = self.env.user.has_group('base.group_system')

                if is_branch_admin and not is_global_admin and company_id:
                    domain = [
                        ('company_id', '=', company_id),
                        ('branch_id', '=', branch_id),
                    ] + list(domain)
            except Exception:
                # Jika gagal (misal saat install), lanjut tanpa filter
                pass

        return super()._search(domain, offset=offset, limit=limit, order=order)

    @api.constrains('groups_id', 'branch_id')
    def _check_branch_admin_branch(self):
        for user in self:
            if user.has_group('apps.group_branch_admin') and not user.branch_id:
                raise ValidationError(
                    "Branch Admin wajib memiliki branch yang di-assign."
                )