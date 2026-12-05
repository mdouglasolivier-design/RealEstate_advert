from odoo import http
from odoo.http import request
from werkzeug.exceptions import NotFound


class EstateWebsiteController(http.Controller):

    @http.route(
        '/real-estate/properties',
        type='http',
        auth='public',
        website=True,
        sitemap=True,
    )
    def property_list(self, search=None, **kwargs):
        domain = [
            ('active', '=', True),
            ('website_published', '=', True),
            ('state', 'in', ('new', 'offer')),
        ]
        if search:
            domain.append(('name', 'ilike', search.strip()))
        properties = request.env['estate.property'].sudo().search(
            domain, order='create_date desc', limit=80)
        return request.render(
            'real_estate_ad.website_property_list',
            {'properties': properties, 'search': search or ''},
        )

    @http.route(
        '/real-estate/properties/<int:property_id>',
        type='http',
        auth='public',
        website=True,
        sitemap=False,
    )
    def property_detail(self, property_id, **kwargs):
        property_record = request.env['estate.property'].sudo().search([
            ('id', '=', property_id),
            ('active', '=', True),
            ('website_published', '=', True),
            ('state', 'in', ('new', 'offer')),
        ], limit=1)
        if not property_record:
            raise NotFound()
        return request.render(
            'real_estate_ad.website_property_detail',
            {'property': property_record},
        )
