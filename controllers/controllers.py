# -*- coding: utf-8 -*-
# from odoo import http


# class CrmInheritance(http.Controller):
#     @http.route('/crm_inheritance/crm_inheritance', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/crm_inheritance/crm_inheritance/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('crm_inheritance.listing', {
#             'root': '/crm_inheritance/crm_inheritance',
#             'objects': http.request.env['crm_inheritance.crm_inheritance'].search([]),
#         })

#     @http.route('/crm_inheritance/crm_inheritance/objects/<model("crm_inheritance.crm_inheritance"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('crm_inheritance.object', {
#             'object': obj
#         })
