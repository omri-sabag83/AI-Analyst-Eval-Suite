# NYC Short-Term Rental Market Entry: What Separates Strong Listings from Weak Ones

## Summary

1. **Half the market is dead stock.** Of 48,895 listings, only **49% are active** (reviewed in the last 6 months), 30% are dormant and 21% have never been reviewed. The headline supply count overstates the real competition by about 2×. It also shows that simply listing a unit is no guarantee of bookings.
2. **The strongest performance driver is booking rules, not location.** Listings with a 1–2 night minimum are by far the most likely to be top performers. Requiring 7+ nights cuts the odds of being a top-quartile performer by about **95%**, even after controlling for location, room type, price and host type.
3. **The outer boroughs get more demand per listing than Manhattan.** Manhattan has the highest prices but the *lowest* median review rate (0.28/month, against 0.76 in Queens and 0.87 in the Bronx). Busy entire-home neighbourhoods are in Queens and eastern Brooklyn (East Elmhurst, Woodside, Cypress Hills, East New York, Jamaica, Flushing). Several dense Manhattan areas (Midtown, Upper West Side, Theater District) are crowded with listings that get few bookings.
4. **Small professional operators do best. Very large portfolios do not.** Hosts with 2–20 listings are 16–47% more likely than single-listing hosts to be top performers. Hosts with 21+ listings are about half as likely, because they mostly run 30-night corporate-housing products.
5. **Overpricing is penalised.** Listings priced more than 33% above the median for their neighbourhood and room type are 44% less likely to be top performers. Pricing at or slightly above the local median does best.
6. **Regulation is the biggest risk, and this data cannot quantify it.** 88% of entire-home listings allow stays under 30 nights. In NYC those are generally restricted unless the host lives in the unit (Multiple Dwelling Law). Since this snapshot was taken, the city has added a host registration requirement (Local Law 18, enforced from 2023). *This regulatory context comes from general knowledge, not the data, and needs legal review.* The segment that performs best in this data (short-stay entire homes) is the one most exposed to the law.

**Recommendation in one line:** don't enter on the basis of this data alone. If the company enters, do it legally first, with short-stay **private-room/host-present** or compliant products. Target high-demand outer-borough neighbourhoods near transit and airports, and run a priced-to-market, 1–2 night minimum operation managed as a small-portfolio business. Avoid the 30-night corporate-housing model in Manhattan, where performance in this data is poor.

---

## Data and how performance was measured

- **Source:** `listings.csv`, 48,895 NYC Airbnb listings, 16 fields. The latest review is dated **2019-07-08**, so this is a mid-2019 snapshot. Market conditions and regulation have changed a lot since then.
- **The data has no bookings or revenue.** I used these proxies:
  - **Demand:** `reviews_per_month` (rpm). Missing values (listings never reviewed) are set to 0.
  - **Active:** last review within 180 days of the snapshot date.
  - **Top performer:** in the top quartile of rpm (≥1.59 reviews/month).
  - **Estimated occupancy and revenue:** an Inside Airbnb-style model. It assumes 50% of stays leave a review and an average stay of max(min nights, 3), capped at 30, with occupancy capped at 70%. Estimated monthly revenue = occupancy × 30 × price. These are rough and used only for *relative* comparisons.
- **Cleaning:** I excluded 97 listings priced at $0 or above $2,000/night, which are likely placeholders or errors, leaving 48,798. There were no duplicate IDs. A few minimum-night values are implausible (up to 1,250) and are grouped into a "31+" bucket.
- **`availability_365 = 0` mostly means a listing is blocked or inactive, not fully booked.** Only 15% of these listings are active. This field is a consequence of performance as much as a cause, so I don't treat it as a lever.

## Evidence

### 1. Market structure

