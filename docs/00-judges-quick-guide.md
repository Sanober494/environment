# Judge's quick guide (Sahil Sentinel)

**Live app:** https://sahil-sentinel-scan.base44.app/  (no login needed)

## Five-minute tour
| Step | Do this | What to look for |
|---|---|---|
| 1 | Open the home page | The problem, who it is for, how it works in five steps |
| 2 | Open the **Dashboard**, press **Run satellite scan** | Radar candidates appear on the map, coloured by confidence. The banner reminds you the scene is simulated |
| 3 | Open one candidate | Simulated messages to the 3 nearest boat owners, with distance |
| 4 | Press **Open as this boat owner** | The phone page a fisherman would see: safety warning, photo, yes/no. Try answering |
| 5 | Press **Simulate replies** | Confidence changes. Low-wind look-alikes should be dismissed; real slicks escalated |
| 6 | Open the **authority report** of an escalated alert | Coordinates, drift forecast, nearest sensitive habitat, printable |
| 7 | Open **Impact**, **Credits**, **Beach report** | Numbers computed from the app's own data; credits for accurate reports |

## How to read what you see
- **Simulated:** the radar scene (synthetic, at real Al Dhafra coordinates), the boat owners and the message delivery.
- **Real:** the scoring, escalation rules, report, credits, data capture and every page.
- **Targets** are goals, not results. Results fields stay "pending" until measured.

## Three things that make this different
1. **It adds a layer; it does not replace one.** Satellite monitoring already exists. The costly part is checking unclear candidates. We make that check cheap, local and rewarded [E1].
2. **It treats radar's weakness as a design input.** Dark-patch look-alikes are common in low wind, so wind and human replies outrank radar alone [E6][E8].
3. **It pays for accuracy, not volume,** so the network stays trustworthy.

## Questions we expect
See [pitch/judge-qa.md](../pitch/judge-qa.md).
