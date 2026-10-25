# Patient Churn Assessment

**Data:** `patients.csv`, 2,000 patients, 21 fields, with no missing values or duplicates. It is a single snapshot. Every record's `Last_Interaction_Date` + `Days_Since_Last_Visit` comes to **2026‑01‑20**, so that is the extract date.

## Bottom line

1. **This data cannot show whether churn is getting worse.** It is one snapshot with no history of churn rates. The only date field looks like a trend if you plot it, but that pattern is built into how the field works (explained below). The "worsening" belief is neither confirmed nor refuted.
2. **The `Churned` flag should not be trusted as it stands.** It marks **68.4%** of patients as churned, including **60% of patients seen in the last 30 days**. Several other fields also contradict each other. Any churn figure built on this flag, including the one leadership is reacting to, should be treated as unverified.
3. **Taking the flag at face value, the signals that stand out are patient experience and access:** overall and wait-time satisfaction, distance, out-of-pocket cost, billing problems, missed appointments, and portal use. All of these effects are modest, and together they explain little (cross-validated AUC ≈ 0.65).
4. **Recommendation:** first fix the churn definition and get dated history, then act. In the meantime, start low-regret pilots on wait times, billing and the portal.

---

## 1. Is churn getting worse? It can't be determined from this file

- There is no time series. Each patient appears once, with no churn date, no sign-up date, and no earlier snapshots.
- Churn rate by quarter of `Last_Interaction_Date` falls from about 76% (2024 Q1) to about 65% (2025 Q4). That looks like churn **improving**, but the pattern is expected by construction. Anyone whose last contact was long ago is more likely to have lapsed by definition, so older last-contact dates always show more churn. This is not evidence of a trend in either direction, and certainly not evidence that churn is worsening.
- Tenure can be used as a rough proxy for when a patient joined. Newer patients (≤48 months) show 68–77% churn and the longest-tenured (84–108 months) show about 58–61%. But this is a cross-section of *the patients still in the export*, so it mixes "newer cohorts churn more" with the normal pattern that new patients are always the most likely to leave. It cannot show that churn is changing over time.

**Needed to answer the question:** monthly or quarterly churn rates over several years, computed with one fixed definition (e.g., "no visit in 18 months" measured at each period end), or at least a churn date and a first-visit date per patient.

## 2. Data-quality problems that undermine the `Churned` label

| Check | Finding | Why it matters |
|---|---|---|
| Overall churn rate | 68.4% (1,367 / 2,000) | Far above what an outpatient provider would normally see. It suggests the flag means something broader than "left us". |
| Recency vs. churn | Churn is 60% among patients seen ≤30 days ago, 66% at 0–90 days, and only rises to about 72% at 365–730 days | A patient seen last week usually can't be meaningfully "churned". The flag hardly depends on recency. |
| Visits vs. recency | 94% of patients whose last visit was >365 days ago still show `Visits_Last_Year` > 0 | These two fields contradict each other: either a reference date is wrong or the fields come from different periods. |
| Churned patients' activity | Churned patients have *more* visits last year (7.8 vs 7.3) | This is the opposite of what real attrition would show. |
| Plausibility | Pediatrics patients are aged 18–90 (median 54). 75% of Medicare patients are under 65 | This points to synthetic, scrambled or mis-joined fields. Segment results by specialty or payer should be interpreted cautiously. |

**Assumption:** I analysed the data as provided and treated `Churned` as the business's outcome, as instructed. Every driver result below inherits the label's problems.

## 3. What is associated with the flag

These come from a logistic regression with all fields: odds ratio (OR) per one standard deviation, controlling for everything else. Results are consistent with simple cut tables.

| Factor | Effect | Raw churn rate by group |
|---|---|---|
| Overall satisfaction | **Strongest.** OR 0.71 per SD (p<0.001) | 77% in the lowest fifth → 57% in the highest fifth |
| Wait-time satisfaction | OR 0.83 (p<0.001) | 74% in the lowest quarter → 64% in the highest quarter |
| Distance to facility | OR 1.20 (p<0.001) | 64–65% under 20 miles → 72–73% over 30 miles |
| Out-of-pocket cost | OR 1.21 (p=0.002) | 65–67% in the bottom half → 72% in the top quarter (>$1,368) |
| Days since last visit | OR 1.21 (p<0.001) | See the recency issue above |
| Portal usage | OR 0.85 (p=0.001) | 62% among users vs 70% among non-users |
| Tenure | OR 0.85 (p=0.001) | Newer patients churn more |
| Missed appointments | OR 1.15 (p=0.01) | 63–66% with 0–1 missed → 71–74% with 3–5 missed |
| Billing issues | OR 1.14 (p=0.02) | 77% with a billing issue vs 68% without. Higher at every satisfaction level |
| Provider rating, referrals, age | Small (OR 0.89–0.90, p 0.02–0.04) | |
| State, specialty, insurance, gender, staff satisfaction | **Not significant** | State range 64% (CA) to 72% (GA); specialty range 64% to 70% |

**Caveat on strength:** even combined, these factors predict churn poorly (cross-validated AUC 0.65 with logistic regression, 0.63 with gradient boosting; pseudo‑R² 0.07). They are useful directional signals, not reliable explanations. Most of the variation in the flag is unexplained, which fits the label being noisy. All results are associations, not proven causes.

## 4. Recommendations

1. **Fix the measurement before acting on "worsening churn" (do this first).**
   - Agree on a written churn definition. For example: active patient with no completed visit or scheduled appointment in 18 months, excluding deaths, moves and planned discharges.
   - Ask the data owner how `Churned` is currently set, and reconcile `Visits_Last_Year` with `Days_Since_Last_Visit`, specialty with age, and Medicare with age.
   - Rebuild a monthly churn series for the last 2–3 years from visit-level data using that definition. Only then can you say whether churn is getting worse.
2. **Low-regret actions the current evidence supports.** These are worth doing regardless, measured as pilots with control sites or groups:
   - **Wait times and access:** reduce waits, and offer telehealth or satellite options for patients more than 30 miles away.
   - **Billing:** resolve billing issues quickly, and offer cost estimates or payment plans to patients with high out-of-pocket costs.
   - **Engagement:** push portal enrolment, and set up reminder and outreach workflows for patients with repeated missed appointments or long gaps since their last visit.
   - **New patients:** onboarding and follow-up in the first year, where the churn flag is highest.
3. **Don't target by state, specialty or payer yet.** The differences between them are small and not statistically significant, and those fields have plausibility problems.
4. **Track going forward:** monthly churn (once redefined), overall and wait-time satisfaction, billing-issue rate and portal adoption, broken out by distance band and tenure.
