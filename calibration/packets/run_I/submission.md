# Checkout page A/B test (2026-09-07 to 2026-09-20): results and recommendation

## Bottom line

- **Do not ship the new checkout page on the strength of this test.**
- The headline result looks like a win: conversion is up 3.6% relative (+0.20 percentage points, p = 0.003). That result is not real.
- The test is broken. The treatment group is missing about 13,300 Android users, mostly on the old app version 5.1.4.
  - Android 5.1.4 users convert far less than anyone else (about 1.2%).
  - With many of them missing from treatment, the treatment average goes up even though the page itself changed nothing.
- When users are compared like-for-like (same platform and app version), the new page shows **no measurable effect on conversion or revenue**.
- The missing users also point to a likely **defect in the new page on older Android builds**. That defect needs to be found before any rollout.

Tags used below: **[OBS]** means computed directly from the data, **[CON]** means a conclusion the evidence supports, and **[HYP]** means a plausible explanation that has not been tested.

## Data and method

- **The data:** `experiment_users.csv` has one row per user: 486,977 users, all unique IDs, no missing values. Assignment dates run from 2026-09-07 to 2026-09-20 (14 full days).
  - `converted` and `revenue` agree everywhere: no revenue without a conversion, and no conversion without revenue.
- **Segments:** platform and app version map one-to-one onto four segments: Android 5.1.4, Android 5.3.2, iOS 6.2.1 and web.
- **Method:** two-proportion z-tests for conversion and Welch t-tests for revenue per user.
  - I also used a *stratified estimate*: the treatment-vs-control gap measured inside each segment, then averaged using control's segment sizes as weights. This removes the effect of the groups having different segment mixes.
  - An independent check, using a regression with platform × version controls and also stratifying by date, gave the same answer.
- **Assumptions:**
  - "Conversion" means the `converted` flag, counted per assigned user.
  - The intended split was 50/50, as the brief says.
  - I have no logs of exposure, crashes or app releases, which limits how far the cause can be pinned down.

## Findings

### 1. The groups are not the size they should be (sample-ratio mismatch) [OBS]

Control has 250,131 users and treatment 236,846, a 51.4 / 48.6 split. The chance of a gap that large under a true 50/50 split is about 1 in 10^80 (χ² test).

| Segment | Control | Treatment | Treatment / control | Balanced? |
|---|---|---|---|---|
| Android 5.1.4 | 29,871 | 19,827 | 0.66 | No (−10,044 users) |
| Android 5.3.2 | 32,590 | 29,371 | 0.90 | No (−3,219 users) |
| iOS 6.2.1 | 87,534 | 87,834 | 1.00 | Yes (p = 0.47) |
| Web | 100,136 | 99,814 | 1.00 | Yes (p = 0.47) |

- **The shortfall is in treatment.** Control's Android 5.1.4 intake is steady at about 2,100 users a day for all 14 days. Treatment's intake falls.
- **It starts on 2026-09-09 and gets worse.** On Android 5.1.4, the treatment/control ratio was 0.98 and 1.02 on 09-07 and 09-08. It then fell steadily (0.89, 0.83, 0.77, …) and settled near 0.45 from 09-16 onward. On 5.3.2 it fell to about 0.84–0.91.

### 2. The headline lift comes from the mismatch, not from the page [CON]

| | Control | Treatment | Difference |
|---|---|---|---|
| Conversion, pooled | 5.513% | 5.710% | +0.197pp (+3.6%), p = 0.003 |
| Revenue per user, pooled | $3.76 | $3.92 | +$0.16, p = 0.002 |

Splitting the pooled difference into a *mix* part (treatment simply has fewer of the low-converting users) and a *rate* part (users actually converting more):

- **Mix effect** (control's segment rates applied to treatment's mix): **+0.198pp**, which is the entire headline.
- **Rate effect** (treatment's segment rates applied to control's mix): **−0.002pp**, 95% CI −0.13 to +0.12pp.
- **Revenue per user, stratified the same way:** +$0.02, 95% CI −$0.08 to +$0.12. Not significant.

The new page made no difference inside any segment:

| Segment | Control CR | Treatment CR | Difference | p |
|---|---|---|---|---|
| Android 5.1.4 | 1.22% | 1.16% | −0.06pp | 0.56 |
| Android 5.3.2 | 4.44% | 4.51% | +0.07pp | 0.66 |
| iOS | 6.93% | 6.80% | −0.13pp | 0.29 |
| Web | 5.90% | 6.00% | +0.10pp | 0.35 |
| **iOS + web (the two balanced segments)** | **6.383%** | **6.378%** | **−0.005pp** | **0.95** |

- **The cleanest comparison is iOS + web.** Those two segments are balanced and make up 77% of users, and they show no effect.
- **The 95% interval there is −0.16 to +0.15pp.** A lift bigger than about +2.4% relative is unlikely, but a smaller one cannot be ruled out.
- **Android pooled looks like +9%, but that is the same mix effect.** It disappears once Android is split by app version.
- **The Android numbers within each version should be treated with caution.** The treatment users who are still in the data may be a selected subgroup (for example, those for whom the page worked).

### 3. Why treatment is losing Android users [HYP]

This data can show *how* the result is distorted; it cannot prove *why* in the real world. The pattern fits these explanations:

- **H1:** the new page crashes, fails to load or redirects on older Android builds. The effect is strongest on 5.1.4 and partial on 5.3.2. A change around 09-09 (a page, SDK or config deploy) set it off or made it worse.
- **H2:** an assignment or logging bug in the treatment path on Android drops users from the experiment table without changing what they actually saw.

The difference matters:

- **Under H1,** real users were harmed. Conversions lost to crashes are invisible because those users were never recorded, so the true effect on Android could be negative.
- **Under H2,** it is only a measurement problem.

**What would settle it:** Android crash and ANR (app not responding) reports by version for the treatment page, release and config logs for 09-08/09, and raw assignment events compared with the logged experiment rows.

## Recommendation

1. **Do not ship on this result.** The +3.6% is an artifact. The best estimate of the true effect on conversion and revenue is roughly zero.
2. **Investigate the Android treatment loss first** (owners: the Android and experimentation-platform teams), using the evidence listed above. If H1 is confirmed, the new page must not reach Android 5.x users in its current state.
3. **Rerun the test after the fix**, with an automatic daily sample-ratio check in every platform × version segment. Raise an alert if a χ² test against 50/50 on the users assigned so far gives p < 0.001 (a chosen, conventional threshold).
   - This check would have caught the problem within a few days. By 09-11, the 5.1.4 shortfall was already about 1,000 users out of about 21,000.
   - To detect a lift of about 0.1pp (about 2% relative) with 80% power, plan for about 1.6 million users in total, roughly 815k per arm. At the current intake of about 35k users a day, that is far longer than two weeks. Alternatively, accept a larger minimum detectable effect.
4. **If the team wants to move faster:** the balanced iOS + web data gives no reason to expect a gain. Shipping there would be a product or design call, not one supported by conversion data.
