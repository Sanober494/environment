# Financial model (illustrative, to be validated)

Every number here is an **assumption** chosen to show the logic. None is a quote, forecast or result. Replace the inputs after the pilot.

## 1. Cost per candidate checked
Inputs (base case): 3 verifiers asked; 60% reply; participation credit AED 2 per reply; accuracy bonus AED 8 per reply that matches the final outcome; 80% of replies match; messaging AED 0.30 per message (placeholder, check current provider pricing); compute and overhead AED 1 per candidate.

**Cost per candidate = (3 x 0.30) + (replies x 2) + (matching replies x 8) + 1**

| Scenario | Reply rate | Match rate | Cost per candidate |
|---|---|---|---|
| Low | 40% | 70% | AED 11.0 |
| **Base** | **60%** | **80%** | **AED 17.0** |
| High | 80% | 90% | AED 24.0 |

**Goal:** under AED 20 per candidate checked (base case passes; high-engagement case does not, so rewards need a cap).

## 2. Cost per confirmed spill
Most candidates are not real spills. EAD reported about 40 verified spills out of about 200 flagged (20%) [E1]. We use that as a conservative reference.

| Share of candidates that are real | Cost per confirmed spill (base) |
|---|---|
| 20% | about AED 85 |
| 30% | about AED 57 |
| 40% | about AED 43 |

Wind gating and human replies should push the share up. The honest comparison is against the cost of sending staff and a boat offshore to check each unclear candidate, which we have not been able to find published. Getting that number from an authority is a pilot task.

## 3. Break-even (illustrative)
Assume a zone has 30 candidates per month at the base cost (variable cost about AED 510), a zone subscription of AED 8,000 per month (price hypothesis), and fixed costs of AED 15,000 per month (part-time community lead, hosting, legal, insurance).

- Contribution per zone per month: about AED 7,490.
- **Break-even: about 2 paying zones.**

## 4. Sensitivities to watch
| If this changes | Effect |
|---|---|
| Reply rate rises | Quality improves, cost per candidate rises. Cap bonuses |
| Candidates per zone double | Variable cost doubles; subscription may need a volume tier |
| Real-spill share rises from 20% to 40% | Cost per confirmed spill halves |
| Messaging price changes | Small effect: messaging is a minor share of cost |

## 5. Funding path
1. Hackathon prize and sponsor connections.
2. A funded 8-week pilot from one port, hotel or sponsor (see [pilot plan](pilot-plan.md)).
3. First zone subscription.
4. Expansion zone by zone along the western coast.

## 6. What we will not claim
No revenue, savings or customer commitments exist yet.
