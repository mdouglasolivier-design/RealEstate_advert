{
    'name': 'The Real Estate Advertisement',
    'version': '17.0.1.0.0',
    'category': 'Real Estate',
    'summary': 'Create and manage real estate property advertisements',
    'author': 'Douglas',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/estate_property_type_views.xml',
        'views/estate_property_tag_views.xml',
        'views/estate_property_offer_views.xml',
        'views/estate_property_views.xml',
        'views/estate_menus.xml',
    ],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
