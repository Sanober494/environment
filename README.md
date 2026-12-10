# Sahil Sentinel

Tatweer Hackathon, Edition 2, Track 1: Environment (Al Dhafra, 25-27 Dec 2026).

A coastline early-warning net: **Sentinel-1 radar flags possible oil sheens, nearby fishermen confirm by WhatsApp photo, a confidence score decides what reaches the authorities.**

> Status: rough sketch. The pipeline logic runs on synthetic data. Satellite download, WhatsApp sending and the dashboard are stubs marked `TODO`.

## Flow
```
Sentinel-1 pass -> detect_slicks -> candidates
   -> dispatch (3 nearest boat owners, WhatsApp) -> photo reply
   -> score (radar + wind + photo) -> High? -> report.md to authorities
```

## Run the sketch
```
python src/demo.py
```
No dependencies beyond Python 3.9+.

## Layout
| Path | What |
|---|---|
| `PLAN.md` | the 2000-character plan |
| `docs/business-model-canvas.md` | Business Model Canvas |
| `docs/for-uae-business-leaders.md` | partner and sponsor pitch |
| `docs/hackathon-evidence.md` | how this answers "what, threat, evidence" + test plan |
| `src/` | detection, dispatch, scoring, report sketches |
| `data/` | synthetic boat owners and scene |

## Open items before submission
- [ ] Pull 3-5 real archived scenes and fill `docs/hackathon-evidence.md` results table
- [ ] Recruit pilot boat owners (consent + WhatsApp opt-in)
- [ ] Replace synthetic scene with real Sentinel-1 GRD
- [ ] Record the demo video
