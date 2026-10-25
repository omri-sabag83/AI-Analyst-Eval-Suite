# Customer churn: has retention deteriorated, and what is driving it?

## Bottom line

1. **There's no reliable evidence that retention got worse over 2023–2024.** The number of churn events rose sharply (73 in 2023, 527 in 2024), but the customer base grew just as fast. Measured against the active base, monthly subscription churn held at about **1% per month** from early 2024 through September 2024. The only rise is in **Q4 2024** (1.6–2.4% per month). That rise comes almost entirely from subscriptions that started weeks earlier, and it matches a known artefact of how churn dates are recorded at the end of a data window. It isn't confirmed deterioration yet.
2. **No variable in the data meaningfully predicts churn.** I tested plan tier, seats, revenue, billing frequency, auto-renew, trial status, upgrades and downgrades, industry, country, acquisition channel, product usage, errors, beta-feature use, support volume, resolution time, first-response time, CSAT and escalations. Churners and retainers look statistically the same on all of them. Multivariable models explain almost nothing: pseudo-R² is 0.004 at subscription level and 0.045 at account level, and neither model beats chance (p = 0.88 and p = 0.13).
3. **The churn data contradicts itself, so it isn't fit for funding decisions yet.** The account churn flag, the churn-event log and the subscription churn flags disagree with each other. Churn "reasons" don't match the customers' own feedback text. 54% of support tickets and 78% of usage records are dated outside the customer's active period.

**Recommendation:** don't fund a large, targeted retention programme (pricing, support or product) on this evidence; the data doesn't point to any one lever. Spend first on a short (roughly 6–8 week) effort to fix how churn is defined and recorded, and to confirm whether the Q4 2024 rise is real. Details are at the end.

---

## 1. Has retention deteriorated?

### What the raw numbers show (and why they mislead)

| Quarter | Churn events logged | Active subscriptions at quarter start (approx.) |
|---|---|---|
| 2023 Q1 | 6 | ~0 |
| 2023 Q3 | 19 | ~135 |
| 2024 Q1 | 54 | ~650 |
| 2024 Q3 | 130 | ~1,740 |
| 2024 Q4 | 251 | ~2,770 |

The event count rose about 40-fold, but the active base rose by a similar factor. Every account in the data signed up in 2023–2024, so the company started from zero, and more churn events are expected simply because there are more customers.

### Churn as a rate (the right measure)

Monthly subscription churn = subscriptions ending in the month ÷ subscriptions active at the start of the month:

| Period | Monthly churn rate |
|---|---|
| Jan–Sep 2024 (each month) | 0.7%–1.4% (stable, ~1.0%) |
| Oct 2024 | 1.8% |
| Nov 2024 | 1.6% |
| Dec 2024 | 2.4% |

Churned revenue as a share of MRR follows the same pattern: 0.5–1.0% per month through September 2024, then 1.7%, 2.1% and 3.3%. 2023 months have bases too small to read reliably. See `churn_trend.png`.

### Why the Q4 2024 rise is not yet a confirmed trend

- **It's concentrated in brand-new subscriptions.** The median subscription that churned in Q4 2024 had been live only 28 days, and a quarter had been live 8 days or less. Subscriptions started in 2023 churned at a flat 13–19 per quarter throughout 2024, with no Q4 increase.
- **Lifetime churn doesn't grow with exposure time, which is implausible.** About 10% of subscriptions are flagged as churned, whether they started in 2023 (up to 2 years of exposure) or in Q4 2024 (under 3 months). For the event log, each churn date sits at a uniformly random point between the account's signup and 31 Dec 2024 (deciles are evenly filled). Data built that way automatically produces more churn per active customer near the end of the window. That points to a recording or extraction artefact (for example, end dates being back-filled), not a real behavioural shift.
- Account-level churn by signup year points the other way: 25.6% of 2023 signups are flagged churned versus 19.0% of 2024 signups (p = 0.10). The gap is consistent with 2024 signups having less time to churn.

**Assessment:** retention looks stable at about 1% monthly subscription churn, roughly 11–12% a year, through Q3 2024. The Q4 2024 rise should be treated as *unverified* until it's re-checked against billing records (see recommendations).

## 2. What is driving churn?

### Account level (500 accounts, 22% flagged churned)

| Factor | Churn rate by group | Significance |
|---|---|---|
| Plan tier | Basic 22.0%, Pro 21.9%, Enterprise 22.1% | p = 1.00 |
| Trial account | 25.8% vs 21.1% non-trial | p = 0.39 |
| Seats (quartiles) | 20.6% / 24.6% / 23.3% / 19.4% | p = 0.73 |
| Country | 12.5%–32% (small groups) | p = 0.66 |
| Referral source | partner 14.6%, organic 17.5%, ads 23.5%, other 24.3%, event 30.2% | p = 0.08 |
| Industry | DevTools 31.0%, FinTech 22.3%, HealthTech 21.9%, EdTech 16.5%, Cybersecurity 16.0% | p = 0.07 |

Support and usage, churned vs retained accounts:

| Metric | Churned | Retained | p |
|---|---|---|---|
| Tickets per account | 3.9 | 4.0 | 0.34 |
| Avg resolution time (h) | 35.5 | 36.5 | 0.72 |
| Avg first response (min) | 85 | 90 | 0.10 |
| Avg CSAT (1–5) | 4.00 | 3.95 | 0.54 |
| Escalation rate | 6.2% | 4.4% | 0.39 |
| Total feature uses | 522 | 495 | 0.21 |
| Total errors | 28.2 | 28.2 | 0.80 |
| Total MRR | $21.4k | $23.0k | 0.63 |

