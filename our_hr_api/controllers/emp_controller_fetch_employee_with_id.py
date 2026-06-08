import base64
import logging
from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)

    # =========================
    # SINGLE EMPLOYEE
    # =========================

class EmployeeControllerById(http.Controller):
    @http.route(
        '/api/v1/employees/<int:emp_id>',
        type='http',
        auth='user',
        csrf=False,
        cors='*',
        methods=['GET', 'OPTIONS']
    )
    def api_get_employee_with_id(self, emp_id, **kwargs):
        if request.httprequest.method == 'OPTIONS':
            return request.make_response(
                '',
                headers=[
                    ('Access-Control-Allow-Origin', '*'),
                    ('Access-Control-Allow-Methods', 'GET, OPTIONS'),
                    ('Access-Control-Allow-Headers', 'Content-Type, Authorization'),
                ]
            )

        try:
            employee = request.env['hr.employee'].sudo().browse(emp_id)
            if not employee.exists():
                return request.make_json_response({"success": False, "error": "Employee not found"}, status=404)

            emp_data = {
                "id": employee.id,
                "name": employee.name,
                "work_email": employee.work_email or "",
                "job_title": employee.job_title or "",
                "department_id": [employee.department_id.id, employee.department_id.complete_name] if employee.department_id else "",
                "job_id": [employee.job_id.id, employee.job_id.name] if employee.job_id else "",
                "parent_id": [employee.parent_id.id, employee.parent_id.name] if employee.parent_id else "",
                "company_id": [employee.company_id.id, employee.company_id.name] if employee.company_id else "",
                "work_phone": employee.work_phone or "",
                "image_1920": f"/web/image/hr.employee/{employee.id}/avatar_128",
            }

            return request.make_json_response({"success": True, "data": emp_data})

        except Exception as e:
            _logger.exception("Error fetching employee")
            return request.make_json_response({"success": False, "error": str(e)}, status=500)
