# Customer churn drivers: assessment of the 2023–2024 extracts

## Bottom line

1. **This data does not show that retention has deteriorated.** Raw churn counts rise steeply: churn events go from 6 in Q1 2023 to 251 in Q4 2024. But that rise comes from how the dates in these extracts are distributed, not from customers behaving worse. The data also can't prove that retention is *stable*. It can't establish the trend in either direction.
2. **No reliable churn driver can be identified.** Across plan, industry, country, acquisition channel, trial status, seats, MRR, billing terms, product usage, errors and support experience, nothing separates churned from retained accounts better than chance. The one weak signal is that DevTools customers churn more (31% vs 19%). It is a lead to check, not a finding.
3. **The underlying problem is the data, not the customers.** The three churn records (account flag, subscription end, churn-event log) disagree with each other. Churn reason codes contradict the customer's own feedback. Usage and ticket dates fall outside the periods they belong to.

**Recommendation:** don't fund a churn-reduction programme aimed at a specific "driver" on the strength of this data. Instead, spend a small, fast effort (weeks, not quarters) on fixing the churn definition and data lineage, then measure retention properly by cohort. Details are at the end.

Tags used below: **[OBS]** is computed directly from the data. **[CON]** is the reading the evidence best supports. **[HYP]** is plausible but not shown.

---

## 1. Data and method (read this first)

**What was analysed.** Five extracts covering January 2023 to 31 December 2024. The extract end date is a hard cut-off, so every record is right-censored there.

| Table | Grain | Rows | Notes |
|---|---|---|---|
| accounts | 1 per account | 500 | Signups are spread evenly (227 in 2023, 273 in 2024). `churn_flag` = True for 110 (22%) |
| subscriptions | 1 per subscription | 5,000 | About 10 per account, most open at the same time. 486 have an end date. End date present ⇔ `churn_flag` |
| churn_events | 1 per recorded churn | 600 | 352 distinct accounts (70% of all accounts). 61 marked reactivation |
| support_tickets | 1 per ticket | 2,000 | 41% have no satisfaction score |
| feature_usage | 1 per usage record | 25,000 | 21 duplicated `usage_id`s |

**Data-quality problems that limit every conclusion [OBS]:**

- **"Churn" has no single definition, and the three sources disagree.**
  - 277 of the 390 accounts *not* flagged as churned have at least one churn event.
  - 35 of the 110 flagged accounts have none.
  - **Every one of the 110 flagged accounts still has an open subscription.**
  - Only 47 of 600 churn events fall within 7 days of a subscription ending.
  - So the share of customers who churned is 22% (account flag), 62% (any ended subscription) or 70% (any churn event), depending on which field you use. I treat all figures as within-sample. I use `accounts.churn_flag` as the main account-level outcome and checked the others.
- **Churn reason codes don't match the feedback text.** The `reason_code` and `feedback_text` of a churn event are statistically independent. For example, "competitor" churns say "too expensive" as often as "switched to competitor". The reason mix therefore can't be used to say *why* customers leave.
- **Activity is dated outside the periods it belongs to.** 77% of usage records are dated *before* their subscription started. 54% of support tickets are dated before the account signed up.
- **Event dates look generated rather than recorded.** See section 2.

---

## 2. Has retention deteriorated?

### What the raw counts show [OBS]

| Quarter | Accounts signed up so far | Churn events | Subscriptions ending | Subscription-years of exposure | Subscription ends per subscription-year |
|---|---|---|---|---|---|
| 2023 Q1 | 55 | 6 | 0 | 3 | – |
| 2023 Q2 | 109 | 11 | 2 | 20 | 0.10 |
| 2023 Q3 | 162 | 19 | 2 | 59 | 0.03 |
| 2023 Q4 | 227 | 37 | 14 | 120 | 0.12 |
| 2024 Q1 | 283 | 54 | 27 | 213 | 0.13 |
| 2024 Q2 | 348 | 92 | 37 | 350 | 0.11 |
| 2024 Q3 | 420 | 130 | 80 | 561 | 0.14 |
| 2024 Q4 | 500 | 251 | 324 | 892 | **0.36** |

Churn counts are clearly rising. Part of that is the larger customer base (the cumulative number of accounts grows 9×). But even per account-year, churn events rise from about 0.5–0.9 to 2.1. Subscription churn per subscription-year is flat at about 0.1 until it jumps in Q4 2024. Read naively, this looks like deterioration, worst in late 2024.

### Why that reading doesn't hold [OBS → CON]

Genuine churn builds up with exposure: a customer observed for two years has more chances to churn than one observed for two months. These extracts don't behave that way.

- **Churn events per account don't depend on how long the account has existed.**
  - Accounts with about 70 days of history average 1.17 churn events; accounts with about 630 days average 1.11 (Spearman ρ = 0.004, p = 0.93).
  - The share ever flagged as churned is 18–26% across the tenure quartiles, with no meaningful gradient.
- **Churn dates fall uniformly between signup and the extract end.**
  - A churn event is equally likely at any point in an account's available window, whether that window is two months or two years (KS test against uniform p = 0.92).
  - Subscription end dates behave the same way (p = 0.25).
  - About 10% of subscriptions end whether they started two weeks or two years before the cut-off (ρ = 0.003).
- **Consequence:** a fixed number of churns per customer gets squeezed into a shorter window for newer customers. That *mechanically* produces:
  - a rising churn rate per account-year over calendar time;
  - "worse" early-tenure churn for 2024 cohorts (3.6 events per account-year in the first 90 days vs 0.8 for 2023 cohorts);
  - the Q4 2024 spike (2,069 subscriptions started in Q4 2024 alone).

  None of these needs any change in customer behaviour.
