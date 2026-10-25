# Patient Churn: Assessment and Recommendations

**Data:** `patients.csv`, 2,000 patients, 21 fields, no missing values. The `Days_Since_Last_Visit` values all line up exactly with a single snapshot date of **2026-01-20**. Last-interaction dates run from Jan 2024 to Jan 2026.

## Bottom line

1. **This export can't tell us whether churn is getting worse.** It is one snapshot. It has no churn dates, no history of earlier snapshots, and no written definition of "churned". The time cuts it does allow show **no sign of worsening**: patients whose last contact was more recent are *less* likely to be flagged as churned, not more.
2. **The `Churned` label is not trustworthy enough to manage against.** 68% of patients are flagged as churned. That rate is implausibly high for an active provider, and the label contradicts other fields (details below). Every driver finding below inherits this problem.
3. **With that caveat, the drivers that show up are consistent and make sense operationally:** low overall and wait-time satisfaction, billing problems, not using the patient portal, higher out-of-pocket cost, living farther from the facility, missed appointments, and short tenure. All of these effects are **modest**. Together they explain little (cross-validated AUC ≈ 0.65), so no single lever will move churn much.
4. **Recommendation:** first agree a definition of churn and rebuild the label from visit history. Then measure churn over time. Meanwhile, pilot low-cost actions on satisfaction, wait times, billing and portal adoption, set up so their effect can be measured.

## 1. Data quality comes first

| Check | Result | Why it matters |
|---|---|---|
| Base rate | 1,367 / 2,000 = **68.4%** flagged churned | Two-thirds of patients lost is not plausible for an ongoing business. The label probably means something broader than "left", or it was set loosely. |
| Recently seen patients flagged churned | **46 of 77** patients seen in the last 30 days (60%) are flagged churned; so are 63% of those seen in the last 150 days | Someone seen last week is hard to call "churned" under any normal definition. |
| Recency barely separates churned from retained | Churn is 63% for patients last seen ≤150 days ago vs 71–74% for those last seen 450+ days ago | A recency-based definition (e.g., "no visit in 12/18 months") would give a much sharper split than this. |
| Visit fields contradict each other | **940 of 996** patients whose last visit was more than 365 days ago still show `Visits_Last_Year` > 0 (median 8) | Either "last year" doesn't mean the 12 months before the snapshot, or the fields come from different extracts or dates. |
| Survey fields | Satisfaction scores are present for 100% of patients | Complete survey coverage is unusual. Ask whether these are imputed or modelled values rather than real responses. |

**Assumption:** I took `Churned` as given in order to profile drivers, because it is the business's stated outcome. I treat the results as directional, not as effect sizes.

## 2. Is churn getting worse?

Because there are no churn dates, I used the two time proxies in the data:

**Churn rate by quarter of last interaction**

| 2024Q1 | 2024Q2 | 2024Q3 | 2024Q4 | 2025Q1 | 2025Q2 | 2025Q3 | 2025Q4 | 2026Q1* |
|---|---|---|---|---|---|---|---|---|
| 76% | 67% | 75% | 70% | 70% | 67% | 58% | 65% | 65% |
| n=218 | 231 | 256 | 241 | 220 | 276 | 254 | 252 | 52 |

\*20 days only.

The trend is downward: odds ratio ≈ 0.73 per year of more recent contact, 95% CI 0.62–0.85. This is mostly what you would expect anyway, since recently seen patients are less likely to have left. So it is **not evidence of improvement either, just no evidence of worsening.**

**Churn rate by approximate join year** (join year = snapshot date minus tenure): 2016 68%, 2017 58%, 2018 61%, 2019 71%, 2020 66%, 2021 70%, 2022 77%, 2023 71%, 2024 68%, 2025 76%. Recent cohorts are noisy but look somewhat higher. However, this comparison suffers from survivorship bias: the older cohorts only include patients who were still on the books at export time. It cannot be read as a trend.

**Conclusion:** The data neither confirms nor refutes leadership's belief. To answer the question you need churn measured *as of* successive dates (e.g., monthly), using one fixed definition.

## 3. What is associated with churn

