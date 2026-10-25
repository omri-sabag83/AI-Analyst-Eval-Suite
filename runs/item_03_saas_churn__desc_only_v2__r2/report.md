# Customer churn: has retention deteriorated, and what is driving it?

## Bottom line

1. **The data does not show a two-year decline in retention.** Churn *counts* have risen a lot: recorded churn events went from 6 in Q1‑2023 to 251 in Q4‑2024. Over the same period the customer base grew even faster: active subscriptions went from 31 to 2,769 and accounts from 55 to 420. Measured as a rate on the active base, churn stayed flat from Q4‑2023 through Q3‑2024, at about **3% of active subscriptions per quarter**. The rising counts reflect growth.
2. **The one real warning sign is Q4‑2024.** In that quarter the rate rose to 4.2% of the starting subscription base (p≈0.006 against Q1–Q3 2024), and many brand-new subscriptions ended within weeks. This is a single quarter at the very edge of the extract, and its pattern matches how the data appears to have been put together (see §2). It is not yet an established trend.
3. **No customer attribute, product signal or support signal we could test explains churn in a way we can act on.** Plan tier, billing frequency, auto-renew, trial status, upgrades and downgrades, seats, industry, acquisition channel, ticket volume and CSAT all show churn rates that are about the same, or differences that disappear when we re-test them another way. Recorded churn reasons are spread almost evenly (15–19% each), and they do not agree with the customers' own feedback text.
4. **Recommendation:** do **not** yet fund a large retention programme aimed at a particular driver, because the data does not identify one. Fund two things first: (a) fixing churn and usage data quality, and (b) a focused check of the Q4‑2024 early-life churn among new subscriptions. Details are in §5.

---

## 1. The data and its quality (read this first)

The five extracts disagree with each other about what "churn" means, and several fields can't be used to establish timing. Every conclusion below should be read with this in mind.

| Issue | Evidence | Consequence |
|---|---|---|
| Three churn definitions that don't reconcile | `accounts.churn_flag` = 110 accounts; `churn_events` covers 352 accounts (600 events); `subscriptions.churn_flag` = 486 subscriptions across 312 accounts. Only 75 of the 110 flagged accounts have any churn event. 277 accounts with churn events are *not* flagged as churned. | There is no single source of truth for churn. |
| "Churned" accounts are still active | Every one of the 500 accounts, including the 110 flagged as churned, has at least one subscription with no end date. | `accounts.churn_flag` can't be a full-account loss. At most it is a partial or contraction flag. |
| Usage dated before its subscription | 77% of usage rows are dated before the start of the subscription they belong to. 290 rows are dated after the subscription ended. 21 `usage_id`s are duplicated with different contents. | Usage can't serve as a leading indicator ("usage dropped, then they churned"). |
| Tickets dated before signup | 1,077 of 2,000 tickets (54%) were submitted before the account's signup date. CSAT is missing on 41% of tickets. | Support data can't be put in sequence before churn. |
| Churn reasons don't match feedback | Free-text feedback ("too expensive", "missing features", "switched to competitor") is spread evenly across every reason code. For example, `support`-coded churns are as likely to say "too expensive" as anything else. | The reason codes aren't reliable evidence of *why* customers leave. |
| End dates bunch at the extract cutoff | 193 subscriptions ended in Dec‑2024, with a median life of 14 days. 24 ended on exactly 2024‑12‑31. Across all churned subscriptions, where the end date falls between start date and 31‑Dec‑2024 is spread almost uniformly (mean fraction 0.50, IQR 0.24–0.75). | Late-window churn may be an artifact of how the extract was built (see §2). |

**Assumptions.** I used the **subscription table** as the main basis for churn because it is the only source with both a start and an end date, so churn can be measured against time at risk. In that table `churn_flag` matches `end_date` exactly (486 = 486). Account flags and churn events are used as cross-checks. I treated the data as running to 31‑Dec‑2024. Duplicate usage rows were dropped where they were exact duplicates.

## 2. Has retention deteriorated?

Quarterly churn measured against the active base. "Start-base churn" is the share of subscriptions active at the start of a quarter that ended during it.

