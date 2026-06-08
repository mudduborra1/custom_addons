from odoo import models, fields

    

class AttendanceTemplate(models.Model):
    _name = "attendance.template"
    _description = "Attendance Template"
    _rec_name = "name"

    name = fields.Char(
        string="Template Name",
        required=True
    )

    active = fields.Boolean(
        default=True
    )

    company_id = fields.Many2one(
        "res.company",
        string="Company",
        default=lambda self: self.env.company
    )

    # Attendance Sources
    allow_batch = fields.Boolean(
        string="Allow Batch Attendance",
        default=True
    )

    allow_manual = fields.Boolean(
        string="Allow Manual Attendance",
        default=True
    )

    allow_biometric = fields.Boolean(
        string="Allow Biometric Attendance",
        default=True
    )

    # Custom Fields Configuration
    use_shift = fields.Boolean(
        string="Enable Shift",
        default=True
    )

    use_department = fields.Boolean(
        string="Enable Department",
        default=True
    )

    use_location = fields.Boolean(
        string="Enable Work Location"
    )

    use_project = fields.Boolean(
        string="Enable Project"
    )

    use_remarks = fields.Boolean(
        string="Enable Remarks",
        default=True
    )

    use_overtime = fields.Boolean(
        string="Enable Overtime"
    )

    use_late_entry = fields.Boolean(
        string="Enable Late Entry"
    )

    use_early_exit = fields.Boolean(
        string="Enable Early Exit"
    )

    notes = fields.Text(
        string="Notes"
    )