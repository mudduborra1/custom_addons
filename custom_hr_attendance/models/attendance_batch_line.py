from odoo import models, fields


class AttendanceBatchLine(models.Model):
    _name = "attendance.batch.line"
    _description = "Attendance Batch Line"

    batch_id = fields.Many2one(
        "attendance.batch",
        required=True,
        ondelete="cascade"
    )

    attendance_id = fields.Many2one(
        "hr.attendance",
        string="Attendance",
        ondelete="set null"
    )

    attendance_date = fields.Date(
        string="Attendance Date",
        required=True,
        default=fields.Date.today
    )

    employee_id = fields.Many2one(
        "hr.employee",
        required=True
    )

    status = fields.Selection(
        [
            ("present", "Present"),
            ("absent", "Absent"),
            ("leave", "Leave"),
            ("holiday", "Holiday"),
        ],
        default="present",
        required=True
    )

    remarks = fields.Text()