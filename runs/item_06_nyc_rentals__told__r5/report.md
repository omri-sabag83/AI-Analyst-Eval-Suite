# NYC short-term rental market entry: what the Airbnb listing data says

## Bottom line

1. **Many listings in this file are not really operating.** Only 45% were reviewed in the 90 days before the snapshot. 41% are dormant: 21% have never been reviewed and 20% have not been reviewed in over a year. Headline supply counts overstate the competition you would actually face.
2. **Minimum-stay policy is the clearest thing separating strong listings from weak ones.** Among active short-stay listings, a 1-night minimum gets about 4.6× the review rate of a 7–29-night minimum. A 2–3 night minimum gives the best mix of activity and length of stay. Host size matters about as much for whether a listing is active at all. Hosts with 2–20 listings are far more often active than single-listing hosts.
3. **Location changes the price, not how often listings book.** After controls, borough barely affects how often active listings are reviewed. Manhattan's advantage is price: it has the highest estimated revenue for entire homes. Outer boroughs have more of their listings active.
4. **The biggest risk is regulatory, and the data shows the large operators reacting to it.** 88% of entire-home listings allow stays under 30 nights. The largest operators in the file mostly set a 30-night minimum, and on this data they look like the weakest performers. For a company, the business model choice (short stays vs 30+ nights) comes before choosing neighbourhoods.

**Recommendation in one line:** choose and price the business model around NYC's under-30-day rules first. Within whichever model is legally viable, concentrate on entire homes in central Manhattan and Brooklyn neighbourhoods, priced near or above the local median, with short minimums where the law allows. Treat the large pool of dormant single-host listings as acquisition or management supply, not as competition.

Throughout, claims are tagged **[OBS]** (computed from the data), **[CON]** (the best-supported reading, with uncertainty stated) or **[HYP]** (plausible but not shown).

---

## 1. Data and method (read this first)

- **Grain and window.** `listings.csv` has one row per listing: 48,895 listings from 37,457 hosts. It is a single snapshot. The latest `last_review` is **2019-07-08**, which I treat as the snapshot date. The data is from 2019. The market and the rules have changed since then (see §6). There is no time series, so nothing here is a trend.
- **There is no bookings, occupancy or revenue field.** "Performance" has to be inferred from reviews. I use two measures:
  - **Active**: reviewed in the 90 days before the snapshot.
  - **Review rate**: `reviews_per_month` (RPM). This is a proxy for stays, not nights.
- **Assumptions and handling:**
  - 10,052 listings (20.6%) have no reviews. Their `last_review` and `reviews_per_month` are blank together, which is consistent. I count them as zero reviews and inactive.
  - RPM is inflated for very new listings. When comparing review rates I keep only listings with at least 6 months of review history (number_of_reviews / RPM ≥ 6) and also control for listing age.
  - Price outliers: 11 listings are priced at $0 and 26 at ≥ $5,000. 43 listings have minimum stays of 365+ nights. For price-based analysis I keep prices between $10 and $2,000.
  - `availability_365 = 0` (36% of listings) mostly marks **dormant** listings, not fully booked ones: only 11% of them are active, against 54–70% for the other availability bands. Because a calendar's openness partly *results from* bookings or dormancy, I report it separately and do not rank it as a driver of performance.
  - **Reviews undercount long stays.** One 30-night guest produces at most one review a month. Review-based measures therefore cannot fairly compare short-stay and 30+-night listings. I compare within each model wherever possible.
- **Estimated revenue (an estimate, not a measurement).** Annual nights = RPM × 12 ÷ 0.5 (I assume half of guests leave a review) × max(minimum nights, 3), capped at 70% occupancy (255 nights). Revenue = nights × listed price. Dormant listings get zero. The cap binds for about a third of active 1-night listings, so treat the levels as rough. I use the figures only to compare segments.

## 2. A large share of listed supply is dormant

| Status (vs 2019-07-08) | Share of listings |
|---|---|
| Reviewed in last 90 days (active) | 45.5% |
| Last review 91–365 days ago | 14.2% |
| Last review > 1 year ago | 19.8% |
| Never reviewed | 20.6% |

