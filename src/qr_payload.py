"""Build the URL each QR sticker encodes. TODO: generate images (qrcode lib) and host audio."""
BASE = "https://example.org/rawi"  # TODO: real domain


def product_qr(producer):
    return f"{BASE}/p/{producer['id']}?lang=ar"


def stop_qr(stop_id):
    return f"{BASE}/stop/{stop_id}"
