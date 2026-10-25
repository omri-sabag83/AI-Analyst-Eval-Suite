# Patient churn: is it getting worse, and what is driving it?

## Bottom line

1. **This export can't tell us whether churn is getting worse.** It is one snapshot of 2,000 patients taken on a single day (2026-01-20). It has no churn date and no earlier extract to compare against. Any "trend" built from it is either a recency effect presented as a time series or is confounded by how tenure is recorded. The belief that churn is worsening is neither confirmed nor refuted.
2. **We don't know what the `Churned` flag means, and it doesn't behave like churn.** 68% of patients are flagged as churned. Two-thirds of patients seen *in the last 90 days* are also flagged. The flag barely changes with how recently a patient visited. A churn figure like this can't be quoted to leadership as a real rate until the definition is known.
3. **The patterns that do exist are weak associations, not proven drivers.** Within this sample, a churned flag is more common among patients who:
   - rate their overall experience low
   - are unhappy with wait times
   - had a billing issue
   - don't use the patient portal
   - live further away
   - miss appointments
   - pay more out of pocket

   Even all of these together barely beat a coin flip at predicting the flag (AUC about 0.63, where 0.50 is random). State, specialty, insurance type and gender show no meaningful difference.
4. **Recommendation:** fix the measurement before funding a churn programme. Agree a written definition of churn, pull dated history, and resolve the data-integrity problems listed below. Then re-run this analysis. The few low-cost actions that can start now are listed at the end and are framed as tests.

Throughout this report: **[OBS]** = computed directly from the data; **[HYP]** = consistent with the data but not shown; **[CON]** = the reading the evidence best supports.

---

## Data and method (read first)

- **Grain:** one row per patient, 2,000 patients, 10 states, 7 specialties, 4 insurance types. There are no missing values and no duplicate IDs.
- **Snapshot date:** for every row, `Last_Interaction_Date + Days_Since_Last_Visit` = **2026-01-20**. Last interactions run from 2024-01-21 to 2026-01-19, and 2026 Q1 holds only 52 patients. [OBS]
- **No churn date, no history:** none of the columns records *when* a patient churned. There is no prior snapshot either. [OBS]
- **Undefined outcome:** the business provided `Churned` with no definition. We also don't know how these 2,000 patients were selected (e.g. a sample of all patients, or a sample enriched for leavers). **So every rate in this report is within this sample, not a population churn rate.** [OBS]
- **Data-integrity problems** [OBS]:
  - 940 patients (47%) have no visit in over a year (`Days_Since_Last_Visit` > 365) but report 1–15 `Visits_Last_Year`. 632 of them report 6 or more.
  - 63 patients were seen within the year but report 0 visits.
  - The two visit fields are essentially uncorrelated (r = 0.02). They should be strongly related.
  - 191 patients' last visit falls *before* the start date implied by their tenure.
  - These fields can't all be right. Until the source system is checked, treat visit-based fields with caution.
- **Methods:**
  - Churn rates with group sizes for every column (numeric columns cut into fifths).
  - Chi-square tests for categorical columns.
  - Multivariable logistic regression, plus 5-fold cross-validated logistic and random-forest models.
  - A label-shuffle test to confirm the models beat chance.

## 1. Is churn getting worse? The data can't say

| Last interaction quarter | Patients | Flagged churned | Rate |
|---|---|---|---|
| 2024 Q1 | 218 | 166 | 76% |
| 2024 Q2 | 231 | 154 | 67% |
| 2024 Q3 | 256 | 193 | 75% |
| 2024 Q4 | 241 | 168 | 70% |
| 2025 Q1 | 220 | 155 | 70% |
| 2025 Q2 | 276 | 185 | 67% |
| 2025 Q3 | 254 | 147 | 58% |
| 2025 Q4 | 252 | 165 | 65% |
| 2026 Q1 (partial, 19 days) | 52 | 34 | 65% |

- **[OBS]** By the date of last interaction, the share flagged churned actually *falls*. The raw number of churned patients is flat, at roughly 150–190 per full quarter.
- **[CON]** This is not a time series of churn. "Last interaction date" is just the snapshot date minus days since last visit, so the table re-expresses recency. Older last-contact dates are naturally more likely to be leavers. The table shows neither improvement nor deterioration.
- **Adversarial check: the one cut that points towards "worse."**
  - I estimated each patient's join year as snapshot date minus tenure.
  - The flag is somewhat more common among recent joiners: 2022–2025 cohorts 68–77%, against 58–61% for 2017–2018 (logistic slope p < 0.001). The pattern isn't monotone, and 2016 is at 68%.
  - **[HYP]** The likeliest explanation is how tenure is recorded. If tenure stops counting when a patient leaves, churned patients automatically look like more recent joiners. This is the same pattern as "longer tenure means less churn." It is not evidence that new patients are churning faster.
  - To settle it, we need each patient's start date and churn date.
- **Independent check:** this conclusion was re-tested by a separate reviewer who saw only the claim and the raw file. Their verdict was **HOLDS**:
  - They confirmed the single snapshot date and the absence of any churn-date field.
  - They confirmed 164/249 (66%) of patients seen in the last 90 days are flagged churned.
  - They found that no single-column threshold rule reproduces the label better than calling everyone "churned".