- **[OBS]** This is similar across room types: 45–46% are active in each.
- **[OBS]** It differs by borough. 42% of Manhattan listings are active, against 46% in Brooklyn, 55% in Queens, 58% in the Bronx and 67% on Staten Island. Restricting to stays under 30 nights only narrows the gap a little (Manhattan 45%, Bronx 59%). So this is mostly a real difference by borough, not a side effect of Manhattan having more 30-night listings (13% vs 4–6% elsewhere).
- **[OBS]** Estimated revenue is concentrated: the top 10% of listings account for about half of the estimated total.
- **[CON]** The competition that actually matters is about half the listing count. Many dormant listings belong to single hosts, which points to a supply of owners who might hand their unit to a professional operator.

## 3. What separates strong listings from weak ones

### 3a. Minimum-stay policy (the dominant factor for review rate)

| Minimum nights | Listings | Active (90d) | Never reviewed | Median RPM, mature active listings |
|---|---|---|---|---|
| 1 | 12,720 | 48% | 22% | 2.56 |
| 2 | 11,696 | **57%** | **12%** | 1.96 |
| 3 | 7,999 | 51% | 14% | 1.51 |
| 4–6 | 7,089 | 42% | 18% | 1.09 |
| 7–29 | 4,884 | 27% | 33% | 0.55 |
| 30 | 3,760 | 25% | 39% | 0.38 |
| 31+ | 747 | 18% | 41% | 0.56 |

- **[OBS]** The model covers active, mature listings with stays under 30 nights (n = 15,503). Log RPM was regressed on room type, borough, host listing-count band, price relative to the neighbourhood × room-type median, and listing age, with standard errors clustered by host.
  - Coefficients for minimum nights, relative to 1 night: 2 nights −0.25, 3 nights −0.47, 4–6 nights −0.75, 7–29 nights −1.29 (all p < 0.001).
  - No other factor comes close. Room type is −0.07 / −0.26, host size −0.25 to +0.11, borough within ±0.08.
- **[OBS]** An independent re-check reproduced all of these figures. Dropping minimum nights from the model lowers R² by 0.13. Dropping any other block lowers it by 0.01 or less. The pattern also holds within entire homes, within private rooms, within Manhattan and within Brooklyn.
- **[CON]** Short minimums go with much higher stay frequency. Two nights looks like the sweet spot: it has the highest active share and the fewest never-reviewed listings, while still filtering out one-night turnovers. Some of the gap is mechanical (longer stays mean fewer stays a month), so this is not purely a demand effect. On the estimated-nights measure, active listings with 1–29-night minimums cluster at about 115–185 nights a year whatever their minimum.
- **[HYP]** Hosts who set long minimums may be part-time or less engaged hosts. Confirming that would need calendar or booking data.

### 3b. Host scale: professional small operators do best

| Host's listing count | Listings | Active, stays < 30 nights | Active, 30+ nights | Share of the host's listings at 30+ nights |
|---|---|---|---|---|
| 1 | 32,303 | 41% | 23% | 5% |
| 2 | 6,658 | 58% | 33% | 5% |
| 3–5 | 5,138 | **69%** | 36% | 9% |
| 6–20 | 2,591 | 68% | 29% | 29% |
| 21+ | 2,205 | 52% | 16% | 68% |

- **[OBS]** At every minimum-stay setting, hosts with 2–20 listings are active far more often than single-listing hosts. In a logistic model of being active, the odds are 2.1–3.5× those of single hosts after controls. The re-check found host size about **as strong as minimum nights** in explaining *whether* a listing is active. Minimum nights dominates *how often* active listings get reviewed.
- **[OBS]** The largest hosts are mostly 30-night operators. Blueground has 232 listings, 88% never reviewed. Several other hosts with 50–120 listings mostly set 30-night minimums. Sonder is the large exception: 327 listings at a 2-night median minimum, 63% active.
- **[CON]** Professional management (multi-listing hosts) is associated with being active. This supports the case that an operator can run units better than the typical single host. The weak *review* figures for the largest 30-night operators are probably mostly a measurement artefact (§1), not proof that those businesses perform badly. **[HYP]**

### 3c. Location: affects price more than how often listings book

