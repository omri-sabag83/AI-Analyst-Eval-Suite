# NYC short-term rental market entry: what the Airbnb listing data says

## Bottom line

1. **The market is smaller than the listing count suggests.** About half of the 48,895 listings show no sign of recent bookings. The live market is about 24,000 listings.
2. **Among live listings, entire homes earn the most.** Per listing, they earn about 1.7–3.4x what private rooms earn in every borough. That comes from nightly price, not from being booked more.
3. **Short minimum stays and hosts who run a few listings go with stronger performance.** Listings priced near their neighbourhood's going rate also do best.
4. **Manhattan earns the most per live listing, but more of its listings are idle.** Outer-borough listings, especially in Queens, are reviewed more often and are more likely to be live.
5. **The biggest risk is regulatory, not commercial.** The model that performs best here (entire homes, stays under 30 nights) is the one New York City law restricts. The data is also from 2019.

**Recommendation:** Do not base an entry case on this file alone. If the company proceeds, it should focus on:
- products it can legally operate: 30+ night furnished rentals, or hosted private rooms;
- competitive pricing close to the neighbourhood median;
- outer-borough locations with high review rates.

Before committing capital, it should get current (2025–26) data and legal advice.

---

## 1. Data and method (read first)

- **What the file is.** One row per listing; 48,895 listings; 16 columns. The latest review date is **2019-07-08**, so I treat this as a mid-2019 snapshot. Reviews date back to 2011. **The data is more than seven years old.** Every number below describes the 2019 market, not today's.
- **No booking, occupancy or revenue fields.** "Performance" has to be inferred. My definitions:
  - **Live:** reviewed in the last 6 months (≤182 days before the snapshot).
  - **Booking intensity:** `reviews_per_month` (rpm).
  - **Estimated revenue (a modelled estimate, not measured):** price × estimated nights.
    - Estimated nights = rpm × 12 ÷ 0.5 (assumes half of stays leave a review) × the larger of minimum nights and 3 (assumed average stay).
    - Nights are capped at 255 a year (70% occupancy). This cap binds for about 12% of listings.
    - I tested review rates of 0.3 and 0.7 and stay floors of 2 and 5. The results that rely on this estimate keep their direction under those changes; magnitudes move.
- **Data-quality issues:**
  - 11 listings are priced at $0 and 26 at $5,000 or more. Revenue figures exclude prices outside $10–$2,000.
  - 10,052 listings (20.6%) have no reviews. Their null `reviews_per_month` means zero.
  - rpm is inflated for very new listings (maximum 58.5/month). Comparisons of rates use only listings on the platform for 6 months or more, estimated as reviews ÷ rpm.
  - `availability_365` = 0 for 36% of listings. That could mean fully booked or blocked/inactive. 44% of listings with no review in the past year show zero availability, so mostly it means blocked or inactive. Availability is also partly an *outcome* (booked nights reduce it), so I keep it out of the driver analysis.
  - Reviews measure stays, not nights. Listings with long minimum stays mechanically collect fewer reviews per night booked.
- Tags: **[OBS]** = computed from the data; **[CON]** = my best reading of the evidence; **[HYP]** = plausible but not shown by this data.

## 2. Finding: half the listed supply is not active [OBS]

| Status (by last review) | Share of listings |
|---|---|
| Reviewed in last 6 months ("live") | 49.5% (24,196) |
| Last review 6–12 months ago | 10.1% |
| Last review more than 12 months ago | 19.8% |
| Never reviewed | 20.6% |

- Share live: Manhattan 46%, Brooklyn 50%, Queens 59%, Bronx 62%, Staten Island 70%.
- **[CON]** Counting listings overstates competition by about 2x. It also says that **getting a listing booked at all** is the first line between good and poor performers.
- **[HYP]** Many inactive listings are probably occasional hosts who list their own home for a few nights. Single-listing hosts have a median of 6 available days a year, and 46% show zero availability.

## 3. What separates strong from weak live listings

Base for this section: live listings, on the platform for 6 months or more, priced $10–$2,000 (n = 17,771).

