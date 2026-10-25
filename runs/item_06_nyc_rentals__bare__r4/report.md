# NYC Short-Term Rental Market Entry: What the Airbnb Listing Data Shows

## Summary

1. **The data is a mid-2019 snapshot and does not describe today's market.** The latest review date is 8 July 2019. NYC rules have tightened a great deal since then (see Risk 1). Use the file to understand *relative* demand patterns. Do not use it to size the current opportunity.
2. **There are far fewer real competitors than the listing count suggests.** Of 48,895 listings, 21% have never been reviewed and another 30% have had no review in the 6 months before the snapshot. Only **49% look active**. About 31% of all listings show 0 days available and no recent review, so they are effectively dormant.
3. **The listings that perform well are short-stay, priced near their local market, and run by small professional hosts.** Among active listings, the top demand quartile differs from the bottom one mainly on minimum stay: 83% of the top quartile accept stays of 1–2 nights, against 42% of the bottom quartile. They do not differ on location or headline price.
4. **Demand is not where supply is.** Manhattan and Brooklyn hold 85% of listings but have the *lowest* booking velocity per listing. Queens, the Bronx and Staten Island listings book more often at lower prices. Manhattan still produces the highest *estimated revenue* per active listing because its prices are higher.
5. **Biggest risk: regulation.** Most of the high-performing pattern in this data is entire apartments rented for under 30 nights, run by multi-listing operators. Under current NYC law that model is largely prohibited.

---

## Data and how "performance" is measured

- `listings.csv` has 48,895 listings and 16 columns: location, room type, nightly price, minimum nights, review counts and dates, host listing count, and availability over 365 days. There are no duplicate IDs. Eleven listings with a price of $0 were excluded from the analyses that use price.
- **The file has no booking, occupancy or revenue data.** I used three proxies:
  - **Reviews per month (RPM)** as the main demand signal. Listings with no reviews were treated as 0.
  - **Active** means the last review is within 180 days of the snapshot date, 8 Jul 2019.
  - **Estimated occupancy and revenue**, which are rough. Nights per month = RPM ÷ 0.5 × max(minimum nights, 3), capped at 21 nights (70%). This assumes about half of stays leave a review and a stay lasts at least 3 nights. Annual revenue = nights × price × 12. These are order-of-magnitude figures for *comparing segments*, not forecasts. They exclude cleaning fees, seasonality and the platform's take.
- **Assumptions and caveats:**
  - Listing prices are asking prices, not prices actually achieved.
  - `availability_365 = 0` can mean the listing is fully booked *or* the calendar is blocked. The data supports the second reading: only 15% of these listings are active.
  - RPM is inflated for very new listings (the maximum is 58.5/month).
  - Every relationship below is an association, not proven causation.

---

## Finding 1: About half the listed supply is inactive

| Status | Share of listings |
|---|---|
| Active (reviewed in the last 6 months) | 49% |
| Stale (last review more than 6 months ago) | 30% |
| Never reviewed | 21% |

- 17,533 listings (36%) show 0 days available. Only 15% of them are active.
- **What this means:** the number of real competitors is roughly 24,000 listings, not 49,000. Headline counts like "3,900 listings in Williamsburg" overstate competition. They also show that many hosts list a property and then give up. **Listing a unit does not guarantee bookings.**

## Finding 2: What separates well-performing from poorly performing listings

I compared the top and bottom quartiles by RPM among active listings with at least 3 reviews and a minimum stay under 30 nights (about 5,050 listings in each group):

| | Bottom quartile (RPM ≤ 0.88) | Top quartile (RPM ≥ 3.17) |
|---|---|---|
| Median price | $111 | $99 |
| Price ÷ local median for the same room type | 1.00 | 1.00 |
| Median minimum nights | 3 | 2 |
| **Share accepting 1–2 night stays** | **42%** | **83%** |
| Median days available per year | 80 | 132 |
| Host has 2+ listings | 37% | 44% |
| Entire home share | 54% | 50% |
| Manhattan share | 41% | 40% |
| Est. occupancy | ~13% | ~70% (cap) |
| Est. annual revenue | ~$4.8k | ~$25k |

