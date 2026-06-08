from odoo import http
from odoo.http import request
import json

class EmployeeController(http.Controller):

    @http.route('/api/v1/employees/update', type='http', auth='public', methods=['POST'], csrf=False, cors='*')
    def update_employee(self, **kwargs):
        try:
            # Parse raw JSON body
            data = json.loads(request.httprequest.data.decode('utf-8'))

            # Unwrap JSON-RPC envelope
            params = data.get("params", {})
            emp_id = int(params.get("id"))
            employee = request.env['hr.employee'].sudo().browse(emp_id)

            if not employee.exists():
                return request.make_json_response({"success": False, "error": "Employee not found"}, status=404)

            vals = {
                "name": params.get("name"),
                "work_email": params.get("work_email"),
                "job_title": params.get("job_title"),
                "work_phone": params.get("work_phone"),
            }

            # Relational fields
            if params.get("department_id"):
                vals["department_id"] = int(params.get("department_id"))
            if params.get("job_id"):
                vals["job_id"] = int(params.get("job_id"))
            if params.get("parent_id"):
                vals["parent_id"] = int(params.get("parent_id"))
            if params.get("company_id"):
                vals["company_id"] = int(params.get("company_id"))

            # Image handling
            if params.get("image_1920"):
                vals["image_1920"] = params.get("image_1920")

            employee.write(vals)

        
            return request.make_json_response({"success": True, "id": employee.id})
        except Exception as e:
            return request.make_json_response({"success": False, "error": str(e)}, status=500)
