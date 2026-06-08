import json
from odoo import http
from odoo.http import Response, request

class ReactSessionController(http.Controller):

    @http.route('/api/v1/auth/logout', type='http', auth='none', cors='*', methods=['POST'])
    def api_logout(self, **kw):
        # Destroy the current Odoo session
        request.session.logout()
        
        return Response(
            json.dumps({'success': True, 'message': 'Logged out successfully'}), 
            status=200, 
            headers={'Content-Type': 'application/json'}
        )
