from odoo import http
from odoo.http import request
import json


@http.route(
    "/api/v1/attendances/<int:id>/update",
    type="json",
    auth="user",
    methods=["POST"]
)
def update_attendance(self, id, **post):

    attendance = request.env[
        "hr.attendance"
    ].sudo().browse(id)

    attendance.write({
        "remarks": post.get(
            "remarks"
        ),

        "attendance_status": post.get(
            "attendance_status"
        ),
    })

    return {
        "success": True
    }