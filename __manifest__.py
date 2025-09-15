{
    'name': 'Real Estate Management',
    'version': '1.0.0',
    'category': 'Real Estate',
    'summary': 'Comprehensive Real Estate Property Management System',
    'description': """
        Real Estate Management Module
    """,
    'author': 'Ammar Maher Matalka',
    'website': '',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/real_estate_views.xml',
        'views/property_type_views.xml',
        'data/real_estate_data.xml',
    ],
    'demo': [
        'demo/real_estate_demo.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}