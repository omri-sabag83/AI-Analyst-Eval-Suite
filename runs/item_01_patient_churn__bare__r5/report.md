# Patient Churn: Is It Getting Worse, What Drives It, What To Do

**Data:** `patients.csv`, 2,000 patients, one row each, no missing values. `Last_Interaction_Date + Days_Since_Last_Visit` comes to **2026‑01‑20** for every row, so this is a single snapshot taken on that date.

## Bottom line

1. **This export can't show whether churn is getting worse.** It's one snapshot with no churn dates and no earlier snapshots. The two time cuts it does allow give no reliable sign of a worsening trend, and both are biased by how they're built (details below).
2. **The `Churned` flag is not reliable enough to manage against.** 68% of patients are flagged as churned, which is implausibly high for an active outpatient base. The flag also barely matches visit recency, and several fields contradict each other.
3. **Taking the flag as given, the drivers are modest and actionable:** low overall and wait‑time satisfaction, distance to the facility, billing problems, out‑of‑pocket cost and missed appointments push churn up. Patient‑portal use, longer tenure and referrals go with less churn. Insurance type, specialty, state and gender make no meaningful difference.
4. **Recommendation:** first fix the churn definition and start keeping dated snapshots, so the trend question can actually be answered. In parallel, run low‑cost, testable retention pilots on wait times, billing and portal adoption.

## 1. Is churn getting worse?

The overall flagged churn rate is **68.4%** (1,367 of 2,000). The file has no churn date, so I could only look at time in two indirect ways:

| View | Result | Why it can't settle the question |
|---|---|---|
| Churn by quarter of last interaction | 76% (2024 Q1) → 65–67% (2025 Q4 / 2026 Q1); range 58–76%, no steady direction | Patients seen recently are naturally less likely to be flagged, so this mostly measures recency, not a trend |
| Churn by year the patient joined (snapshot date minus tenure) | Joined 2016–2018: 58–68%; joined 2022–2025: 68–77% | Survivorship: long‑tenure patients are by definition the ones who stayed. A real trend can't be separated from this bias |

**Conclusion:** there is **no evidence in this data** that churn is worsening, and no evidence that it isn't. Leadership's belief can't be confirmed or refuted from this export.

## 2. Problems with the outcome field and the data

These affect how much weight any finding can carry:

- **Implausible base rate.** If 68% of patients had truly left, the organization would be in crisis. The flag probably means something broader, such as "no visit in X months" or "any lapse in some window", or it's mislabeled.
- **The flag barely tracks recency.**
  - 445 patients not seen in over 180 days are flagged *not* churned.
  - 164 patients seen in the last 90 days are flagged churned.
  - Churn rate is 66% for patients seen within 90 days and 72% for those not seen in 540+ days. That gap is tiny for something called "churn".
- **Internal inconsistencies:**
  - 940 patients (47%) have `Visits_Last_Year > 0` but `Days_Since_Last_Visit > 365`, which is impossible if both fields mean what their names say.
  - 191 patients have a last visit earlier than their tenure start.
  - Every "Pediatrics" patient is aged 18–86.
- **Weak predictability.** A model using every available field separates churners from non‑churners only slightly better than chance (cross‑validated AUC 0.65 for logistic regression, 0.63 for gradient boosting). Either churn is driven mostly by things not recorded here, or the label is noisy. Both are likely.

## 3. What is associated with churn (taking the flag at face value)

Multivariable logistic regression on all fields (McFadden pseudo‑R² = 0.07). The "Raw churn rate" column is a simple univariate comparison, not adjusted for other factors.

| Factor | Direction | Raw churn rate (low → high group) | Adjusted effect (p) |
|---|---|---|---|
| Overall satisfaction | Higher → less churn | 77% (bottom fifth) → 57% (top fifth) | OR 0.71 per point (p<0.001) — strongest |
| Wait‑time satisfaction | Higher → less churn | 74% → 63% | OR 0.83 per point (p<0.001) |
| Distance to facility | Farther → more churn | 65% (<21 mi) → 72–73% (>30 mi) | OR 1.14 per 10 mi (p<0.001) |
| Patient‑portal use | Users churn less | 70% non‑users vs 62% users | OR 0.66 (p=0.001) |
| Billing issues | More churn | 68% vs 77% | OR 1.62 (p=0.02) |
| Out‑of‑pocket cost | Higher → more churn | 66% (<$1k) → 72% (>$1k) | OR 1.03 per $100 (p=0.002) |
| Missed appointments | More → more churn | 63–66% (0–1) → 74% (5) | OR 1.08 each (p=0.01) |
| Tenure | Longer → less churn | 72–74% (<4 yrs) → 65% (>6 yrs) | OR 0.995/month (p=0.001) |
| Referrals made, provider rating, age | Small protective effects | — | p=0.02–0.04 |
| Insurance, specialty, state, gender, staff satisfaction | **No significant effect** | 64–74% across all groups | n.s. |

Factors stack up. Patients with low satisfaction (<2.9) who also live more than 30 miles away churn at **79%**, against **60%** for satisfied patients living nearby.

**Caveats:**
- These are associations, not proven causes. Portal users, for example, may simply be more engaged patients to begin with.
- Every individual effect is small. No single lever will move churn dramatically.

## 4. Recommendations

**Fix the measurement first (weeks, low cost):**
1. **Write down and agree on what "churned" means.** For example: "no completed visit in 18 months and no future appointment", or "records transferred out". Then recompute the flag from source systems and check whether the 68% rate holds up.
2. **Fix the contradictory fields.** Reconcile Visits_Last_Year against Days_Since_Last_Visit, tenure against last visit, and the Pediatrics age data with the data owners.
3. **Start keeping dated history.** Save a monthly snapshot of the active patient list, or record a churn date for each patient. That makes it possible to track cohort retention (for example, 12‑month retention by start quarter), which is what actually answers "is churn getting worse?".
4. **Collect the reasons patients leave.** Short exit surveys or outreach calls would help explain the large share of churn this data can't account for.

**Retention pilots on the measurable levers (start now, measure with controls):**
5. **Wait times and overall experience.** Satisfaction is the strongest signal. Target the sites and specialties with the lowest wait‑time scores.
6. **Billing.** Run a billing‑error resolution workflow and up‑front cost estimates for patients with high out‑of‑pocket costs (>$1k).
7. **Portal adoption.** Only 21% of patients use the portal. Push enrollment, reminders and online scheduling. Also aim to reduce missed appointments.
8. **Distant patients.** Offer telehealth or follow‑up options to patients living more than 30 miles away.
9. **Run each pilot as a randomized or matched test** against the corrected churn definition. The current data can't show causation, so the tests have to.

**What not to do:** don't reallocate resources by state, specialty or insurance type based on churn. These show no meaningful differences in this data.

## Assumptions

- `Churned` was analysed as provided. Its exact definition and time window are unknown.
- The snapshot date (2026‑01‑20) is inferred from the date arithmetic described above.
- Join year was approximated as the snapshot date minus `Tenure_Months` × 30.44 days.
