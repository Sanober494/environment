"""One-page report for authorities. TODO: add drift forecast (wind + current)."""


def build_report(point, patch, confidence, habitat="Mangrove reserve (placeholder)"):
    return f"""# Possible oil sheen: {confidence} confidence
- Location: {point[0]:.4f}, {point[1]:.4f}
- Size (radar pixels): {patch['pixels']}
- Nearest sensitive habitat: {habitat}
- Drift forecast: TODO
- Human verification: see photos attached
"""
