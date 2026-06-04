# -*- coding: utf-8 -*-
{
"name": "crm inheritance",

"summary": "Manage client relations ",

"author": "Mr. Zakaria OUDRHIRI",

"license": "AGPL-3",

"website": "https://github.com/PacktPublishing"
"/Odoo-15-Development-Essentials",

"version": "17.0.1.0.0",

"depends": ['base','crm'],

"application": True,
"sequence" : "-100",

"category": "Services/crm",

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'data/data.xml',
        'views/mission_lead_view.xml',
        'reports/fiche_client.xml',



    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
