# Customer churn: has retention deteriorated, and what is driving it?

## Summary

1. **Retention has worsened, but mostly in the second half of 2024 and especially Q4 2024. It has not been declining steadily for two years.** Part of the rise in raw churn counts comes from the customer base growing about 150-fold in active subscriptions. After adjusting for the size of the base:
   - Subscription churn held at about 1% per month from 2023 through mid-2024. It rose to about 2% in Oct–Nov 2024 and 5% in Dec 2024.
   - Churned revenue (MRR) was about 2% per quarter through Q3 2024. It jumped to **7.9% in Q4 2024**: $872k of the $1.13M MRR that ended in 2024 ended in Q4.
   - The churn-events log shows an earlier and steadier rise. The share of accounts with a churn event in a quarter went from about 10% (H1 2023) to 18% (Q1 2024) and then 36% (Q4 2024).
2. **None of the recorded customer, product or support attributes explains churn.** I tested plan tier, billing frequency, auto-renew, trial status, upgrades and downgrades, seats, MRR, industry, country, referral source, feature usage, error rates, beta-feature use, ticket volume, CSAT, escalations, and response and resolution times. Churners and non-churners look the same on all of them. The one strong pattern is timing: **subscriptions started in late 2024 churn much faster early in their life than earlier ones.** In the Dec 2024 starts, 6% ended within 7 days, compared with about 1% or less for starts before Q3 2024.
3. **The recorded churn reasons cannot be used.** The six reason codes are almost evenly split (15–19% each), with "unknown" at 16%, and the mix hardly changed between periods. The reason code and the free-text feedback on the same event disagree at random.
4. **The data itself has serious integrity problems** (details below). The three sources of "churn" disagree with each other, and the usage and ticket tables are not correctly dated against the accounts and subscriptions they belong to. This is a major reason no driver can be found. It also limits how far any of these numbers can be trusted.

**Recommendation:** Don't fund a broad retention programme aimed at one assumed cause (for example pricing or support). Nothing in this data supports picking one. Instead, fund three things: (a) a fast investigation of what changed in H2/Q4 2024 for new subscriptions; (b) fixing the churn data so drivers can actually be measured; (c) a small, controlled early-life (first 30 days) retention test, since that is where the new churn is concentrated.

---

## Data and definitions

Five extracts, Jan 2023 – Dec 2024 (all tables end on 2024-12-31): 500 accounts, 5,000 subscriptions, 600 churn events, 2,000 support tickets and 25,000 feature-usage rows.

### Data-quality issues (read these before the findings)

| Issue | Evidence | Consequence |
|---|---|---|
| Three inconsistent definitions of churn | 110 accounts have `churn_flag = True`. 352 accounts have at least one churn event, and 277 of those have `churn_flag = False`. 35 flagged accounts have no churn event at all. **No account has ended all of its subscriptions**, and flagged churned accounts still hold about 9 open subscriptions on average. | It's unclear what "churned customer" means. I report each measure separately rather than pick one. |
| Churn events don't line up with subscription ends | Only 47 of 600 churn events fall within 7 days of a subscription ending on the same account. | The events log and the billing data describe different things. |
| Many subscription "ends" are plan changes | 215 of 486 ended subscriptions (44%) have a new subscription on the same account starting within 7 days. | Subscription churn overstates real loss of customers. |
| Usage data is mis-dated | 77% of usage rows are dated *before* their subscription started. Usage volume is flat at about 1,000 rows a month while active subscriptions grew 150-fold. | Usage can't be reliably tied to a subscription's life, so any "low usage causes churn" test is compromised. |
| Ticket data is mis-dated | 54% of tickets are dated *before* the account signed up. Volume is flat at about 85 tickets a month. | Same problem for support-driven churn. |
| Reason codes are unreliable | Reason code and free-text feedback are independent of each other (e.g. "pricing" events are as likely to say "missing features" as "too expensive"). 25% of feedback is blank. | Stated reasons can't tell us what drives churn. |
| Last-day effect | 24 subscriptions end exactly on 2024-12-31, about 4× the daily average. | Probably a small extract-boundary effect. Removing them doesn't change the Q4 conclusion. |

