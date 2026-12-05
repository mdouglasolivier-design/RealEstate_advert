from datetime import timedelta

from odoo import fields
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestEstateProperty(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.buyer = cls.env['res.partner'].create({
            'name': 'Test Buyer',
            'email': 'buyer@example.com',
        })
        cls.property_record = cls.env['estate.property'].create({
            'name': 'Test Property',
            'expected_price': 200000,
        })

    def _create_offer(self, **values):
        offer_values = {
            'property_id': self.property_record.id,
            'partner_id': self.buyer.id,
            'price': 190000,
        }
        offer_values.update(values)
        return self.env['estate.property.offer'].create(offer_values)

    def test_property_reference_uses_sequence(self):
        self.assertTrue(self.property_record.reference.startswith('EST/'))
        self.assertNotEqual(self.property_record.reference, 'New')

    def test_offer_creation_updates_property_state(self):
        offer = self._create_offer()
        self.assertEqual(offer.status, 'pending')
        self.assertEqual(self.property_record.state, 'offer')
        self.assertTrue(offer.date_deadline)

    def test_accept_offer_sells_property_at_offer_price(self):
        offer = self._create_offer()
        offer.action_accept()
        self.assertEqual(offer.status, 'accepted')
        self.assertEqual(self.property_record.state, 'sold')
        self.assertEqual(self.property_record.selling_price, offer.price)

    def test_expiry_cron_marks_past_due_pending_offers_expired(self):
        offer = self._create_offer()
        today = fields.Date.context_today(self.env['estate.property'])
        yesterday = today - timedelta(days=1)
        offer.flush_recordset(['date_deadline'])
        self.env.cr.execute(
            'UPDATE estate_property_offer SET date_deadline = %s WHERE id = %s',
            (fields.Date.to_string(yesterday), offer.id),
        )
        offer.invalidate_recordset(['date_deadline'])

        expired_count = self.env['estate.property.offer']._cron_expire_offers()

        self.assertEqual(expired_count, 1)
        self.assertEqual(offer.status, 'expired')

    def test_offer_wizard_creates_offer(self):
        wizard = self.env['estate.property.offer.wizard'].create({
            'property_id': self.property_record.id,
            'partner_id': self.buyer.id,
            'price': 195000,
            'validity': 10,
        })

        action = wizard.action_create_offer()

        offer = self.env['estate.property.offer'].search([
            ('property_id', '=', self.property_record.id),
            ('partner_id', '=', self.buyer.id),
        ], limit=1)
        self.assertEqual(action['type'], 'ir.actions.act_window_close')
        self.assertEqual(offer.price, 195000)
        self.assertEqual(offer.validity, 10)
