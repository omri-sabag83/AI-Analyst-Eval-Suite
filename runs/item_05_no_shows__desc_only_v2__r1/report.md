# Appointment no-shows: drivers, the SMS reminder programme, and what to do

## Bottom line

1. **Keep the SMS reminder programme and expand it.** In the raw numbers, patients who got an SMS miss *more* often (27.6% vs 16.7%). That gap is misleading. SMS is only ever sent for appointments booked 3 or more days ahead, and those appointments are missed far more often whatever happens. When I compare like with like (same lead time), SMS appointments are missed **about 5 percentage points less often** (roughly 31% → 26%). That lower rate holds in every lead-time band, age group and patient type I checked.
2. **The biggest driver of no-shows is lead time**, meaning the number of days between booking and the appointment. Same-day appointments are missed 4.6% of the time. Appointments booked 1–2 days ahead are missed about 23% of the time, and those booked more than 2 weeks ahead about 33%.
3. Other drivers are smaller: age (teens and young adults miss most, over-60s least), a past no-show, being on the welfare programme (`Scholarship`), and alcoholism. Gender, weekday and hypertension barely matter.
4. **Recommendations:** (a) send reminders for every appointment booked 3+ days ahead, since about 41% of them currently get none, and test reminders for appointments booked 1–2 days ahead; (b) cut long booking waits and shift capacity toward short-notice and same-day booking; (c) give extra follow-up (a second reminder or a phone call) to high-risk bookings, especially patients who have missed before and appointments booked weeks ahead.

## Data and assumptions

- `appointments.csv`: 110,527 appointments (62,299 patients) due between 29 Apr and 8 Jun 2016, across 81 neighbourhoods. Overall no-show rate: **20.2%** (22,319 missed).
- No missing values. I dropped 5 rows where the appointment date is earlier than the booking date. One row has age −1; I kept it because it makes no difference.
- Lead time = appointment date minus booking date, in calendar days. Appointment times are recorded as midnight, so I only use dates.
- "Received SMS" is taken at face value. The data doesn't say when the SMS was sent or why one eligible appointment got it and another didn't.
- The data covers only about 6 weeks, so I can't test seasonality or trends over time.
- **The SMS result comes from observational data, not a randomised trial.** Treat it as a well-supported estimate rather than a proven causal effect (see caveats).

## Finding 1: The raw SMS comparison is misleading because of lead time

| Lead time | Appointments | No-show rate | Share with SMS |
|---|---|---|---|
| Same day | 38,563 | 4.6% | 0% |
| 1 day | 5,213 | 21.4% | 0% |
| 2 days | 6,725 | 23.8% | 0% |
| 3 days | 2,737 | 23.5% | 33% |
| 4–7 days | 17,510 | 25.2% | 61% |
| 8–14 days | 12,025 | 30.5% | 58% |
| 15–30 days | 17,371 | 32.6% | 61% |
| 31–60 days | 8,283 | 34.2% | 61% |
| 61+ days | 2,095 | 28.4% | 64% |

No appointment booked fewer than 3 days ahead ever got an SMS. That excludes the large group of low-risk same-day appointments. The SMS group is therefore made up entirely of long-lead, high-risk appointments, and that alone explains why its raw no-show rate is higher.

## Finding 2: At the same lead time, SMS appointments are missed less often

No-show rate without and with SMS, eligible appointments only (lead time ≥ 3 days, n = 60,021):

| Lead time | No SMS | SMS | Difference |
|---|---|---|---|
| 3 days | 24.6% | 21.3% | −3.3 pts |
| 4–7 days | 27.1% | 24.0% | −3.1 pts |
| 8–14 days | 33.8% | 28.1% | −5.6 pts |
| 15–30 days | 36.9% | 29.8% | −7.1 pts |
| 31–60 days | 38.4% | 31.5% | −6.9 pts |
| 61+ days | 33.9% | 25.5% | −8.4 pts |

I checked this result several ways:

| Method (eligible appointments) | SMS effect on no-show rate | 95% CI |
|---|---|---|
| Exact lead-day stratification | −5.5 pts | – |
| Logistic regression adjusting for lead time, age, sex, welfare, chronic conditions, weekday, patient history (average marginal effect) | −5.2 pts | −6.0 to −4.5 |
| Linear model with lead-day and neighbourhood controls (clustered by patient) | −5.0 pts | −5.8 to −4.2 |
| **Within-patient comparison** (6,219 patients with both reminded and unreminded appointments) | **−2.7 pts** | −3.9 to −1.5 |