### Subscription level (5,000 subscriptions, 9.7% churned)

Churn is flat across plan tier (9.5–10.0%), billing frequency (annual 10.0%, monthly 9.4%), auto-renew (9.6% vs 9.7%), trial (10.0% vs 9.7%), upgrade (8.7% vs 9.8%), downgrade (11.5% vs 9.6%) and MRR quartile (9.1–10.2%). All p-values are above 0.4. Feature usage, error counts, error rate, distinct features used and beta-feature share also don't differ (all p > 0.25).

### Multivariable models

- Subscription-level logistic regression on all of the above: pseudo-R² 0.004, no coefficient significant, and the model as a whole has p = 0.88.
- Account-level logistic regression (firmographics, support, usage, exposure time): pseudo-R² 0.045, model p = 0.13. The only nominally significant term is **DevTools industry** (odds ratio about 2.4, p = 0.014). That is one hit among about 17 coefficients and doesn't survive a multiple-testing correction. It's worth watching, not funding.

### Stated churn reasons

Reason codes are spread almost evenly: features 19%, support 17%, budget 17%, unknown 16%, competitor 15%, pricing 15%. The mix didn't change between 2023 and 2024 (p = 0.48). However, the **reason code is unrelated to the customer's own feedback text** (p = 0.99). For example, events coded "support" are as likely to say "too expensive" as events coded "pricing". Accounts whose churn was coded "support" filed no more tickets than others (4.0 vs 3.8–4.2). In their current form, the reason codes can't be used to prioritise between pricing, product and support.

**Conclusion on drivers:** churn appears to be evenly spread across the customer base. No segment, behaviour or service experience in this data separates churners from retainers. Either the true drivers aren't captured here, or the data quality problems below are hiding them.

## 3. Data quality problems that limit any conclusion

| Issue | Evidence |
|---|---|
| Three inconsistent definitions of churn | Of 110 accounts flagged churned, 35 have no churn event. Of 390 accounts flagged active, 277 have at least one churn event. 240 "active" accounts have churned subscriptions. |
| Churn events vs reactivations | 352 accounts have 600 events (up to 5 each), but only 10% are marked as reactivations. |
| Reason codes don't match feedback | Reason code vs feedback text: p = 0.99 (independent). |
| Activity outside the customer lifetime | 54% of support tickets are dated before the account's signup date. 78% of usage records fall outside their subscription's start/end dates. |
| Support volume flat while the base grew | About 230–270 tickets every quarter, while active subscriptions grew more than 20-fold. |
| Churn timing artefact | Churn dates sit uniformly between signup and the 31 Dec 2024 extract cut-off, which inflates measured churn at the end of the window. |
| Minor | 21 duplicate usage IDs; 41% of tickets have no CSAT; 25% of churn events have no feedback text. |

Because of these problems, a real driver (for example poor onboarding, product gaps or support failures) could exist and still be invisible in this data. The finding of no drivers is a statement about this data, not proof that churn is random in the business.

## 4. Recommendations

1. **Don't launch a large targeted retention programme yet.** The data doesn't support the belief that retention deteriorated over two years, and it doesn't identify a lever. Funding pricing changes, support headcount or product work for churn reasons now would be a guess.
2. **Fund a churn-data fix first (about 6–8 weeks, small cost):**
   - Agree one churn definition, preferably revenue-based: a subscription or account that ends with no replacement within N days. Reconcile `accounts.churn_flag`, `churn_events` and `subscriptions.churn_flag` against billing.
   - Audit the date fields. Find out why tickets precede signup and usage falls outside subscriptions; these look like ID-mapping or extraction faults.
   - Make reason capture structured and checked: one required reason from a fixed list, confirmed against the exit conversation, so codes match the feedback text.
3. **Verify the Q4 2024 rise directly.** Pull Q4 2024 cancellations from billing and check whether very short-tenure churn (median 28 days) is real. If it is, the issue is early-life or onboarding failure among new subscriptions, and a focused onboarding programme for the first 30–60 days is the right low-cost response. Re-measure monthly churn on Q1–Q2 2025 data with the end-of-window effect removed.
4. **Watch two weak signals cheaply instead of funding them:** DevTools accounts (31% churn vs 16–22% elsewhere) and event-sourced accounts (30% vs 15% for partner referrals). Track them in a monthly retention dashboard. If they hold up on clean data, they justify targeted action, such as reviewing event-acquisition quality or a DevTools-specific success motion.
5. **Report retention as a rate going forward:** monthly logo churn and gross/net revenue retention on the active base, plus cohort curves. Raw event counts in a fast-growing customer base will always look like deterioration.

## Assumptions and method notes

- The data window is 1 Jan 2023 to 31 Dec 2024. A subscription is active if it started before the month and has no end date, or ended on or after the month start. A subscription counts as churned when `churn_flag` is True (which always matches having an `end_date`).
- Group differences were tested with chi-square (categorical) and Mann-Whitney U (numeric) tests. Drivers were also tested jointly with logistic regression (statsmodels). Missing CSAT and resolution values were mean-imputed in the account model only.
- "Monthly churn rate" is subscription-based. An account-level time series can't be built reliably because the account flag has no date and conflicts with the event log.
- Chart: `churn_trend.png` (raw churn events per month vs churn rate as a % of the active base).
