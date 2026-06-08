from odoo import http
from odoo.http import request


class EmployeeManagersAPI(http.Controller):

    @http.route(
        '/api/v1/managers',
        type='http',
        auth='public',
        methods=['GET', 'OPTIONS'],
        csrf=False,
        cors='*'
    )
    def fetch_managers(self, **kwargs):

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
            departments = request.env['hr.department'].sudo().search([])

            managers_data = []
            manager_ids = set()

            for dept in departments:

                # Skip departments without a manager
                if not dept.manager_id:
                    continue

                # Avoid duplicates
                if dept.manager_id.id in manager_ids:
                    continue

                manager_ids.add(dept.manager_id.id)

                managers_data.append({
                    "id": dept.manager_id.id,
                    "name": dept.manager_id.name or "",
                    "image": f"/web/image/hr.employee/{dept.manager_id.id}/avatar_128",
                })

            print(managers_data)

            return request.make_json_response({
                "success": True,
                "count": len(managers_data),
                "data": managers_data,
            })

        except Exception as e:
            return request.make_json_response({
                "success": False,
                "message": str(e),
            }, status=500)