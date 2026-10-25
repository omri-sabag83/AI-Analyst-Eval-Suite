# Appointment no-shows: what drives them, and what to do about SMS reminders

## Summary

- **Keep the SMS programme and expand it.** On a simple comparison, SMS recipients look *worse*: 27.6% of them no-show against 16.7% of non-recipients. That comparison is misleading. Reminders only go to appointments booked 3 or more days ahead, and those appointments no-show far more often for reasons unrelated to SMS. Comparing like with like, **reminders reduce no-shows by about 4–6 percentage points** (from roughly 33% to 28% among appointments booked 3+ days ahead). That works out to **about one no-show prevented for every 20–25 SMS sent**.
- **The biggest driver is booking lead time.** Same-day appointments no-show 4.6% of the time. Appointments booked 1–2 days ahead no-show 23%, and those booked 3+ days ahead 30%, rising to about 37% beyond two weeks. Appointments booked 3+ days ahead are 54% of all appointments but **80% of all no-shows**.
- **Other drivers:** a past no-show by the same patient (29% vs 17% for patients who attended before), age (teenagers and young adults about 25%, people over 55 about 15%), welfare-programme enrolment (`Scholarship`, 24% vs 20%) and neighbourhood (15% to 29%). Sex, weekday, hypertension and disability make little or no difference.
- **What to do:** (1) send reminders to every eligible appointment and make sure the system cannot go down without anyone noticing; (2) pilot reminders for appointments booked 1–2 days ahead; (3) shorten booking lead times where possible; (4) follow up more closely with patients who have no-showed before.

## Data and assumptions

- 110,527 appointments for 62,299 patients. Appointment dates run from 29 Apr to 8 Jun 2016 (27 clinic days); bookings were made from Nov 2015 onwards. The overall no-show rate is 20.2%.
- Lead time = appointment date minus booking date, in days. `AppointmentDay` has no time of day, so lead time is measured in whole days.
- Data quality problems are minor: 5 appointments are dated before they were booked (excluded from the models), 1 age is −1, and 7 ages are over 100. `Handcap` takes values 0–4, so it looks like a count rather than a yes/no flag. `Hipertension` is the column's original spelling. No appointment ID appears twice.
- "Prior no-show" looks back only over the 6-week window, so many patients appear as first visits when they probably are not. That makes the measured effect of history smaller than the true one.
- The data shows associations only; I cannot see any patient's reasons. Causal claims about SMS rest on the natural experiment described below.

## 1. Why the raw SMS comparison is wrong

| Lead time | Share of appointments sent an SMS | No-show rate, no SMS | No-show rate, SMS |
|---|---|---|---|
| Same day | 0% | 4.6% | – |
| 1–2 days | 0% | 22.7% | – |
| 3 days | 33% | 24.6% | 21.3% |
| 4–7 days | 61% | 27.1% | 24.0% |
| 8–14 days | 58% | 33.8% | 28.1% |
| 15–30 days | 61% | 36.9% | 29.8% |
| 31–60 days | 61% | 38.4% | 31.5% |
| 60+ days | 64% | 33.9% | 25.5% |

No appointment booked less than 3 days ahead ever received an SMS. Those are the appointments least likely to be missed. So the "no SMS" group is mostly low-risk same-day visits, and the "SMS" group is entirely higher-risk appointments booked further ahead. **Within every lead-time band, SMS recipients no-show less** than non-recipients, by 3–8 points.

## 2. Stronger evidence: days when no reminders went out

On 7 appointment days (9, 13 and 16–20 May 2016), **no** appointment received an SMS, even though the usual eligibility rules applied. On every other day, about 82% of eligible appointments (booked 3+ days ahead) got one. I assume this was a system outage or a pause in the programme. Either way, the patients affected had no say in it, so these days work as a natural experiment.

Eligible appointments (booked 3+ days ahead):

| | Appointments | SMS coverage | No-show rate |
|---|---|---|---|
| Normal days | 43,437 | 82% | 28.6% |
| Days with no SMS | 16,584 | 0% | **32.5%** |

