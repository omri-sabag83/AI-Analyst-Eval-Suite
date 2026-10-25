# Patient Churn: Assessment of `patients.csv`

## Bottom line

1. **This export cannot show whether churn is getting worse.** It is one snapshot: every record's `Last_Interaction_Date + Days_Since_Last_Visit` comes to the same date, **2026-01-20**. There is no churn rate from any earlier period to compare against. The obvious workarounds (grouping by last-interaction date or by join cohort) are either biased by design or show no consistent trend. Neither supports the claim that churn is getting worse.
2. **The `Churned` flag is not reliable enough to steer decisions yet.** It marks **68% of patients (1,367 of 2,000)** as churned, which is far too high for an active outpatient panel. It also marks **60% of patients seen in the last 30 days** as churned. The visit fields contradict each other in about half the records (details below). Until the business defines what "churned" means and rebuilds the flag, any rate or driver taken from it is provisional.
3. **Within the flag as given, the drivers are weak.** All of them point in a sensible direction: low overall satisfaction, poor wait-time satisfaction, billing issues, not using the portal, long travel distance, missed appointments, high out-of-pocket cost and short tenure. Together they barely predict the flag, though (cross-validated AUC ≈ 0.65; 0.5 = coin flip). Overall satisfaction is the strongest single signal.

**Recommendation:** first fix the measurement, which means defining churn and producing period-by-period churn rates. Then act on the drivers, starting with low-risk steps (satisfaction/wait-time follow-up, billing-issue resolution, portal enrolment). Do not fund a large "churn crisis" programme on the strength of this export.

---

## 1. Is churn getting worse?

**What the data is:** 2,000 patients, 21 fields, no missing values. Each patient appears once, with one churn flag and no date for when they churned. Last-interaction dates run from 2024-01-21 to 2026-01-19, and all records share the snapshot date 2026-01-20.

A trend needs a churn rate measured the same way at two or more points in time. This file has one point in time. The two proxies one might try:

| Proxy | Result | Why it can't answer the question |
|---|---|---|
| Churn rate by quarter of last interaction | 2024 Q1 76% → 2025 Q3 58% → 2025 Q4 65% (taken at face value, this looks like *improving*) | The calendar is mixed up with recency. Patients whose last contact was long ago are more likely to have lapsed *by definition*, so older quarters will always look worse. This says nothing about whether the rate is changing. |
| Churn rate by join year (from tenure) | 2016 68%, 2017 58%, 2018 61%, 2019 71%, 2020 66%, 2021 70%, 2022 77%, 2023 71%, 2024 68%, 2025 76% | No consistent direction. The swings fit noise for groups of about 200 (±6 pts at 95%). The cohorts have also been watched for different lengths of time. |

**Conclusion:** the data neither confirms nor refutes "churn is getting worse." The belief needs to be checked against historical snapshots or a proper retention table (see Recommendations).

## 2. Data quality: the `Churned` flag and the visit fields

These problems are serious enough that they should come before any driver analysis:

- **Implausible base rate.** 68% churned. If that were true, the organisation would be losing two-thirds of its patients.
- **The flag doesn't track activity.** Churn rate by days since last visit:

  | Days since last visit | 0–90 | 91–180 | 181–270 | 271–365 | 366–450 | 451–540 | 541–630 | 631–730 |
  |---|---|---|---|---|---|---|---|---|
  | % churned | 66% | 60% | 65% | 67% | 72% | 73% | 73% | 71% |

  Patients seen in the last 30 days: 60% churned (n=77). Patients with 12+ visits last year *and* a visit in the last 90 days: 63% churned (n=71). Patients with **zero** visits last year have a *lower* churn rate (60%) than active patients. Whatever the flag captures, it is not "stopped coming."
- **Visit fields contradict each other.** 940 patients have visits in the last year but a last visit more than 365 days ago. Another 63 have zero visits last year but a last visit within 365 days. Together that is about 50% of records. In addition, 191 patients have a last visit that falls before their stated tenure began.

**Assumption:** I have analysed `Churned` as provided because it is the business's outcome field. Everything in Section 3 should be read as "what is associated with *this flag*," not as a confirmed cause of patients leaving.

## 3. What is associated with the churn flag

**Method:** single-factor comparisons, plus a multivariable logistic regression on all 18 attributes so that each factor is adjusted for the others. Predictive strength was checked with 5-fold cross-validation (logistic AUC 0.65; gradient boosting 0.63, so there is no hidden non-linear signal). Pseudo-R² is 0.07. The flag is mostly unexplained by anything in the file.

Factors that are significant after adjustment (p < 0.05), ordered by practical importance:

| Factor | Raw churn-rate contrast | Adjusted odds ratio |
|---|---|---|
| Overall satisfaction | 78% (score ≤2.0) vs 52% (score >4.5) | 0.71 per +1 point |
| Portal usage | 62% users vs 70% non-users | 0.66 |
| Billing issues | 77% with vs 68% without | 1.62 |
| Wait-time satisfaction | 74% (bottom quartile) vs 64% (top quartile) | 0.83 per +1 point |
| Distance to facility | 63% (<13 mi) vs 73% (>37 mi) | 1.013 per mile (~1.4× across 25 mi) |
| Missed appointments | 66% (0–2) vs 73% (4–5) | 1.08 per missed appt |
| Out-of-pocket cost | 67% (lowest quartile) vs 72% (highest quartile) | 1.38 per +$1,000 |
| Tenure | 76% (first year) vs 63% (8–10 yrs) | 0.995 per month (~0.94 per year) |
| Provider rating, referrals made, age | small protective effects | 0.86 / 0.91 / 0.99 |

**Not associated:** gender, state, specialty, insurance type, and staff satisfaction. Differences between categories are within about 8 points and not significant after adjustment. Churn is spread evenly across the network rather than concentrated in a particular state or service line.

**Caveats:** this is observational, snapshot data, so these are associations and not proven causes. Some of them may share an underlying cause (for example, a dissatisfied patient may also stop using the portal). Because the flag itself is questionable, any of these may be measuring whatever process generated the flag rather than real attrition.

## 4. Recommendations

**Do first (measurement, about 2–4 weeks):**
1. **Write down an operational definition of churn**, for example "no completed visit in N months among patients expected to return," with transfers, deaths and moves excluded. Rebuild the flag from scheduling and visit records.
2. **Fix the visit fields** (`Visits_Last_Year` vs `Days_Since_Last_Visit` vs tenure) at the source system. Half the records are internally inconsistent.
3. **Produce a monthly or quarterly retention series**, either from historical snapshots or a cohort retention table, so the "getting worse" question can actually be answered. Report the number of patients lost alongside the rate.

**Do in parallel (low-cost, low-regret actions, given the consistent direction of the signals):**
4. **Follow up quickly with low scorers.** Contact patients who rate overall or wait-time satisfaction at 2.5 or below. This is the strongest and most consistent signal.
5. **Resolve billing issues and cut out-of-pocket surprises.** Only 8% of patients have billing issues, but they carry the highest adjusted risk.
6. **Push portal enrolment**, which currently stands at 21%. Treat it as a test rather than a sure win: portal users may simply be more engaged patients to begin with.
7. **For patients more than 35 miles away or with repeated no-shows**, pilot telehealth options and reminder or rescheduling outreach.

**Validate before scaling:** run steps 4–7 as controlled pilots, randomising which at-risk patients get outreach. Measure the effect on the *redefined* churn measure. Only then decide on larger investments.
