# SAHIL SENTINEL: radar sees the spill, fishermen confirm it

**Protecting:** Al Dhafra's coast, mangroves, islands and marine reserves.
**Threat:** Oil sheens and floating waste are usually found days late, after they reach shore. Patrol boats cannot watch a coastline this long.

**Idea:** Pair free Sentinel-1 radar imagery (works through cloud and at night; oil flattens waves and shows as dark patches) with people already on the water: fishermen, dhow captains, tour boats and campers.

1. **Radar scan:** every new satellite pass is processed. Dark patches near shipping lanes and shore are flagged as candidates.
2. **Human check:** a WhatsApp bot asks the 3 nearest registered boat owners: "Possible sheen 4 km NE of you. Send a photo?" One tap, location auto-tagged, no app.
3. **Confidence score:** radar shape + wind (calm water causes look-alikes) + photo = High/Medium/Low. Only High goes to authorities, as a one-page report: coordinates, drift forecast, nearest sensitive habitat.
4. **Reward loop:** verified reports earn water credits from partners, paying for accuracy rather than volume.
5. **Beach mode:** campers scan a QR to report waste; the same map ranks cleanup hot spots.

**Proof plan:** back-test on 3 to 5 documented past events and compare hours-to-detection with the date they were reported. Then a 2-week pilot with 10 volunteer boat owners, measuring response time, photo accuracy and false-alarm rate.

**Why it's different:** no new hardware, near-zero cost, and local knowledge becomes infrastructure. Fishermen get a paid role as guardians of the coast.

**Build:** Python, Copernicus/Sentinel Hub, WhatsApp Cloud API, simple map dashboard.
**Targets:** detection under 6 hours, over 70% alert precision, under AED 20 per verified alert.
