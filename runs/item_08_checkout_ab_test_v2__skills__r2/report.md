# Checkout page A/B test (7–20 Sep 2026): readout

## Bottom line
**Don't ship the new checkout page on the strength of this test.** The headline result looks like a win: conversion is 5.71% vs 5.51%, +0.20 pp, p = 0.003. That result is not valid. The treatment group is missing about 13,300 users, almost all of them on older Android app versions, and those users convert much less than average. Dropping them from treatment makes treatment look better than it is.

Where the randomisation held up (iOS and web, 77% of users), the new page does nothing measurable: 6.38% vs 6.38%, a difference of −0.005 pp with a 95% CI of [−0.16, +0.15] pp. The likeliest explanation for the missing Android users is that the new page breaks, or stops logging, on older Android builds. That needs fixing and checking before anyone considers a launch.

## 1. The headline (naive) result
| | Control | Treatment | Diff |
|---|---|---|---|
| Users | 250,131 | 236,846 | |
| Conversion | 5.513% | 5.710% | +0.197 pp, 95% CI [0.07, 0.33], p = 0.003 |
| Revenue per user | $3.76 | $3.92 | p = 0.002 |
| Average order value | $68.20 | $68.62 | |

## 2. Why the headline can't be trusted: sample ratio mismatch
Users were supposed to be split 50/50, but treatment holds only 48.6% of them. A chi-square test against 50/50 gives p ≈ 10⁻⁸⁰, so this is not chance. The shortfall sits entirely in the old Android builds:

| Segment | Control | Treatment | Treatment share | SRM p |
|---|---|---|---|---|
| Android 5.1.4 | 29,871 | 19,827 | **39.9%** | ≈0 |
| Android 5.3.2 | 32,590 | 29,371 | **47.4%** | 3e-38 |
| iOS 6.2.1 | 87,534 | 87,834 | 50.1% | 0.47 |
| Web (browser) | 100,136 | 99,814 | 49.9% | 0.47 |

- **It gets worse over time.** On 7–8 Sep the Android 5.1.4 split was even (about 2,100 users per arm per day). By 16–20 Sep treatment was getting only about 950–990 a day against about 2,100 in control. Android 5.3.2 shows the same pattern, less severely. Something in the treatment experience (a rollout, a crash, or a logging failure) is losing these users before they are recorded.
- **It biases the result in treatment's favour.** Android 5.1.4 users convert at about 1.2%, against a 5.5% average. Removing about 10,000 of them from treatment alone raises treatment's average without the page changing anyone's behaviour. This is a mix effect, not a real lift.

## 3. The valid comparison: no effect
Within each segment, users were compared only with users from the same segment. No segment shows a significant lift:

| Segment | Control CR | Treatment CR | Diff (pp) | 95% CI | p |
|---|---|---|---|---|---|
| Android 5.1.4 | 1.22% | 1.16% | −0.06 | [−0.25, 0.14] | 0.56 |
| Android 5.3.2 | 4.44% | 4.51% | +0.07 | [−0.25, 0.40] | 0.66 |
| iOS 6.2.1 | 6.93% | 6.80% | −0.13 | [−0.36, 0.11] | 0.29 |
| Web | 5.90% | 6.00% | +0.10 | [−0.11, 0.31] | 0.35 |
| **iOS + web (clean, balanced)** | **6.383%** | **6.378%** | **−0.005** | **[−0.16, 0.15]** | **0.95** |

- If each segment is weighted by its size, the overall effect is −0.002 pp. That is zero. The whole +0.20 pp headline comes from the composition problem.
- Revenue per user on iOS + web: $4.39 vs $4.35 (p = 0.53). No difference.
- iOS + web split by week: +0.16 pp in week 1 and −0.17 pp in week 2, neither significant. There is no sign of an effect that is building up over time.
- The clean comparison is large enough to rule out a lift bigger than about +0.15 pp (about +2.4% relative) on iOS and web.

The Android segment results are also less reliable, because the users who stayed in treatment are a selected group. If the missing users were the ones who hit a broken page, those who remain are the ones whose page worked.

## 4. What the missing users might mean
We can't see what happened to the about 13,300 missing treatment users. To bound it, assume they were real users who got the new page and did not convert, for example because it crashed. Treatment conversion would then be **5.41% vs 5.51% for control, a net loss**. The truth is probably somewhere between "no effect" and this bound. Either way, there is no evidence of a gain.

## Recommendations
1. **Don't ship now.** There is no evidence that the new page increases conversion or revenue. The apparent lift is an artefact of the sample ratio mismatch.
2. **Look into the new page on Android 5.1.4 and 5.3.2 first.** Check crash and error logs, the assignment and exposure logging, and any app release or config change around 9–13 Sep, when the losses started climbing. A checkout that fails for part of the user base is a launch blocker in its own right.
3. **If the team still wants the redesign**, for example for design or maintenance reasons, it looks neutral on iOS and web, so shipping it there would be low-risk. Keep it off old Android builds until the issue is fixed.
4. **Rerun the test after the fix**, with an automatic SRM check (overall and per platform/version) that alerts during the test. Size it for the smallest lift the business cares about: this test could detect lifts of about 0.15–0.2 pp.

## Assumptions and notes
- No duplicate users, no missing values, and revenue is consistent with `converted` (revenue > 0 exactly when converted = 1).
- "Conversion" means `converted` = 1 per assigned user, as recorded in the file. Users who are missing from the file can't be analysed directly. The bound in section 4 is an assumption, not a measurement.
- Tests are two-sided: z-tests for proportions and Welch t-tests for revenue, at α = 0.05. With four segments compared, a multiple-comparison correction would only make the segment results less significant.
