from odoo import http
from odoo.http import request


class DepartmentAPI(http.Controller):

    @http.route(
        '/api/v1/departments',
        type='http',
        auth='public',
        methods=['GET', 'OPTIONS'],
        csrf=False,
        cors='*'
    )
    def fetch_departments(self, **kwargs):

        # Handle CORS preflight
        if request.httprequest.method == 'OPTIONS':
            return request.make_response(
                '',
                headers=[
                    ('Access-Control-Allow-Origin', '*'),
                    ('Access-Control-Allow-Methods', 'GET, OPTIONS'),
                    ('Access-Control-Allow-Headers', 'Content-Type'),
                ]
            )

        try:

            departments = request.env[
                'hr.department'
            ].sudo().search([])

            departments_data = []

            for dept in departments:

                departments_data.append({
                    "id": dept.id,
                    "name": dept.name,

                    "manager":
                        dept.manager_id.name
                        if dept.manager_id
                        else "",

                    "parent_department":
                        dept.parent_id.name
                        if dept.parent_id
                        else "",

                    "complete_name":
                        dept.complete_name
                        if dept.complete_name
                        else "",

                    "company":
                        dept.company_id.name
                        if dept.company_id
                        else "",

                    "employees_count":
                        dept.total_employee,

                    "color":
                        dept.color,

                    "image": f"/web/image/hr.employee/{dept.manager_id.id}/avatar_128"
                })

               

            return request.make_json_response({
                "success": True,
                "count": len(departments_data),
                "data": departments_data,
            })

        except Exception as e:

            return request.make_json_response({
                "success": False,
                "message": str(e),
            }, status=500)