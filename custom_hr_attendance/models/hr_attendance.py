# models/hr_attendance.py

from odoo import models, fields, api
import base64
import io
import qrcode
import uuid

class HrAttendance(models.Model):
    _inherit = "hr.attendance"

#     template_id = fields.Many2one(
#     "attendance.template",
#     string="Attendance Template"
# )

    source = fields.Selection([
        ("batch", "Batch"),
        ("biometric", "Biometric"),
        ("manual", "Manual"),
    ], default="manual")

    attendance_status = fields.Selection([
        ("present", "Present"),
        ("absent", "Absent"),
        ("leave", "Leave"),
        ("holiday", "Holiday"),
    ])

    attendance_date = fields.Date()

    remarks = fields.Text()

    shift_id = fields.Many2one(
        "resource.calendar",
        string="Shift"
    )

  