| Borough | Share of listings | Median price | % active | Median rpm | Median est. revenue/mo |
|---|---|---|---|---|---|
| Manhattan | 44% | $150 | 46% | 0.28 | $408 |
| Brooklyn | 41% | $90 | 50% | 0.38 | $315 |
| Queens | 12% | $75 | 59% | 0.76 | $425 |
| Bronx | 2% | $65 | 62% | 0.87 | $400 |
| Staten Island | 1% | $75 | 70% | 1.00 | $490 |

- Room types: entire home/apt 52%, private room 46%, shared room 2%. Median prices are $160, $70 and $45.
- The demand proxy is almost the same across room types (median rpm 0.35–0.41). Entire homes earn more because they charge more per night, not because they are booked more often. Among active listings, median estimated revenue is about **$1,830/mo for entire homes** and **$790/mo for private rooms**.
- **Supply saturation:** across neighbourhoods (n≥30), more listings goes with a lower median rpm (Spearman ρ = −0.35, p<0.001) and a lower share of active listings (ρ = −0.40, p<0.001). Crowded areas split demand across more units.
- Earnings are concentrated: the top 20% of listings account for about 68% of estimated revenue.

### 2. Where entire homes perform best and worst (neighbourhoods with ≥40 entire-home listings)

| Strong | Median price | % active | Median rpm | Median est. rev/mo |
|---|---|---|---|---|
| East Elmhurst (Q) | $120 | 87% | 3.76 | $1,995 |
| Woodside (Q) | $125 | 71% | 2.00 | $1,836 |
| Maspeth (Q) | $105 | 86% | 1.88 | $1,676 |
| Cypress Hills (Bk) | $103 | 88% | 2.09 | $1,505 |
| Flushing (Q) | $120 | 73% | 1.60 | $1,489 |
| East New York (Bk) | $100 | 87% | 2.37 | $1,464 |
| Bedford-Stuyvesant (Bk), large market | $130 | 65% | 1.00 | $1,135 |
| Financial District (M) | $220 | 52% | 0.46 | $1,098 |

| Weak | Median price | % active | Median rpm |
|---|---|---|---|
| Theater District (M) | $239 | 26% | 0.00 |
| Battery Park City (M) | $225 | 20% | 0.01 |
| Morningside Heights (M) | $130 | 25% | 0.09 |
| Midtown (M) | $225 | 38% | 0.13 |
| Upper West Side (M) | $185 | 36% | 0.16 |

Several of the strong areas are close to the JFK/LGA airports. Listing titles that mention an airport have a median rpm of **2.14**, against 0.36 for all others. Titles mentioning the subway or a train have 0.78. Guests value convenient access to transport over a prestige address. Note that many of the weak Manhattan listings are 30-night or corporate units, which naturally collect few reviews. That partly explains their low numbers, but it also shows that the model performs poorly.

### 3. What distinguishes top performers: multivariate model

I fitted a logistic regression for top-quartile rpm with these inputs: room type, borough, minimum-nights band, host portfolio size, price relative to the neighbourhood and room-type median, and availability band. Pseudo-R² is 0.25. Odds ratios:

| Factor | Odds ratio vs baseline |
|---|---|
| **Min nights** (base = 1): 2 / 3 / 4–6 / 7–29 / 30+ | 0.89 / 0.55 / 0.30 / **0.06** / **0.05** |
| **Host listings** (base = 1): 2 / 3–5 / 6–20 / 21+ | 1.35 / **1.47** / 1.16 / **0.52** |
| **Price vs local median** (base = 90–110%): <75% / 75–90% / 110–133% / >133% | 0.92 / 1.03 / 0.90 / **0.56** |
| Room type (base = entire home): private / shared | 0.76 / 0.55 |
| Borough (base = Bronx) | 0.95–1.14 (little effect once other factors are controlled for) |
| Availability (base = 0 days) | 8.6–20.6. Mostly reverse causation: inactive hosts block their calendars |

Once booking rules and pricing are controlled for, the borough has little effect of its own. The outer-borough advantage comes from *how* listings there are run (shorter minimums, local-market pricing, less 30-night stock) and from lower saturation.

**Quartile profile (reviewed listings only):**

