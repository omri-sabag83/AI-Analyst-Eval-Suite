# Checkout page A/B test (7–20 Sep 2026): readout

## Bottom line
**The new checkout page did not measurably increase conversion. Do not ship it on the strength of this test.**

The headline result looks like a win: conversion went from 5.51% to 5.71%, +3.6% relative, p = 0.003. That number is not trustworthy. About 13,000 treatment users on **older Android app versions are missing from the data**. Those users convert far below average, so losing them pushes the treatment average up even if the page does nothing. When I compare like with like (within each platform/app version, or only in the segments where the data is intact), the difference is essentially zero.

Recommendation: hold the launch, find out why old-Android treatment users are dropping out of the experiment, fix it, and re-run the test.

## 1. The headline result
| | Control | Treatment | Difference |
|---|---|---|---|
| Users | 250,131 | 236,846 | |
| Conversion | 5.513% | 5.710% | +0.20 pp (95% CI +0.07 to +0.33), p = 0.003 |
| Revenue per user | $3.76 | $3.92 | p = 0.002 |

## 2. The test failed its basic sanity check (sample ratio mismatch)
Users were supposed to be split 50/50. Instead treatment has **13,285 fewer users** than control. With samples this large, a gap like that has essentially zero chance of happening by luck (binomial p ≈ 10⁻⁸¹). Some treatment users are being lost from the data.

The loss is confined to particular segments:

| App version | Control | Treatment | Treatment share | Split looks OK? |
|---|---|---|---|---|
| Web (browser) | 100,136 | 99,814 | 49.9% | Yes (p = 0.47) |
| iOS 6.2.1 | 87,534 | 87,834 | 50.1% | Yes (p = 0.48) |
| Android 5.3.2 | 32,590 | 29,371 | 47.4% | **No** (p ≈ 10⁻³⁸) |
| Android 5.1.4 | 29,871 | 19,827 | 39.9% | **No** (p ≈ 0) |

The loss also **got worse during the test**. On 7–8 Sep the split was fine (each Android version about 50/50). By the second week, Android 5.1.4 treatment enrolled only about 950–1,000 users a day, against about 2,100 a day in control. Android 5.3.2 shows a smaller version of the same pattern. Web and iOS stayed at 50/50 every day.

This pattern points to something on older Android builds, specifically with the new page. For example, the new checkout could be crashing or failing to load on those builds, or the assignment/logging event might not fire, so those users never show up in the treatment data. I can't tell which from this dataset. Either way, the missing users are not random.

## 3. Why the missing users inflate the headline number
The older Android versions are the lowest-converting users in the test:

| Segment | Control conversion |
|---|---|
| Android 5.1.4 | 1.2% |
| Android 5.3.2 | 4.4% |
| Web | 5.9% |
| iOS 6.2.1 | 6.9% |

Treatment lost a disproportionate share of its 1.2%- and 4.4%-converting users. As a result its overall average is weighted toward iOS and web users, who would have converted more under either page. That mix shift alone produces the "lift".

## 4. Like-for-like comparisons show no effect
**Within each segment** (none of these is statistically significant):

| Segment | Control CR | Treatment CR | Difference (95% CI) | p |
|---|---|---|---|---|
| Web | 5.90% | 6.00% | +0.10 pp (−0.11, +0.31) | 0.35 |
| iOS 6.2.1 | 6.93% | 6.80% | −0.13 pp (−0.36, +0.11) | 0.29 |
| Android 5.3.2 | 4.44% | 4.51% | +0.07 pp (−0.25, +0.40) | 0.66 |
| Android 5.1.4 | 1.22% | 1.16% | −0.06 pp (−0.25, +0.14) | 0.56 |

**Clean segments only (web + iOS, 375k users, split 50.0/50.0, SRM p = 0.97):**
- Conversion: control 6.383%, treatment 6.378%. Difference −0.005 pp, 95% CI −0.16 to +0.15 pp, p = 0.95.
- Revenue per user: $4.35 vs $4.39, p = 0.53.

**Mix-adjusted estimate across all users:** I weighted each segment's treatment and control rates by the control group's segment mix. That gives treatment 5.511% vs control 5.513%, a difference of −0.002 pp. Once the mix shift is removed, the +0.20 pp lift is gone.

Average order value among buyers is also similar between groups in every segment (about $63–69), so revenue tells the same story as conversion.

## 5. What we can and can't conclude
- In the clean segments, the 95% interval rules out a lift larger than about +0.15 pp (roughly +2.4% relative). The test had about 80% power to detect a +3.5% relative lift there. So **any real effect is small at best**, and the most likely value is zero.
- For older Android, we have no trustworthy estimate. The surviving treatment users are a selected group. If the missing users are people for whom the new page broke, the true effect on those devices could be **negative**. Users who can't complete checkout don't convert.
- Assumptions: each row is one unique user (verified, no duplicate IDs). `converted`/`revenue` are measured the same way in both arms. There are no missing values, and revenue is non-zero only for converters, which is consistent. I treated `app_version` as the device/build segment (web rows are all "browser").

## Recommendations
1. **Do not ship based on this test.** The apparent +3.6% lift comes from data loss, not from the page. The valid comparison shows no improvement.
2. **Investigate the Android 5.1.4 / 5.3.2 issue first.** Check crash logs, checkout page load errors and assignment/exposure logging for the new page on those builds. The worsening from 7 to 20 Sep suggests the problem grew over time, for example a rollout or config change. If the new page breaks on old Android, that alone blocks a launch.
3. **Re-run after the fix**, with an automated sample-ratio check by platform and app version from day one. If ~3% relative is the smallest lift worth shipping for, plan for at least the same sample size as this test (~190k users per arm in good segments).
4. **If the team wants to ship anyway** for design or maintenance reasons, treat it as conversion-neutral, not a win. Limit it to web and iOS, where it shows no harm, and keep old Android builds on the current page until the issue is resolved.