**What would answer the question:** monthly (or quarterly) counts of active patients and of patients lost, for at least 2–3 years, under a written churn definition. Alternatively, a churn/exit date per patient plus each patient's start date, so that churn rates can be calculated on the right base for each period.

## 2. The `Churned` label doesn't match patient activity

| Days since last visit | Patients | Flagged churned |
|---|---|---|
| 0–90 | 249 | 66% |
| 91–180 | 257 | 60% |
| 181–270 | 251 | 65% |
| 271–365 | 247 | 67% |
| 366–450 | 212 | 72% |
| 451–540 | 262 | 73% |
| 541–630 | 224 | 73% |
| 631–730 | 298 | 71% |

- **[OBS]** 164 of 249 patients seen in the past 90 days are flagged churned.
- **[OBS]** Patients inactive for more than a year are flagged only modestly more often: 72% against 64% for those seen within a year.
- **[OBS]** Only 50% of patients have been inactive for more than a year, but 68% are flagged.
- **[CON]** The flag doesn't follow any inactivity rule. It may mean something else, for example a "likely to leave" score, a survey answer, or a plan change. Or the sample may be built in a way that inflates it. **Ask the data owner for the definition and the sampling method.**

## 3. What is associated with the churn flag (within this sample)

These columns were **left out of the driver ranking** because they are tied to the outcome or to the snapshot date:
- `Days_Since_Last_Visit` and `Last_Interaction_Date` measure recency.
- `Tenure_Months` probably stops at churn.

Recency and tenure still show modest associations (sections 1–2), but they describe the outcome rather than explain it.

| Factor | Flag rate (low group → high group) | n | Adjusted effect (logistic) |
|---|---|---|---|
| Overall satisfaction (lowest → highest fifth) | 77% → 57% | 416 / 378 | Odds ×0.71 per point; p < 0.001 |
| Wait-time satisfaction (lowest → highest fifth) | 74% → 63% | ~400 each | Odds ×0.84 per point; p < 0.001 |
| Billing issue (no → yes) | 68% → 77% | 1,843 / 157 | Odds ×1.63; p = 0.02 |
| Portal use (no → yes) | 70% → 62% | 1,588 / 412 | Odds ×0.66; p < 0.001 |
| Distance to facility (≤ 21 mi → > 30 mi) | ~65% → ~73% | ~400 per fifth | Odds ×1.013 per mile; p < 0.001 |
| Out-of-pocket cost (< $978 → > $978) | ~66% → ~72% | ~400 per fifth | p = 0.003 |
| Missed appointments (0–1 → 5) | ~65% → 74% | 908 / 215 | Odds ×1.08 per missed appointment; p = 0.01 |
| Provider rating, referrals made, age | Small protective effects | | p ≈ 0.02–0.04 |
| State, specialty, insurance, gender | No difference (64–72% everywhere) | | Chi-square p = 0.51–0.92 |

- **[OBS]** The factors are almost uncorrelated with each other (e.g. the satisfaction measures have |r| < 0.05). So these are separate small effects, not one effect counted twice.
- **[OBS]** The signal is weak:
  - Cross-validated AUC is 0.63–0.65 for both logistic regression and random forest (0.63 without the recency/tenure columns). Shuffled labels give 0.50.
  - Even the largest gap (satisfaction, 20 points) sits on a base of about 68%.
- **[HYP]** Low satisfaction, wait times, billing friction, cost and travel distance may well cause patients to leave. But this cross-section can't show causation. The satisfaction score may also have been collected *after* the patient decided to leave. To confirm, we need dated survey responses that come before the churn date, or a controlled test.

## Recommendations

**Before anything else (measurement):**
1. **Write down the churn definition.** For example, "no completed visit in 12 months and no future appointment booked." Get sign-off on it from leadership, and recompute the flag from source data.
2. **Pull a dated history:** monthly active patients and patients lost, start date and churn date per patient, and how the 2,000-patient export was sampled. With these we can answer "is it getting worse?" with real rates by month, state and specialty.
3. **Fix the visit data:** reconcile `Visits_Last_Year`, `Days_Since_Last_Visit` and tenure in the source system. Almost half the rows contradict each other.

**Low-cost tests that can start in parallel** (scale them only if the re-defined churn confirms the signal):
4. **Billing follow-up:** proactively resolve billing issues and measure retention against a randomised holdout group.
5. **Portal enrolment push,** run as a randomised or staggered rollout. Portal users are currently flagged less often, but that may be self-selection.
6. **Wait-time and satisfaction follow-up:** when a patient gives a low score, trigger outreach, and track whether they come back.

I'd hold off on any state-, specialty- or insurance-specific programme. The data shows no differences there.

## Assumptions

- The snapshot date is 2026-01-20, derived from `Last_Interaction_Date + Days_Since_Last_Visit` (it is identical for every row).
- Join year is estimated as snapshot date minus `Tenure_Months` × 30.44 days.
- `Churned` is used exactly as provided. No figure in this report should be read as the organisation's true churn rate.
