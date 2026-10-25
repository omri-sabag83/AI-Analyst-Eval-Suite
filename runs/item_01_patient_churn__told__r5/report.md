# Patient churn: is it getting worse, what drives it, what to do next

## Bottom line

1. **This export can't show whether churn is getting worse, and none of the views it allows show it rising.** The file is one point-in-time snapshot with no date for when patients churned. Grouped by last-interaction date, both the number and the share of churned patients are flat or falling. The cut that does rise (newer patients churn more) is how loyalty normally works, not a trend over time.
2. **The `Churned` field itself needs to be explained before anyone acts on it.** 68% of patients are flagged as churned, which is too high to be believable for an outpatient provider. 60% of patients seen in the last 30 days are also flagged as churned. Either the label means something other than "patient left", or this file is not a representative sample of patients.
3. **The factors linked to the label are weak but consistent.** The strongest is low overall satisfaction. Smaller ones are poor wait-time satisfaction, not using the patient portal, billing issues, distance to the facility, missed appointments and shorter tenure. Location, specialty, insurance type and gender make no detectable difference. Together these factors only modestly predict who is flagged (model accuracy score AUC ≈ 0.64; 0.5 means no better than chance, 1.0 means perfect).
4. **Recommendation:** fix how churn is defined and measured first. In parallel, run a few cheap, controlled tests on the most plausible levers. Don't start a large retention programme on this data.

Every figure below describes **this file of 2,000 patients only**. None of them should be read as the organisation's actual churn rate.

Tags: **[OBS]** = calculated from the data; **[HYP]** = plausible but not shown; **[CON]** = the reading the evidence best supports.

---

## Data and method (read first)

- **What the file covers:** one row per patient, 2,000 patients, 21 columns, no missing values. Last-interaction dates run from 2024-01-21 to 2026-01-19. For every row, last-interaction date plus days since last visit equals **2026-01-20**, so this is a single snapshot taken on that date. **[OBS]**
- **No churn date or history.** Nothing in the file says *when* a patient churned, and there is no earlier snapshot to compare with. A churn trend needs churn events dated over time and the number of active patients in each period. Neither is here. **[OBS]**
- **The `Churned` label has no definition and doesn't behave like real churn** **[OBS]**:
  - 1,367 of 2,000 patients (68.4%) are flagged as churned.
  - Of the 77 patients seen in the last 30 days, 46 (59.7%) are flagged as churned.
  - The label barely changes with time since the last visit:

    | Days since last visit | Churn rate | Patients |
    |---|---|---|
    | 0–90 | 66% | 249 |
    | 91–180 | 60% | 257 |
    | 181–365 | 66% | 498 |
    | 366–540 | 73% | 474 |
    | 541–730 | 72% | 522 |

  - With a definition like "no visit in 12 months", patients not seen for over a year would be close to 100% churned and recent visitors close to 0%.
- **Fields that contradict each other** **[OBS]**:
  - 996 patients were last seen more than 365 days ago, yet 940 of them have at least one visit in `Visits_Last_Year`.
  - 191 patients have a last visit dated before their tenure began, i.e. last visit earlier than they joined.

  Either some fields come from different time periods, or the data is synthetic or loosely joined.
- **Method:**
  - Churn rate with patient counts for every segment.
  - A logistic regression of `Churned` on all patient attributes, reporting statistical significance and average marginal effects.
  - A check with a second model type (gradient boosting with permutation importance).
  - `Days_Since_Last_Visit` and `Last_Interaction_Date` are left out of the driver ranking because they are tied to the snapshot date and to how churn is usually defined. They are reported separately.

## 1. Is churn getting worse?

**[CON] The data doesn't support "getting worse". It can't measure a trend at all.**

Churn by half-year of last interaction **[OBS]**:

| Last interaction | Patients | Churned | Churn rate |
|---|---|---|---|
| 2024 H1 | 449 | 320 | 71.3% |
| 2024 H2 | 497 | 361 | 72.6% |
| 2025 H1 | 496 | 340 | 68.5% |
| 2025 H2 | 506 | 312 | 61.7% |
| 2026 H1 (partial, 19 days) | 52 | 34 | 65.4% |

- Neither the count nor the rate rises. The rate falls, and the fall is statistically significant (p < 0.001).
- This is **not** evidence that churn is improving. Grouping by last-interaction date really groups patients by how recently they were seen. Recently seen patients should naturally look less churned.
- **The one rising cut:** if patients are grouped by joining year (snapshot date minus tenure), newer patients churn more. Joiners in 2017 churn at 58%, joiners in 2022–2025 at about 68–77% (2025 joiners: 76% of 193). **[OBS]**
  - In a single snapshot, joining year and tenure are the same thing. New patients always leave more often than established ones. That's the normal tenure effect, not a sign that things changed over time. **[CON]**
  - If anyone shows leadership this cut as evidence of worsening, this is the counter-argument.