**Assumptions.** A subscription has churned if it has an `end_date`. Subscriptions still open on 2024-12-31 are treated as censored, not retained. Churn rates use exposure (active subscriptions, signed-up accounts or subscription-months) as the denominator, not raw counts.

## Finding 1: Retention has deteriorated recently, not across both years

Raw churn counts grew from 6 events in Q1 2023 to 251 in Q4 2024. The base also grew: active subscriptions went from 31 to 4,838. Rates after adjusting for the base:

| Quarter | Active subs | Subs ended | Sub churn % (qtr) | MRR churn % (qtr) | Accounts | Accounts with a churn event | % of accounts |
|---|---|---|---|---|---|---|---|
| 2023Q1 | 31 | 0 | 0.0 | 0.0 | 55 | 6 | 10.9 |
| 2023Q2 | 137 | 2 | 1.5 | 0.6 | 109 | 11 | 10.1 |
| 2023Q3 | 338 | 2 | 0.6 | 0.1 | 162 | 17 | 10.5 |
| 2023Q4 | 662 | 14 | 2.1 | 3.7 | 227 | 36 | 15.9 |
| 2024Q1 | 1,120 | 27 | 2.4 | 2.2 | 283 | 50 | 17.7 |
| 2024Q2 | 1,779 | 37 | 2.1 | 1.5 | 348 | 77 | 22.1 |
| 2024Q3 | 2,849 | 80 | 2.8 | 2.4 | 420 | 107 | 25.5 |
| **2024Q4** | **4,838** | **324** | **6.7** | **7.9** | **500** | **180** | **36.0** |

Monthly subscription churn (ended ÷ active at the start of the month) was 0.9–1.7% from Jan to Jul 2024. It was 1.4–1.5% in Aug–Sep, 2.1–2.3% in Oct–Nov and **5.1% in Dec 2024**.

**Cohort view.** This compares groups of subscriptions by start date, at the same subscription age, using Kaplan–Meier estimates:

| Start cohort | % ended by day 30 | by day 90 |
|---|---|---|
| 2023Q4 | 0.6% | 2.1% |
| 2024Q1 | 0.8% | 3.2% |
| 2024Q2 | 0.6% | 2.9% |
| 2024Q3 | 2.4% | 6.5% |
| 2024Q4 | 9.9% | 16.3%* |

\*Most of this cohort was observed for fewer than 90 days.

By start month in H2 2024, the share ended by day 30 was 0.6% (Jul), 2.7% (Aug), 3.6% (Sep), 3.6% (Oct), 7.7% (Nov) and 23.2% (Dec, a small number observed that long). A Poisson model of subscription churn with all attributes included gives a rate ratio of **9.2 (p<0.001)** for Q4 2024 starts against Q1 2023. Every other quarter is not significantly different, apart from 2.1 for Q3 2024 (p=0.07).

Account-level churn events show the same direction, but the rise starts earlier. By signup cohort, the share with a churn event within 90 days was 16% (2023H1), 23% (2023H2), 39% (2024H1) and 70% (2024H2). Given the data-quality issues above, I trust the billing-based subscription measure more. Either way, the leadership view is right that retention has worsened. The timing points to a change during 2024, sharpening in Q4, rather than steady decline since 2023.

**Caveat.** This is two years of data from a fast-growing base, and the biggest move is in the final quarter. An end-of-extract effect, or a change in how endings were recorded in late 2024, can't be ruled out. That should be the first thing checked (see recommendations).

## Finding 2: None of the measured attributes explains churn

Subscription churn rates per 1,000 subscription-months (all differences small, none significant in the multivariable model):

- Plan: Basic 17.3, Pro 18.3, Enterprise 19.2.
- Billing: monthly 17.6, annual 18.9.
- Auto-renew: on 18.3, off 18.1.
- Trial: 18.4 vs 18.2 for non-trial.
- Upgraded: 15.0 vs 18.7. Downgraded: 21.6 vs 18.1. Rate ratios 0.84 (p=0.25) and 1.15 (p=0.50).
- Seats and MRR (quartiles): 16–20 across all bands.
- Industry: 16.2–20.5. Referral source: 15.2–22.5. Country: mostly 18–24, with India (10.8) and Germany (13.5) based on few events.

