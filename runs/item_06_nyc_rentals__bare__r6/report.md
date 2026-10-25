# NYC Short-Term Rental Market: Listing Performance, Risks and Opportunities

## Bottom line

1. **Half the listings are not really trading.** Of 48,895 listings, only 49% had a review in the last 6 months. 21% have never been reviewed, and 30% have not been reviewed for more than 6 months. Headline supply overstates the real competition by about 2x.
2. **What sets performers apart is how they are run more than where they are:** short minimum stays (1–3 nights), an open calendar that is actively managed, and a price set near or modestly above the local going rate. Location and room type set the *level* of revenue. Operations decide whether a listing performs at all.
3. **Manhattan entire homes earn the most per listing,** at roughly 2x outer-borough homes. Outer-borough listings get booked as often or more often, and have more upside per dollar invested.
4. **The biggest risk is regulatory, not demand.** About 88% of entire-home listings allow stays under 30 nights. In most NYC buildings that is not legal unless the host is present. The data also predates major changes in enforcement. **Do not base an expansion case on this data's entire-home, sub-30-night economics until it has been checked legally and against current data.**

## Data and method (assumptions)

- **Data:** `listings.csv`, 48,895 listings with location, room type, nightly price, minimum nights, review counts and dates, host listing count, and next-365-day availability. The latest review is dated **8 July 2019**, so this is a mid-2019 snapshot. It has no occupancy, revenue, ratings, amenities or size.
- **Performance proxy:** reviews per month, which tracks booking frequency.
  - "Active" means the last review was within 6 months of the snapshot.
  - Estimated nights/year = reviews/month ÷ 50% review rate × max(min nights, 3-night average stay) × 12, capped at 70% occupancy. This is the common Inside Airbnb convention.
  - Estimated revenue = nights × price.
  - These are **indicative, not booked revenue**. 21% of active short-stay listings hit the 70% cap, which compresses differences at the top. For 30+ night listings the formula assumes long stays, so their revenue estimates are inflated and I exclude them from the rankings.
- **Cleaning:** 11 listings with $0 price and 239 listings above $1,000/night are excluded from price analysis (outliers or placeholders). There are no duplicate IDs.
- **Relative price** = listing price ÷ median price for the same neighbourhood × room type.

## Market structure

| Borough | Listings | % active | Median price (active) | Median est. revenue (active) |
|---|---|---|---|---|
| Manhattan | 21,661 | 46% | $146 | $19.1k |
| Brooklyn | 20,104 | 50% | $95 | $12.2k |
| Queens | 5,666 | 59% | $70 | $11.0k |
| Bronx | 1,091 | 62% | $64 | $8.9k |
| Staten Island | 373 | 70% | $71 | $9.6k |

- **Room type** (active listings): entire homes have a median price of $159 and about $22k estimated revenue. Private rooms are $70 and about $9.5k. Shared rooms are $42 and about $5k and are a niche. Entire homes and private rooms are booked about equally often (about 1.5 reviews/month). Revenue differences come almost entirely from price.
- **Manhattan and Brooklyn hold 85% of supply but have the lowest share of active listings.** Many of their listings are dormant. Queens and the Bronx are booked slightly *more* often (median about 2 reviews/month vs about 1.4).
- **Supply is fragmented.** There are 37,457 hosts, and 66% of listings belong to single-listing hosts. Professional operators with 11+ listings hold 6% of listings, e.g. Sonder (327 + 96), Blueground (232), and "Corporate Housing" (91). Most large operators, apart from Sonder, list almost entirely at **30+ night minimums**, i.e. they have already moved to the monthly rental model.

## What separates good performers from poor ones

**1. Calendar availability: dormant inventory is the clearest signature of a poor listing.**

| Availability next 365 days | Listings | % active | Median est. revenue |
|---|---|---|---|
| 0 days | 17,463 | 15% | $0.8k |
| 1–90 | 11,682 | 71% | $9.1k |
| 91–180 | 5,252 | 74% | $11.6k |
| 181–270 | 4,487 | 73% | $14.3k |
| 271–365 | 9,761 | 62% | $7.6k |

- 36% of listings show zero availability, and 80% of dormant listings do. Most of these are switched-off listings, not fully booked ones.
- Fully open calendars (271–365 days) also underperform: those listings are open but not getting booked.

**2. Minimum stay: the strongest operational lever.**

| Minimum nights | % active | Median reviews/mo (all listings) |
|---|---|---|
| 1 | 52% | 0.60 |
| 2 | 60% | 0.89 |
| 3 | 55% | 0.53 |
| 4–6 | 46% | 0.28 |
| 7–29 | 31% | 0.11 |
| 30+ | 32% | 0.09 |

- In a regression of log reviews/month among active listings, controlling for neighbourhood, room type, host type and relative price:
  - each step up in minimum stay reduces booking frequency;
  - 7–29 night minimums have about 72% fewer reviews per month than 1-night minimums (coefficient −1.28).
