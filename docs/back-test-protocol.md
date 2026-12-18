# Back-test protocol

**Goal:** measure, on documented past events, how many hours a Sentinel-1 pass could have flagged a spill before it was publicly reported, and how many look-alikes the scoring would have kept out.

**Status:** not yet run. No results are claimed.

## Steps
1. **Pick 3 to 5 events** with a public report date and an approximate location. Candidates: the October 2026 tanker spill off Umm Al Quwain [E2]; older UAE or Gulf incidents recorded in public archives; and one event with no spill (a known look-alike scene) as a control.
2. **Find the scenes:** search the free Copernicus Data Space browser for Sentinel-1 IW GRD VV scenes covering the area in the days before and after the report [E9].
3. **Get the wind:** use the reanalysis wind (ERA5) for each scene time, as in recent research [E7].
4. **Process:** apply the same steps as the app (speckle smoothing, dark-patch threshold, size filter, wind gate).
5. **Compare:** for each event record the first scene where a candidate appears, the date of the first public report, and the hours between them.
6. **Check look-alikes:** count candidates elsewhere in each scene and whether wind gating would have scored them Low.
7. **Record limits:** scene availability depends on the roughly six-day revisit [E10]; many events will have no useful pass before the report. Report that honestly.

## Result template
| Event | First useful scene (UTC) | Public report (UTC) | Hours earlier | Candidates | Low-scored look-alikes | Notes |
|---|---|---|---|---|---|---|
| Pending | | | | | | |

## Rules
- Use public data only; cite the scene IDs.
- Do not edit the threshold per event to improve results. Fix it first, then run.
- Publish failures too (events with no useful pass).
