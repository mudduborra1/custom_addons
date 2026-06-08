{
    "name": "HR Employee API",
    "version": "1.0",
    'depends': ['base', 'web', 'hr'], # 'web' is mandatory for http routing
    "data": [
        "security/ir.model.access.csv",
        "views/employee_view.xml"
    ],
    "installable": True,
    "application": False,
    "license": "LGPL-3"
}