import json

from odoo import http
from odoo.http import request   

class ReactAuthController(http.Controller):
    @http.route(
        '/api/v1/auth/logout',
        type='http',
        auth='public', # Switches context back to a database-bound state
        csrf=False,
        cors='*',
        methods=['POST']
    )
    def api_logout(self):
        try:
            print("===== LOGOUT REQUEST =====")
            print("Session ID before logout:", request.session.sid)

            # Destroys the active session on the Odoo server
            request.session.logout()

            print("Logout successful")
            return request.make_json_response({
                "success": True,
                "message": "Logged out successfully"
            })

        except Exception as e:
            print("LOGOUT ERROR:", str(e))
            return request.make_json_response({
                "success": False,
                "error": str(e)
            })
