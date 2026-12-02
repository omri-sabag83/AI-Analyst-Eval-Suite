# Customer churn, 2023–2024: has retention deteriorated, and why?

## Bottom line

1. **Most of the apparent rise in churn comes from a growing customer base, not from customers leaving faster.** Recorded churn events went from 73 in 2023 to 527 in 2024. Over the same period the number of active subscriptions grew about 9×. Measured as a *rate*, churn was flat from Q4 2023 to Q3 2024 at roughly 2–3% of open subscriptions per quarter.
2. **There is one real but recent warning sign, in H2 2024.** Subscriptions started in Q3 2024 were twice as likely to end within 90 days (6.5% vs ~3% for earlier cohorts). Churn of open subscriptions rose to 4.2% in Q4 2024. The data can't yet tell us whether this is a lasting trend, a year-end renewal effect, or a recording artefact.
3. **The data identifies no clear churn driver.** Churn rates are nearly identical across plan tier, trial status, billing frequency, auto-renew, seat count, product usage, error rates and support experience (ticket volume, response time, resolution time, CSAT, escalations). A model using every available attribute predicts churned accounts no better than chance (cross-validated AUC 0.52; 0.50 = coin flip).
4. **The data has serious integrity problems,** and these limit any claim about drivers. Three sources that should agree about churn do not, and the usage and ticket tables don't line up in time with the subscriptions and accounts they belong to (details below).

**Recommendation:** don't fund a broad retention programme aimed at any specific cause yet. Nothing here supports pricing, support or product as the lever. Fund two smaller things first: (a) fix churn definitions and data linkage, and (b) look closely at the H2-2024 early-life churn uptick. Then revisit the question with data that can answer it.

---

## 1. Has retention deteriorated?

### Raw counts mislead
| Quarter | Churn events | Subscriptions ended | Open subscriptions at quarter start | Accounts signed up by quarter start |
|---|---|---|---|---|
| 2023 Q1 | 6 | 0 | 0 | 0 |
| 2023 Q2 | 11 | 2 | 31 | 55 |
| 2023 Q3 | 19 | 2 | 135 | 109 |
| 2023 Q4 | 37 | 14 | 336 | 162 |
| 2024 Q1 | 54 | 27 | 648 | 227 |
| 2024 Q2 | 92 | 37 | 1,093 | 283 |
| 2024 Q3 | 130 | 80 | 1,742 | 348 |
| 2024 Q4 | 251 | 324 | 2,769 | 420 |

Churn counts rise steeply, but the base rises just as fast. New subscriptions per quarter went from 31 (Q1 2023) to 2,069 (Q4 2024).

### Normalised rates are mostly flat
| Quarter | Share of open subs that ended in quarter | MRR churn (of open MRR) | Churn events per active subscription |
|---|---|---|---|
| 2023 Q4 | 3.6% | 7.3% | 0.056 |
| 2024 Q1 | 2.9% | 2.0% | 0.048 |
| 2024 Q2 | 2.8% | 2.3% | 0.052 |
| 2024 Q3 | 2.9% | 2.1% | 0.046 |
| 2024 Q4 | **4.2%** | **5.1%** | 0.052 |

(Earlier quarters have too few subscriptions to give stable rates.)

- Through Q3 2024 the quarterly churn rate is stable at about 3%. Churn events per active subscription stay flat at about 5% across all of 2023 Q2–2024 Q4.
- **Churn events per account do rise,** from 0.15 to 0.50 per active account per quarter. That is because each account holds more and more subscriptions over time, not because a given subscription is more likely to churn. If leadership has been watching account-level event counts, that explains why it feels like deterioration.
- By signup cohort, the share of accounts with `churn_flag = True` does **not** worsen for newer cohorts: 29% / 24% / 21% / 28% for the 2023 quarters, and 20% / 23% / 19% / 15% for 2024. Newer cohorts have had less time to churn, but they show no sign of churning faster.

### The real signal: early-life churn and Q4 2024
Share of new subscriptions that ended within 90 days, by start quarter (only cohorts with a full 90 days observed):

| Start quarter | 2023 Q3 | 2023 Q4 | 2024 Q1 | 2024 Q2 | **2024 Q3** |
|---|---|---|---|---|---|
| Ended ≤90 days | 3.4% | 2.1% | 3.2% | 2.9% | **6.5%** |

The 60-day rate shows the same pattern: about 2% before, 5.1% for Q3 2024 starts and 6.9% for Q4 2024 starts.

Subscription end dates are also heavily concentrated in December 2024: 193 of the 486 ever recorded, including 61 on 29–31 December alone. Most of these were subscriptions *started* in Nov–Dec 2024. The ended subscriptions have the same mix of plan, billing frequency, trial and auto-renew as the rest of the base, so this isn't a shift in customer mix. A year-end clean-up, a contract or term change, or a logging change could each produce this pattern. **Ask Finance/RevOps what happened operationally in Q4 2024 before treating it as a behavioural trend.**

**Verdict:** across 2023–2024 as a whole, retention has *not* broadly deteriorated on a rate basis. There is a credible, recent (H2 2024) deterioration in early-life subscription retention that needs confirming.

## 2. What is driving churn?

