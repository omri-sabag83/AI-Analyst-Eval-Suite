# Customer churn drivers: assessment, 2023–2024

## Bottom line

1. **The data does not show that retention has deteriorated.** Churn *counts* have risen steeply (recorded churn events went from 6 in Q1 2023 to 251 in Q4 2024). But the customer base grew just as fast: new subscriptions per quarter went from 31 to 2,069. Measured as a rate, the share of each subscription cohort that churns is flat at about 8–11% (2023 cohorts were, if anything, higher). The one sharp jump, in Q4 2024, comes from how end dates are recorded at the end of the extract. It is not a change in customer behaviour.
2. **I could not find any driver of churn in this data.** I tested plan tier, seats, trial status, industry, country, referral source, billing frequency, auto-renew, upgrades and downgrades, support volume, response and resolution times, CSAT, escalations, product usage, errors and beta-feature use. None of them separates churners from retained customers reliably. A machine-learning model given all of these predicts churn no better than a coin flip (cross-validated AUC 0.51).
3. **The three churn records disagree with each other.** The account churn flag, the subscription end dates and the churn-event log identify largely different customers. The stated churn reasons are spread evenly across six categories, and the free-text feedback is statistically unrelated to the reason code.

**Recommendation:** don't fund a large churn-reduction programme on the basis of this data. It neither shows a problem getting worse nor points to a cause to target. Fund a small effort first to fix churn measurement (definition, capture of reasons, exit data), then look again in 1–2 quarters. Details are at the end.

---

## 1. Has retention deteriorated?

### What leadership is likely seeing
| Quarter | Recorded churn events | Subscriptions ended | New subscriptions started |
|---|---|---|---|
| 2023 Q1 | 6 | 0 | 31 |
| 2023 Q2 | 11 | 2 | 106 |
| 2023 Q3 | 19 | 2 | 203 |
| 2023 Q4 | 37 | 14 | 326 |
| 2024 Q1 | 54 | 27 | 472 |
| 2024 Q2 | 92 | 37 | 686 |
| 2024 Q3 | 130 | 80 | 1,107 |
| 2024 Q4 | 251 | 324 | 2,069 |

Raw churn counts rose about 40-fold. Over the same period the subscription base grew more than 60-fold, so the counts mostly reflect growth.

### Churn as a rate
- **Monthly churn per active subscription-month** (exposure-adjusted) was about **0.9–1.2% in every quarter from Q4 2023 to Q3 2024**. Earlier quarters were similar but based on very few subscriptions. Revenue-weighted (MRR) churn shows the same pattern, at roughly 0.7–1.0% a month.
- **Share of each start cohort that has ever churned:** 19% (2023 Q1, n=31), 10%, 16%, 11% (2023 Q2–Q4), 9%, 9%, 8%, 10% (2024 Q1–Q4). There is no upward trend.
- **Accounts:** the share of accounts flagged as churned falls from about 25% for 2023 signups to about 19% for 2024 signups. That is what you'd expect when the older accounts have simply been around longer. It is not a sign of deterioration.
- **Once subscriptions mature, their churn is stable.** Subscriptions older than 180 days churned at about 0.6–1.1% a month in every quarter, including Q4 2024.

### The Q4 2024 spike is an artifact of the data
Q4 2024 shows monthly churn of about 3% (MRR-weighted about 3.7%). Nearly all of it comes from subscriptions ending within 30 days of starting, mostly in December. Three things show this is a recording artifact:
- About 10% of every cohort has an end date, whether the subscription was observed for 2 years or 2 weeks. Real churn would build up with exposure time.
- Where an end date exists, it falls evenly between the start date and 31 Dec 2024 (median 49% of the way through the available window). This holds for every cohort.
- So subscriptions started in December that "churn" can only do so within days, which inflates early-life churn at the end of the extract.

The cause could be the way the extract was built, a backfill of end dates, or a genuine end-of-year cleanup. Someone who owns the billing system needs to confirm which. Either way, Q4 2024 should not be read as a behavioural shift until that is checked. Even if it is genuine, it is a single quarter, it affects only brand-new subscriptions, and no customer attribute explains it: tier, trial, billing, industry, country and referral source all sit within 6–10%.

## 2. What is driving churn?

