import base64
import json
import logging
from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)

class EmployeeController(http.Controller):

    @http.route('/api/v1/employees/create', type='http', auth='public',
                methods=['POST', 'OPTIONS'], csrf=False, cors='*')
    def api_create_employee(self, **kwargs):
        # Handle CORS preflight
        if request.httprequest.method == 'OPTIONS':
            return request.make_response(
                '',
                headers=[
                    ('Access-Control-Allow-Origin', '*'),
                    ('Access-Control-Allow-Methods', 'POST, OPTIONS'),
                    ('Access-Control-Allow-Headers', 'Content-Type, Authorization'),
                ]
            )

        try:
            # Parse raw JSON body
            data = json.loads(request.httprequest.data.decode('utf-8'))
            params = data.get("params", {})

            image_base64 = None
            image = params.get("image_1920")
            if image:
                # If frontend sends base64 string directly, just assign
                if isinstance(image, str):
                    image_base64 = image
                else:
                    image_base64 = base64.b64encode(image.read()).decode('utf-8')

            employee = request.env['hr.employee'].sudo().create({
                'name': params.get('name'),
                'job_title': params.get('job_title'),
                'work_email': params.get('work_email'),
                'mobile_phone': params.get('mobile_phone'),
                'department_id': int(params['department_id']) if params.get('department_id') else False,
                'job_id': int(params['job_id']) if params.get('job_id') else False,
                'parent_id': int(params['parent_id']) if params.get('parent_id') else False,
                'company_id': int(params['company_id']) if params.get('company_id') else False,
                'image_1920': image_base64,
            })

            return request.make_json_response({'success': True, 'id': employee.id})

        except Exception as e:
            _logger.exception("Error creating employee")
            return request.make_json_response({'success': False, 'error': str(e)}, status=500)
