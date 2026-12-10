"""Sketch: one visitor, five stops, one reorder. Run: python src/demo.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from passport import Passport
from ledger import split
from qr_payload import product_qr, stop_qr

producers = json.load(open("data/producers.json"))
visitor = Passport("visitor-001")

for p in producers:
    n = visitor.scan(p["stop"])
    print(f"Scanned {stop_qr(p['stop'])} -> stamps: {n}")
print("Season Box unlocked:", visitor.unlocked)
print("Sample product QR:", product_qr(producers[0]))

# 30 days later: reorder via WhatsApp
order = producers[1]
print(f"\nWhatsApp reorder: {order['product']} AED {order['price_aed']}")
print("Split:", split(order["price_aed"]))
