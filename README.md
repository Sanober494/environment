# Rawi (راوي)

Tatweer Hackathon, Edition 2, Track 2: Community (Al Dhafra, 25-27 Dec 2026).

**Every product tells its maker's story by QR. Young local "Rawis" guide visitors and sell. A passport and WhatsApp keep visitors buying after the festival ends.**

> Status: rough sketch. Passport, ledger and QR payload logic run on sample data. Audio hosting, the WhatsApp bot and the dashboard are stubs marked `TODO`.

## Flow
```
Visitor scans QR on product / at stop -> story plays -> stamp added
   -> 5 stamps -> Season Box unlocked -> WhatsApp opt-in
   -> reorder from maker -> ledger splits 85 / 10 / 5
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
| `docs/hackathon-evidence.md` | who gains, what they gain, proof plan |
| `docs/whatsapp-flow.md` | conversation design |
| `src/` | passport, ledger, QR sketches |
| `data/` | sample producers and stops |

## Open items before submission
- [ ] Recruit 5 real producers and 6 youth Rawis (consent for voice and photo)
- [ ] Record first 10 stories
- [ ] Print QR stickers for the demo
- [ ] Fill measured results in `docs/hackathon-evidence.md`
