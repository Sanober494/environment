# Solution and how it works

![How it works](assets/how-it-works.png)

## Roles
| Role | What they do | What they get |
|---|---|---|
| **Operator / authority** | Reviews candidates, receives escalated reports | Fewer false alarms, a ready one-page report, local eyes |
| **Verifier** (boat owner, fisherman, tour operator) | Answers "do you see a sheen?" with a photo and note, only if safe | Water credits for accurate reports; a respected role |
| **Visitor** | Reports beach litter, tar or marine life incidents by QR/phone | A cleaner beach; the cleanup map ranks hot spots |

## The alert lifecycle
1. **Scan:** a satellite pass is processed; dark patches become candidates with location, size and local wind.
2. **Ask:** the 3 nearest registered verifiers get a phone link, with distance and a safety warning.
3. **Reply:** each answers yes or no, optionally with a photo and note. One answer per link.
4. **Score:** points update after every reply.
5. **Decide:** the candidate becomes *escalated*, *dismissed*, *review* or stays *awaiting*.
6. **Report:** escalated alerts open a one-page report: coordinates, wind, confirmations, photos, a 24-hour drift forecast and the nearest sensitive habitat.
7. **Reward:** credits are issued for replies and, on top, for answers that match the final outcome.

## Scoring rules (as built in the live app)
| Factor | Points |
|---|---|
| Patch size 14 pixels or more | +2 (otherwise +1) |
| Wind between 3 and 10 m/s | +1 (otherwise -1) |
| Each "yes" | +3 |
| Each "no" | -2 |
| Each "yes" with a photo | +1 extra |

**Labels:** High at 6 or more, Medium at 3 to 5, Low below 3. **Escalated** needs High and at least one "yes". **Dismissed** needs Low and at least two replies.

**Why these rules:** the 3 m/s wind line reflects the standard warning that low-wind areas are a leading source of look-alikes [E8][E6]. People outweigh radar because a person on site can see what radar can only suggest.

## Design decisions and why
| Decision | Reason |
|---|---|
| Ask only the 3 nearest verifiers | Limits message load and keeps replies relevant |
| Safety warning before any question | Verifiers must never approach a spill, fumes or a shipping lane |
| Credits pay for matching the outcome | Prevents "yes to everything" farming |
| Hidden ground truth in the demo | The simulation cannot leak which candidates are real |
| One-page report | Responders need coordinates, drift and habitat on one sheet |
| Beach mode | Visitors are already at the shoreline; their reports build a litter hot-spot map |

## What the live app contains
Home, dashboard with map, candidate detail and outbox, verifier page, authority report, beach report, credits, impact, evidence, how it works, business model, leaders page, privacy and project summary pages.

## Where the Ma Hawa Environment Award fits
The sponsor makes water from air. Our credits are redeemable in water, so protecting the sea is rewarded with drinking water. Ma Hawa's mobile units for vehicles, campers and off-grid installations [E14] suggest a natural fit for boat-owner and port-side refill points. This is an idea to propose, not an agreed arrangement.
