# Customer churn: has retention deteriorated, and what is driving it?

## Bottom line

1. **Retention has not been getting steadily worse for two years.** Recorded churn rose from 6 events in Q1 2023 to 251 in Q4 2024. Until mid-2024 that rise was almost entirely because there were more subscriptions to cancel. Per active subscription, the cancellation rate stayed flat at about 3% per quarter from Q4 2023 to Q3 2024.
2. **There has been a real, recent deterioration, starting around August 2024.** Brand-new subscriptions are being cancelled within their first 30 days far more often:
   - under 1% of each monthly start cohort through July 2024;
   - about 3–4% for the August–October 2024 cohorts;
   - 7.7% for the November 2024 cohort.

   As a result, Q4 2024's cancellation rate per active subscription was about 2.8 times the Q1–Q3 2024 rate. Subscriptions older than 90 days cancelled at an unchanged rate throughout.
3. **No customer attribute or behaviour in the data explains churn.** Plan tier, seats, industry, country, referral source, trial status, billing frequency, auto-renew, support load, satisfaction scores and product usage or errors all have no meaningful link to churn. The recent spike is spread evenly across every segment.
4. **The company's churn data is not fit for steering a funding decision as it stands.** Its three churn records (the churn flag on accounts, the churn-events log, and subscription end dates) contradict each other. None of the 500 accounts has actually stopped being a customer.

**Recommendation:** do not fund a broad, segment-targeted retention programme. The data gives no segment to target. Fund two smaller things first:

- an urgent look at what changed for new subscriptions from August 2024 onwards (onboarding, provisioning, billing or contract handling, sales practices);
- fixing the churn definition and data.

---

## Data and method (read first)

- **Extracts:** 500 accounts, 5,000 subscriptions (about 10 per account), 25,000 feature-usage rows, 2,000 support tickets and 600 churn events. Dates run from January 2023 to 31 Dec 2024.
- **Grain:** most rates here are per **subscription**, with exposure measured in active subscription-days. Raw counts are always shown next to rates.
- **Strong growth:** subscription starts went from 31 in Q1 2023 to 2,069 in Q4 2024, so raw churn counts were bound to rise. Rates have to be compared on exposure.
- **Edge of the extract:** December 2024 is the last month. Recent cohorts have short follow-up, which, if anything, *understates* their early-cancellation rate.

### Data-quality problems that change how to read "churn"

- **The three churn sources disagree:**
  - `accounts.churn_flag` marks 110 of 500 accounts (22%) as churned.
  - `churn_events` records events for 352 accounts (70%). Of these, 277 are *not* flagged as churned, and 35 flagged accounts have no event at all.
  - Subscription end dates record 486 ended subscriptions.
- **No account has actually left.** Every account, including all 110 flagged as churned, still has at least one active subscription at 31 Dec 2024. 81% of accounts with a churn event started a new subscription after their last event.
  - So "churn" here means a subscription ending (contraction or churn on one product line), not loss of the customer.
  - It is also possible that the extract includes only current customers. If so, account-level retention cannot be measured from it at all.
- **Churn reason codes are unreliable.** `reason_code` has no relationship with `feedback_text`. For example, "pricing" events are as likely to say "missing features" as "too expensive". Reasons are spread almost evenly across six codes, so they cannot rank causes.
- All figures below are **within this extract**, not population rates.

---

## Finding 1: The cancellation rate was stable until mid-2024 [OBS]

Subscription cancellations per 1,000 active subscription-days:

| Quarter | Cancellations | Active sub-days | Rate per 1,000 sub-days | ≈ % of active subs per quarter |
|---|---|---|---|---|
| 2023 Q4 | 14 | 43,982 | 0.32 | 2.9% |
| 2024 Q1 | 27 | 77,617 | 0.35 | 3.2% |
| 2024 Q2 | 37 | 127,874 | 0.29 | 2.6% |
| 2024 Q3 | 80 | 204,823 | 0.39 | 3.6% |
| **2024 Q4** | **324** | **325,588** | **1.00** | **9.1%** |

Q1–Q3 2023 have 0–2 cancellations each, which is too few to estimate a rate.

- Monthly rates show the rise starting in August 2024: July 0.29, August 0.41, September 0.45, October 0.63, November 0.70, December 1.50.
- At the Q1–Q3 2024 rate, Q4 2024 would have had about 114 cancellations instead of 324.
  - Growth in subscriptions accounts for about a quarter of the rise in Q4 counts.
  - A genuinely higher rate accounts for about three-quarters.
- **The churn-events log tells a consistent story at subscription grain.** Events per 1,000 subscription-days ran 0.84, 0.70, 0.72, 0.64 and 0.77 from Q4 2023 to Q4 2024.
- **Per account, events look like they are steadily rising** (2.1 → 5.9 per 1,000 account-days). That is because each account holds more and more subscriptions: active subscriptions per account went from 1.3 to 9.7.
  - This is why someone looking at churn events per customer would conclude that retention is deteriorating.
  - On a like-for-like basis it is not, apart from the late-2024 spike.

