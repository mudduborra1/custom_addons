from odoo import http
from odoo.http import request

class CompanyController(http.Controller):

    @http.route('/api/v1/companies', type='http', auth='user', methods=['GET'], csrf=False, cors='*')
    def get_companies(self, **kwargs):
        try:
            companies = request.env['res.company'].sudo().search([])
            data = [
                {
                    "id": company.id,
                    "name": company.name,
                }
                for company in companies
            ]
            return request.make_json_response({"success": True, "companies": data})
        except Exception as e:
            return request.make_json_response({"success": False, "error": str(e)}, status=500)
