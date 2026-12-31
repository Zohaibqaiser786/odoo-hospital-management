{
    'name': 'Hospital Management',
    'version': '20.0.0',
    'summary': 'Hospital and Patient Management System',
    'description': 'Custom Hospital Management Application for Odoo 20',
    'category': 'Healthcare',
    'author': 'Zohaib',
    'depends': ['base'],
    'data': [
        'security/ir.access.csv',
        'views/patient_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
