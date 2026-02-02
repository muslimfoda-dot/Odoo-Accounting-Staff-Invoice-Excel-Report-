# -*- coding: utf-8 -*-
{
    'name': 'Add In Accounting',
    'version': '17.0.1.0.0',
    'summary': 'Add custom Excel invoice reports by staff member',
    'description': '''
This module extends Odoo Accounting by adding a custom wizard
to generate Excel reports for customer invoices by staff member.

Features:
- Select date range
- Select staff member
- Export invoices to Excel
- Handle refunds correctly
- Show untaxed amount, collected amount, and totals
    ''',
    'category': 'Accounting',
    'author': 'Youssef Abdelazim',
    'company': 'Youssef Abdelazim',
    'maintainer': 'Youssef Abdelazim',
    'website': 'https://www.youssefabdelazim.com',
    'depends': [
        'base',
        'mail',
        'account',
        'account_accountant',
        'account_reports',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/add_in_accounting_views.xml',
        'views/add_field_in_invoices_accounting_views.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
    'application': False,
    'auto_install': False,
}