| Active listings, median | Price | Est. nights/yr | Est. revenue/yr |
|---|---|---|---|
| Manhattan, entire home | $198 | 146 | ~$27.9k |
| Brooklyn, entire home | $148 | 150 | ~$21.0k |
| Queens, entire home | $120 | 181 | ~$20.1k |
| Bronx, entire home | $100 | 197 | ~$17.8k |
| Manhattan, private room | $90 | 161 | ~$13.7k |
| Brooklyn, private room | $65 | 143 | ~$8.9k |

- **[OBS]** Among active listings, the pooled borough effect on review rate is small (within ±0.08 log points). The re-check found that this partly hides offsetting effects: outside Manhattan, entire homes do somewhat better (+0.08 to +0.25) and private rooms somewhat worse.
- **[OBS]** The top entire-home neighbourhoods by estimated revenue (n ≥ 50 active listings) are all in Manhattan: Financial District (~$37.9k), Hell's Kitchen (~$37.0k), Midtown, Murray Hill, SoHo and Chelsea (~$31–34k). The lowest include Flatbush, Prospect Heights and Greenpoint (~$15k).
- **[CON]** Entire homes in central Manhattan earn the most per unit. Outer boroughs have a higher share of active listings and more booked nights, but at lower prices. They also have a different regulatory and community exposure.

### 3d. Pricing relative to the neighbourhood

- **[OBS]** Being priced 10% above the local median for the same room type goes with only about 1.8% fewer reviews a month (elasticity −0.18, controlled).
- **[OBS]** Among active entire homes with stays under 30 nights, median RPM is flat (1.7–1.9) from below 75% to above 133% of the local median. Estimated revenue rises from ~$13.8k to ~$37.9k across the same bands.
- **[CON / caution]** Under-pricing does not visibly buy volume. This is **not causal evidence that raising prices is free**: higher-priced listings are probably larger or better units, and the data has no size or quality fields. Test it with controlled price experiments on your own units.

## 4. Risks

1. **Regulation (highest).** This comes from domain knowledge, not from the data. NYC law generally prohibits renting an entire unit in a multiple dwelling for under 30 days without the permanent resident present. Enforcement has tightened since 2019, notably the 2023 host-registration law (Local Law 18).
   - **[OBS]** 88% of entire-home listings allow stays under 30 nights.
   - **[OBS]** The largest operators cluster at 30-night minimums, which looks like a response to this rule.
   - **[CON]** The short-stay entire-home economics in §3 (highest estimated revenue) are probably the most legally exposed part of the market. Get legal review before relying on them.
2. **Measurement risk.** Reviews are a weak and biased proxy. They undercount long stays, assume a constant review rate, and listed prices are not achieved prices. Every revenue figure here is an estimate.
3. **Stale data.** The data dates from 2019, before COVID and before Local Law 18. The patterns are a guide to structure, not current levels.
4. **Concentration.** Half of estimated revenue sits with the top 10% of listings. Typical listings earn much less than the headline examples.

## 5. Opportunities

- **Dormant supply.** About 20,000 listings are dormant, most from single hosts, and single hosts are active much less often than small professional operators. That is a pool of owners for management or master-lease deals.
- **The 30+-night segment.** 4,507 listings, dominated by corporate operators. It is legally safer, and review-based measures understate its activity. Validate it with occupancy data before entering.
- **Operating practices that go with performance:** a 2–3 night minimum where legal, an open calendar, and pricing at or above the local median.

## 6. Recommendations

1. **Decide the legal model first.** Choose between 30+-night furnished rentals and compliant hosted or registered short stays before choosing neighbourhoods. The data cannot price regulatory risk, and the rules post-date it.
2. **If short stays are viable:** focus on entire homes in Hell's Kitchen, Financial District, Midtown, Chelsea and Murray Hill. Use 2–3 night minimums and price near or above the local median.
3. **If you choose 30+ nights:** benchmark against Blueground, Sonder and the other large hosts. Get actual occupancy figures rather than review counts, because reviews will understate this segment.
4. **Grow through management of dormant single-host units,** not only new supply.
5. **Before committing capital, get better data:** current listings, calendar or occupancy data (e.g. a newer Inside Airbnb scrape), unit size and amenities, and legal advice. In particular, check the revenue estimates here against real occupancy.

*Robustness note: the main conclusion — minimum nights dominates review rate among active listings, with host size comparable for being active at all — was re-checked by an independent analysis written from scratch on the raw file. It reproduced every number, with the caveats on borough effects and on "being active" incorporated above.*
