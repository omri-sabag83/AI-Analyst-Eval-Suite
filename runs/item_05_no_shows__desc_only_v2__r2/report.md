# Appointment no-shows: what drives them, and what to do about SMS reminders

## Bottom line
1. **Keep the SMS reminder programme, and expand it.** At first glance SMS looks harmful: patients who got a text missed 27.6% of appointments, against 16.7% for those who didn't. That gap is a mix effect. Texts only go to appointments booked 3 or more days ahead, and those appointments are the ones most often missed anyway. Comparing like with like, reminders **reduce** no-shows by about **3–5 percentage points** (roughly a 10–17% relative cut). The best evidence comes from a period when the system stopped sending texts. During that period, no-shows rose for the appointments that would normally have been texted and stayed the same for all other appointments.
2. **The biggest driver of no-shows is booking lead time.** Same-day appointments are missed 4.6% of the time. Appointments booked 2 weeks or more ahead are missed 30–34% of the time. After lead time, the next driver is a **patient's own record of past no-shows**, followed by younger age (teens and young adults), being on the welfare scholarship, and alcoholism.
3. **Recommended actions:** fix the gaps in SMS coverage (missed days and missed patients); test reminders for appointments booked 1–2 days ahead; book appointments sooner where capacity allows; and target extra contact (a call or a second reminder) at the high-risk group identified by a simple risk score.

## Data and assumptions
- The file has 110,527 appointments for 62,299 patients. Appointment dates run from 29 Apr to 8 Jun 2016, over 27 days. The overall no-show rate is **20.2%**.
- Lead time = appointment date − booking date, in days. `AppointmentDay` has no time of day, so lead time is measured to the day. Five rows have negative lead times (all recorded as no-shows), which are data errors and were excluded. One row has age −1, and seven have ages over 100; ages were capped at 0–100.
- "Prior no-show history" counts a patient's earlier appointments **within this 6-week file only**, so it understates real history.
- SMS was not randomly assigned. Every causal claim below rests on the reasoning given for it and should be read as an estimate.

## 1. What drives no-shows

**Lead time matters most.**

| Days between booking and appointment | No-show rate | Appointments | Share that received SMS |
|---|---|---|---|
| 0 (same day) | 4.6% | 38,563 | 0% |
| 1–2 | 22.7% | 11,938 | 0% |
| 3–7 | 25.0% | 20,247 | 57% |
| 8–14 | 30.5% | 12,025 | 58% |
| 15–30 | 32.6% | 17,371 | 61% |
| 31–60 | 34.2% | 8,283 | 61% |
| 61+ | 28.4% | 2,095 | 64% |

Same-day appointments make up 35% of all bookings and almost never result in a no-show.

**Other factors.** These rates are unadjusted. The odds ratios come from a logistic model that also controls for lead time and SMS.

| Factor | No-show rate | Adjusted odds ratio |
|---|---|---|
| Past no-shows in this file: none / some (≤50%) / mostly (>50%) | 17.1% / 24.3% / 35.0% | 1.0 / 1.64 / 2.65 |
| Age 13–18 and 19–30, vs 61–75 | 26.1%, 24.7% vs 14.9% | Strong curve: risk is highest in teens and 20s |
| Welfare scholarship (Bolsa Família) | 23.7% vs 19.8% | 1.25 |
| Alcoholism | 20.2% vs 20.2% | 1.33 (shows up once age and other factors are controlled for) |
| Gender, hypertension, handicap, weekday | Small differences (≤2 pp) | Not meaningful in practice |
| Neighbourhood (81 areas) | Ranges from about 15% to 29% among areas with ≥200 appointments | Worth checking locally |

A model built on these factors ranks risk reasonably well (AUC 0.73). The **top 30% of appointments by predicted risk account for 53% of all no-shows**, with no-show rates of 30–43%. The bottom 30% have rates of 3–4%.

## 2. Does the SMS programme work?

**The raw comparison is misleading.** Overall, SMS recipients miss more often (27.6% vs 16.7%). The reason is that **no appointment booked 0–2 days ahead ever gets a text**, and those are the low-risk appointments. Within each lead-time band, recipients consistently do *better*:

