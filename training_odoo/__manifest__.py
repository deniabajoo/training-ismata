# -*- coding: utf-8 -*-
{
    'name': "training_odoo",
 
    'summary': "Untuk Kegiatan Pelatihan Technical Training Odoo 18",
 
    'description': """
Untuk Kegiatan Pelatihan Technical Training Odoo 18
    """,
 
    'author': "Deni Nasrullah",
    'website': "https://www.deninasrullah.com",
 
    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',
 
    # any module necessary for this one to work correctly
    'depends': ['base', 'product', 'mail', 'report_xlsx'],
 
    # always loaded
    'data': [
        'reports/report_training_session.xml', 
        'reports/report_action.xml',
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
        'views/partner_view.xml',
        'wizard/training_wizard_views.xml',
        'views/menuitem_views.xml',
        'views/sequence_data.xml',
        'views/scheduler_data.xml',

    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'installable': True,
    'application': True,
}