### Customer and commercial attributes
Churn rates on the account churn flag (overall 22%):
- **Plan tier:** Basic 22.0%, Pro 21.9%, Enterprise 22.1% (p≈1.0)
- **Trial vs paid:** 25.8% vs 21.1% (p=0.39)
- **Country:** no significant difference (p=0.66)
- **Seats, MRR, billing frequency, auto-renew, upgrade and downgrade history:** no significant difference (all p>0.15)
- **Industry:** DevTools churned at 31% against 16–22% for the other industries (p=0.015 in a multivariate model). I tested around 30 factors, so one result at this level is expected by chance. It also does not hold up on the other two churn measures: DevTools subscription churn is 10.8% against 8.4–10.2% elsewhere (p=0.31), and its churn events per account are 1.26 against 1.14–1.25. **I treat this as unconfirmed.**
- **Referral source:** event-sourced accounts 30% and partner-sourced 15% (overall p=0.08). This is not significant and is also not confirmed on the other measures.

### Support experience
Churned and retained accounts look the same: about 4 tickets each, 35–36 hours to resolve, 85–90 minutes to first response, CSAT about 4.0 out of 5, 4–6% of tickets escalated. None of these differences is significant (all p>0.1).

### Product usage
At both account and subscription level, churners and retained customers have the same number of usage records, usage counts, session duration, error rates (about 0.55 per record), feature breadth and beta-feature share (all p>0.08).

### Stated churn reasons
The 600 churn events split evenly: features 114, support 104, budget 104, unknown 95, competitor 92, pricing 91. No reason dominates, and the mix does not change over time. The free-text feedback ("too expensive", "missing features", "switched to competitor") is **unrelated to the reason code** (χ² p=0.95). For example, events coded "support" are as likely to say "too expensive" as anything else. **Neither field can be used to target spending as currently captured.**

### Multivariate check
- A logistic regression on all of these factors explains about 5% of the variation in churn (pseudo-R² 0.05).
- A random forest using all account, support, usage and subscription features scores a cross-validated AUC of **0.51**, which is no better than random.

## 3. Data quality problems that limit any conclusion
- **The three churn definitions disagree:**
  - 110 accounts carry `churn_flag = True`.
  - 352 accounts have at least one churn event.
  - 312 accounts have at least one ended subscription.
  - Among flagged accounts, 68% have a churn event. Among *unflagged* accounts, 71% do. The flag and the event log are essentially unrelated.
- **There are more churn events than accounts that could churn:** 600 events across 352 accounts, up to 5 per account. Only 61 are marked as reactivations. That suggests events are logged per subscription or per action, not per lost customer.
- **Subscription end dates** follow the artifact pattern described in section 1.
- **Smaller issues:** 21 duplicate `usage_id`s in feature usage, and 41% of support tickets have no satisfaction score.

## Assumptions
- I treated 31 Dec 2024 as the end of observation. Subscriptions with no end date are active (censored) at that point.
- I treated an ended subscription (`end_date` present, which matches `churn_flag` exactly) as subscription churn. I used the account `churn_flag` and churn events as alternative churn measures and checked findings against all three.
- Statistical tests are Mann-Whitney (numeric), chi-square (categorical), logistic and Poisson regression, and random forest. Unless noted, I used p<0.05 without adjusting for multiple comparisons, which is generous towards finding drivers.

## Recommendations
1. **Hold off on a large retention spend.** There is no evidence of deterioration and no identified driver, so any programme would be untargeted and its impact could not be measured.
2. **Fix churn measurement first** (low cost, about one quarter):
   - Agree one definition of churn. I suggest an account counts as churned when all its paid subscriptions have lapsed for 30+ days. Measure gross and net revenue retention alongside it.
   - Rebuild the account `churn_flag` and the churn-event log from that definition, and record one event per lost customer.
   - Have the billing or data owner explain the end-date pattern, especially the December 2024 cluster of subscriptions ending within days of starting.
   - Make reason capture mandatory and consistent: one primary reason from a fixed list, with free text that must be consistent with it. Consider a short exit interview for accounts above an MRR threshold.
3. **Report retention as rates and cohorts, not counts.** Use monthly logo and MRR churn per active base, and cohort survival curves. This avoids the growth effect that probably caused the current concern.
4. **Low-cost hypotheses to watch, not fund yet:**
   - higher churn in DevTools accounts and event-sourced accounts
   - early-life churn in the first 30 days, where hazard is about 3–5× that of mature subscriptions in every period

   Tracking these after the data is fixed will show whether they are real. Early-life (onboarding) churn is the most plausible place for a future intervention.
5. **Reassess in 1–2 quarters** with the cleaned data before deciding on a funded response.
