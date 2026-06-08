from odoo import models, fields, api


class AttendanceBatch(models.Model):
    _name = "attendance.batch"
    _description = "Attendance Batch"
    _rec_name = "name"

    name = fields.Char(
        string="Batch Reference",
        required=True,
        default="New"
    )

    attendance_date = fields.Date(
        string="Attendance Date",
        required=True,
        default=fields.Date.today
    )

    company_id = fields.Many2one(
        "res.company",
        string="Company",
        default=lambda self: self.env.company
    )

    department_id = fields.Many2one(
        "hr.department",
        string="Department"
    )

    attendance_id = fields.Many2one(
        "hr.attendance",
        string="Attendance"
    )

    attendance_source = fields.Selection([
        ("batch", "Batch"),
        ("manual", "Manual"),
        ("biometric", "Biometric"),
    ],
    default="batch",
    readonly=True
    )

    # source = fields.Selection(
    #     [
    #         ("batch", "Batch"),
    #     ],
    #     default="batch",
    #     readonly=True
    # )

    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("confirmed", "Confirmed"),
            ("done", "Done"),
        ],
        default="draft"
    )

    line_ids = fields.One2many(
        "attendance.batch.line",
        "batch_id",
        string="Attendance Lines"
    )

    total_employees = fields.Integer(
        compute="_compute_counts",
        store=True
    )

    total_present = fields.Integer(
        compute="_compute_counts",
        store=True
    )

    total_absent = fields.Integer(
        compute="_compute_counts",
        store=True
    )

    @api.depends("line_ids.status")
    def _compute_counts(self):
        for rec in self:
            rec.total_employees = len(rec.line_ids)

            rec.total_present = len(
                rec.line_ids.filtered(
                    lambda l: l.status == "present"
                )
            )

            rec.total_absent = len(
                rec.line_ids.filtered(
                    lambda l: l.status == "absent"
                )
            )

    @api.model_create_multi
    def create(self, vals_list):

        records = super().create(vals_list)

        return records

    # @api.model
    # def create(self, vals):
    #     if vals.get("name", "New") == "New":
    #         vals["name"] = self.env[
    #             "ir.sequence"
    #         ].next_by_code(
    #             "attendance.batch"
    #         ) or "New"

    #     return super().create(vals)

    def action_confirm(self):
        self.write({
            "state": "confirmed"
        })

    def action_done(self):
        self.write({
            "state": "done"
        })

    def action_reset_draft(self):
        self.write({
            "state": "draft"
        })