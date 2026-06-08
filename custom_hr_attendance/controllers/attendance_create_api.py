# controllers/attendance_api.py

from odoo import http
from odoo.http import request
import json

@http.route(
    "/api/v1/attendances/create",
    type="json",
    auth="user",
    methods=["POST"]
)
def create_attendance(self, **post):

    attendance = request.env[
        "hr.attendance"
    ].sudo().create({

        "employee_id": post.get(
            "employee_id"
        ),

        "check_in": post.get(
            "check_in"
        ),

        "check_out": post.get(
            "check_out"
        ),

        "source": post.get(
            "source",
            "manual"
        ),

        "attendance_status": post.get(
            "attendance_status"
        ),

        "remarks": post.get(
            "remarks"
        ),
    })

    return {
        "success": True,
        "id": attendance.id
    }