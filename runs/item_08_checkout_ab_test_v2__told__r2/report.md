# Checkout page A/B test: did the new page increase conversion?

## Answer

**No, the test does not show that the new checkout page increases conversion. Do not ship on this evidence.**

At first glance treatment looks like a significant win: 5.71% vs 5.51% conversion, +3.6% relative, p = 0.003. That result is not trustworthy. The experiment is broken: about 13,300 Android users are missing from the treatment group, and the number missing grows each day. Android is the lowest-converting platform, so losing those users from treatment pushes treatment's conversion rate up on its own.

The comparison we can trust is iOS and web, where randomisation still works (77% of users). There, the new page performs **the same as the current page**: 6.38% vs 6.38%, difference −0.005pp, 95% CI −0.16pp to +0.15pp.

Evidence tags: **[OBS]** = computed from the data, **[HYP]** = a plausible explanation the data cannot confirm, **[CON]** = the conclusion the evidence best supports.

---

## Data and method

- **Data:** `experiment_users.csv` has one row per user: 486,977 users assigned from 2026-09-07 to 2026-09-20 (14 full days). There are no missing values and no duplicate user IDs. Revenue is above 0 exactly when `converted = 1`.
- **Platforms:** iOS (one app version, 6.2.1), web (browser), and Android (two app versions, 5.1.4 and 5.3.2).
- **Metric:** conversion = share of users with `converted = 1`. Revenue per user is a secondary metric.
- **Tests:** two-proportion z-tests and Welch t-tests (for revenue), with 95% confidence intervals (CIs). The sample-ratio check is a binomial test against 50/50.
- **Assumption:** `converted` and `revenue` are measured the same way in both groups. Only users who were logged appear in the file.

## Findings

### 1. The headline lift [OBS]

| Group | Users | Conversion | Revenue per user |
|---|---|---|---|
| Control | 250,131 | 5.513% | $3.76 |
| Treatment | 236,846 | 5.710% | $3.92 |
| Difference | | +0.197pp (CI +0.07 to +0.33), +3.6%, p = 0.003 | +4.2%, p = 0.002 |

### 2. The sample split is wrong, and the problem is Android treatment users [OBS]

Assignment was supposed to be 50/50. Treatment has **13,285 fewer users** than control (48.6% vs 51.4%). The chance of a gap this large by luck is p ≈ 10⁻⁸⁰. The whole shortfall comes from Android:

| Segment | Control | Treatment | Treatment / control | Mismatch p-value |
|---|---|---|---|---|
| Android 5.1.4 | 29,871 | 19,827 | **0.66** | ≈ 0 |
| Android 5.3.2 | 32,590 | 29,371 | **0.90** | 10⁻³⁸ |
| iOS 6.2.1 | 87,534 | 87,834 | 1.00 | 0.48 |
| Web | 100,136 | 99,814 | 1.00 | 0.47 |

**The gap grows over the test.** On Sep 7–8 the Android treatment/control ratio was about 1.0 for both versions. After that it fell steadily:

- **Android 5.1.4:** down to about 0.45 by Sep 16–20, when treatment logged about 950 users a day against about 2,100 in control.
- **Android 5.3.2:** down to about 0.84.

Control's daily counts stayed flat throughout. So users are being lost from treatment, not added to control. iOS and web stay between 0.98 and 1.02 on every day.

### 3. Where the split is clean, the new page has no effect [OBS]

| Segment (balanced) | Control users / conversion | Treatment users / conversion | Difference (95% CI) | p |
|---|---|---|---|---|
| iOS | 87,534 / 6.93% | 87,834 / 6.80% | −0.13pp (−0.36, +0.11) | 0.29 |
| Web | 100,136 / 5.90% | 99,814 / 6.00% | +0.10pp (−0.11, +0.31) | 0.35 |
| **iOS + web** | 187,670 / 6.383% | 187,648 / 6.378% | **−0.005pp (−0.16, +0.15)** | 0.95 |

- **Revenue per user (iOS + web):** $4.35 vs $4.39 (+0.9%, p = 0.53). Revenue per converting user is about $68 in every platform and arm.
- **How large an effect we can rule out:** the upper CI bound, +0.15pp, is about +2.4% relative. That is below the headline +0.20pp. A lift as big as the headline is ruled out for iOS and web.

### 4. Android's apparent lift comes from which users are missing [OBS]

Pooled across Android, treatment looks better: 3.16% vs 2.90%, +9%, p = 0.01. Within each Android version, there is no difference:

- **5.1.4:** 1.16% vs 1.22% (p = 0.55)
- **5.3.2:** 4.51% vs 4.44% (p = 0.66)

Treatment lost mostly 5.1.4 users, who convert at only about 1.2%. That leaves treatment's Android group weighted toward 5.3.2 users, who convert at about 4.4%. Treatment's Android average goes up even though neither version improved.

If we compare treatment and control within each app version and weight by control's mix, the overall difference is **−0.002pp (CI −0.13 to +0.12)**, essentially zero. Caveat: the treatment Android users who remain may themselves be an unrepresentative subset, so the Android figures are not clean either.

### 5. Range of plausible overall effects [OBS, estimate]

We don't know how the missing 13,263 Android treatment users behaved, so the true overall effect can only be bounded under assumptions:

- **If they converted at zero** (for example, the page failed for them): treatment would be 5.41% vs 5.51%, **−1.9%**. Revenue per user would be −1.3%.
- **If they converted at control's rate for their app version:** treatment would be 5.51% vs 5.51%, **0.0%**. Revenue per user would be +0.6%.

Under neither assumption is there a positive conversion effect. The early, clean days (Sep 7–8, before the gap opened) show +0.11pp, p = 0.53. That is not significant, though two days of data is too little to say much.

### 6. Likely cause [HYP]

The data fits a defect in the new page on Android that gets worse over time and is worst on the older app version 5.1.4. Users hit by it either never get logged into the experiment, or the page crashes or fails to load for them. One possibility is a staged rollout or app-config change after Sep 8.

The CSV cannot tell apart "users silently not logged" from "users unable to check out". In the first case the business harm is unknown. In the second, the new page is actively losing Android sales.

**To confirm:** raw assignment/bucketing logs (did assigned users ever reach the page?), Android crash and error logs for 5.1.4 and 5.3.2 broken down by experiment arm, page-load telemetry, and the release/config change history around Sep 8–9.

## Conclusion [CON]

- The reported +3.6% lift is caused by Android treatment users dropping out of the data. It is not an effect of the new page.
- On iOS and web, where the experiment ran correctly, the new page performs the same as the current one for both conversion and revenue. Any true lift there is probably below about 2.4%.
- For Android the effect cannot be measured, and there are signs the new page may be broken there.

An independent check, run without seeing this analysis, reproduced all of these figures and reached the same verdict.

## Recommendations

1. **Do not ship the new checkout page on the basis of this test.** The evidence does not support a conversion increase, and on Android it may be causing harm.
2. **Investigate Android now.** Pull crash, error and assignment logs for app versions 5.1.4 and 5.3.2 in the treatment arm, starting from Sep 9. If the new page is failing on those versions, fix it before any rollout.
3. **If the team still wants the redesign,** re-run the test after the fix:
   - Set up automatic sample-ratio-mismatch alerts by platform and app version each day.
   - Count users at assignment, not at page render.
   - Size the test for the effect worth detecting. This test could already rule out lifts above about 2.4% on iOS and web, so a smaller effect would need more traffic or time.
4. **Shipping on iOS/web only is not justified on conversion grounds** (no measurable lift). It would only make sense for non-conversion reasons, such as maintainability or design consistency.
