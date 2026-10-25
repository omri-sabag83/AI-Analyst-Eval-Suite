# Customer churn drivers: assessment, 2023–2024

## Bottom line

1. **Retention did not get worse steadily over two years.** The number of churn events went up about 40-fold (6 in Q1 2023, 251 in Q4 2024). Over the same period the customer base grew from 31 to about 4,800 active subscriptions. Once churn is measured as a rate, it stayed flat at roughly **1% of subscriptions per month from Q4 2023 through Q3 2024**. The belief that retention deteriorated probably comes from looking at raw counts while the base was growing fast.
2. **There is one real spike, and it is recent: December 2024.** In Q4 2024 the churn rate tripled to about 3% per month, and nearly all of the increase came from **subscriptions in their first 30 days** (8.3% per month, against about 1–2% before). December alone accounts for 193 of the 486 subscriptions that ended in two years, and for **49% of all churned MRR over the two years**. It is one month of data, at the very end of the extract, so it needs to be confirmed before anyone treats it as a trend.
3. **The data cannot identify what drives churn, and the three churn records contradict each other.** Plan, seats, industry, country, referral source, trial status, billing terms, auto-renew, support experience and product usage show no reliable link to churn. A predictive model scores no better than a coin flip. The recorded churn reasons are evenly spread across six categories and do not agree with customers' own feedback text.
4. **Recommendation: before funding a large retention programme, spend a few weeks fixing how churn is defined and measured, and diagnose the December 2024 early-life spike.** Detail is in the Recommendations section.

---

## Data and how I measured churn

Five extracts covering 2023-01-01 to 2024-12-31: 500 accounts, 5,000 subscriptions, 600 churn events, 2,000 support tickets and 25,000 feature-usage rows. There are no duplicate keys and no missing values except where expected: an open subscription has no end date, and some tickets have no satisfaction score and some churn events have no feedback text.

The extracts define churn in three different ways, and those definitions don't agree (see Data quality). Because of that, I used **subscription churn** as the main measure: a subscription counts as churned when it has an end date (which matches its `churn_flag` exactly). It is the only definition with a dependable date and a clear denominator. The rate is **churned subscriptions per 100 subscription-months of exposure**. I also show it split by tenure band, so that the large influx of brand-new subscriptions doesn't skew the trend.

## Finding 1: The rate stayed flat until late 2024; the counts rose because the base grew

| Quarter | Active subs | Subs churned | Churn events (table) | Churn per 100 sub-months | Same, tenure-standardised |
|---|---|---|---|---|---|
| 2023 Q1 | 31 | 0 | 6 | 0.00 | 0.00 |
| 2023 Q2 | 137 | 2 | 11 | 0.84 | – (tiny base) |
| 2023 Q3 | 338 | 2 | 19 | 0.28 | 0.22 |
| 2023 Q4 | 662 | 14 | 37 | 0.97 | 0.98 |
| 2024 Q1 | 1,120 | 27 | 54 | 1.06 | 1.00 |
| 2024 Q2 | 1,779 | 37 | 92 | 0.88 | 0.88 |
| 2024 Q3 | 2,849 | 80 | 130 | 1.19 | 1.22 |
| **2024 Q4** | **4,838** | **324** | **251** | **3.03** | **3.13** |

- Over the same period, accounts grew from 55 to 500, active MRR from about $42k to about $10.3M, and new subscription starts per month from about 10 to 953 (December 2024).
- From Q4 2023 to Q3 2024 the rate sits between 0.9 and 1.2 per 100 sub-months. That is stable. 2023 Q1–Q3 are based on very small numbers (0–2 churns) and say nothing either way.
- Churn events per active subscription are also flat, at about 0.05 per quarter from 2023 Q3 to 2024 Q4. Churn events per account rise, but only because each account holds more subscriptions over time.
- Accounts that signed up early do not churn worse than later ones. Cumulative account churn flags by signup cohort run from 29% (2023 Q1) to 15% (2024 Q4). That is the decline you would expect simply because later cohorts have been customers for less time.

## Finding 2: The Q4 2024 jump is about new subscriptions churning in their first month

Monthly churn rate by tenure band (per 100 sub-months):

| Quarter | 0–30 days | 31–90 days | 91–180 days | 180+ days |
|---|---|---|---|---|
| 2024 Q1 | 1.1 | 1.3 | 1.2 | 0.5 |
| 2024 Q2 | 0.7 | 1.0 | 0.7 | 1.1 |
| 2024 Q3 | 1.9 | 1.3 | 1.3 | 0.6 |
| **2024 Q4** | **8.3** | 2.5 | 1.1 | 1.0 |

- Subscriptions older than 90 days show **no deterioration** in Q4. The established base is stable.
- Of the 953 subscriptions started in December 2024, 103 (10.8%) ended within December. In August–October the comparable figure was 1–2% (5/337, 8/440 and 7/504), and November was already rising (22/612, 3.6%).
- December end dates bunch up at year end: 61 of 193 fall on 29–31 December. They are spread over 149 accounts, with at most 4 per account. They lean slightly towards Enterprise (40% of December churn against 34% of all subscriptions) and are mostly not trials (13%).
- **This is an observation, not an explained cause.** There are three plausible explanations, and the data here can't separate them: (a) a real early-life problem with whatever was sold or onboarded in Nov–Dec 2024, perhaps linked to the acceleration in sales; (b) year-end administrative closures such as contract consolidation, re-papering or plan swaps being recorded as "churn" (no account lost all of its subscriptions, see below); (c) an artefact of the extract being cut on 31 December. The fact that 2024 Q4 contributes **$872k of the $1.18M** two-year churned MRR makes settling this the top priority.

