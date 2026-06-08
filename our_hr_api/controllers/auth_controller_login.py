from odoo import http
from odoo.http import request
import json

class AuthController(http.Controller):
    @http.route(
        '/api/v1/auth/login', 
        type='http', 
        auth='none', 
        methods=['POST'], 
        csrf=False, 
        cors='*'
    )
    def api_login(self, **kwargs):
        try:
            db = None
            login = None
            password = None

            # 1. Try parsing as a raw JSON request stream (Axios default JSON payload)
            raw_data = request.httprequest.data.decode('utf-8') if request.httprequest.data else ''
            if raw_data.strip():
                try:
                    body = json.loads(raw_data)
                    params = body.get("params", {})
                    db = params.get("db")
                    login = params.get("login")
                    password = params.get("password")
                except json.JSONDecodeError:
                    pass # Not valid JSON, fallback to form parameters below

            # 2. Fallback: Try reading as a standard URL Form / FormData payload (Option 2 style)
            if not all([db, login, password]):
                db = request.params.get("db") or kwargs.get("db")
                login = request.params.get("login") or kwargs.get("login")
                password = request.params.get("password") or kwargs.get("password")

            # Validate that we successfully extracted parameters from either method
            if not all([db, login, password]):
                return request.make_response(
                    json.dumps({"jsonrpc": "2.0", "error": "Missing parameters inside request wrapper"}),
                    status=400,
                    headers=[('Content-Type', 'application/json')]
                )

            # Authenticate session against Odoo core engine
            credentials = {'login': login, 'password': password, 'type': 'password'}
            uid = request.session.authenticate(db, credentials)
            
            return request.make_response(
                json.dumps({
                    "jsonrpc": "2.0",
                    "result": {
                        "success": True, 
                        "uid": uid,
                        "session_id": request.session.sid
                    }
                }),
                headers=[('Content-Type', 'application/json')]
            )
            
        except Exception as e:
            return request.make_response(
                json.dumps({
                    "jsonrpc": "2.0", 
                    "error": {"code": 401, "message": str(e)}
                }),
                status=401,
                headers=[('Content-Type', 'application/json')]
            )
