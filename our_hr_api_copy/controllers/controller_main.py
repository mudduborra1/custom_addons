import json
from odoo import http
from odoo.http import request

class AuthAPI(http.Controller):

    @http.route('/app/login', type='http', auth='public', csrf=False, methods=['GET', 'POST'])
    def login(self, **kwargs):
        return "success"