"""Confidence scoring: radar evidence + wind + human photo."""


def score(patch, wind_ms, confirmations, denials):
    s = 0
    s += 2 if patch["pixels"] >= 10 else 1            # bigger coherent patch
    # Look-alikes (low wind slicks) are common below ~3 m/s; best detection 3-10 m/s
    s += 1 if 3 <= wind_ms <= 10 else -1
    s += 3 * confirmations - 2 * denials               # people outweigh radar
    if s >= 5:
        return "High"
    return "Medium" if s >= 3 else "Low"