Below are univariate churn rates, plus a multivariable logistic regression that includes every field (demographics, state, specialty and insurance as controls).

| Factor | Univariate churn rate | Adjusted odds ratio (95% CI) |
|---|---|---|
| Overall satisfaction (per +1 point) | 77% in the lowest fifth vs 57% in the highest fifth | **0.71** (0.64–0.78) |
| Wait-time satisfaction (per +1 point) | 74% lowest vs 63% highest | **0.83** (0.75–0.92) |
| Billing issue | 77% with vs 68% without (n=157 with) | **1.62** (1.08–2.43) |
| Portal user | 62% users vs 70% non-users | **0.66** (0.52–0.84) |
| Distance (per +10 miles) | 65% (<21 mi) vs 72–73% (>30 mi) | **1.14** (1.06–1.22) |
| Out-of-pocket cost (per +$100) | 64–67% (<$978) vs 72% (>$978) | **1.03** (1.01–1.05) |
| Missed appointments (per +1) | 63–66% (0–1 missed) vs 74% (5 missed) | **1.08** (1.02–1.15) |
| Tenure (per +1 year) | 76% in first year vs 63% at 7.5+ years | **0.94** (0.91–0.98) |
| Provider rating (per +1) | 71–72% vs 65–67% | 0.86 (0.75–0.99) |
| Referrals made (per +1) | 72% (0) vs 66% (3) | 0.91 (0.83–1.00) |

**Not material once other factors are controlled:** state (64–72%), specialty (64–70%), insurance type (67–71%), gender, staff satisfaction and visit count. None is statistically significant. Differences between states and specialties look like noise, so I would not target particular regions or service lines on this evidence.

**Signal strength:** pseudo-R² is 0.07. Cross-validated AUC is 0.65 for logistic regression and 0.63 for gradient boosting. Dropping recency barely changes AUC (0.64), so the model is not just picking up "hasn't visited lately". The drivers are real but weak. Possible reasons are that the label is noisy, or that the main causes of churn (moves, insurance changes, death, care completed) aren't in this data.

**Combined example:** among patients with low overall satisfaction (≤2.9) who don't use the portal (n=662), churn is 77%. Among satisfied portal users (n=237) it is 54%.

These are associations, not proven causes. For example, portal users may simply be more engaged patients to begin with.

## 4. Recommendations

1. **Fix the measurement (now, low cost, highest value).**
   - Write down a churn definition, e.g., "no completed visit in 18 months and no future appointment booked", with exclusions for deceased patients, transfers and completed episodes of care.
   - Rebuild `Churned` from raw visit and scheduling records.
   - Reconcile `Visits_Last_Year` with `Days_Since_Last_Visit`.
   - Confirm whether the satisfaction scores are actual survey responses.
2. **Answer the "worse?" question properly.** Compute monthly churn as at each month-end for the last 24–36 months using the fixed definition. Break it down by state and specialty, and check whether any change comes from changes in rates or from changes in patient mix.
3. **Pilot the levers the data points to, with control groups so the effect can be measured:**
   - **Wait times and experience:** follow up on low satisfaction scores (≤2.9 covers about 42% of patients).
   - **Billing:** fast-track resolution for the roughly 8% of patients with billing issues. This is the largest per-patient effect and the group is small and easy to identify.
   - **Portal adoption:** only 21% use the portal. Run an onboarding push, especially at the first visit, since first-year patients churn the most.
   - **Access:** offer telehealth or reminder outreach for patients more than 30 miles away and those with repeated missed appointments.
   - **Cost:** contact high out-of-pocket patients (over about $1,000) about payment plans or financial counselling.
4. **Don't build a churn-risk scoring model on this label yet.** With an AUC of about 0.65 and a questionable outcome definition, it would rank patients only slightly better than chance.

## Assumptions and limitations
- The snapshot date is 2026-01-20, inferred from the date fields, which agree exactly.
- I assumed `Churned` reflects status at the snapshot date. Its definition is unknown.
- Join year is approximated as snapshot date minus tenure, using 30.44 days per month.
- The data is cross-sectional, so every driver finding is correlational.