**Location and room type alone do not separate the two groups. Operating choices do.**

### Regression check

I fitted a regression of log RPM on 36,095 reviewed listings with a minimum stay under 30 nights (R² = 0.39). It holds borough, room type, price position, minimum nights, host size and availability constant. It confirms the following drivers:

- **Minimum nights is the strongest controllable lever.** Doubling the minimum stay goes with about 26% fewer reviews per month (coefficient −0.44 on log minimum nights). Across the whole dataset, median RPM falls steadily as the minimum stay rises:

  | Minimum nights | Median RPM | Never reviewed |
  |---|---|---|
  | 1 | 0.58 | 22% |
  | 2 | 0.88 | 12% |
  | 3 | 0.53 | 14% |
  | 4–6 | 0.28 | 18% |
  | 7–29 | 0.11 | 33% |
  | 30+ | ~0.09 | ~39% |

  The 1-night minimum does slightly worse than 2 nights. Its median price is also lower ($90 vs $110), so a 2-night minimum looks like the best balance.

- **Price close to the local market works best, and the relationship is an inverted U.** I compared each listing's price with the median for its neighbourhood and room type:

  | Price vs local median | Median RPM | Never reviewed |
  |---|---|---|
  | Below 0.75× | 0.24 | — |
  | 0.92–1.09× | 0.48 | — |
  | 1.09–1.43× | 0.54 | 19% |
  | Above 1.43× | 0.30 | **28%** |

  The highest estimated revenue comes from the 1.0–1.4× band. Pricing far above the local median is the clearest sign of a listing that never takes off.

- **Small professional hosts beat both single-listing hosts and large operators.** RPM is about 25–37% higher for hosts with 2–20 listings than for single-listing hosts, after controls. Without controls, median RPM is:
  - 0.28 for hosts with 1 listing
  - 1.03 for hosts with 3–5 listings
  - 0.05 for hosts with 21+ listings

  The largest hosts (Blueground, Kara, Corporate Housing and others) mostly use 30+ night minimums (68% of their listings) and are aimed at a corporate or monthly market. **Sonder** is the exception. It runs 327 short-stay Manhattan listings at a median of $228 with an RPM of 1.0. That is the closest benchmark for a professional short-stay operator.

- **Calendar availability matters.** Listings with 0 open days are mostly dormant (coefficient −1.86 in log terms). Listings open 30–300 days a year have the highest RPM (1.0–1.2). Listings open almost all year (more than 300 days) have lower RPM (0.45), which suggests unsold inventory.

- **Room type:** after controls, private rooms get about 18% fewer reviews per month than entire homes, and shared rooms about 28% fewer. Entire homes also earn far more per listing.

- **Listing names (descriptive only).** These are not causal and are confounded with location and price:
  - Names that mention transport or convenience do best. "airport/JFK/LGA" has a median RPM of 2.1, "Times Square" 1.1, "subway" 0.9 and "private" 0.6, against a baseline of about 0.37.
  - "Luxury", "view" and "loft" go with higher prices and *lower* velocity (RPM 0.25–0.33).
  - Longer, more descriptive names (over 41 characters) have about double the RPM of short ones.

## Finding 3: Where demand is strongest

**Active, short-stay listings, by borough and room type (median estimated annual revenue):**

| Borough | Entire home: price / est. occupancy / est. revenue | Private room: est. revenue |
|---|---|---|
| Manhattan | $199 / 36% / **~$25k** | **~$13k** |
| Brooklyn | $147 / 39% / ~$19k | ~$8k |
| Queens | $120 / 47% / ~$19k | ~$9k |
| Bronx | $100 / 53% / ~$17k | ~$7k |
| Staten Island | $100 / 43% / ~$16k | ~$5k |