- **[HYP]** Leadership's sense of worsening may come from another source, such as falling visit volumes or a different report. Before treating this export as the evidence, find out which numbers prompted the concern.

*An independent check by a separate analyst process that didn't see this reasoning reproduced every number above (verdict: holds, with the joining-year caveat added above).*

## 2. What is associated with the `Churned` flag?

These factors are linked to the flag as given. Because the flag's meaning is unclear (above), they are **associations with the flag**, not proven causes of patients leaving. **[OBS]** unless marked otherwise.

| Factor | Churn rate across the range (patients) | Adjusted effect on churn probability* |
|---|---|---|
| Overall satisfaction | ≤2: 78% (305) → 2–3: 74% (590) → 3–4: 66% (552) → 4–5: 59% (553) | −6.9 pts per scale point (p<0.001) |
| Patient portal use | non-users 70% (1,588) vs users 62% (412) | −8.3 pts (p<0.001) |
| Billing issue | none 68% (1,843) vs had one 77% (157) | +10 pts (p≈0.015; small group) |
| Wait-time satisfaction | — | −3.5 pts per scale point (p<0.001) |
| Distance to facility | ≤15 mi 63% (573) → 15–30 mi 68% (630) → 30–50 mi 73% (797) | +2.6 pts per 10 miles (p<0.001) |
| Missed appointments | 0–1: 65% (908) → 2–3: 70% (597) → 4–5: 73% (495) | +1.6 pts per missed appointment (p≈0.014) |
| Tenure | ≤12 months 76% (193) vs 91–120 months 63% (528) | −1.0 pt per 10 months (p<0.001) |
| Provider rating, referrals, age, out-of-pocket cost | small effects | each roughly 1–3 pts, p 0.002–0.04 |
| State, specialty, insurance type, gender, staff satisfaction | 64–72% across groups | not significant |

\*Average marginal effect from a logistic regression with all attributes included, excluding the recency fields. "Pts" = percentage points.

- **The ranking holds across model types.** Gradient boosting also ranks overall satisfaction clearly first, followed by tenure, provider rating, distance, age and cost. **[OBS]**
- **The signal is weak.** Cross-validated accuracy is AUC ≈ 0.64–0.65, and the regression explains little of the variation (pseudo-R² ≈ 0.07). Even the strongest factor shifts churn by about 20 points on a 68% base. No single lever explains most of the churn. **[CON]**
- **The factors don't overlap.** Correlations between them are near zero; the only exception is visits vs missed appointments at 0.34. So each one is a separate, small association rather than one underlying cause showing up several times. **[OBS]**
- **Real-world causes are hypotheses.** **[HYP]**
  - Dissatisfaction, billing friction and travel burden could plausibly push patients away.
  - Portal use may only mark already-engaged patients rather than keep them.
  - Confirming any of these needs a controlled test or dated before/after data.

## 3. Recommendations

**Do first (diagnosis):**
1. **Get a written definition of `Churned` from whoever produced it.** Ask what makes a patient churned and as of what date. Also ask how these 2,000 patients were chosen (all patients, a sample, or a list pulled for a churn study?). Until that's answered, don't quote 68% as a churn rate.
2. **Rebuild churn from visit records with a clear rule.** For example: no completed visit in 12 (or 18) months, excluding deaths, moves out of the service area and planned discharges. Calculate it **monthly or quarterly** as churned patients ÷ patients active at the start of the period. That's the only way to answer "is it getting worse".
3. **Check data quality at the source.** Resolve the 940 patients with visits last year but no visit in over a year, and the 191 patients last seen before they joined.
4. **Find out what prompted leadership's concern** (which report or metric), and check it against the rebuilt measure.

**Then (low-cost, testable — only after step 1 confirms the label is meaningful):**
- Run small randomised pilots on the levers the data points to:
  - follow-up outreach to patients who give low satisfaction scores;
  - faster resolution of billing issues;
  - portal sign-up at check-in;
  - telehealth or reminder support for patients living more than 30 miles away or with repeated missed appointments.
- Measure each pilot against a control group using the rebuilt churn measure.
- Don't build a full retention programme until the measure exists: on this data the expected gains are a few points at most, and they rest on a label we can't yet interpret.

## Assumptions
- `Churned` is used as provided, even though its definition is unknown.
- The snapshot date is taken to be 2026-01-20, derived from the date fields.
- Joining year is approximated as the snapshot date minus `Tenure_Months` (30.44 days per month).
- Satisfaction scales are treated as numeric 1–5 scores.
