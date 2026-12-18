# Sahil Sentinel (ساحل)

**Radar flags it. The people on the water confirm it.**
Tatweer Hackathon, Edition 2 | Track 1: Environment | Al Dhafra, Abu Dhabi

[![Live demo](https://img.shields.io/badge/Live_demo-sahil--sentinel--scan.base44.app-2dd4bf)](https://sahil-sentinel-scan.base44.app/)
[![Built with Base44](https://img.shields.io/badge/Built_with-Base44_(low--code)-0b1f2a)](https://base44.com)

**Live app: https://sahil-sentinel-scan.base44.app/**

> This repository holds the project's documentation, evidence plan and business case. The working app is built and hosted on [Base44](https://base44.com), a low-code platform, so there is no application source code here.

## In one minute
| | |
|---|---|
| **What we protect** | Al Dhafra's coast: mangroves, islands, seagrass and the Marawah Marine Biosphere Reserve, home to most of the UAE's dugongs [E4] |
| **What threatens it** | Oil sheens and floating waste. Most radar candidates are not real spills, and each unclear one needs someone to go and look [E1] |
| **What we built** | A scan-to-report pipeline: radar candidates, nearest boat owners asked to verify by photo, a confidence score, an escalated one-page report, and credits for accurate reporters |
| **Who it is for** | Environmental authorities and reserve managers, ports and energy operators, marinas and hotels, and the fishermen who become paid verifiers |
| **Proof status** | Working app on a simulated radar scene at real coordinates. Field pilot and back-test are the next step (see [evidence plan](docs/hackathon-evidence.md)) |

## Judge's 2-minute path
1. Open the [live app](https://sahil-sentinel-scan.base44.app/) and press **Run satellite scan**.
2. Open a candidate. Note the simulated messages to the 3 nearest boat owners.
3. Press **Simulate replies** and watch the confidence label change. Low-wind look-alikes get dismissed.
4. Open the **authority report** for an escalated alert: location, drift forecast, nearest sensitive habitat.
5. Check the **impact** and **credits** pages. Full guide: [docs/00-judges-quick-guide.md](docs/00-judges-quick-guide.md).

## Why this matters now
- In October 2026 a tanker spill off Umm Al Quwain led to beach closures and a halt to fishing while the clean-up ran [E2][E3].
- Abu Dhabi's Environment Agency now runs an AI and satellite monitoring system. Of about 200 incidents flagged in six months, about 40 were verified spills; for unidentified ones, staff and the coastguard still go offshore to check [E1].
- Radar produces dark-patch look-alikes, mainly in low wind, so human context matters [E6][E8].
- Sentinel-1 revisits a given area about every six days (nominal), so short-lived sheens can fall between passes [E9][E10].

Sahil Sentinel adds a low-cost verification and between-pass layer to that picture. It does not claim to replace or outperform the authorities' own systems. See [docs/03-fit-with-existing-systems.md](docs/03-fit-with-existing-systems.md).

![How it works](docs/assets/how-it-works.png)

## What is real and what is simulated
| Part | Status |
|---|---|
| Scan, candidate list, map, scoring, escalation, report, credits, beach reports | Working in the live app |
| Radar scene | **Simulated** (synthetic, placed at real Al Dhafra coordinates) |
| Boat owners, WhatsApp delivery | **Simulated** (sample entries, on-screen outbox) |
| Real Sentinel-1 ingestion, wind data, WhatsApp Business link | Planned, see [architecture](docs/technical-architecture.md) |
| Field pilot with real boat owners | Planned, see [pilot plan](docs/pilot-plan.md) |
| Partnerships with local entities | None claimed. Outreach plan in [partnership plan](docs/partnership-plan.md) |

Details: [docs/SIMULATION-STATEMENT.md](docs/SIMULATION-STATEMENT.md).

## Documents
| Area | File |
|---|---|
| Submission | [FINAL-SUBMISSION.md](FINAL-SUBMISSION.md), [PLAN.md](PLAN.md), [MILESTONE3.md](MILESTONE3.md) |
| Problem and evidence | [01 Problem and evidence](docs/01-problem-and-evidence.md), [Hackathon evidence plan](docs/hackathon-evidence.md), [Back-test protocol](docs/back-test-protocol.md) |
| Solution | [02 Solution and how it works](docs/02-solution-and-how-it-works.md), [03 Fit with existing systems](docs/03-fit-with-existing-systems.md), [Technical architecture](docs/technical-architecture.md) |
| Business | [Business Model Canvas](docs/business-model-canvas.md), [Financial model](docs/financial-model.md), [For UAE business leaders](docs/for-uae-business-leaders.md), [Partnership plan](docs/partnership-plan.md) |
| Delivery | [Pilot plan](docs/pilot-plan.md), [Roadmap](docs/roadmap.md), [Risk register](docs/risk-register.md) |
| Trust | [Safety, privacy and ethics](docs/safety-privacy-ethics.md), [SDG alignment](docs/sdg-and-policy-alignment.md), [AI disclosure](docs/AI-DISCLOSURE.md), [Sources](docs/sources.md) |
| Pitch kit | [3-minute pitch](pitch/pitch-script-3min.md), [Demo video script](pitch/demo-video-script.md), [Slides](pitch/slide-outline.md), [Judge Q&A](pitch/judge-qa.md), [One-pager](pitch/one-pager.md) |

Bracketed tags like [E1] point to numbered sources in [docs/sources.md](docs/sources.md).
