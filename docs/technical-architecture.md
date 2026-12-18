# Technical architecture

## Today: the live app (Base44, low-code)
The app is built and hosted on [Base44](https://base44.com). It runs a simulated scan, stores candidates, verifier requests, replies, beach reports and credits in the platform's database, and serves the dashboard, phone pages and report. Nothing here needs a server to be managed by us.

## Target pipeline
```mermaid
flowchart LR
  A[Sentinel-1 scenes<br/>Copernicus Data Space] --> B[Pre-process<br/>speckle filter, land mask]
  W[Wind data<br/>reanalysis] --> C
  B --> C[Dark-patch detection<br/>+ wind gate]
  C --> D[Candidate store]
  D --> E[Verification requests<br/>nearest 3 verifiers]
  E --> F[Verifier phone page<br/>photo, yes/no, note]
  F --> G[Scoring + escalation]
  G -->|High| H[One-page report<br/>drift + habitat]
  G -->|Low| I[Dismiss and learn]
  H --> J[Authority / operator]
  F --> K[Credits ledger]
```

## Components
| Component | Today | Target |
|---|---|---|
| Imagery | Synthetic scene generator at real coordinates | Real Sentinel-1 IW GRD scenes, free from Copernicus [E9] |
| Wind | Random value per scene | Reanalysis wind per scene time [E7] |
| Detection | Smoothing, threshold, size filter | Same, then a texture or learned classifier, as in the research [E6][E7] |
| Ship and rig filtering | Not included | Use vessel-position data to rule out ships; Sentinel-1C/D carry an on-board ship-tracking antenna [E9] |
| Verification | On-screen outbox and links | WhatsApp Business messages with the same phone page |
| Report | Printable web page | PDF and email to the responder; optional machine-readable feed |
| Credits | Counter in the app | Voucher codes with a partner such as Ma Hawa |

## Data model (simplified)
| Entity | Key fields |
|---|---|
| Verifier | id, name, area, phone (consented), active |
| Candidate | id, scan, location, patch size, wind, points, label, status |
| Request | token, candidate, verifier, distance |
| Reply | request, answer, note, photo, time |
| Beach report | location, type, note, photo, consent |
| Credit entry | verifier, reason, amount |

## Non-functional goals
| Area | Goal |
|---|---|
| Speed | Request sent within 15 minutes of a candidate; page loads fast on 4G |
| Privacy | Minimal data, consent first, deletion on request [E15] |
| Cost | Under AED 20 per candidate checked (see [financial model](financial-model.md)) |
| Resilience | The dashboard still works if the map fails to load |
| Auditability | Every alert keeps its inputs and outcome |

## Integration questions for authorities
Which format do responders prefer (PDF, email, a feed)? How should reports be labelled so they are never mistaken for official detections?
