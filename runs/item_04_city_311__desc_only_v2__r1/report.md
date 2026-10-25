# NYC 311 — August 2026 Monthly Briefing

*Source: NYC Open Data "311 Service Requests from 2020 to Present", extracted 2026-09-15. Files used: the August 2026 request-level extract (328,701 rows), monthly totals for Sep 2025–Aug 2026, and pre-aggregated breakdowns for May–Jul 2026, Aug 2025 and Aug 2026. The request-level file matches the Aug 2026 breakdowns exactly on every dimension, and there are no duplicate request IDs.*

## Bottom line

1. **August's overall volume was normal.** There were 328,701 requests, about 10,600 a day. That is 3.4% below the May–Jul daily rate and almost exactly the 12-month average (≈328,500 a month). It is **8.1% above August 2025** (304,039).
2. **Housing (HPD) is the main driver of the year-over-year increase, and the one to watch.** HPD received 56,003 requests, up 15,925 (+40%) on August 2025 and +8% on the May–Jul rate, even though overall demand fell this month. On its own, HPD accounts for about 64% of the citywide +24,662 year-over-year gain.
3. **Storms drove a burst of sewer and water-leak complaints on Aug 3, 20, 21 and 23.** This was an event, not a lasting trend. Most of it was in Queens and Brooklyn.
4. **Several of the biggest "changes" are not real changes in demand.** They come from category renames (DEP water and sewer) or from August 2025 being unusual (Drug Activity, helicopter noise, Lead). Leaders should not act on them as trends. See the data-quality section.
5. **August backlog figures are not yet reliable.** About 12% of August requests are still open, but the data was pulled only 2–6 weeks after they were filed. Comparing that with August 2025 or May–Jul, which have had months to close, would greatly overstate any deterioration.

## 1. What happened in August

| | Requests | Per day | vs May–Jul daily rate | vs Aug 2025 |
|---|---:|---:|---:|---:|
| Aug 2026 | 328,701 | 10,603 | −3.4% | +8.1% |

- **Daily pattern:** there were no outages or missing days. Volume ran between 9,249 (Sun Aug 16) and 11,667 (Mon Aug 24), with the usual pattern of busy Mondays (~11,300) and quiet Saturdays (~9,850).
- **Largest complaint types:** Illegal Parking 51,216; Noise – Residential 30,622; Noise – Street/Sidewalk 23,644; Blocked Driveway 14,636; Unsanitary Condition (HPD) 14,650.
- **By agency:** NYPD handles 46% of requests (149,901), then HPD 17% (56,003), DSNY 9%, DOT 7% and DEP 7%.
- **By channel:** Online 51%, Phone 22%, Mobile 19%, Unknown 9%.

## 2. What changed

Two comparisons are used. May–Jul is scaled to 31 days so it is comparable to August. **The year-over-year comparison is the fairer one for seasonal complaint types** such as fireworks, heat and noise.

### Agencies (sorted by year-over-year change)

| Agency | Aug 2025 | Aug 2026 | YoY | vs May–Jul rate |
|---|---:|---:|---:|---:|
| HPD (housing) | 40,078 | 56,003 | **+15,925 (+40%)** | +8% |
| DOT (streets) | 17,321 | 23,395 | +6,074 (+35%) | −4% |
| DOB (buildings) | 9,008 | 12,239 | +3,231 (+36%) | +12% |
| DEP (water/sewer) | 19,267 | 22,233 | +2,966 (+15%) | −7% |
| DPR (parks) | 12,908 | 15,705 | +2,797 (+22%) | −19% |
| NYPD | 154,237 | 149,901 | −4,336 (−3%) | −7% |
| DHS (homeless services) | 6,083 | 4,188 | −1,895 (−31%) | −13% |
| EDC (helicopter noise) | 1,842 | 229 | −1,613 (−88%) | −67% |

### Complaint types that moved most (Aug 2026 vs Aug 2025)

**Increases.** Illegal Parking +3,973 (+8%) · Street Condition +3,962 (+71%) · Unsanitary Condition +3,808 (+35%) · Water Leak +2,356 (+75%) · Plumbing +1,919 (+40%) · Paint/Plaster +1,839 (+39%) · HPD "General" +1,795 (+67%) · Damaged Tree +1,514 (+46%) · Blocked Driveway +1,354 (+10%) · Building/Use +1,287 (+63%) · Elevator +849 (+47%). Also Heat/Hot Water +753 (+26%).

**Decreases.** Drug Activity −4,500 (−83%) · Noise – Residential −2,134 (−7%) · Noise – Helicopter −1,613 (−88%) · Noise – Street/Sidewalk −1,561 (−6%) · Lead −1,275 (−46%) · Homeless Person Assistance −1,250 (−27%) · Traffic −1,145 (−71%).

**Compared with May–Jul**, the biggest drops are seasonal and expected. Illegal Fireworks fell 83% (July 4th effect), and Noise – Residential, Illegal Parking, Blocked Driveway and Heat/Hot Water were all lower. All except Noise – Residential (−7%) are at or above their August 2025 levels, so none of these drops is a concern.

### Boroughs and channels
- **Brooklyn grew most year over year:** +15,601 (+18%), against +8% for the Bronx and Staten Island, +4% for Manhattan and +1% for Queens. Brooklyn also has the most HPD requests (17,474). Our data cannot split last August by borough and agency together, so **it is a hypothesis, not a finding, that HPD growth explains the Brooklyn rise.**
- **Online requests rose** +30,498 (+22%) year over year, while Phone fell −8,577 (−11%) and Mobile −4,275 (−7%). HPD gets 58% of its requests online, so this channel shift probably overlaps with the HPD increase.