- Patients who got an SMS look very similar to eligible patients who didn't (average age 37.5 vs 37.7; welfare 9.9% vs 9.2%; hypertension 19.4% vs 20.2%). So there's no sign that SMS went to an unusually reliable group.
- The SMS group has lower no-show rates in every age band (−3 to −7 pts), for welfare and non-welfare patients, and especially for patients who had missed before (46% → 35%).
- The most conservative estimate is the within-patient one, at about −3 points. That's a relative reduction of roughly 10–17% in an eligible group whose base no-show rate is about 31%.

**What this is worth:** about 24,500 eligible appointments in this 6-week window got no SMS. At −2.7 to −5.5 points, reminding them would have prevented roughly **650–1,350 no-shows**, about 3–6% of all no-shows. SMS is cheap, so the case for it is strong.

## Finding 3: What drives no-shows

These come from a multivariable logistic regression on all appointments (odds ratios, all else equal), plus raw rates.

| Factor | Effect | Notes |
|---|---|---|
| **Lead time** | Very large: odds roughly 7× (1–2 days) to 13× (30+ days) higher than same-day | Same-day bookings are 35% of appointments but only 8% of no-shows. Bookings 15+ days ahead are 25% of appointments but 41% of no-shows. |
| **Age** | Ages 13–18: OR 1.48; 19–30: OR 1.25; 61–75: OR 0.59 (vs ages 31–45) | Raw rates: 26% for teens vs 15% for ages 61–75 |
| **Past no-show** | Rate 21.5% if the patient missed an earlier appointment that had already taken place before this booking, vs 13.5% if they attended all earlier ones | Counts only history known when the booking was made (no look-ahead). The window is short, so most patients (72%) have no history. |
| **Welfare (`Scholarship`)** | OR 1.23 (23.7% vs 19.8%) | Likely reflects socioeconomic barriers such as transport and work |
| **Alcoholism** | OR 1.37 after adjustment | Small group (3% of appointments) |
| **Diabetes** | OR 1.16 after adjustment | Raw rate is lower, because diabetic patients are older |
| **Neighbourhood** | 15% to 29% among neighbourhoods with ≥200 appointments | Some of this reflects patient mix. Worth a local look at the worst areas (e.g. Santos Dumont, Santa Cecília, Itararé). |
| Gender, weekday, hypertension, disability | Little or no effect | Not useful for targeting |

## Recommendations

1. **Keep and expand SMS (decision requested).**
   - Send a reminder for *every* appointment booked 3+ days ahead; about 41% currently get none. Find out why those were missed (opt-outs, missing phone numbers, process gaps) and fix it.
   - Pilot reminders for appointments booked 1–2 days ahead. Their no-show rate is about 22–24%, almost as high as the eligible group, and they get no reminder today.
   - The benefit is largest for long-lead bookings and patients who have missed before. Consider a second reminder close to the appointment for those.
2. **Cut lead times.** This is the biggest lever. Move capacity toward same-day and short-notice booking (open-access or "carve-out" slots). Review which services make patients wait weeks.
3. **Target extra contact by risk.** A simple risk score using lead time, age, past no-shows and welfare status can flag the riskiest bookings for a phone call, an easy way to reschedule or cancel, or help with transport. Selective overbooking of high-risk slots is an option, but it should be watched closely.
4. **Measure SMS properly from now on.** When expanding, roll out SMS in randomised waves (or randomise the timing of a second reminder). That would confirm the size of the effect, which this data can estimate but can't prove. Also record when each SMS was sent and whether it was delivered.

## Caveats

- **SMS was not randomly assigned.** I adjusted for everything measured, and the within-patient comparison removes stable patient traits. Something unmeasured, such as the clinic, specialty or booking channel, could still affect both who got an SMS and attendance. The direction of the result is consistent across every method; the exact size (−3 to −5.5 pts) is less certain.
- The data covers only 6 weeks and doesn't identify clinic or specialty. Patient history is therefore short, and lead-time effects may partly reflect the type of service.
- The effects above are associations except where stated. Lead time is clearly linked to no-shows, but long lead times may also reflect less urgent visit types.
