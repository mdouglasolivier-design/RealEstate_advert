from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError


class EstatePropertyOffer(models.Model):
    _name = 'estate.property.offer'
    _description = 'Property Offer'
    _order = 'price desc'

    price = fields.Float(required=True)
    status = fields.Selection(
        [('pending', 'Pending'), ('accepted', 'Accepted'), ('refused', 'Refused')],
        required=True, default='pending', copy=False, readonly=True)
    partner_id = fields.Many2one('res.partner', string='Buyer', required=True)
    property_id = fields.Many2one(
        'estate.property', string='Property', required=True, ondelete='cascade')
    validity = fields.Integer(default=7)
    date_deadline = fields.Date(
        compute='_compute_date_deadline', inverse='_inverse_date_deadline',
        string='Deadline')

    _sql_constraints = [
        ('check_price', 'CHECK(price > 0)', 'An offer price must be strictly positive.'),
        ('check_validity', 'CHECK(validity >= 0)', 'Offer validity cannot be negative.'),
    ]

    @api.depends('create_date', 'validity')
    def _compute_date_deadline(self):
        for offer in self:
            base_date = fields.Date.to_date(offer.create_date) or fields.Date.today()
            offer.date_deadline = base_date + timedelta(days=offer.validity)

    def _inverse_date_deadline(self):
        for offer in self:
            if offer.date_deadline:
                base_date = fields.Date.to_date(offer.create_date) or fields.Date.today()
                offer.validity = (offer.date_deadline - base_date).days

    @api.constrains('property_id')
    def _check_property_available(self):
        for offer in self:
            if offer.property_id.state in ('sold', 'cancelled'):
                raise UserError('You cannot make an offer on a sold or cancelled property.')

    @api.model_create_multi
    def create(self, vals_list):
        offers = super().create(vals_list)
        for property_record in offers.mapped('property_id'):
            if property_record.state == 'new':
                property_record.state = 'offer'
        return offers

    def action_accept(self):
        self.ensure_one()
        if self.status != 'pending':
            raise UserError('Only pending offers can be accepted.')
        if self.property_id.state in ('sold', 'cancelled'):
            raise UserError('You cannot accept an offer for a sold or cancelled property.')
        other_accepted_offer = self.search([
            ('property_id', '=', self.property_id.id),
            ('status', '=', 'accepted'),
            ('id', '!=', self.id),
        ], limit=1)
        if other_accepted_offer:
            raise UserError('This property already has an accepted offer.')

        self.write({'status': 'accepted'})
        self.property_id.write({
            'selling_price': self.price,
            'state': 'sold',
        })
        return True

    def action_refuse(self):
        self.ensure_one()
        if self.status != 'pending':
            raise UserError('Only pending offers can be refused.')
        self.status = 'refused'
        return True