## 3. What is unusual or needs attention

**A. Sustained growth in housing-condition complaints (highest priority).** HPD volume is up 40% year over year and is still rising against the spring/summer trend. The increase is broad, covering unsanitary conditions, leaks, plumbing, paint/plaster, doors and windows, elevators and general complaints, so it does not look like a single-category artifact. HPD is also the slowest of the large agencies: its median time to close is about 9 days (219 hours), against 1.4 hours for NYPD and 40 hours for DSNY. In addition, 21% of August HPD requests were still open when the data was pulled. Higher volume combined with slow closure is the clearest risk to service levels. *Caveat: storm days raised Water Leak complaints (e.g. 462 on Aug 20 against roughly 150 on a typical day), so some of the leak increase is weather.*

**B. Storm-driven sewer surge on Aug 3, 20, 21 and 23.** Sewer Maintenance complaints jumped from about 100 a day to 410–520 on those days. Most were sewer backups, street flooding and clogged catch basins, and 74–90% came from Queens and Brooklyn. HPD Water Leak complaints spiked on the same days. Even with renamed categories combined (see D), sewer complaints totalled 5,062, about double August 2025 (2,479) and 27% above the May–Jul rate. Hydrant complaints (Fire Hydrant Emergency/Running) peaked separately on Aug 6–12, which is consistent with a heat spell; this is an inference, since the data has no weather information.

**C. Street Condition +71% year over year (DOT).** 9,552 requests, against 5,590 in August 2025. It is still 13% below the May–Jul rate, so this may reflect a higher base level this year rather than an August spike. Worth confirming with DOT.

**D. Category renames distort the comparisons.** DEP's "Water System" and "Sewer" categories (in use in Aug 2025 and most of May–Jul) are replaced in August 2026 by "Water Maintenance" and "Sewer Maintenance". Viewed category by category, this looks like "Water Maintenance +8,925 / Water System −7,129". **These lines must be combined before comparing.** Combined, water complaints are +25% year over year and −21% against the May–Jul rate. Smaller renames follow the same pattern: Hazardous Materials → Hazardous Material, and Bike/Roller/Skate Chronic → Bike/Roller/Skate. "Cannabis Retailer" (OOS, 390 requests) also appears in 2026 but did not exist in August 2025.

**E. August 2025 was unusual for several categories, which creates false year-over-year drops.** Drug Activity (5,447 in Aug 2025, 947 in Aug 2026, about 861 a month in May–Jul), helicopter noise (1,842 → 229), Lead (2,780 → 1,505) and Homeless Person Assistance (4,646 → 3,396) all look sharply down. In fact August 2026 is in line with recent months. The falls reflect last August's spikes, not improvements this year.

## 4. Data quality and caveats
- **Open/closed status is incomplete.** At extraction 12.3% of August requests were not closed, against 1.4% for August 2025 (which has had a year to close). Agencies with high open shares include EDC (100%: none of the helicopter complaints show as closed), TLC 82%, DPR 57%, DOHMH 45% and DOB 36%. Treat these figures as a snapshot, not a trend.
- **342 requests have a closed date before their created date.** 329 of them are DEP water and sewer complaints, mostly by seconds. A further 5,550 were closed at exactly the moment they were created. Both groups should be excluded from any response-time measure.
- Missing fields: 2.4% lack a council district and 1.9% lack coordinates, which matters for geographic analysis. 367 requests have an "Unspecified" borough.
- **Only one year-over-year point.** The monthly series begins in Sep 2025, so we cannot tell whether +8% is a lasting trend or one unusual year. The breakdowns are also one dimension at a time, so the change cannot be split by borough and complaint type together.

## 5. Recommendations — what to investigate next
1. **HPD growth (highest priority).** Get monthly HPD volume by complaint type and borough for the past 24 months. Establish whether the +40% is a real rise in housing problems, a change in how complaints are taken in (e.g. online intake or routing changes), or concentrated in particular buildings or landlords (look for repeat addresses). Track HPD time-to-close and how long open requests have been waiting.
2. **Fix category mapping in reporting.** Map old DEP category names to new ones (Water System ↔ Water Maintenance, Sewer ↔ Sewer Maintenance, and the smaller renames) before any trend dashboards are published. Confirm the switchover date with DEP or the 311 data team.
3. **Storm response review with DEP.** Overlay rainfall data for Aug 3, 20, 21 and 23. Identify the community boards in Queens and Brooklyn with repeated sewer backups and catch-basin complaints, and check whether they are known flood-prone areas, since they are likely candidates for preventive maintenance.
4. **Street Condition (DOT).** Confirm whether the year-over-year rise reflects actual pavement condition, a change in reporting, or an intake change. 56% of DOT requests come through the "Unknown" channel.
5. **Re-run backlog metrics.** Repeat in about 60 days, comparing each period at the same age (e.g. "% closed within 30 days of creation"). Ask EDC and TLC why their requests show no or few closures.
6. **Last August's spikes.** If useful for context, check what caused the Aug 2025 surges in Drug Activity, helicopter noise and Lead, so that next year's comparisons use a sensible baseline.

*Assumptions: "May–Jul" monthly-equivalent = combined count × 31/92 days. Status and closure metrics are as of 2026-09-15. Weather explanations are inferred from complaint descriptors and timing; no weather data was available.*