**Top vs bottom quartile of estimated revenue [OBS]**

| | Bottom 25% | Top 25% |
|---|---|---|
| Median estimated revenue | $3.6k | $35.5k |
| Entire home/apt | 30% | 86% |
| Median nightly price | $71 | $175 |
| Median reviews/month | 0.51 | 2.81 |
| In Manhattan | 28% | 54% |
| Median minimum nights | 2 | 2 |

Revenue is price × nights, so the top quartile has a higher price partly by construction. The useful question is whether the top performers win on price, on bookings, or on both. Both matter, and they break down as follows.

**a) Room type: entire homes earn more because of price, not because they book more [CON, independently verified with a caveat]**

Live listings with stays under 30 nights, medians:

| Borough | n entire / private | Price entire / private | rpm entire / private | Estimated revenue entire / private | Ratio |
|---|---|---|---|---|---|
| Manhattan | 3,585 / 2,706 | $190 / $90 | 1.24 / 1.76 | $21.6k / $12.8k | 1.7x |
| Brooklyn | 3,861 / 3,370 | $145 / $65 | 1.60 / 1.46 | $18.5k / $7.9k | 2.3x |
| Queens | 890 / 1,336 | $120 / $59 | 2.13 / 1.80 | $18.2k / $8.2k | 2.2x |
| Bronx | 180 / 272 | $103 / $50 | 2.42 / 1.81 | $17.2k / $7.1k | 2.4x |
| Staten Island | 93 / 99 | $99 / $49 | 2.00 / 1.53 | $16.6k / $4.8k | 3.4x (small n; 2.4x on means) |

- Entire homes price at about 2x private rooms everywhere. Outside Manhattan they are also reviewed *more* often.
- **Manhattan is the exception.** Entire homes there are reviewed less than private rooms, so their revenue advantage shrinks to about 1.7x.
- A separate verifier recomputed this from the raw file and confirmed the direction in every borough. It held under every variant tested: means vs medians, review rates of 0.3 and 0.7, stay floors of 2 and 5, and dropping the months-listed filter. The one correction was the magnitude in Manhattan (1.7x, not "2x or more"). The table above reflects it.

**b) Minimum-stay length: the strongest correlate of booking intensity, partly by construction [OBS + caveat]**

Median rpm for live listings: 2.40 at a 1-night minimum, 1.93 at 2, 1.46 at 3, 1.06 at 4–6, 0.61 at 7–29, and 0.41 at 30+.

- In a regression of log rpm that controls for room type, borough, host size and relative price, the minimum-stay band is the largest effect. A 30+ night minimum is about −1.45 log points vs a 1-night minimum. The model explains only 21% of variation, so treat it as directional.
- Much of this is mechanical: longer stays produce fewer reviews per night booked.
- On *estimated revenue*, 2-night minimums rank consistently well. 30+ night listings rank high or mid depending on the assumed stay length.
- **[CON]** Short minimums do attract more bookings. But the data **cannot** show that 30-day rentals underperform. Their revenue is the least certain figure in this report.

**c) Host scale: small multi-listing operators do best; large operators run a different model [OBS]**

| Listings per host | Share of listings | Share live | Median estimated nights | Median availability (days) | 30+ night minimum |
|---|---|---|---|---|---|
| 1 | 66% | 43% | 29 | 6 | 5% |
| 2 | 14% | 62% | 72 | 84 | 5% |
| 3–10 | 14% | 70% | 106 | 187 | 13% |
| 11+ | 6% | 41% | 43 | 317 | 61% |

- With room type, borough, minimum stay and price controlled, hosts with 2–10 listings still have about 10% higher review rates than single hosts. Hosts with 11+ listings have about 33% lower rates.
- **[HYP]** The biggest hosts are corporate mid-term operators: Sonder (327 + 96 listings), Blueground (232) and "Corporate Housing" (91). They run mostly 30+ night stays with high availability, so review-based metrics understate them. These operators are the company's most direct competitors.

**d) Price positioning: being near the neighbourhood median works best [OBS]**

Price relative to the median for the same neighbourhood and room type, against median rpm (live listings, about 4,800 per band):

