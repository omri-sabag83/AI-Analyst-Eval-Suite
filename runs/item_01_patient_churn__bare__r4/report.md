# Patient Churn Assessment

**Data:** `patients.csv`, 2,000 patients, one row each, as of a single snapshot. Every row satisfies `Last_Interaction_Date + Days_Since_Last_Visit = 2026-01-20`, so that is the extract date. No values are missing.

## Bottom line

1. **This data cannot show whether churn is getting worse.** The extract is one point in time. It has no churn date and no history, so there is no churn rate over time to compare. The proxies that are available don't show a worsening trend either (see §1).
2. **The `Churned` flag should not be trusted until it is defined.** It marks 68% of patients as churned. That includes 66% of patients seen in the last 90 days, and the flag barely depends on how long ago a patient was last seen. Other fields in the extract also contradict each other (see §2).
3. **The drivers are consistent but weak.** Low overall satisfaction, low wait-time satisfaction, billing problems, not using the portal, living far from the facility, higher out-of-pocket costs, missed appointments and shorter tenure are each linked to higher churn. All of them together predict churn only modestly (cross-validated AUC about 0.65, where 0.5 is a coin flip). Demographics, state, specialty and insurance type make no meaningful difference (see §3).
4. **Recommendation:** first fix the churn definition and set up a monthly churn measure over time. Then pilot the actions that are cheapest and best supported: portal enrolment, faster billing resolution, wait-time improvements, and outreach to dissatisfied, far-away or newer patients. Measure the pilots against a control group (see §4).

---

## 1. Is churn getting worse?

The data has no way to answer this directly. Each patient appears once, and the churn flag has no date attached, so a churn rate per period can't be built. The two proxies that exist don't support the view that churn is getting worse:

| Proxy | What it shows | Why it can't prove a trend |
|---|---|---|
| Churn by quarter of last interaction | 2024 Q1 76%, Q2 67%, Q3 75%, Q4 70%; 2025 Q1 70%, Q2 67%, Q3 58%, Q4 65% | If anything it's flat to falling. But this is just "days since last visit" in another form, so it describes recency, not the calendar. |
| Churn by tenure (when the patient joined) | ≤12 months 76%, 12–36 months about 69%, 36–60 months 73%, 60–90 months 67%, 90–120 months 63% | Newer patients churn somewhat more. That is the usual early-attrition pattern plus survivorship (long-tenure patients are, by definition, the ones who stayed). It isn't evidence that recent years got worse. |

**Assumption:** the belief that churn is getting worse comes from outside this extract, such as finance or visit volumes. It should be tested with dated data (see §4).

## 2. Problems with the data and the churn label

- **The churn rate is implausibly high.** 68.4% churned (1,367 of 2,000) would be extreme for outpatient care.
- **The flag doesn't match recency.** Churn is 66% for patients last seen 0–90 days ago, 60% at 90–180 days, 64–67% at 180–365 days, and 72–73% beyond 365 days. A patient seen last week who is flagged as churned is hard to explain under any normal definition.
- **The visit fields contradict each other.** 940 patients have no visit in over 365 days, yet report one or more visits in the last year (median 8).
- **The Pediatrics patients are all adults.** All 284 are aged 18 to 90; the youngest patient in the whole file is 18.
- **The variables are almost uncorrelated with each other** (all |r| < 0.06 except visits vs. missed appointments). Real patient records usually show more structure. The extract may have been assembled or simulated, and should be checked against the source system.

Because of these problems, every finding below is about whatever the business's `Churned` flag actually measures. That may not be real patient loss.

## 3. What is associated with churn

**Method:** a multivariable logistic regression on all fields, so each effect is measured with the others held constant. A gradient-boosting model was also checked, and the regression results were confirmed with simple group comparisons.

**Statistically significant factors** (odds ratio per one standard deviation, or for yes/no flags; above 1 means more churn):

| Factor | Effect (OR) | Churn rate by group |
|---|---|---|
| Overall satisfaction (higher) | **0.71** per SD, p<0.001 | 78% at scores ≤2.0 vs 52% at 4.5–5.0 |
| Billing issue (yes) | **1.62**, p=0.02 | 77% vs 68% |
| Portal user (yes) | **0.66**, p<0.001 | 62% vs 70% |
| Wait-time satisfaction (higher) | 0.83 per SD, p<0.001 | 72–73% at ≤3 vs 65% at >3 |
| Days since last visit | 1.21 per SD, p<0.001 | 64% within a year vs 72% beyond |
| Out-of-pocket cost | 1.21 per SD, p=0.002 | 64–67% below $980 vs 72% above |
| Distance to facility | 1.20 per SD, p<0.001 | 65% under 20 miles vs 73% over 30 miles |
| Missed appointments | 1.15 per SD, p=0.01 | 63–66% with 0–1 missed vs 74% with 5 |
| Tenure (longer) | 0.85 per SD, p<0.001 | 76% in the first year vs 63% after 7.5+ years |
| Age (older) | 0.89 per SD, p=0.02 | 77% for ages 18–30 vs 65–67% for 45+ |
| Provider rating; referrals made | about 0.90 per SD, p≈0.03–0.04 | small |

**No meaningful effect:** gender, state (64–72%, none significant), specialty (64–70%, none significant), insurance type (67–71%), staff satisfaction, and visits in the last year.

**These effects are small.** Using every field, the models separate churners from non-churners only modestly (cross-validated AUC 0.65 for logistic regression, 0.63 for gradient boosting). Most of the variation in the flag is not explained by anything in this file. That fits with the label problems in §2. It also means a risk score built on this data would target outreach poorly.

All of these are associations, not proven causes. For example, dissatisfied patients may also be the ones with billing problems.

## 4. Recommendations

1. **Define churn before acting on it (next 2–4 weeks).** Agree a written, clinically sensible rule, for example "no visit or scheduled appointment in 12 or 18 months, excluding deaths, moves and completed episodes of care." Re-derive the flag from visit records and reconcile it with the current `Churned` field. Fix the fields that contradict each other: visits vs. days since last visit, and specialty vs. age.
2. **Build the trend leadership is asking about.** Pull dated visit history and compute churn per month or quarter for each joining cohort under the new definition. Only that will show whether churn is actually getting worse, and in which states or service lines.
3. **Run low-cost pilots on the best-supported levers, with control groups:**
   - **Patient portal enrolment** at check-in. Portal users churn about 8 points less, with an odds ratio of 0.66 after controls.
   - **Billing:** resolve disputes quickly and contact patients who have had a billing issue. Odds ratio 1.62; this affects about 8% of patients.
   - **Wait times and the overall experience.** Satisfaction is the strongest single signal in the data.
   - **Outreach after missed appointments**, telehealth for patients 30+ miles away, and cost counselling for high out-of-pocket patients.
   - **Onboarding and follow-up in the first year**, and engagement aimed at patients under 30.
4. **Don't reorganise by state, specialty or insurance type yet.** This data shows no meaningful differences across them.
5. **Re-run this analysis once the label is fixed.** The direction of the drivers may hold, but their size and ranking could change.