| Quarter | Active subs at start | New subs | Ended (all) | Start-base churn | Churn events per account |
|---|---|---|---|---|---|
| 2023Q2 | 31 | 106 | 2 | 3.2% | 0.20 |
| 2023Q3 | 135 | 203 | 2 | 0.7% | 0.17 |
| 2023Q4 | 336 | 326 | 14 | 3.6% | 0.23 |
| 2024Q1 | 648 | 472 | 27 | 2.9% | 0.24 |
| 2024Q2 | 1,093 | 686 | 37 | 2.8% | 0.33 |
| 2024Q3 | 1,742 | 1,107 | 80 | 2.9% | 0.37 |
| **2024Q4** | 2,769 | 2,069 | **324** | **4.2%** | 0.60 |

- **From 2023Q4 to 2024Q3 the rate is flat at about 3% per quarter**, even though the base grew five-fold. The 2023 quarters rest on very small bases (31–336 subscriptions), so their rates are noisy.
- **The share of each signup cohort that ever churned does not get worse over time.** It is 19%, 10%, 16%, 11%, 9%, 9%, 8% and 10% for the start-quarters 2023Q1 to 2024Q4. Older cohorts have had more time to churn, so a flat or falling share is consistent with stable or improving retention.
- The large rise in churn-event *counts* (6 → 251 per quarter) is mostly a volume effect. Per active subscription, events stay at roughly 8–11% per quarter. Per account they rise, but accounts are also gaining subscriptions, so this ratio mixes in growth.
- **Q4‑2024 is the exception.** Start-base churn rose to 4.2%, compared with 2.9% across Q1–Q3 2024 (z=2.8, p≈0.006). Early-life churn also rose for new subscriptions: the share ending within 30 days was 0.6–1.0% for subscriptions started from 2023Q2 to 2024Q2, then 2.4% for 2024Q3 starts, 6.0% for Oct–Nov 2024 starts, and 10.8% of December starts had ended by 31‑Dec. Measured as revenue, MRR lost in Q4 was $872k, against $147k in Q3.
- **Why I don't call Q4 a trend yet.** Across all churned subscriptions, the end date sits uniformly between start date and the extract cutoff, whatever the start date. That is the pattern you get when end dates are generated or back-filled relative to the extract date, not the pattern of real customer behaviour. It mechanically squeezes the churn of late-starting subscriptions into the last few weeks. It also fits with the 10% ever-churned share for Q4‑2024 starts, which matches two-year-old cohorts even though those subscriptions were at most three months old. If the effect is real, it is an early-life (onboarding) problem in the newest cohort. Either way, one quarter at the boundary of the data can't establish a trend. It needs a re-pull that includes 2025 data.

**Conclusion:** leadership's belief that retention has worsened over two years **is not supported**. Absolute churn has grown in line with the business, and the rate has held steady. There is a possible **recent (Q4‑2024) rise in early-life churn** that still needs to be checked.

## 3. What drives churn?

### Subscription level (churned subscriptions per 100 subscription-years, adjusted for time at risk)

| Factor | Range across groups | Verdict |
|---|---|---|
| Plan tier (Basic / Pro / Enterprise) | 20.6 / 21.8 / 22.9 | No difference |
| Billing (annual / monthly) | 22.6 / 21.0 | No difference |
| Auto-renew (off / on) | 21.6 / 21.8 | No difference |
| Trial (no / yes) | 21.8 / 22.0 | No difference |
| Upgraded / downgraded | 18.0 / 25.8 vs 22.3 / 21.6 baseline | Direction as expected, but not significant (p=0.18 / 0.42) |
| Seats (quartiles) | 19.6–23.8 | No pattern |
| Industry | 19.4 (FinTech) – 24.5 (Cyber) | Not significant in the multivariate model |
| Acquisition channel | 18.2 (partner) – 26.8 (organic) | Organic is borderline (IRR 1.32, p=0.055) |
| Country | India is lower: 12.9 vs about 22 | IRR 0.56, p=0.001. See caveat below |
| Support tickets per account | 17.3 (≤2 tickets) – 24.8 (7+) | Weak (IRR 1.04 per ticket, p=0.08) |
| CSAT, error rate | Flat across quartiles | No difference |