- A 2-night minimum has the highest chance of being active, because it filters out costly one-night turnovers without losing demand.

**3. Price relative to the local market: modest premiums pay, extremes do not.**

| Price vs neighbourhood/room median | % active | Median est. revenue |
|---|---|---|
| <70% | 43% | $2.2k |
| 70–90% | 49% | $3.9k |
| 90–110% | 52% | $4.9k |
| 110–130% | 54% | $6.2k |
| 130–200% | 51% | $6.2k |
| >200% | 44% | $6.6k |

(The revenue column covers all listings with a valid price, including inactive ones, so values are low.)

- Booking frequency is only weakly sensitive to relative price: the elasticity is about −0.04 among active listings.
- The top revenue quartile of active listings is priced at a median **127%** of its local segment, vs 91% for the bottom quartile.
- Interpretation: well-presented listings can hold a 10–30% premium without losing bookings. Deep discounting is associated with *poor* performance, which probably signals lower quality.
- Caveat: there is no quality data, so part of the "premium" effect is likely unobserved quality. It is not proof that raising prices raises revenue.

**4. Host type: small multi-listing hosts perform best.**

| Host type | % active |
|---|---|
| 1 listing | 43% |
| 2 listings | 62% |
| 3–10 listings | 70% |
| 11+ listings | 41% (40% never reviewed; median availability 309 days) |

- Single-listing hosts are often part-time and intermittent.
- Small operators with 3–10 listings run their listings consistently. That is the model a professional company would replicate.
- Big portfolios at 30+ night minimums are a different business (furnished monthly rentals).

**5. Review track record.** 93% of listings with 50+ reviews are active, vs 38% of those with 1–4. A new listing faces a cold-start penalty, so a company entering the market should budget for a ramp-up period, or buy and convert existing well-reviewed listings.

## Where revenue is highest (active listings, minimum stay under 30 nights, at least 40 listings per neighbourhood)

- **Entire homes:**
  - Highest: Tribeca ($38k), Financial District ($37k), Hell's Kitchen ($37k), Murray Hill ($33k), Midtown ($32k), Chelsea ($30k).
  - Standouts outside the core: Woodside, Queens ($28k at $125/night, 2.9 reviews/month, airport/transit demand) and East Harlem ($26k).
  - Lowest: Greenpoint, Prospect Heights, Brooklyn Heights and Washington Heights (about $13k). These are priced like Manhattan but booked less often.
- **Private rooms:**
  - Highest: Theater District ($26k), Midtown ($21k), Hell's Kitchen ($20k).
  - Lowest: southern Brooklyn, e.g. Borough Park and Sunset Park (about $4–5k).

These are estimates from a review-based model. Treat them as rankings, not forecasts.

## Risks

1. **Regulation (critical).**
   - The data shows 88% of entire homes accept stays under 30 nights.
   - NYC's Multiple Dwelling Law generally bans renting a whole apartment for under 30 days when the host is absent. Since this data was collected, the city has introduced host registration and enforcement (Local Law 18, effective 2023). This context comes from outside the dataset.
   - The most lucrative segment in this data, Manhattan entire homes on short stays, is the one most exposed. The large operators' shift to 30+ night minimums is consistent with this.
2. **Stale data.** This is a mid-2019 snapshot from before COVID and before the regulatory change. Today's supply, prices and demand are likely to be materially different.
3. **Overstated supply and saturation.** Half of all listings are inactive. Manhattan and Brooklyn have the most dormant stock, which suggests marginal listings there struggle.
4. **The performance proxy is imperfect.** Reviews undercount stays, the review rate varies, and the occupancy cap and stay-length assumption drive the revenue figures. There are no actual bookings, costs, cleaning fees or quality ratings.

## Recommendations

1. **Before committing capital, get a legal review and up-to-date data.** Model two scenarios:
   - (a) compliant short stays: private rooms with the host present, or legally permitted building types;
   - (b) 30+ night furnished rentals (the Blueground/corporate-housing model).
   Do not underwrite on the entire-home, sub-30-night figures in this report.
2. **If short stays are viable, run listings the way the top performers do:**
   - a 2–3 night minimum;
   - an actively managed calendar that is neither closed nor left fully open;
   - pricing at 100–130% of the local segment median, supported by quality and presentation;
   - a plan for building reviews quickly at launch.
3. **Target locations:**
   - Midtown West, Hell's Kitchen, Financial District, Chelsea and Murray Hill for the highest revenue per unit;
   - Woodside, East Harlem and Queens/airport-adjacent areas for high booking frequency at lower entry cost.
   - Avoid premium-priced, low-frequency Brooklyn areas and low-price southern Brooklyn private rooms.
4. **Grow by acquisition, not only new listings:** the 3–10 listing hosts are the best-run segment, and their established listings avoid the cold-start penalty.
5. **Next analyses, once better data is available:** actual occupancy and revenue (calendar data), ratings and amenities to separate quality from price, and costs, to turn the revenue rankings into returns.
