# Checkout page A/B test (2026-09-07 to 2026-09-20): readout

## Bottom line

- **On the raw numbers the new page looks like a win, but that result can't be trusted.** Treatment converts at 5.71% and control at 5.51%: +0.20 pp, or +3.6% relative, with p = 0.003. Revenue per user is also up 4.2%.
- **The test is broken.** The 50/50 split didn't hold. Treatment has about 13,300 fewer users than control (236,846 vs 250,131). The chance of a gap this size under a true 50/50 split is about 1 in 10^80 (p ≈ 10⁻⁸⁰).
- **All of the missing users are treatment users on older Android app versions (5.1.4 and 5.3.2).** Those users convert much less often than average, so losing them from treatment pushes treatment's conversion rate up. The "lift" is this change in user mix, not an effect of the new page.
- **When we compare like with like, the new page has no measurable effect.** This holds within every platform and app version, and in the segments the problem didn't touch:
  - iOS + web: −0.005 pp (95% CI −0.16 to +0.15 pp), p = 0.95.
  - All users, adjusted for app version: −0.002 pp (95% CI −0.13 to +0.13 pp).
- **Recommendation: don't ship on the strength of this test.**
  1. First find out why treatment users on old Android versions are missing. It's probably a crash, a failed page load or broken event logging in the new page on those versions.
  2. Fix it, then re-run the test, or at least re-read it after the fix.
  3. If the company wants to ship anyway, the best case supported by this data is "no change in conversion". Even then, it must not go out to Android 5.x until the defect is understood.

## Evidence

### 1. Sample ratio mismatch (SRM), traced to old Android versions

| App version (platform) | Control | Treatment | Treatment share | p (vs 50%) |
|---|---|---|---|---|
| browser (web) | 100,136 | 99,814 | 49.9% | 0.47 |
| 6.2.1 (iOS) | 87,534 | 87,834 | 50.1% | 0.48 |
| 5.3.2 (Android) | 32,590 | 29,371 | 47.4% | <1e-37 |
| 5.1.4 (Android) | 29,871 | 19,827 | **39.9%** | ≈0 |

- Web and iOS are split 50/50, exactly as designed.
- On Android 5.1.4, about 10,000 treatment users are missing. On Android 5.3.2, about 3,200 are missing.

The problem started partway through the test and got worse:

- **Sept 7–8:** Android 5.1.4 is balanced (2,114 vs 2,082 and 2,120 vs 2,152), and the overall split is fine.
- **From Sept 9:** treatment counts on 5.1.4 fall steadily, to about 950 per day against about 2,100 in control by Sept 16–20. The 5.3.2 version shows a smaller version of the same decline.
- **Overall:** the daily treatment share falls from 49.6% to 47.4%.

This pattern points to something that changed around Sept 9 in how the treatment page behaves or is logged on older Android builds. Examples would be a release, a config change or a CDN change. It does not look like random noise.

Control is unaffected, so the issue is specific to the new page.

### 2. Why the imbalance creates a fake lift

| Segment | Control conversion rate |
|---|---|
| Android 5.1.4 | 1.2% |
| Android 5.3.2 | 4.4% |
| Web | 5.9% |
| iOS | 6.9% |

- Android 5.1.4 is the lowest-converting segment by a wide margin.
- Removing about a third of those users from treatment, but not from control, raises treatment's average conversion rate even if the page does nothing.

### 3. Like-for-like comparisons show no effect

Conversion rate:

| Segment | Control | Treatment | Difference (95% CI) | p |
|---|---|---|---|---|
| **All users (raw, biased)** | 5.51% | 5.71% | +0.20 pp (+0.07, +0.33) | 0.003 |
| Web | 5.90% | 6.00% | +0.10 pp (−0.11, +0.31) | 0.35 |
| iOS 6.2.1 | 6.93% | 6.80% | −0.13 pp (−0.36, +0.11) | 0.29 |
| Android 5.3.2 | 4.44% | 4.51% | +0.07 pp (−0.25, +0.40) | 0.66 |
| Android 5.1.4 | 1.22% | 1.16% | −0.06 pp (−0.25, +0.14) | 0.55 |
| **iOS + web (clean segments)** | 6.38% | 6.38% | −0.005 pp (−0.16, +0.15) | 0.95 |
| **Adjusted for app version, all users** | | | −0.002 pp (−0.13, +0.13) | 0.98 |
| First two days only (before the problem) | 5.51% | 5.62% | +0.11 pp (−0.23, +0.44) | 0.53 |

Revenue per user tells the same story:

- Raw: +$0.16 per user (+4.2%), p = 0.002.
- iOS + web: +$0.04 (95% CI −$0.08 to +$0.16), p = 0.53.
- Adjusted for app version: +$0.02 (95% CI −$0.08 to +$0.12).

Among users who converted, the average order is almost the same in both groups ($68.20 control vs $68.62 treatment).

How to read the clean segments:

- The iOS + web comparison covers about 375,000 users with an intact 50/50 split.
- Its confidence interval rules out a true lift bigger than about +0.15 pp, or roughly +2.4% relative.
- So if the new page has any positive effect, it is small. It is clearly not the +3.6% the raw numbers suggest.

## Assumptions and caveats

- **Data checks:** each user ID appears once; there are no missing values; revenue is positive exactly when `converted` = 1.
- **The adjusted Android figures carry an extra assumption.** The version-adjusted estimate treats the treatment users we *do* see on old Android as representative of all treatment users on those versions. That is probably optimistic. If the new page crashed or failed to load for the missing users, they likely couldn't check out at all, and the page's real effect on them is negative. We can't measure that, because those users aren't in the data.
- **What we don't know:** the data doesn't tell us whether the missing users were never exposed, were exposed but not logged, or had a broken experience. Engineering needs to answer that using client crash reports and logs for treatment on Android 5.1.4 and 5.3.2 from around Sept 9 onward.

## Recommendations

1. **Don't ship based on this test.** The significant headline result comes entirely from the sample imbalance.
2. **Investigate the new page on Android 5.1.4 and 5.3.2:**
   - crash rates and page-load failures;
   - assignment and exposure logging;
   - anything deployed around Sept 8–9.
3. **Fix it and re-run.** Monitor the sample ratio every day, by platform and app version, with an automatic alert when the split drifts.
4. **Plan the re-test sample size.** The clean data suggests any real effect is small (at most about +2% relative). Size the next test so it can detect an effect of about 1–2% relative, or decide in advance that "no worse than control" is good enough to ship for design or maintenance reasons.
5. **If leadership wants to ship now anyway:** roll out to web and iOS only, where the data shows no harm. Hold back Android 5.x until the defect is fixed, and present the rollout as neutral, not as a +3.6% gain.
