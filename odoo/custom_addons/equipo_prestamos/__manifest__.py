{
    'name': "Equipo y Préstamos",

    'summary': "Gestión de equipos y muebles",

    'description': """
Gestión de equipos prestables y del inventario de muebles.
    """,

    'author': "Programación II",

    'category': 'Inventory',
    'version': '19.0.1.0.0',
    'license': 'LGPL-3',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
        'views/equipo_views.xml',
        'views/marca_views.xml',
        'views/mueble_views.xml',
        'views/etiqueta_views.xml',
        'views/prestamo_views.xml',
        'views/resguardo_views.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'application': True,
    'installable': True,
}


