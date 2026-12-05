from odoo import _, fields, models
from odoo.exceptions import UserError


class EstatePropertyOfferWizard(models.TransientModel):
    _name = 'estate.property.offer.wizard'
    _description = 'Create Property Offer'

    property_id = fields.Many2one(
        'estate.property', string='Property', required=True, readonly=True)
    partner_id = fields.Many2one('res.partner', string='Buyer', required=True)
    currency_id = fields.Many2one(
        'res.currency', related='property_id.currency_id', readonly=True)
    price = fields.Monetary(required=True, currency_field='currency_id')
    validity = fields.Integer(default=7, required=True)

    def action_create_offer(self):
        self.ensure_one()
        if self.validity < 0:
            raise UserError(_('Offer validity cannot be negative.'))
        self.env['estate.property.offer'].create({
            'property_id': self.property_id.id,
            'partner_id': self.partner_id.id,
            'price': self.price,
            'validity': self.validity,
        })
        return {'type': 'ir.actions.act_window_close'}
