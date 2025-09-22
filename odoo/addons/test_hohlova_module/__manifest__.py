{
    'name':'Test Hohlova Module',
    'version': '1.0', 
    'depends': ['base', 'product'],
    'author': 'Hohlova', 
    'category': 'Custom',
    'description':'A custom Odoo 18 module',
    'data': [
        'security/ir.model.access.csv',
        'views/invoice_views.xml',
        'views/specification_views.xml',
        'views/menu.xml'
    ],
    'installable': True, 
    'auto_install': False,
}