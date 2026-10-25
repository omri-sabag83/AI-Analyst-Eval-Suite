# Checkout page A/B test (7–20 Sep 2026): readout

## Bottom line
**The new checkout page did not increase conversion, so it should not ship on the strength of this test.**
The headline result looks like a significant win: 5.71% vs 5.51%, +3.6% relative, p = 0.003. But that result comes from a broken experiment, not from the page. About 13,300 treatment users are **missing from the data**, almost all of them on older Android app versions. Those users convert much less than average, so losing them pushes treatment's average up on its own. When users are compared like for like, the lift is **zero**: −0.002 pp, 95% CI −0.13 to +0.12 pp.

There is also a probable bug in the new page on Android 5.1.4 and 5.3.2. It needs fixing before any re-test.

## 1. The randomisation is broken (sample ratio mismatch)
With a 50/50 split, both groups should be close to 243,500 users. Instead:

| | Control | Treatment | SRM test p-value |
|---|---|---|---|
| All users | 250,131 | 236,846 | 8 × 10⁻⁸¹ |
| Web (browser) | 100,136 | 99,814 | 0.47 (balanced) |
| iOS 6.2.1 | 87,534 | 87,834 | 0.47 (balanced) |
| Android 5.3.2 | 32,590 | 29,371 | 3 × 10⁻³⁸ |
| Android 5.1.4 | 29,871 | 19,827 | ≈ 0 |

- The whole shortfall is on **Android 5.1.4** (about 10,000 users missing, a third of the treatment arm for that version) and **Android 5.3.2** (about 3,200 missing). Web and iOS are perfectly balanced.
- The shortfall **grows over time**. On 7–8 Sep the 5.1.4 groups were equal (4,234 users each). From 9 Sep treatment shrinks steadily, down to roughly 45% of control from 16 Sep onwards (for example 940 vs 2,097 on 16 Sep). Android 5.3.2 shows a milder version of the same pattern. Something changed around 9 Sep, such as an app or page release, a logging change, or a crash, that stopped some old-Android treatment users from being recorded or from reaching the page.

## 2. Why this creates a fake lift
The missing users come from the lowest-converting segments:

| Segment | Control conversion |
|---|---|
| Android 5.1.4 | 1.2% |
| Android 5.3.2 | 4.4% |
| iOS | 6.9% |
| Web | 5.9% |

Treatment has lost about a third of its 1.2%-converting users, so its mix leans towards higher-converting iOS and web users. That raises its average conversion even if the page has no effect at all. This is a composition (Simpson's paradox) effect.

## 3. Like-for-like comparison: no effect anywhere
Treatment minus control conversion, with 95% confidence intervals:

| Segment | Control | Treatment | Difference (pp) | p |
|---|---|---|---|---|
| Web | 5.90% | 6.00% | +0.10 [−0.11, +0.31] | 0.35 |
| iOS | 6.93% | 6.80% | −0.13 [−0.36, +0.11] | 0.29 |
| Android 5.3.2 | 4.44% | 4.51% | +0.07 [−0.25, +0.40] | 0.66 |
| Android 5.1.4 | 1.22% | 1.16% | −0.06 [−0.25, +0.14] | 0.56 |
| **Web + iOS (clean, balanced)** | 6.38% | 6.38% | **−0.01 [−0.16, +0.15]** | 0.95 |
| **Stratified by version (control weights)** | | | **−0.002 [−0.13, +0.12]** | |

- No segment shows a significant lift. The point estimates go both ways.
- Web + iOS has no sample problem and about 375,000 users. That gives 80% power to detect roughly a 0.22 pp (3.5% relative) lift, which is about the size of the headline claim. The estimate there is flat. If the page has any real effect, it is much smaller than the reported +3.6%.
- Day-by-day differences on web + iOS swing between about −0.6 and +0.5 pp around zero, with no upward trend.
- Revenue tells the same story. Revenue per user is higher for treatment overall (p = 0.002) but flat within segments. For example, web + iOS is 4.39 vs 4.35, p = 0.53. Order value among converters is about the same in both groups (around 67–69).

## 4. The Android problem may be real harm, not just a data gap
The data cannot tell us what happened to the ~13,300 missing treatment users. There are two possibilities:
- **Logging/assignment bug.** Users saw the page but were not recorded. In that case the segment estimates above are unbiased and the answer is "no effect".
- **Page failure.** The new checkout crashed or failed to load on old Android versions, so users dropped out before being logged. In that case the true effect for those users is *negative*: they could not check out. The surviving treatment users on 5.1.4 would also be a selected, non-representative group.

In both cases the test does not support shipping. In the second case, shipping would hurt Android users on older versions.

## Assumptions
- Each row is a unique user; there are no duplicate IDs or missing values. Assignment was meant to be 50/50 as stated.
- Platform and app version were recorded at assignment and are not affected by the treatment. This holds for web and iOS, where counts are balanced.
- The headline revenue figure includes non-converters as 0.

## Recommendations
1. **Do not ship based on this test.** The apparent +3.6% lift comes from the sample ratio mismatch. On clean, balanced traffic the effect is zero.
2. **Investigate the Android 5.1.4 / 5.3.2 treatment path**, starting with what changed around 9 Sep. Check crash logs, page-load and exposure events, and whether the assignment event fires when the new page loads on those versions.
3. **Fix the problem and re-run the test**, with an automatic SRM check (overall and by platform/version) that stops or flags the test early. If the business wants to detect lifts below about 3% relative, size the test for that.
4. If there is a non-conversion reason to adopt the new design (maintainability, brand), it could be rolled out to web and iOS on the basis that it is *neutral*, not better. It must not reach old Android versions until the issue is fixed.