- The only outcome that doesn't depend on dates, `accounts.churn_flag`, is **not** higher for newer customers: 25.5% for 2023 signups vs 19.0% for 2024 signups (logistic trend on signup date p = 0.07). That fits newer customers simply having had less time.
- The churn-reason mix doesn't shift between 2023 and 2024 (χ² p = 0.48).

**[CON] The apparent deterioration is an artefact of how dates are populated in these extracts.** This data can't show whether real retention got better or worse.

**[HYP] Why the dates look like this.** The extracts may have been rebuilt or back-filled with placeholder dates, for example by a migration or a reporting job. To confirm, ask the data owners how `churn_date`, `end_date`, `usage_date` and `submitted_at` are populated, and compare against billing or cancellation logs.

*Verification:* a fresh, independent analyst re-tested this conclusion from the raw files only. Their verdict was **HOLDS WITH CAVEAT**. They reproduced the counts and the artefact, and found the same "deterioration" in tenure-matched cohorts, explained by the same uniform-date mechanism. Their caveats, adopted above:
- the correct wording is "no evidence of deterioration", not "retention is fine";
- signups were roughly flat (55–80 per quarter), so the main mechanism is how dates are placed rather than growth in new customers.

---

## 3. What is driving churn?

**[OBS] Nothing in the data predicts which accounts churn.**

- **Account attributes.** Churn rates are essentially identical:
  - plan: Basic 22.0%, Pro 21.9%, Enterprise 22.1%;
  - trial vs paid: 25.8% vs 21.1% (p = 0.39);
  - country, seats: no meaningful difference (p = 0.66 and 0.69).
- **Commercial terms.** No differences in average MRR, upgrades or downgrades, annual vs monthly billing, or auto-renew. At subscription level, churn per subscription-year is 0.21–0.23 for every plan, billing frequency, auto-renew setting and trial status.
- **Product usage and quality.** No differences in usage volume, number of features used, error rate or beta-feature use.
- **Support experience.** No differences in ticket count, resolution time, first-response time, satisfaction score or escalations.
- **Multiple comparisons.** Of the 28 comparisons tested, none survives correction for the number of tests.
- **Models.**
  - A logistic regression with all factors together is not significant overall (p = 0.20; pseudo-R² 0.05).
  - Three predictive models (logistic, random forest, gradient boosting) score a cross-validated AUC of 0.52, where 0.50 is a coin flip.
- **Reasons given.** The six reason codes are almost evenly split (features 19%, support 17%, budget 17%, unknown 16%, competitor 15%, pricing 15%). As noted in section 1, they don't agree with the customer's own feedback text, so they can't identify a cause.
- **Excluded from the ranking.** Account tenure and usage-per-day are tied to exposure time (the artefact in section 2), so I left them out of the driver ranking. Usage-per-day *looks* 2.4× higher for churned subscriptions purely because their lifetimes are shorter.

**The one lead: DevTools [HYP].**
- DevTools accounts churn at 31% (35 of 113) vs 19% elsewhere (Fisher p = 0.014). This is the only notable difference.
- It is the most extreme of five industries, though. Allowing for that choice, a permutation test gives p = 0.06.
- It is concentrated in 2023 DevTools signups (42% vs 20% for 2024 DevTools signups), and it isn't explained by any single acquisition channel.
- **Treat it as a question for the DevTools account team, not a funded finding.**

**[CON]** With the labels this unreliable, "no detectable driver" most likely means the churn labels aren't capturing real churn. It probably doesn't mean churn is truly random.

For reference only [OBS, descriptive]: subscriptions with an end date carry $1.18M of the $11.34M total recorded MRR (10.4%). This is not an estimate of lost revenue, because the matching accounts mostly still have open subscriptions.

---

## 4. Recommendations

1. **Don't fund a driver-specific retention programme yet.** No pricing, support, feature or plan initiative is justified by this data; any of them would be a guess.
2. **Fix the churn definition and data lineage first (highest priority, low cost).**
   - Agree one written definition of a churned customer, for example "no active paid subscription for 30+ days".
   - Rebuild the flag from billing or cancellation records.
   - Ask the data owners how `churn_date`, subscription `end_date`, `usage_date` and ticket `submitted_at` are generated. Fix the flag/event/subscription mismatches and dates that fall out of sequence.
   - Make reason codes mandatory, a single choice, and consistent with the feedback text.
3. **Then measure retention properly.**
   - Track logo and revenue retention by signup cohort at fixed tenures (3, 6, 12 months), counting only cohorts observed for the full period.
   - Show volumes beside rates.
   - This is the metric that would answer leadership's question.
4. **Re-run the driver analysis on the corrected data.** Candidates to test then are usage decline, errors, support experience, plan or billing terms, and industry.
5. **Cheap check now:** have the DevTools account team review the roughly 35 churned DevTools accounts, especially the 2023 signups. Check whether they genuinely churned and why. If confirmed, that is a targeted, inexpensive intervention.

## Assumptions

- The extracts are complete for 2023–2024, and 31 Dec 2024 is the extract date.
- `accounts.churn_flag` is the primary account-level churn label. Results were checked against churn events and subscription ends, and the conclusions don't change.
- Subscriptions with no end date are active. A subscription's end date is present exactly when its `churn_flag` is True.
- Statistical tests use 5% significance, with a note where many tests were run.
