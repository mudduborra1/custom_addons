from odoo import models, fields

class HrEmployeeApi(models.Model):
    _name = "hr.employee.api"
    _description = "Employee API"

    name = fields.Char()
    employee_code = fields.Char()