| Price vs neighbourhood median | Median rpm |
|---|---|
| Below 0.77x | 1.24 |
| 0.77–0.93x | 1.57 |
| 0.93–1.10x | **1.76** |
| 1.10–1.40x | 1.67 |
| Above 1.40x | 1.47 |

In the regression, each 10% above the local median is linked to about 1% fewer reviews per month.

**[HYP]** The weaker performance of the cheapest listings probably reflects quality or location within the neighbourhood, not price itself.

## 4. Location: Manhattan earns most per live listing; outer boroughs have deeper demand per listing [CON]

- The headline numbers across *all* listings favour the outer boroughs. For entire homes with stays under 30 nights, median estimated revenue is about $13.2k in Staten Island, $10.9k in the Bronx, $9.5k in Queens and $6.3k in Manhattan.
- Most of that gap is a **mix effect**: Manhattan has more idle listings (48% live vs 62–77% in Queens, the Bronx and Staten Island).
- Among *live* listings, Manhattan entire homes earn the most ($21.6k median). Manhattan's lower review rate is offset by price.
- Outer-borough listings have higher review rates (median rpm about 1.9–2.0 in Queens and the Bronx vs about 1.4–1.5 in Manhattan and Brooklyn).
- **[HYP]** Airport-adjacent pockets stand out in volume terms. The top review-rate listings cluster near JFK and LaGuardia. East Elmhurst has 84% live and the highest median estimated revenue of any neighbourhood with 100+ listings ($11.5k, all listings). Flushing, Cypress Hills, East New York and Jamaica are also 69–79% live.
- **[CON]** Manhattan offers the highest revenue per unit, along with the most competition and the highest property costs, which this data does not capture. Queens and Brooklyn offer reliable bookings at lower prices. Without cost data, I can't say which yields a better return.

## 5. Risks

1. **Regulation (highest).** Under New York City law, renting a whole apartment in most multi-unit buildings for under 30 days without the host present is restricted.
   - In this data, **45.5%** of listings are entire homes with minimum stays under 30 nights. 7,980 of them are also available 90+ days a year. That is exactly the high-earning segment in Section 3a.
   - Outside this data: I understand enforcement tightened significantly after 2019, notably with the host registration rules that took effect in 2023. This needs legal confirmation.
   - **[CON]** An entry plan built on the entire-home, short-stay economics shown here is legally exposed.
2. **Stale data.** A 2019 snapshot predates COVID and the regulatory changes. Prices, supply and demand mix have very likely shifted.
3. **Measurement risk.** All revenue figures are modelled from reviews. Real occupancy could differ substantially, especially for long-stay listings.
4. **Competition from professional operators.** Large operators already hold about 6% of listings and focus on the compliant 30+ night niche.
5. **Execution risk.** Half of listed supply is inactive, so simply listing a unit does not guarantee bookings.

## 6. Recommendations

1. **Get current data and legal advice before deciding.** You need:
   - a recent listings snapshot plus calendar/occupancy data (for example, a booked-nights feed);
   - unit cost data, to turn revenue into return;
   - legal advice on which product types are allowed.
2. **Favour compliant products:**
   - **30+ night furnished rentals**, where the large operators already are and where review metrics understate performance;
   - **hosted private rooms**, which earn less per unit but book strongly. In Manhattan, private rooms are reviewed *more* often than entire homes (1.76 vs 1.24 rpm).
3. **Price close to the neighbourhood median** and use short minimum stays wherever the law allows.
4. **Location:** use Manhattan for revenue per unit. Use Queens (airport corridor, Flushing) and Brooklyn for occupancy reliability. Run both against unit cost data.
5. **Operate like the best-performing hosts.** The 2–10 listing hosts keep their calendars open and keep listings active. Track bookings per listing from day one, because becoming inactive is the most common way listings fail.

*Assumptions:* snapshot date = latest review (2019-07-08); half of stays leave a review; average stay is at least 3 nights; occupancy is capped at 70%; prices are nightly USD. All figures are within this file. They describe the listings in it, not the whole market.
