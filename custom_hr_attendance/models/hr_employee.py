from odoo import models, fields, api
import uuid
import base64
import io
import qrcode
import logging
from io import BytesIO
_logger = logging.getLogger(__name__)

class HrEmployee(models.Model):
    _inherit = "hr.employee"

    qr_token = fields.Char("QR Token")
    qr_image = fields.Binary("QR Code")

    def generate_qr(self):
        for rec in self:

            if not rec.qr_token:
                rec.qr_token = str(uuid.uuid4())

            qr = qrcode.QRCode(
                version=1,
                box_size=10,
                border=4,
            )

            qr.add_data(rec.qr_token)
            qr.make(fit=True)

            img = qr.make_image(fill_color="black", back_color="white")

            buffer = BytesIO()
            img.save(buffer, format="PNG")

            rec.qr_image = base64.b64encode(
                buffer.getvalue()
            )