## Finding 2: The late-2024 deterioration is in brand-new subscriptions [OBS]

Cancellation rate per 1,000 sub-days, by subscription age:

| Quarter | 0–30 days old | 31–90 days | 91+ days |
|---|---|---|---|
| 2024 Q1 | 0.37 (5) | 0.36 (8) | 0.33 (14) |
| 2024 Q2 | 0.15 (3) | 0.31 (10) | 0.32 (24) |
| 2024 Q3 | 0.65 (20) | 0.48 (23) | 0.29 (37) |
| **2024 Q4** | **3.27 (176)** | **1.03 (75)** | **0.37 (73)** |

Counts of cancellations are in brackets.

Cohort view, as a check that does not depend on the exposure method: the share of each month's new subscriptions cancelled within 30 days.

| Start month | New subs | Cancelled ≤30 days | % |
|---|---|---|---|
| Feb–Jul 2024 (each month) | 152–330 | 0–3 | 0–1.2% |
| Aug 2024 | 337 | 9 | 2.7% |
| Sep 2024 | 440 | 16 | 3.6% |
| Oct 2024 | 504 | 18 | 3.6% |
| Nov 2024 | 612 | 47 | 7.7% |

- This is a **change in the rate within each age band, not a change in mix**. The rise is not just because more subscriptions are new; mature subscriptions are unaffected.
- It is **not concentrated in any segment**. Q4 rates reached 0.9–1.06 per 1,000 sub-days in every plan tier, for trial and non-trial, annual and monthly billing, and with or without auto-renew. Early cancellations mirror the mix of new subscriptions by industry, country and referral source.
- **Scale (estimate):** subscriptions ending in Q4 2024 carried about $0.87M of MRR, against about $10.2M of MRR still active. Roughly two-thirds of the Q4 cancellations exceed the earlier baseline rate.

**Possible causes [HYP], not testable with these extracts:**
- a change in onboarding or provisioning for new subscriptions from August 2024;
- a change in sales or contracting practice, such as more speculative add-on subscriptions;
- a billing or payment failure on first invoice;
- a system or data change in how subscriptions are opened and closed, such as plan changes recorded as a cancel plus a new subscription.

The last is plausible because every account with a cancelled subscription still has active ones. Confirming any of these needs a release and process change log, first-invoice and payment outcomes, and whether a cancelled subscription was replaced by another one at the same account.

## Finding 3: No customer attribute or behaviour explains churn [CON]

Two levels were tested.

**Account level, using `churn_flag`.** Churn rates were the same across:
- plan tier: Basic 22.0%, Pro 21.9%, Enterprise 22.1%;
- trial status, seats, number of support tickets, escalations, first-response and resolution times, satisfaction score;
- feature usage volume and duration, error counts, beta-feature use, MRR, billing frequency, auto-renew, upgrades and downgrades.

All individual tests gave p > 0.05. A multivariable logistic model has no explanatory power (likelihood-ratio p = 0.37).

**Subscription level, with exposure.** A Poisson model of cancellations per sub-day (5,000 subscriptions) found no significant factor among plan, billing, auto-renew, trial, upgrade or downgrade, industry, seats and error rate.

- DevTools accounts look worse at account level (31% flagged, against 16–22% for other industries, p = 0.07 across five industries). This does not replicate at subscription level (0.64 against an overall 0.60 per 1,000 sub-days), so treat it as noise.
- **Caveat:** "no driver found" covers only the variables available. Price changes, competitor activity, product releases and contract terms are not in the data.

---

## Recommendations

1. **Investigate the August–December 2024 rise in early cancellations, now.** It is the one real deterioration in the data, and it is growing month by month.
   - Pull a sample of subscriptions cancelled within 30 days since August 2024.
   - For each, check whether it was replaced by another subscription at the same account (a re-plan rather than a loss), first-invoice and payment status, onboarding completion, and which team or channel created it.
   - Overlay the timeline of product, pricing and process changes around July–August 2024.
2. **Fix the churn definition before funding a retention programme.**
   - Agree one definition: customer churn (no active subscription) versus subscription or revenue churn.
   - Reconcile `churn_flag`, `churn_events` and subscription end dates to it.
   - Make reason codes mandatory and consistent with the customer's feedback.
   - Track net revenue retention and account-level logo retention as the leadership metrics.
3. **Don't fund segment-targeted retention spending** (by plan tier, industry, support or usage) on this evidence. Nothing in the data shows that any segment or behaviour churns more.
4. **Re-measure in Q1 2025** with the early-cancellation cohort metric (share of new subscriptions cancelled within 30 days by start month). This tells you whether the fix works and whether the rise is still accelerating.

## How this was checked

- **Rigor review:** after a rigor review, I added exposure-based rates, separated rate from mix by subscription age, separated the stable baseline from the recent incident, and added a cohort-based re-check.
- **Independent verification:** an independent re-computation from the raw files reproduced the stable baseline, the early-cancellation cohort rates and the flat rate for mature subscriptions. It corrected one earlier draft statement: Q4 2024's increase is mainly a higher rate, not subscription growth. The report above reflects that correction.
