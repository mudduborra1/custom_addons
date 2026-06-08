from odoo import http
from odoo.http import request
import json

class EmployeeJobsAPI(http.Controller):

    @http.route(
        '/api/v1/jobs',
        type='http',
        auth='public',
        methods=['GET', 'OPTIONS'],
        csrf=False,
        cors='*'
    )
    def fetch_jobs(self, **kwargs):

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
            jobs = request.env[
                'hr.job'
            ].sudo().search([])

            jobs_data = []

            for job in jobs:

                jobs_data.append({
                    "id": job['id'],

                    "name": job['name'],

                    "complete_name":
                        job['name']
                        if job.name
                        else "",

                })
                   
            return request.make_json_response({
                "success": True,
                "count": len(jobs_data),
                "data": jobs_data,
            })

        except Exception as e:

            return request.make_json_response({
                "success": False,
                "message": str(e),
            }, status=500)


    