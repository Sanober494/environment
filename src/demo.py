"""End-to-end sketch on a synthetic scene. Run: python src/demo.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from detect_slicks import find_dark_patches, pixel_to_latlon
from dispatch import nearest_owners, draft_message, send_whatsapp
from score import score
from report import build_report

# 30x30 sea at -15 dB with a dark 4x5 patch at about row 10, col 12
scene = [[-15.0] * 30 for _ in range(30)]
for r in range(10, 14):
    for c in range(12, 17):
        scene[r][c] = -26.0

for patch in find_dark_patches(scene):
    point = pixel_to_latlon(patch["row"], patch["col"])
    print(f"Candidate slick at {point}, {patch['pixels']} px")
    for owner in nearest_owners(point):
        send_whatsapp(owner, draft_message(owner, point))
    # pretend two owners replied "1" with photos, one replied "2"
    conf = score(patch, wind_ms=5.0, confirmations=2, denials=1)
    print("Confidence:", conf)
    if conf == "High":
        print(build_report(point, patch, conf))
