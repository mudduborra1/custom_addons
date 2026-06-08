from odoo import http
from odoo.http import request
import json

@http.route(
    "/api/v1/attendances/<int:id>/delete",
    type="json",
    auth="user",
    methods=["POST"]
)
def delete_attendance(self, id):

    request.env[
        "hr.attendance"
    ].sudo().browse(id).unlink()

    return {
        "success": True
    }