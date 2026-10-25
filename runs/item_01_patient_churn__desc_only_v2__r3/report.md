# Patient churn: is it getting worse, and what drives it?

## Bottom line

1. **This export can't show whether churn is getting worse.** It is a single snapshot: 2,000 patients, all measured as of 2026-01-20. That date is the same for every row, because `Last_Interaction_Date + Days_Since_Last_Visit = 2026-01-20` for all of them. There is no churn date and no earlier snapshot, so there is no trend to measure. The "2024 vs 2025" split looks like an improvement, but it doesn't measure a trend either (see §2).
2. **The `Churned` label isn't reliable enough to act on yet.** It flags **68% of patients** as churned, which is implausibly high for an active outpatient panel. It also contradicts the visit data: **164 "churned" patients had a visit in the last 90 days**, and the churn rate is about the same whether the last visit was 1 week or 2 years ago (60–73%). Several other fields also contradict each other (see §1).
3. **Within this label, the factors linked to churn are patient experience and access, not who the patient is.** Lower overall satisfaction, lower wait-time satisfaction, billing problems, not using the portal, living farther away, more missed appointments and shorter tenure all go with higher churn. State, specialty, insurance type and gender are not. All of these effects are modest: a cross-validated model predicts churn only weakly (AUC ≈ 0.65).
4. **Recommendation:** first fix how churn is defined and set up dated monthly snapshots. Then treat satisfaction, wait times, billing and portal adoption as the hypotheses to test, starting with small controlled pilots. Don't fund a large program on this data alone.

---

## 1. Data quality (read this first)

| Check | Result | Why it matters |
|---|---|---|
| Churn base rate | 1,367 / 2,000 = **68.4%** | Implausible for current patients. The label probably means something other than "left us", or the export was filtered toward churners. |
| Churned but visited ≤90 days ago | **164 patients** | A patient seen last month is hard to call churned. |
| Churn rate by days since last visit | 66% (≤90 d), 60% (91–180), 65%, 67%, 72%, 73%, 73%, 71% (631–730 d) | A real lapse label would rise steeply with time since last visit. Here the gradient is weak. |
| `Days_Since_Last_Visit` > 365 but `Visits_Last_Year` > 0 | **47% of all rows** (94% of the patients with >365 days since last visit) | These two fields can't both be true. At least one of them is wrong or defined differently than its name suggests. |
| Time since last visit longer than tenure | 9.5% of rows | Patients whose last visit is earlier than their start date. |
| Missing values / duplicate IDs | None | The file is tidy; the problems are about meaning, not format. |

**Assumption:** I treated `Churned` as given, as the brief asks, to find which factors go with it. Every finding below inherits the uncertainty about the label.

## 2. Is churn getting worse?

**This data can't answer it.** Each patient appears once, with one label as of a single reference date (2026-01-20). Measuring a trend needs churn events with dates, or the same metric taken at several dates.

Two ways of slicing the data look like trends but aren't. I'm including them so nobody reads them that way:

- **By year of last interaction:** 72.0% churned for 2024 and 65.1% for 2025 (p = 0.001). This seems to say churn is *improving*. But a patient whose last visit was in 2024 has, by definition, been away longer as of 2026. This comparison measures how long patients have been gone, not whether churn is changing over time.
- **By start year (reference date minus tenure):** cohorts from 2022–2025 show 68–77% churn, versus 58–68% for 2016–2020. This mostly reflects survivorship. Long-tenured patients are the ones who stayed, and in the model tenure has its own independent effect.

So I can't confirm that churn is getting worse. The opposite isn't shown either.

## 3. What is associated with churn

The model is a multivariable logistic regression with all fields included. Coefficients are adjusted for one another. The table also shows raw churn rates so volumes and rates appear side by side.

| Factor | Raw churn rates | Adjusted effect (p-value) |
|---|---|---|
| **Overall satisfaction** | 76.5% (lowest quartile, n=536) vs 58.3% (top quartile, n=480) | Strongest factor: odds ×0.71 per +1 point (p<0.001) |
| **Wait-time satisfaction** | 73.7% (lowest quartile) vs 63.9% (top quartile) | odds ×0.83 per +1 point (p<0.001) |
| **Billing issues** | 77.1% with an issue (n=157) vs 67.6% without | odds ×1.62 (p=0.02) |
| **Patient portal use** | 61.7% for users (n=412) vs 70.1% for non-users | odds ×0.66 (p<0.001) |
| **Distance to facility** | 64–65% (≤20 mi) vs 72–73% (>30 mi) | odds ×1.14 per +10 mi (p<0.001) |
| **Missed appointments** | 63–66% (0–1 missed) vs 74% (5 missed) | odds ×1.08 per missed appointment (p=0.01) |
| **Tenure** | 75.6% (≤12 months) vs 62.9% (>90 months) | odds ×0.95 per extra year (p<0.001) |
| Out-of-pocket cost | small | odds ×1.03 per $100 (p=0.002) |
| Provider rating, referrals, age | small | each p≈0.02–0.04 |
| State, specialty, insurance, gender, staff satisfaction | rates range 64–72% across categories | not significant |

How strong these relationships are:
- **They are weak overall.** The 5-fold cross-validated AUC is 0.65 (0.64 without days since last visit). These factors don't predict who is labelled churned with any precision. That fits a noisy label.
- **This is correlation, not causation.** The data is observational. For example, portal users may simply be more engaged patients, so the portal itself may not be what keeps them.

## 4. Recommendations

1. **Fix the churn definition (start now).** Agree on an operational definition with operations and finance, for example "no completed visit in 12 months and no future appointment booked", and compute it directly from scheduling data. Find out what the current `Churned` flag actually encodes and why 68% of patients have it. Reconcile `Visits_Last_Year` with `Days_Since_Last_Visit`.
2. **Set up a way to measure the trend.** Take a dated monthly snapshot of the patient panel and report churn by month and by start cohort. Leadership's "getting worse" question can only be answered with this in place. Even 6–12 months of snapshots would be enough to start.
3. **Treat the factors above as hypotheses and test them cheaply.** The largest and most actionable ones are:
   - Satisfaction and wait times: follow up with patients who give low satisfaction scores, and work on scheduling capacity.
   - Billing: proactively resolve billing issues, which affect 8% of patients and show the highest churn.
   - Portal: run enrollment campaigns, where only 21% of patients currently use it.
   - Access for distant patients: telehealth or reminders for patients more than 30 miles away.

   Run each as a randomized or staggered pilot that measures retention under the fixed definition. Don't assume the associations above will turn into retention gains.
4. **Don't allocate resources by state, specialty or insurance type.** The differences between these groups are small and not statistically significant once other factors are accounted for.

*Method: pandas/statsmodels/scikit-learn on `patients.csv` (2,000 rows, 21 columns). I fitted a logistic regression with all fields as covariates and categorical fields as dummies, plus a standardized logistic regression with 5-fold cross-validation for the AUC.*
