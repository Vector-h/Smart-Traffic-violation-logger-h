import qrcode
import os
from flask import current_app

def generate_violation_qr(violation_id, url):
    """
    Generates a QR code for a given violation ID linking to the provided URL.
    Returns the filename of the saved QR code.
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    
    filename = f"qr_{violation_id}.png"
    filepath = os.path.join(current_app.config['QR_FOLDER'], filename)
    
    # Ensure folder exists
    os.makedirs(current_app.config['QR_FOLDER'], exist_ok=True)
    
    img.save(filepath)
    return filename
