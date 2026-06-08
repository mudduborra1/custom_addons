from odoo import http
from odoo.http import request

class EmployeeAPI(http.Controller):

    @http.route('/api/employees', type='json', auth='public', methods=['POST'], cors='*')
    def get_employees(self):
        # Search all employees and read specific fields
        employees = request.env['hr.employee'].sudo().search_read(
            [], ['id', 'name', 'work_email', 'work_phone']
        )
        return {
            "status": "success",
            "data": employees
        }