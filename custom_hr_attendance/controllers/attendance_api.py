from odoo import http, fields
from odoo.http import request

class AttendanceAPI(http.Controller):

    @http.route("/api/v1/attendances", type="http", auth="user", methods=["GET"], csrf=False)
    def get_attendances(self, **kw):
        domain = []
        if kw.get("employee_id"):
            domain.append(("employee_id", "=", int(kw["employee_id"])))
        if kw.get("status"):
            domain.append(("attendance_status", "=", kw["status"]))

        limit = int(kw.get("limit", 100))
        offset = int(kw.get("offset", 0))

        records = request.env["hr.attendance"].sudo().search(domain, limit=limit, offset=offset)

        result = [{
            "id": rec.id,
            "employee_id": rec.employee_id.id,
            "employee_name": rec.employee_id.name,
            "check_in": fields.Datetime.to_string(rec.check_in),
            "check_out": fields.Datetime.to_string(rec.check_out),
            "source": rec.source,
            "status": rec.attendance_status,
            "remarks": rec.remarks,
            # Exclude qr_image or serve via /web/image
        } for rec in records]

        return request.make_json_response({
            "success": True,
            "count": len(result),
            "data": result
        })
    
from odoo import http
from odoo.http import request

import base64
from odoo import http
from odoo.http import request

import base64
from odoo import http
from odoo.http import request

from odoo import models, fields, api
import uuid
import base64
import io
import qrcode
import logging
from io import BytesIO
_logger = logging.getLogger(__name__)

class EmployeeAPI(http.Controller):

    @http.route(
        "/api/v1/employees/<int:employee_id>/qr_image",
        type="http",
        auth="user",
        methods=["GET"],
        csrf=False
    )
    def get_employee_qr_image(self, employee_id, **kw):
        emp = request.env["hr.employee"].sudo().browse(6)

        emp.generate_qr()

        print(emp.qr_token)
        print(type(emp.qr_image))

        # print(employee.qr_image)

        # if not employee.exists() or not employee.qr_image:
        #     return request.not_found()

        # try:
        #     image = employee.qr_image
        # except Exception:
        #     return request.not_found()        
        

        return request.make_response(
            base64.b64decode(emp.qr_image),
            headers=[
                ("Content-Type", "image/png"),
            ]
        )
    

    def generate_qr(self):

        for rec in self:

            if not rec.qr_token:
                rec.qr_token = str(uuid.uuid4())

            qr = qrcode.QRCode(
                version=1,
                box_size=10,
                border=4,
            )

            qr.add_data(rec.qr_token)
            qr.make(fit=True)

            img = qr.make_image(
                fill_color="black",
                back_color="white"
            )

            buffer = BytesIO()
            img.save(buffer, format="PNG")

            image_data = base64.b64encode(
                buffer.getvalue()
            )

            rec.qr_image = image_data

            _logger.info(
                "QR Generated for %s, image length=%s",
                rec.name,
                len(image_data)
            )

            return request.make_response(
                image_data,
                headers=[
                    ("Content-Type", "image/png"),  # adjust if jpeg
                    ("Content-Length", str(len(image_data)))
                ]
            )








# from odoo import http
# from odoo.http import request
# import json

# @http.route(
#     "/api/v1/attendances",
#     type="http",
#     auth="user",
#     methods=["GET"],
#     csrf=False
# )
# def get_attendances(self, **kw):

#     records = request.env[
#         "hr.attendance"
#     ].sudo().search([], limit=100)

#     result = []

#     for rec in records:
#         result.append({
#             "id": rec.id,
#             "employee_id": rec.employee_id.id,
#             "employee_name": rec.employee_id.name,
#             "check_in": str(rec.check_in),
#             "check_out": str(rec.check_out),
#             "source": rec.source,
#             "status": rec.attendance_status,
#             "remarks": rec.remarks,
#             "qr_image": rec.qr_image,
#         })

#     return request.make_json_response({
#         "success": True,
#         "data": result
#     })