A Poisson model with every factor entered together (offset by exposure) finds **no factor significant at p<0.05**.

### Account level (`accounts.churn_flag`, 110 of 500)
- DevTools stands out: 31% are flagged, against 16–22% elsewhere (OR 2.4, p=0.013). Acquisition via events is also high, at 30% against 15% for partner-sourced accounts (not significant).
- The model explains very little (pseudo-R² 0.04). Plan, seats, trial, tickets and CSAT are all not significant.

### Why I don't treat DevTools or India as drivers
Each of them appears on only *one* of the churn definitions and reverses or vanishes on the other. DevTools is the highest at account level but has an average rate at subscription level (IRR 0.92). India is the lowest at subscription level but average at account level (20%). With about 40 comparisons tested, one or two results at p≈0.01 are what chance alone would produce. They are hypotheses, not findings.

### Stated churn reasons
Reasons are close to evenly split: features 19%, support 17%, budget 17%, unknown 16%, competitor 15%, pricing 15%. The mix barely moved between 2023 and 2024, with features up 6 points and support down 8 points, on only 73 events in 2023. Because the reason codes don't agree with customers' own feedback text, they shouldn't be used to direct investment. For example, they shouldn't be read as evidence that "pricing is the problem".

### Usage and support as early-warning signals
These can't be tested in this extract. Most usage and ticket records carry dates that fall before the subscription or account they belong to (§1), so "low usage → churn" can't be put in sequence. Raw usage *per year* looks strongly related to churn, but that is purely a time-at-risk artifact: short-lived subscriptions compress their usage into a few days. It is not evidence of a driver.

## 4. What this means

- The business is **growing fast with a stable churn rate of roughly 3% of subscriptions per quarter**. Absolute churn will keep rising as the base grows. That alone is not a sign of deterioration, and dashboards that show churn counts will keep giving that misleading impression.
- **Churn in this data looks evenly spread across segments.** No segment, plan or behaviour concentrates it, so there is no obvious targeted fix. A programme built around one assumed cause (a price change, a support overhaul, or a plan redesign) would be a bet the data does not support.
- The **only lead worth pursuing now** is early-life churn among subscriptions started in late 2024, provided it survives a data check.

## 5. Recommendations

1. **Fix the churn measurement first (low cost, high priority).** Agree on one definition: subscription end with no replacement, plus account-level loss when *all* subscriptions end. Then reconcile `accounts.churn_flag`, `churn_events` and `subscriptions.end_date` against it. Report churn as a **rate on the active base** (subscriptions, accounts and MRR), not as counts.
2. **Check the Q4‑2024 spike before acting on it.** Re-pull subscriptions with end dates through at least Q1‑2025 and confirm that the December end dates are real cancellations rather than extract or back-fill artifacts. If they are real, treat it as an onboarding problem: look at what changed for subscriptions started from Sep–Dec 2024 (pricing, onboarding flow, sales channel, product releases).
3. **Repair the event data so drivers can be identified.** Fix the usage-to-subscription and ticket-to-account date linkage, remove duplicate usage IDs, and make churn reason capture structured and validated against exit feedback. Without this, no driver analysis on this data will be reliable.
4. **Hold off on a large driver-specific retention fund.** If leadership wants to act now, use small, measurable tests: an early-life onboarding check-in for new subscriptions, and optionally a DevTools-segment pilot. Run each with a control group so the effect can be measured.
5. **Re-run this analysis in a quarter** on the cleaned data. With reliable dates, test usage decline and support experience as leading indicators. These are the drivers most likely to be actionable and the ones this extract can't assess.

---
*Method notes:* Rates are adjusted for time at risk: subscription-years run from start date to end date, or to 1‑Jan‑2025 for subscriptions still active. Multivariate models are a Poisson GLM with a log-exposure offset and robust standard errors (subscription level), and a logistic regression controlling for tenure (account level). Significance tests are two-sided. The analysis was done in Python (pandas, statsmodels, scipy).
