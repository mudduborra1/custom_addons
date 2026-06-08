from odoo import http
from odoo.http import request
import json

from odoo.http import Response


class AttendanceController(http.Controller):

    @http.route(
        '/api/v1/attendance/save',
        type='http',
        auth='user',
        methods=['POST', 'OPTIONS'],
        csrf=False,
        cors='*'
    )
    def save_attendance(self, **post):

        if request.httprequest.method == 'OPTIONS':
            return request.make_response(
                '',
                headers={
                    'Access-Control-Allow-Origin': 'http://localhost:5173',
                    'Access-Control-Allow-Credentials': 'true',
                    'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE, OPTIONS',
                    'Access-Control-Allow-Headers': 'Origin, Content-Type, Accept, Authorization',
                },
                status=200
            )

        try:

            call_data = json.loads(
                request.httprequest.data.decode('utf-8')
            )

            data = call_data['params']



            attendance_date = data.get('date')
            attendance_source = data.get('attendance_source')
            employees = data.get('employees', [])

            # print("Attendance Data:", attendance_date)
            # print("Attendance Source:", attendance_source)
            # test first
            # print("Attendance Data:", employees)

            # return request.make_json_response({
            #     "success": True,
            #     "message": "Received"
            # })

            # # data = request.jsonrequest

            # # attendance_date = data.get("date")
            # # attendance_source = data.get(
            # #     "attendance_source"
            # # )

            # # employees = data.get(
            # #     "employees",
            # #     []
            # # )

            batch = request.env[
                "attendance.batch"
            ].sudo().create({

                "name": f"Batch Attendance {attendance_date}",

                "attendance_date":
                attendance_date,

                "attendance_source":
                attendance_source,
            })

            for employee in employees:

                request.env[
                    "attendance.batch.line"
                ].sudo().create({

                    "batch_id":
                    batch.id,

                    "employee_id":
                    employee["id"],

                    "status":
                    employee["status"],
                })

            return request.make_json_response({
                        "success": True,
                        "batch_id": batch.id,
                        "message": "Attendance Saved"
                    })

        except Exception as e:

            return request.make_json_response({
                'success': False,
                'error': str(e)
            }, status=500)

########################################################################

from odoo import http
from odoo.http import request



class AttendanceControllerFetchBatch(http.Controller):

    @http.route(
        "/api/v1/attendance/batch",
        type='http',
        auth='public',
        methods=['GET', 'OPTIONS'],
        csrf=False,
        cors='*'
    )
    def get_batches(self, **kwargs):

        # =========================
        # HANDLE OPTIONS REQUEST
        # =========================
        if request.httprequest.method == 'OPTIONS':

            return request.make_response(
                '',
                headers=[
                    ('Access-Control-Allow-Origin', '*'),
                    ('Access-Control-Allow-Methods', 'GET, OPTIONS'),
                    ('Access-Control-Allow-Headers', 'Content-Type'),
                ]
            )

        # =========================
        # FETCH BATCHES
        # =========================

        try:
        
            batches = request.env[
                "attendance.batch"
            ].sudo().search(
                [],
                order="attendance_date desc"
            )

            data = []

            for batch in batches:

                data.append({
                    "id": batch.id,
                    "name": batch.name,
                    "attendance_date": str(
                        batch.attendance_date
                    ),
                    "attendance_source":
                        batch.attendance_source,
                    "state": batch.state,
                    "total_employees":
                        len(batch.line_ids),
                })

            return request.make_json_response({
                "success": True,
                "data": data                
                })           
    
        except Exception as e:

            return request.make_json_response({
                'success': False,
                'error': str(e)
            }, status=500)
        
import logging
_logger = logging.getLogger(__name__)

class AttendanceControllerFetchList(http.Controller):

    @http.route(
        '/api/v1/attendance/batchlist',
        type='http',
        auth='public',
        methods=['GET', 'OPTIONS'],
        csrf=False,
        cors='*'
    )
    def get_batchlist_with_batchlist(self, **kwargs):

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

            batches = request.env[
                'attendance.batch'
            ].sudo().search(
                [],
                order='attendance_date desc'
            )

            attendances_web = request.env[
                'hr.attendance'
            ].sudo().search(
                [],
                order='check_in desc'
            )


            data_list = []

            # batch_data = {
            #     "id": "",
            #     "name": "",
            #     "attendance_date": "",
            #     "attendance_source": "",
            #     "lines": []
            # }

            # data_web = []

            for att in attendances_web:

                data_list.append({

                    "id": att.id,

                    "employee_id":
                        att.employee_id.id if att.employee_id else False,

                    "employee_name":
                        att.employee_id.name if att.employee_id else "",

                    "attendance_date": str(att.check_in).split(" ")[0] or "",

                    "department_name":
                        att.employee_id.department_id.complete_name
                        if att.employee_id and att.employee_id.department_id
                        else "",

                    "manager":
                        att.employee_id.parent_id.name
                        if att.employee_id and att.employee_id.parent_id
                        else "",

                     "method":
                            att.source
                            if att.source
                            else "",

                    "status":
                         str("present") if att.check_in else "",

                    "check_in":
                        str(att.check_in) if att.check_in else "",

                    "check_out":
                        str(att.check_out) if att.check_out else "",
                })

        
           
            for batch in batches:

                batch_data = {
                    "id": batch.id,
                    "name": batch.name or "",
                    "attendance_date": str(batch.attendance_date or ""),
                    "attendance_source": batch.attendance_source or "",
                    "lines": []
                }

                for line in batch.line_ids:

                    batch_data["lines"].append({

                        "id": line.id,

                        "employee_id":
                            line.employee_id.id if line.employee_id else False,

                        "qr_image": line.employee_id.qr_image,

                        "employee_name":
                            line.employee_id.name if line.employee_id else "",

                        "attendance_date":
                            str(line.attendance_date or ""),

                        "department_name":
                            line.employee_id.department_id.complete_name
                            if line.employee_id and line.employee_id.department_id
                            else "",

                        "manager":
                            line.employee_id.parent_id.name
                            if line.employee_id and line.employee_id.parent_id
                            else "",

                        "method":
                            line.batch_id.attendance_source
                            if line.batch_id
                            else "",

                        "status":
                            line.status or "",

                        "check_in": "",
                           
                        "check_out": "",
                          
                    })

                data_list.extend(batch_data['lines'])

            return request.make_json_response({
                "success": True,
                "data": data_list,
                "batch_count": len(data_list)
            })

        except Exception as e:

            return request.make_json_response({
                "success": False,
                "error": str(e)
            }, status=500)


