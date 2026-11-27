from odoo import fields, models


class EstatePropertyType(models.Model):
    _name = 'estate.property.type'
    _description = 'Property Type'
    _order = 'name'

    name = fields.Char(string='Type', required=True)

    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'This property type already exists.'),
    ]