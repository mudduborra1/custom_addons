import base64
import logging
from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)

class EmployeeController(http.Controller):

    # =========================
    # LIST EMPLOYEES
    # =========================
    @http.route(
        '/api/v1/employees',
        type='http',
        auth='public',
        methods=['GET', 'OPTIONS'],
        csrf=False,
        cors='*'
    )
    def fetch_employees(self, **kwargs):
        if request.httprequest.method == 'OPTIONS':
            return request.make_response(
                '',
                headers=[
                    ('Access-Control-Allow-Origin', '*'),
                    ('Access-Control-Allow-Methods', 'GET, OPTIONS'),
                    ('Access-Control-Allow-Headers', 'Content-Type'),
                ]
            )

        employees = request.env['hr.employee'].sudo().search([])
        employees_data = []

        for emp in employees:
            employees_data.append({
                "id": emp.id,
                "name": emp.name,
                "work_email": emp.work_email or "",
                "job_title": emp.job_title or "",
                "department_id": [emp.department_id.id, emp.department_id.complete_name] if emp.department_id else "",
                "job_id": [emp.job_id.id, emp.job_id.name] if emp.job_id else "",
                "parent_id": [emp.parent_id.id, emp.parent_id.name] if emp.parent_id else "",
                "company_id": [emp.company_id.id, emp.company_id.name] if emp.company_id else "",
                "work_phone": emp.work_phone or "",
                "image": f"/web/image/hr.employee/{emp.id}/avatar_128",
            })

        return request.make_json_response({"success": True, "data": employees_data})

    
