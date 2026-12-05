{
    'name': 'The Real Estate Advertisement',
    'version': '17.0.2.0.0',
    'category': 'Real Estate',
    'summary': 'Create and manage real estate property advertisements',
    'author': 'Douglas',
    'depends': ['base', 'mail', 'website'],
    'data': [
        'data/estate_sequence.xml',
        'data/estate_mail_templates.xml',
        'data/estate_cron.xml',
        'security/ir.model.access.csv',
        'views/estate_property_type_views.xml',
        'views/estate_property_tag_views.xml',
        'views/estate_property_offer_views.xml',
        'views/estate_property_views.xml',
        'views/estate_offer_wizard_views.xml',
        'views/estate_website_templates.xml',
        'views/estate_menus.xml',
        'report/estate_property_report.xml',
        'report/estate_property_templates.xml',
    ],
    'demo': [
        'demo/estate_demo.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'real_estate_ad/static/src/css/estate_website.css',
        ],
    },
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
