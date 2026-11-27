from odoo import fields, models


class EstatePropertyTag(models.Model):
    _name = 'estate.property.tag'
    _description = 'Property Tag'
    _order = 'name'

    name = fields.Char(string='Tag', required=True)
    color = fields.Integer(string='Color')

    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'This tag already exists.'),
    ]