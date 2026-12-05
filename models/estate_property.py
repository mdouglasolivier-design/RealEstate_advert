from odoo import _, api, fields, models
from odoo.exceptions import UserError


class EstateProperty(models.Model):
    _name = 'estate.property'
    _description = 'Real Estate Advertisement'
    _order = 'id desc'

    reference = fields.Char(
        string='Reference', required=True, readonly=True, copy=False,
        default='New', index=True)
    name = fields.Char(string='Title', required=True)
    description = fields.Text()
    postcode = fields.Char()
    date_availability = fields.Date(
        string='Available From', copy=False,
        default=lambda self: fields.Date.add(fields.Date.today(), months=3))
    currency_id = fields.Many2one(
        'res.currency', required=True,
        default=lambda self: self.env.company.currency_id)
    expected_price = fields.Monetary(required=True, currency_field='currency_id')
    selling_price = fields.Monetary(readonly=True, copy=False, currency_field='currency_id')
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
    website_published = fields.Boolean(string='Published on Website', default=False, copy=False)
    property_type_id = fields.Many2one('estate.property.type', string='Property Type')
    tag_ids = fields.Many2many('estate.property.tag', string='Tags')
    salesperson_id = fields.Many2one('res.users', default=lambda self: self.env.user)
    offer_ids = fields.One2many('estate.property.offer', 'property_id', string='Offers')

    _sql_constraints = [
        ('check_expected_price', 'CHECK(expected_price > 0)',
         'The expected price must be strictly positive.'),
    ]

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('reference', 'New') == 'New':
                vals['reference'] = self.env['ir.sequence'].next_by_code(
                    'estate.property') or 'New'
        return super().create(vals_list)

    @api.depends('living_area', 'garden_area')
    def _compute_total_area(self):
        for rec in self:
            rec.total_area = rec.living_area + rec.garden_area

    def action_sold(self):
        for rec in self:
            if rec.state == 'cancelled':
                raise UserError(_('A cancelled advertisement cannot be sold.'))
            rec.state = 'sold'
        return True

    def action_cancel(self):
        for rec in self:
            if rec.state == 'sold':
                raise UserError(_('A sold advertisement cannot be cancelled.'))
            rec.state = 'cancelled'
        return True

    def action_open_offer_wizard(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('Create Offer'),
            'res_model': 'estate.property.offer.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_property_id': self.id},
        }