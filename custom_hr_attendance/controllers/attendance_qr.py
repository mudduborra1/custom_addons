from odoo import http, fields
from odoo.http import request
import logging

_logger = logging.getLogger(__name__)


class AttendanceQRController(http.Controller):

    @http.route(
    '/api/v1/attendance/scan',
    type='json',
    auth='user',
    methods=['POST'],
    csrf=False
        )
   
    def scan_qr(self, qr_code):
        employee = request.env["hr.employee"].sudo().search([
            ("qr_code", "=", qr_code)
        ], limit=1)

        if not employee:
            return {
                "success": False,
                "message": "Employee not found"
            }

        last_attendance = request.env["hr.attendance"].sudo().search([
            ("employee_id", "=", employee.id)
        ], order="check_in desc", limit=1)

        if last_attendance and not last_attendance.check_out:
            last_attendance.check_out = fields.Datetime.now()

            return {
                "success": True,
                "type": "check_out",
                "employee": employee.name,
            }

        attendance = request.env["hr.attendance"].sudo().create({
            "employee_id": employee.id,
            "check_in": fields.Datetime.now(),
        })

        return {
            "success": True,
            "type": "check_in",
            "employee": employee.name,
        }