"""Pick nearest boat owners and draft the WhatsApp ask."""
import json
import math


def haversine_km(a, b):
    r = 6371.0
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dphi = p2 - p1
    dl = math.radians(b[1] - a[1])
    h = math.sin(dphi / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def nearest_owners(point, path="data/boat_owners.json", n=3):
    owners = json.load(open(path))
    for o in owners:
        o["km"] = haversine_km(point, (o["lat"], o["lon"]))
    return sorted(owners, key=lambda o: o["km"])[:n]


def draft_message(owner, point):
    return (f"Possible oil sheen about {owner['km']:.0f} km from you "
            f"({point[0]:.3f}, {point[1]:.3f}). If safe, send one photo. "
            "Reply 1 = confirmed, 2 = nothing seen. Verified reports earn water credits.")


def send_whatsapp(owner, text):
    """TODO: WhatsApp Cloud API call. Printing for the sketch."""
    print(f"  -> {owner['name']} ({owner['whatsapp']}): {text}")