- The no-show rate was higher on no-SMS days in every lead-time band, by 2–6 points.
- Adjusting for lead time, age, welfare enrolment, chronic conditions and weekday, no-SMS days added **+4.0 points** (95% CI 2.7 to 5.2).
- **Placebo check:** appointments booked 0–2 days ahead never get an SMS. If something else about those dates caused the rise, it should show up in this group too. It does not: their no-show rate was identical on both kinds of day (8.9% vs 8.9%; adjusted +0.2 points, CI −0.8 to +1.2).
- **Second check:** I compared the change for eligible appointments against the change for ineligible ones, with a separate baseline for each date. The gap is +3.8 points (CI 0.5 to 7.1).
- Removing reminders from 82% of eligible appointments raised no-shows by about 4 points. That implies roughly **4.8 points per reminder actually sent**. A separate check on normal days only gives a similar figure: with the same adjustments plus the date, SMS recipients no-show **6.2 points less** (CI 4.8 to 7.5).

**What this is worth:** about 1 no-show prevented per 20–25 reminders. Across the roughly 35,500 reminders in this period, that is on the order of **1,700 fewer missed appointments**. The cost of an SMS is tiny next to an empty clinic slot. This is an estimate and assumes the no-SMS days were otherwise typical; the placebo check supports that assumption.

## 3. What drives no-shows

These results come from a logistic regression covering all factors at once. The odds ratios (OR) below are each adjusted for the others.

| Driver | Raw no-show rate | Adjusted OR |
|---|---|---|
| **Lead time** (vs same day) | 4.6% same day → 23% at 1–2 days → 30–38% at 8+ days | 6–13× |
| **Previous no-show** in the window (vs first visit seen) | 29.1% vs 19.5% (17.1% if previously attended) | 1.78 (1.70–1.86) |
| **Age** 12–18 / 18–25 (vs 0–5) | 26% / 25% vs 19% | 1.47 / 1.31 |
| **Age** 55+ (vs 0–5) | about 15–16% | about 0.63 |
| **Welfare enrolment** (`Scholarship`) | 23.7% vs 19.8% | 1.23 |
| **Alcoholism** | 20.1% vs 20.2% raw (it only appears once age is accounted for) | 1.37 |
| **SMS received** | (see sections 1–2) | 0.77 (0.75–0.80) |
| Sex, weekday, hypertension, disability | 18–21% | about 1.0 |

- **Repeat no-show patients matter:** 3,226 patients missed 2 or more appointments in just 6 weeks, and they account for **35% of all no-shows**.
- **Neighbourhood:** among neighbourhoods with 200+ appointments, rates range from 15% (e.g. Mário Cypreste) to 29% (Santos Dumont), with Itararé (26%, 3,500 appointments) and Jesus de Nazareth (24%) among the large high-rate areas. Some of this gap may come from differences in age, welfare enrolment and lead time; I did not adjust for those here.

## 4. Recommendations

1. **Keep the SMS programme and expand it.** Do not cut it: the evidence says reminders work, and the raw comparison suggesting otherwise is a sampling artefact.
   - **Close the coverage gap:** on normal days, 18% of eligible appointments still received no SMS. Find out why (missing or invalid phone numbers?) and fix it.
   - **Make the system reliable:** the 7 no-SMS days probably cost several hundred extra no-shows. Set up daily monitoring of how many messages are sent, with an alert whenever the count is zero.
   - **Pilot reminders for appointments booked 1–2 days ahead** (23% no-show, about 12,000 appointments in this period). There is no data on SMS at this lead time, so test it rather than assume. A randomised pilot, for example alternating by clinic or by day, would settle the question.
2. **Shorten lead times.** Offer more same-day and next-few-days slots (open-access scheduling), and consider a confirm-or-cancel request for appointments booked more than 2 weeks ahead so freed slots can be rebooked.
3. **Follow up more closely with high-risk appointments:** patients with a previous no-show, teenagers and young adults, welfare-programme patients, and high-rate neighbourhoods. Options include a second reminder or a phone call for long-lead bookings. Where some no-shows remain unavoidable, targeted overbooking for these high-risk slots is another option.
4. **Measure going forward:** record when each SMS is sent and whether it was delivered, collect a longer history of patient attendance, and run any future changes to the programme as controlled tests.

## Limitations

- The data covers only 6 weeks of appointments from a single network.
- The causal estimate for SMS depends on the no-SMS days being otherwise comparable to normal days. The placebo and second checks support this, but cannot prove it.
- Effects on patients' health, and the actual cost per SMS, are not in the data.
