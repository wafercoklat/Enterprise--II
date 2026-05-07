from odoo import models, fields

class CRM_Stage(models.Model):
    _name = 'crms.stage'
    _description = 'CRM Stage'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True, string='Name')
    urutan = fields.Integer(required=True, string='Urutan')
    module = fields.Char(string='Module')
    disabled = fields.Boolean(default=False, string='Disabled')

class CRM_Status(models.Model):
    _name = 'crms.status'
    _description = 'CRM Status'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True, string='Name')
    urutan = fields.Integer(required=True, string='Urutan')
    disabled = fields.Boolean(default=False, string='Disabled')

class CRM_Priority(models.Model):
    _name = 'crms.priority'
    _description = 'CRM Priority'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True, string='Name')
    urutan = fields.Integer(required=True, string='Urutan')
    disabled = fields.Boolean(default=False, string='Disabled')

class CRM_Industry(models.Model):
    _name = 'crms.industry'
    _description = 'CRM Industry'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True, string='Name')
    disabled = fields.Boolean(default=False, string='Disabled')

class CRM_Intensity(models.Model):
    _name = 'crms.intensity'
    _description = 'CRM Intensity'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True, string='Name')
    disabled = fields.Boolean(default=False, string='Disabled')

class CRM_Periode(models.Model):
    _name = 'crms.periode'
    _description = 'CRM Periode'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True, string='Name')
    disabled = fields.Boolean(default=False, string='Disabled')
    
class CRM_DealBusinessUnit(models.Model):
    _name = 'crms.business.unit'
    _description = 'CRM Deal Business Unit'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True)
    disabled = fields.Boolean(default=False)
    
class CRM_TransportationMode(models.Model):
    _name = 'crms.transportation.mode'
    _description = 'CRM Transportation Mode'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True)
    disabled = fields.Boolean(default=False)
    
class CRM_BusinessUnit(models.Model):
    _name = 'crms.business.unit'
    _description = 'CRM Deal Business Unit'
    _rec_name = 'name'
    _rec_names_search = ['name']

    name = fields.Char(required=True)
    disabled = fields.Boolean(default=False)