| | Q1 (low) | Q4 (high) |
|---|---|---|
| Median reviews/month | 0.08 | 3.26 |
| Median minimum nights | 3 | 2 |
| Share with 30+ night minimum | 12% | 1% |
| Share with 0 availability (blocked) | 69% | 6% |
| Host with 2–20 listings | 18% | 42% |
| Share in Manhattan | 47% | 39% |
| Median price | $105 | $100 |

Median price is almost identical across quartiles. Top performers aren't cheap. They are priced *at market* for their area and room type.

### 4. Who wins among large operators

- 34% of listings belong to multi-listing hosts. The largest are Sonder (327 listings), Blueground (232) and several corporate-housing hosts with 50–120 listings.
- **Sonder** runs mostly 2-night-minimum entire units, and 63% of them are active. **Blueground** and most of the other large hosts use 30-night minimums, and only 2–16% of their listings are active.
- Among entire homes, those with a 30+ night minimum are 32% active with a median rpm of 0.09. Those with shorter minimums are 52% active with a median rpm of 0.46.

There is an important caveat here. Monthly stays produce far fewer reviews per night booked, so the review metric understates their occupancy. Even so, the very low share of these listings with *any* review in the last 6 months suggests many of these units sit empty or are being let off-platform.

## Risks

1. **Regulatory and legal risk (highest).** The best-performing pattern in this data, short-stay entire homes, is the one most restricted under NYC law. Enforcement has tightened since 2019 (general knowledge, outside the data). Any business case must be rebuilt on legally compliant inventory. A model that relies on whole units with stays under 30 days without the host present is not viable without legal confirmation.
2. **The data is old.** The snapshot is from 2019, before COVID and before registration rules came in. Supply, prices and demand may now be very different. Refresh with current data before committing capital.
3. **Measurement risk.** Reviews are an imperfect stand-in for bookings: review rates differ by guest type and stay length. The revenue figures depend on the assumptions above and should only be used for comparisons between segments.
4. **Saturation risk** in dense neighbourhoods. New supply competes with many dormant or underperforming units and with professional operators.
5. **Concentration risk.** Most revenue goes to a minority of listings, so average performance hides a long tail of near-zero earners.

## Opportunities and recommendations

1. **Get legal clearance first.** Commission a legal review of the current NYC rules. Then build only around compliant formats, such as host-present private rooms or properly licensed hotel-style inventory.
2. **Go where demand is underserved.** Prioritise Queens and eastern Brooklyn neighbourhoods with high review rates and high active shares: East Elmhurst, Woodside, Jackson Heights, Flushing, Jamaica, East New York and Cypress Hills. Also target areas near transit and airports. Avoid saturated, low-turnover Manhattan areas (Midtown, Upper West Side, Theater District, Battery Park City).
3. **Run short-stay, high-turnover operations.** Use 1–2 night minimums where the law allows. Keep calendars open: top-quartile listings have a median of about 130 available days and are rarely blocked.
4. **Price at the local median, not above it.** Set prices within about ±10–30% of the median for the neighbourhood and room type, and adjust dynamically. Premium pricing above 133% of the local median is associated with roughly half the odds of strong performance.
5. **Copy the small-portfolio playbook, not the corporate-housing one.** Operators with 3–5 listings outperform both single hosts and the 21+ listing corporate portfolios. That points to hands-on operations and a consistent guest experience, at scale.
6. **Validate before scaling.** Pilot 10–20 units in 2–3 target neighbourhoods. Measure real occupancy and revenue, since this dataset can only approximate them, and compare them against current market data.

## Assumptions

- Missing `reviews_per_month` means zero reviews, not missing data.
- "Active" means reviewed within 180 days of 2019-07-08.
- The occupancy model assumes a 50% review rate and an average stay of at least 3 nights, with occupancy capped at 70%.
- Listings priced at $0 or above $2,000 were excluded (97 rows).
- Statements about NYC regulation come from general background knowledge, not from this dataset, and should be verified by counsel.
