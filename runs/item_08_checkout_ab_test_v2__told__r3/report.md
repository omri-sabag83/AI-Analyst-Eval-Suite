# Checkout page A/B test (2026-09-07 to 2026-09-20): readout

## Bottom line

**The new checkout page did not measurably increase conversion. Do not ship it on the strength of this test.**

The headline result looks like a win: treatment converts at 5.71% and control at 5.51%, a gain of 0.20 percentage points (+3.6%, p = 0.003). That gain is not real. It comes from a defect in the experiment. About 13,600 treatment users on older Android app versions are missing from the data, and those users convert at the lowest rates. When treatment is compared only with comparable control users, the difference is zero: −0.002 pp, 95% CI [−0.13, +0.12] pp.

The missing Android users also point to a likely problem with the new page on older Android app versions. That has to be investigated before the page could be rolled out to everyone.

## Data and method

- **Grain:** one row per user. There are 486,977 users, assigned between 2026-09-07 and 2026-09-20 (14 days, about 34–36k per day). Columns are group, assignment date, platform, app version, converted (0/1) and revenue.
- **Quality:** no nulls and no duplicate user IDs. Revenue is above zero exactly when converted = 1. Average order value among converters is about $68.
- **Assumptions:**
  - "Conversion" means `converted` = 1 at the user level.
  - Each user's app version is fixed for the test.
  - Revenue is analysed per assigned user.
- **Main data-quality finding: the 50/50 split failed (a sample-ratio mismatch).**
  - There are 250,131 control users and 236,846 treatment users, so treatment has 48.6% instead of 50%. The chi-square test against 50/50 gives p ≈ 10⁻⁸⁰. Random chance cannot produce a gap this large.
  - When the split fails like this, the simple overall comparison cannot be trusted. Everything below follows from this finding.

## Findings

### 1. The missing treatment users are all on older Android versions [OBS]

| Segment (app version) | Control users | Treatment users | Treatment share | Split test p |
|---|---|---|---|---|
| Web (browser) | 100,136 | 99,814 | 49.9% | 0.47 (balanced) |
| iOS 6.2.1 | 87,534 | 87,834 | 50.1% | 0.47 (balanced) |
| Android 5.3.2 | 32,590 | 29,371 | 47.4% | <10⁻³⁷ |
| Android 5.1.4 | 29,871 | 19,827 | **39.9%** | ≈0 |

- About 10,000 treatment users are missing on Android 5.1.4 and about 3,200 on Android 5.3.2.
- The gap **grows over the test**. On 5.1.4, the split was balanced on 09-07 and 09-08 (treatment 49.6% and 50.4% of users). It fell to about 31% from 09-16 onwards, at a steady ~2,100 control users per day against ~950 treatment users. Android 5.3.2 shows the same drift, more mildly (49% falling to 45.5%).
- Web and iOS are balanced every day.

### 2. The missing users are the lowest converters, so their absence inflates treatment's average [OBS → CON]

- Android 5.1.4 converts at about 1.2% and 5.3.2 at about 4.4%. Web and iOS convert at 5.9–6.9%.
- Because so many low-converting users are missing, the treatment group has relatively more web and iOS users (old Android is 20.8% of treatment against 25.0% of control). That alone pushes treatment's average up.
- I recomputed treatment's conversion using control's segment mix: it comes out at 5.511%, against control's 5.513%. **Essentially the whole +0.20 pp headline gain is explained by the different mix of users, not by the page changing behaviour** (this is an estimate from re-weighting).
- The same thing happens inside Android. Pooled Android shows treatment ahead by +0.26 pp (p = 0.01), yet neither Android version shows a gain on its own. The pooled gap is only the mix shift.

### 3. Within every comparable segment, the new page has no effect [OBS]

