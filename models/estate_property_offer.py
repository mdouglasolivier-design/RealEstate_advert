from datetime import timedelta

from odoo import _, api, fields, models
from odoo.exceptions import UserError


class EstatePropertyOffer(models.Model):
    _name = 'estate.property.offer'
    _description = 'Property Offer'
    _order = 'price desc'

    currency_id = fields.Many2one(
        'res.currency', related='property_id.currency_id', readonly=True)
    price = fields.Monetary(required=True, currency_field='currency_id')
    status = fields.Selection(
        [('pending', 'Pending'), ('accepted', 'Accepted'), ('refused', 'Refused'),
         ('expired', 'Expired')],
        required=True, default='pending', copy=False, readonly=True)
    partner_id = fields.Many2one('res.partner', string='Buyer', required=True)
    property_id = fields.Many2one(
        'estate.property', string='Property', required=True, ondelete='cascade')
    validity = fields.Integer(default=7)
    date_deadline = fields.Date(
        compute='_compute_date_deadline', inverse='_inverse_date_deadline',
        string='Deadline', store=True)

    _sql_constraints = [
        ('check_price', 'CHECK(price > 0)', 'An offer price must be strictly positive.'),
        ('check_validity', 'CHECK(validity >= 0)', 'Offer validity cannot be negative.'),
    ]

    @api.depends('create_date', 'validity')
    def _compute_date_deadline(self):
        for offer in self:
            base_date = (
                fields.Date.to_date(offer.create_date)
                or fields.Date.context_today(offer))
            offer.date_deadline = base_date + timedelta(days=offer.validity)

    def _inverse_date_deadline(self):
        for offer in self:
            if offer.date_deadline:
                base_date = (
                    fields.Date.to_date(offer.create_date)
                    or fields.Date.context_today(offer))
                offer.validity = (offer.date_deadline - base_date).days

    @api.constrains('property_id')
    def _check_property_available(self):
        for offer in self:
            if offer.property_id.state in ('sold', 'cancelled'):
                raise UserError(
                    _('You cannot make an offer on a sold or cancelled property.'))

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
            raise UserError(_('Only pending offers can be accepted.'))
        if self.date_deadline < fields.Date.context_today(self):
            raise UserError(_('This offer has expired.'))
        if self.property_id.state in ('sold', 'cancelled'):
            raise UserError(
                _('You cannot accept an offer for a sold or cancelled property.'))
        other_accepted_offer = self.search([
            ('property_id', '=', self.property_id.id),
            ('status', '=', 'accepted'),
            ('id', '!=', self.id),
        ], limit=1)
        if other_accepted_offer:
            raise UserError(_('This property already has an accepted offer.'))

        self.write({'status': 'accepted'})
        self.property_id.write({
            'selling_price': self.price,
            'state': 'sold',
        })
        return True

    def action_refuse(self):
        self.ensure_one()
        if self.status != 'pending':
            raise UserError(_('Only pending offers can be refused.'))
        self.status = 'refused'
        return True

    @api.model
    def _cron_expire_offers(self):
        expired_offers = self.search([
            ('status', '=', 'pending'),
            ('date_deadline', '<', fields.Date.context_today(self)),
        ])
        expired_offers.write({'status': 'expired'})
        return len(expired_offers)