- **Manhattan** has the highest revenue per unit but the lowest velocity, and probably the highest acquisition and lease costs. These costs are not in the data.
- **Neighbourhoods with the highest estimated revenue (entire homes, at least 40 active listings):**
  - Hell's Kitchen: $215, about 51% occupancy, about $37k
  - Financial District: about $37k
  - Tribeca: about $38k, on few listings
  - Murray Hill, Midtown, Chelsea and SoHo: $30–33k
  - Hell's Kitchen, Midtown and Theater District also lead for private rooms.
- **Outer-borough opportunity:** demand is strong near the airports and transit. Woodside and East Elmhurst (Queens) entire homes run at about 57–70% estimated occupancy for about $122–125/night. Several of the highest-RPM listings in the city are budget rooms near JFK and LGA.
- **Weakest segments for revenue:**
  - Brooklyn private rooms in Borough Park, Sunset Park and Canarsie (about $4–6k a year)
  - Brownstone areas of Brooklyn such as Greenpoint, Prospect Heights and Brooklyn Heights. Entire homes there earn only about $13k because velocity is low despite prices of $150–175.
- **Most crowded areas:** Williamsburg, Bedford-Stuyvesant, Harlem and Bushwick have the most listings, and their velocity per listing is middling.

---

## Risks

1. **Regulation (critical).** This comes from general knowledge, not from the dataset, and should be verified with counsel.
   - NYC law prohibits renting an entire apartment in most multi-unit residential buildings for under 30 days unless the permanent resident is present.
   - Since September 2023, Local Law 18 has also required hosts to register with the city. Platforms are barred from processing bookings for unregistered short stays.
   - In the 2019 data, **88% of entire-home listings allowed stays under 30 nights, including 68% of those from multi-listing hosts.** This is exactly the format that performs best in the data, and it is the format most exposed to enforcement.
   - A strategy copied from the 2019 high performers would probably be non-compliant today.
2. **The data is old.** It predates COVID, the 2023 rules and current supply levels. Every figure needs refreshing with current data before any investment decision.
3. **No ground truth on revenue.** Occupancy and revenue are inferred from reviews. The review rate, stay length, fees and seasonality are all assumptions. Treat the dollar figures as a ranking, not a forecast.
4. **High failure rate.** About half of listings are inactive, and about 28% of overpriced listings never receive a review.
5. **Concentration and competition.** Professional operators such as Sonder already hold large Manhattan portfolios, and the monthly-rental niche is held by Blueground and similar firms.

## Recommendations

1. **Do a legal and compliance review first, before any further analysis.** Confirm which formats are legal in which building types under current law. That decision limits everything below.
2. **Pick a format the law allows, and compare it using this data's demand signals.** The options are:
   - **30+ night furnished rentals.** This is the legal default for entire units. The 2019 data shows low review velocity for it, but reviews understate long stays. Benchmark against Blueground-type operators.
   - **Host-present private-room stays**, where those are allowed. Manhattan private rooms in Hell's Kitchen, Midtown, Theater District and Chelsea earned about $15–25k a year per room.
   - **Licensed hotel or commercially zoned inventory** for true short stays.
3. **Apply the operating patterns that separate top performers from bottom ones**, whatever the format:
   - Set the shortest minimum stay the law and economics allow.
   - Price at 1.0–1.4× the local median for the same room type. Avoid pricing above about 1.4×.
   - Keep calendars open, aiming for 30–300 days a year.
   - Write descriptive listing titles that lead with transit or location.
4. **Location:**
   - Choose Manhattan Midtown West, Financial District or Chelsea for the highest revenue per unit.
   - Consider transit- and airport-adjacent Queens (Woodside, East Elmhurst, Jamaica/JFK area) for high occupancy with lower acquisition cost.
   - Treat saturated Brooklyn markets (Williamsburg, Bushwick, Bedford-Stuyvesant) and low-velocity brownstone areas with caution.
5. **Before committing capital, rerun this analysis on a current listing snapshot.** Ideally add calendar or occupancy data such as booked nights and real revenue, and validate against Sonder- or Blueground-type benchmarks.