## Finding 3: Nothing in the data distinguishes customers who churn

I tested every available attribute against account `churn_flag` (22% of accounts) and against subscription churn, adjusted for exposure. The results:

- **Plan tier, seats, trial, billing frequency, auto-renew, upgrades/downgrades:** churn rates are within noise of each other. For example, plan tiers churn at 1.7, 1.9 and 1.8 per 100 sub-months, and all Poisson-model p-values are 0.15 or higher.
- **Support:** ticket volume, resolution time, first-response time, CSAT and escalations are essentially the same for churned and retained accounts (all p ≥ 0.10).
- **Product usage:** usage volume, error counts and error rates, number of features and beta usage show no difference (all p ≥ 0.1). *Caveat:* 77% of usage rows are dated **before** their subscription started, so the usage-to-subscription link is unreliable (see Data quality).
- **Industry and referral source:** DevTools accounts (31% flagged) and event-sourced accounts (30%) look higher. Within a multivariable logistic model, DevTools has p = 0.014. That is one result out of more than 30 comparisons. It doesn't survive a multiple-testing correction, and the model as a whole is not significant (likelihood-ratio p = 0.07). I'd treat it as a lead to watch, not a finding.
- **Predictive check:** a random-forest model using every available feature has a cross-validated AUC of **0.50**, which means it has no ability to predict churn.
- **Stated reasons:** the six reason codes (features, support, budget, unknown, competitor, pricing) each account for 15–19% of events, which is statistically indistinguishable from an even split (p = 0.55). The free-text feedback ("too expensive", "missing features", "switched to competitor") is **completely independent of the reason code** (p = 0.95). For example, events coded "support" are as likely to say "too expensive" as anything else. **The reason data cannot be used to decide whether to fund pricing, product or support work.**

## Data quality: the three churn records don't agree

| Source | What it says |
|---|---|
| `accounts.churn_flag` | 110 of 500 accounts (22%) churned |
| `churn_events` | 600 events at 352 accounts (70%), and only 75 of those 352 are flagged as churned. 35 flagged accounts have no event. |
| `subscriptions` | 486 ended subscriptions, but **no account has lost all of its subscriptions**. Accounts flagged as churned still hold on average 9.2 active subscriptions, against 9.0 for non-churned accounts. |

The other tables don't line up either. Only 12% of ended subscriptions have a churn event for the same account within 7 days of the end date. In addition, 77% of feature-usage rows predate their subscription's start date and 290 rows fall after it ended, and 21 usage IDs are duplicated.

**What this means:** "customer churn" is not defined consistently anywhere in these systems. If "customer churn" means a customer leaving entirely, the subscription data shows **zero** such losses in two years. Any headline churn figure depends on which table it came from.

## Recommendations

1. **Agree on one definition of churn before funding anything.** For example: logo churn means an account with no active paid subscription, and revenue churn means MRR lost net of expansion. Then rebuild the churn-event, account-flag and subscription records so they reconcile. Until that is done, any retention budget is being aimed at a number that can't be checked.
2. **Diagnose the December 2024 early-life spike now.** This is the one signal that matters. Pull the roughly 103 December-start subscriptions that ended in December and the 193 December endings, and check each one: is it a genuine cancellation, a plan swap or consolidation, or a booking or extract artefact? Compare against January 2025 data as soon as it exists. If the spike is genuine, the response should focus on **sales qualification and onboarding in the first 30 days**, not on the established base, which is not deteriorating.
3. **Don't fund a broad pricing, product or support programme on the strength of the current reason codes.** They are statistically uninformative. Fix how reasons are captured instead: one required reason chosen from a validated list, checked against the free-text feedback, and recorded by someone who knows the customer.
4. **Fix the usage-to-subscription linkage** so that product engagement can be tested as an early-warning signal. Usage is normally the strongest churn predictor, and it can't be assessed here.
5. **Keep an eye on DevTools and event-sourced accounts** as a low-cost hypothesis. Re-test once the churn definition is clean.

## Assumptions and limitations

- I treated a subscription as churned when it has an end date, since this matches `churn_flag` exactly. Open subscriptions are treated as active until 2024-12-31.
- Rates are based on exposure (subscription-days ÷ 30.4). "Tenure-standardised" rates reweight each quarter to the pooled two-year tenure mix.
- 2023 quarters have very small bases, so their rates are noisy. The trend conclusion rests on 2023 Q4 to 2024 Q4.
- The December 2024 spike is a single month at the edge of the data, so it can't yet be called a trend. Its cause is not determined.
- Because the churn records conflict, driver tests were run against both the account flag and churn events, and separately against subscription churn. None of them found a reliable driver.
