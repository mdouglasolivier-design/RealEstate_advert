from odoo import api, fields, models
from odoo.exceptions import UserError



class EstateProperty(models.Model):
    _name = 'estate.property'
    _description = 'Real Estate Advertisement'
    _order = 'id desc'

    name = fields.Char(string='Title', required=True)
    description = fields.Text()
    postcode = fields.Char()
    date_availability = fields.Date(
        string='Available From', copy=False,
        default=lambda self: fields.Date.add(fields.Date.today(), months=3))
    expected_price = fields.Float(required=True)
    selling_price = fields.Float(readonly=True, copy=False)
    bedrooms = fields.Integer(default=2)
    living_area = fields.Integer(string='Living Area (sqm)')
    garden = fields.Boolean()
    garden_area = fields.Integer(string='Garden Area (sqm)')
    total_area = fields.Integer(compute='_compute_total_area', store=True)
    state = fields.Selection(
        [('new', 'New'), ('offer', 'Offer Received'),
         ('sold', 'Sold'), ('cancelled', 'Cancelled')],
        string='Status', required=True, copy=False, default='new')
    active = fields.Boolean(default=True)
    property_type_id = fields.Many2one('estate.property.type', string='Property Type')
    tag_ids = fields.Many2many('estate.property.tag', string='Tags')
    salesperson_id = fields.Many2one('res.users', default=lambda self: self.env.user)
    offer_ids = fields.One2many('estate.property.offer', 'property_id', string='Offers')

    _sql_constraints = [
        ('check_expected_price', 'CHECK(expected_price > 0)',
         'The expected price must be strictly positive.'),
    ]

    @api.depends('living_area', 'garden_area')
    def _compute_total_area(self):
        for rec in self:
            rec.total_area = rec.living_area + rec.garden_area

    def action_sold(self):
        for rec in self:
            if rec.state == 'cancelled':
                raise UserError('A cancelled advertisement cannot be sold.')
            rec.state = 'sold'
        return True

    def action_cancel(self):
        for rec in self:
            if rec.state == 'sold':
                raise UserError('A sold advertisement cannot be cancelled.')
            rec.state = 'cancelled'
        return True