### Method
- **Subscription level** (5,000 subscriptions, 486 ended): a Cox proportional-hazards model of time to subscription end. It accounts for how long each subscription has been observed, so long-running subscriptions aren't unfairly counted as "safer". Also churn per 1,000 subscription-months by segment.
- **Account level** (500 accounts, 110 flagged churned): chi-square and Mann-Whitney tests, a logistic regression, and a cross-validated random forest. Inputs: plan, trial, seats, tenure, industry, country, referral source, ticket metrics, usage, and error rates.

### Results: essentially no driver signal
Churn per 1,000 subscription-months:

| Factor | Rates |
|---|---|
| Plan tier | Basic 17.0, Pro 18.0, Enterprise 18.9 |
| Trial vs paid | 18.2 vs 18.0 |
| Billing | Monthly 17.4, Annual 18.7 |
| Auto-renew | Off 17.9, On 18.0 |
| Downgraded / upgraded | 21.3 / 14.8 (not significant) |
| Seat-count quartiles | 19.6 / 16.2 / 17.1 / 19.1 |
| Error-rate quartiles | 16.7 / 18.9 / 19.3 / 17.2 |
| Ticket-volume quartiles | 17.1 / 19.9 / 20.3 / 16.8 |
| CSAT quartiles | 18.5 / 18.4 / 17.1 / 19.7 |

- **Cox model:** none of the product, commercial or support variables is significant. Hazard ratios: Enterprise 1.08, monthly billing 0.93, auto-renew 0.99, CSAT 0.97, ticket count 1.03 per ticket; all p > 0.1.
- **Only two segment effects reached p < 0.05,** and both are modest: India (HR 0.59, p = 0.004) and organic referrals (HR 1.25, p = 0.03). At account level, DevTools (31% flagged churned vs ~16–22% elsewhere; overall industry test p = 0.07) and Germany appear. These effects are inconsistent across levels: DevTools does not stand out at subscription level, and India does not stand out at account level. With about 30 comparisons tested, one or two "significant" results would be expected by chance. **Treat them as hypotheses, not drivers.**
- **Predictive check:** a random forest using every attribute separates churned from retained accounts at AUC 0.52, which is no better than chance. The logistic model's pseudo-R² is 0.07.
- **Stated churn reasons are evenly spread:** features 19%, budget 17%, unknown 16%, pricing 15%, support 17%, competitor 15%. The mix hardly changed between 2023 and 2024. The free-text feedback ("too expensive", "missing features", "switched to competitor") **is independent of the reason code.** For example, events coded "support" are as likely to say "too expensive" as anything else. So the stated reasons can't be relied on either.

**Conclusion:** none of the measured attributes explains who churns. Either the drivers aren't captured in these extracts (for example contract terms, champion turnover, or competitor offers), or the linkage problems below are hiding them.

## 3. Data-quality issues that limit this analysis

| Issue | Evidence | Impact |
|---|---|---|
| Three inconsistent churn definitions | `accounts.churn_flag` = 110 accounts; `churn_events` covers 352 accounts (600 events); only 75 accounts appear in both. No account has all of its subscriptions ended, so even "churned" accounts still hold active subscriptions. | We can't say how many customers were actually lost. |
| Churn events don't match subscription end dates | Only 1% of churn events fall on the date any subscription for that account ended. | The events log and the billing data describe different things. |
| Usage is out of sync with subscriptions | 77% of usage records are dated *before* the subscription they belong to started. | Usage-based health signals can't be built reliably. |
| Tickets are out of sync with accounts | 54% of tickets were submitted *before* the account's signup date. | Support-experience effects can't be tested cleanly. |
| Reason code vs feedback text | The two fields are statistically independent. | Exit-survey data isn't usable as it stands. |
| Minor | 21 duplicate usage IDs (removed); CSAT missing on 41% of tickets. | Small. |

## 4. Recommendations

1. **Don't fund a cause-specific retention programme yet** (price cuts, support headcount, feature build). Nothing in this data shows that any of these levers moves churn, and spending on them would be a guess.
2. **Fix the measurement first (small, fast investment).**
   - Agree one definition of churn: logo churn is all subscriptions ended; revenue churn is MRR lost. Make `churn_flag`, `churn_events` and subscription `end_date` all derive from it.
   - Repair the joins between subscription, usage and ticket records, and fix the timestamps.
   - Make reason codes and feedback text come from the same exit interaction.
   - Report churn as a **rate** (per open subscription or per MRR), not as a count, so that growth isn't mistaken for deterioration.
3. **Investigate the H2-2024 early-life uptick now.** It is the one credible negative signal.
   - Check whether the December 2024 end-date spike reflects a year-end process, a contract-term change or a system change.
   - If it's real, review onboarding for subscriptions started from Q3 2024 onward (90-day churn has doubled), and track the 60- and 90-day churn of the Q4 2024 and Q1 2025 cohorts monthly.
4. **Follow up the weak segment hints cheaply:** DevTools accounts, organic sign-ups, and the low churn in India. Use qualitative interviews with recently churned customers rather than spend.
5. **Re-run this analysis** once the data is fixed and two more quarters of clean data exist.

## Assumptions
- "Churn" at subscription level means `subscriptions.churn_flag = True`, which is exactly the set with an `end_date`. Subscriptions without an end date are treated as active and censored at 2024-12-31.
- Rates are computed per quarter against subscriptions open at the start of the quarter, unless stated otherwise.
- Trial subscriptions (MRR = 0) are included; excluding them does not change the conclusions, since trial and paid churn rates are equal.
- All figures come from the five extracts provided; no external data was used.