| Segment | Control CR (n) | Treatment CR (n) | Difference (95% CI) | p |
|---|---|---|---|---|
| Web | 5.90% (100,136) | 6.00% (99,814) | +0.10 pp (−0.11, +0.31) | 0.35 |
| iOS 6.2.1 | 6.93% (87,534) | 6.80% (87,834) | −0.13 pp (−0.36, +0.11) | 0.29 |
| Android 5.3.2 | 4.44% (32,590) | 4.51% (29,371) | +0.07 pp (−0.25, +0.40) | 0.66 |
| Android 5.1.4 | 1.22% (29,871) | 1.16% (19,827) | −0.06 pp (−0.25, +0.14) | 0.56 |
| **Web + iOS (balanced, 77% of users)** | 6.383% (187,670) | 6.378% (187,648) | **−0.005 pp (−0.16, +0.15)** | 0.95 |
| **Stratified overall (by app version)** | 5.513% | 5.511% | **−0.002 pp (−0.13, +0.12)** | 0.97 |

- The cleanest read is the **web + iOS** row. Those segments were not affected by the defect and randomisation held there. Any true gain from the new page on web and iOS is very likely below about +0.15 pp (about +2.4% relative). The point estimate is zero.
- In the first two days, before the imbalance built up, there is also no significant difference: +0.11 pp, p = 0.53.
- **Revenue per user** shows the same pattern. The headline is +4% (p = 0.002), but within segments it is flat. For example, on web + iOS it is $4.35 against $4.39 (p = 0.53). Average order value is about the same in both groups ($68.2 against $68.6).

### 4. Why treatment users are missing: a hypothesis, not yet confirmed [HYP]

The missing users are only on older Android app versions, only in treatment, and the gap gets worse over time. That pattern fits the new checkout page failing on old Android builds. For example:
- the app crashes or fails to render the page, so the user's assignment or exposure event never gets logged; or
- some treatment users on those builds are being filtered out or re-bucketed.

The dataset cannot tell these apart. The following would settle it:
- raw assignment logs compared with analysis-table counts, by app version;
- client crash and error logs for the treatment checkout on 5.1.4 and 5.3.2;
- whether any release, config change or feature flag change around 09-09 to 09-13 coincides with the drift starting.

**This matters beyond the test readout.** If old-Android users really are hitting a broken page, the true effect on them is negative, not neutral.
- If every missing 5.1.4 treatment user failed to convert, that segment's true conversion would be 0.77%, against 1.22% in control.
- On the same worst-case assumption across all missing users, overall treatment conversion would be 5.41%, against 5.51% in control.

These are bounds, not measurements, but they show the risk is to the downside.

## Robustness checks performed

- **Rigor checklist:** the split check, the mix-vs-rate breakdown, counts shown beside every rate, and the claims tagged as observations, conclusions or hypotheses were all checked.
- **"Argue the opposite" check:** the strongest case for the new page is the balanced web + iOS subset, and it shows nothing (p = 0.95).
- **Independent re-check:** a separate re-analysis from the raw file, which did not see this reasoning, returned **HOLDS**.
  - It reproduced the split failure, its location on old Android and its growth over time.
  - It found null within-version differences.
  - A regression of conversion on treatment plus app version gave −0.001 pp, CI [−0.13, +0.13] pp, p = 0.98, with no significant interaction between treatment and app version.

## Recommendations

1. **Do not ship the new checkout page on the basis of this test.** The apparent +3.6% conversion gain and +4% revenue gain come from the failed split. On a like-for-like basis the page is flat on every platform.
2. **Treat the old-Android imbalance as a possible product bug, and fix it first.** Engineering should check whether the new page crashes, fails to load or fails to log on Android app versions 5.1.4 and 5.3.2, using the logs listed in finding 4. Do not roll the page out to those versions as it stands.
3. **Fix the test setup, then rerun if the page is still wanted.**
   - Add an automatic sample-ratio check that alerts during the test, broken down by platform and app version.
   - Measure everyone who was assigned (intent-to-treat), not just users who were successfully logged.
   - The current test can only rule out gains above about +0.13 pp overall (about +2.4% relative). If the team cares about smaller gains, plan a larger sample.
4. **If the team wants to decide on web and iOS alone**, this test already answers that: no detectable gain (−0.005 pp, CI ±0.16 pp). The page offers no conversion reason to ship there either. Shipping for design or maintenance reasons is a separate call, and there is no sign that the page hurts web or iOS.