At the account level (`churn_flag`), plan, trial, country and seats were all non-significant. Industry (p=0.07) and referral source (p=0.08) were borderline. DevTools accounts have a 31% flag rate against 16–22% for other industries (logit p=0.02). However, the model as a whole is not significant (p=0.11), many tests were run, and the DevTools gap doesn't show up in subscription churn (rate ratio 1.05) or churn events (74% vs 67–73%). **I treat it as noise unless it is confirmed elsewhere.**

Product and support signals, churned vs not:
- Usage per subscription: 49 vs 50 uses. Error rate: 5.6% vs 5.9%. Beta-feature share: 10.7% vs 10.2%.
- Tickets per account: 4.0 vs 4.1. CSAT: 4.0 vs 3.95. Escalation rate: 6.2% vs 4.4%. Resolution time: 35 h vs 36 h. All Mann–Whitney p ≥ 0.10.

These null results are affected by the mis-dated usage and ticket data, so "no effect" partly means "can't be measured".

Stated reasons: features 19%, support 17%, budget 17%, unknown 16%, competitor 15%, pricing 15%. The mix in H2 2024 is about the same as before. Since codes don't match the customers' own feedback text, the reasons don't single out a cause.

## What this means

The data supports **"something changed for new subscriptions in H2 2024, worst in Q4"**. It does not support "customers on plan X / in segment Y / with poor support are leaving". The late-2024 churners resemble earlier churners and non-churners on every recorded attribute (Q4 enders are slightly more Enterprise-heavy and higher-MRR, which is why revenue churn rose more than the count). So the cause is likely something the extracts don't capture, for example:
- a pricing, packaging or billing change;
- onboarding or provisioning for the large Q4 intake (starts nearly doubled from 504 in Oct to 953 in Dec);
- a product release;
- a change in how subscription endings or plan changes are recorded.

These are hypotheses, not findings.

## Recommendations

1. **Investigate the late-2024 change (weeks, not months).** List everything that changed from Aug to Dec 2024: pricing, billing system, onboarding flow, sales or channel push, releases, and data pipeline. Pull a sample of the roughly 190 subscriptions that ended in Dec 2024 and interview or review those customers directly. First confirm the Q4 spike is real and not a recording change (see the plan-change and Dec-31 issues).
2. **Fix the churn data before funding a driver-specific programme.**
   - Agree one definition of customer churn (all paid subscriptions ended, net of replacements) and one of revenue churn (gross and net MRR), and reconcile `churn_flag`, `churn_events` and subscription end dates to them.
   - Separate plan changes from cancellations.
   - Repair the dates or keys linking usage and tickets to subscriptions and accounts.
   - Make the cancellation reason a required, validated field consistent with the feedback.
3. **Run a targeted, measurable early-life retention test.** The excess churn is concentrated in the first 30 days of new subscriptions. Fund a modest onboarding or check-in programme for new subscriptions, randomised against a holdout, and measure 30- and 90-day survival. This addresses the observed problem without betting on an unproven cause.
4. **Track the right metric going forward.** Report churn as rates on the active base and by start-month cohort (30- and 90-day survival), plus MRR churn. Raw churn counts will keep rising as the company grows, even if retention is fine.
5. **Revisit drivers after steps 1–2.** Once usage, tickets and reasons are reliably linked, re-run this driver analysis. Pre-specify the hypotheses (e.g. DevTools, low usage, downgrades) so they can be confirmed or ruled out properly.

## Method notes

- Rates use exposure denominators: active subscriptions in the period, accounts signed up by the period end, or subscription-months.
- Survival curves are Kaplan–Meier with right-censoring at 2024-12-31.
- Multivariable models:
  - Poisson GLM of subscription end with a log-exposure offset, adjusted for plan, billing, auto-renew, trial, upgrade/downgrade, industry, referral, log seats and start quarter;
  - logistic regression of account `churn_flag` on industry, referral, plan, trial, log seats and signup year.
- Univariate tests: chi-square for categories, Mann–Whitney for continuous measures.
- Analysis in Python (pandas, scipy, statsmodels).