| Lead time | No-show without SMS | No-show with SMS |
|---|---|---|
| 3–7 days | 26.6% | 23.8% |
| 8–14 days | 33.8% | 28.1% |
| 15–30 days | 36.9% | 29.8% |
| 31–60 days | 38.4% | 31.5% |
| 61+ days | 33.9% | 25.5% |

Weighted by exact lead time, the gap is −5.5 pp. A regression that also controls for age, conditions, scholarship, past no-shows, weekday, neighbourhood and booking month gives **−4.9 pp (95% CI −5.7 to −4.1)**. That comparison could still be biased if the clinic chose which patients to text. Two further checks address this:

- **Same patient, different appointments.** 6,219 patients had some eligible appointments with a text and some without. For the same patient, a text is linked to **−2.7 pp** (CI −4.0 to −1.5), after controlling for lead time.
- **Natural experiment: the SMS outage.** On 7 appointment days (9, 13 and 16–20 May), **not one** eligible appointment received a text. On every other day, about 82% of eligible appointments did. That points to a system outage rather than anyone's choice. The patients booked on those days look the same as everyone else (mean age 36.7 vs 37.2, scholarship 9.5% vs 9.9%, similar lead times).

| | Normal days | Outage days |
|---|---|---|
| Booked ≥3 days ahead (normally texted) | 28.6% | **32.5%** |
| Booked 0–2 days ahead (never texted) | 8.9% | 8.9% |

No-shows rose only in the group that lost its texts, and the other group stayed flat. A difference-in-differences model with day and lead-time controls estimates that losing SMS added **+4.0 pp** of no-shows to eligible appointments (CI +2.3 to +5.8). That works out to about **5 pp per text actually received**. If the comparison is limited to the nearby window of 2–25 May, the estimate shrinks to **+2.6 pp (CI +0.7 to +4.5)**. Some caution is warranted because no-show rates were also drifting down over the period.

**Conclusion.** Several methods with different weaknesses all point the same way: reminders prevent roughly **3–5 no-shows per 100 texted appointments**. Against a base rate of about 30% for those appointments, that is a meaningful reduction. A text costs very little compared with an empty clinical slot, so the programme is very likely to pay for itself. **Do not cut it.**

## 3. Recommendations
1. **Keep SMS and close the coverage gaps.** (a) Fix whatever caused the 7-day outage, and monitor daily SMS coverage so that it alerts if coverage drops to zero. On those 7 days, about 16,600 eligible appointments went without a text, which by this estimate cost roughly 650 extra no-shows. (b) Even on normal days, about 18% of eligible appointments get no text. Find out why (no phone number on file, opt-outs, or rules) and fill in contact details at booking.
2. **Extend reminders to appointments booked 1–2 days ahead**, which currently get none despite a 21–24% no-show rate. Run this as a **randomised pilot** so that the effect is measured directly rather than assumed. Randomising also gives a clean way to test second reminders or reminder timing.
3. **Shorten lead times where possible.** No-show risk rises steeply with lead time. Releasing more same-day and next-few-days slots, and using waitlists to backfill cancellations, should lower no-shows. Expect less than the raw 4.6% vs 30% gap suggests, because some of that gap reflects who books same-day (urgent need), not the lead time itself.
4. **Target high-risk appointments.** Use a simple score (lead time, past no-shows, age, scholarship) to flag about the top 30% of appointments. Give them extra contact, such as a phone call, a confirm-or-cancel text, or a reminder closer to the day. Consider careful overbooking for those slots only. Concentrate effort on patients with repeated no-shows (2.65× the odds).
5. **Measure.** Track no-show rate by lead-time band and SMS status every month, and judge the SMS programme with like-for-like comparisons, never the raw overall rates.

## Caveats
- The data covers only six weeks from one network. The SMS effect is estimated, not taken from a trial; the outage analysis is the strongest evidence, and the pilot in recommendation 2 would confirm it.
- Clinic, specialty, appointment type, distance and patient phone access are not in the data, so they could not be examined.
- The cost per SMS and the cost of an empty slot were not provided, so the return on investment is argued qualitatively.
