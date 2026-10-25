# NYC short-term rental market entry: what the Airbnb listing data says

## Bottom line

1. **The headline supply figure overstates the real competition by about 2x.** Of 48,895 listings, only 49% had a guest review in the 6 months before the snapshot. 21% have never been reviewed at all. The live market is about 24,000 listings.
2. **Location sets revenue mainly through price, not demand.** Once room type, price, minimum stay and host type are held constant, booking activity is roughly the same in every borough. Manhattan earns more because it charges more. Manhattan entire homes in the Financial District, Hell's Kitchen, Midtown, Chelsea and Murray Hill have the highest *estimated* revenue per listing (about $30–40k/yr median).
3. **Minimum stay length is the strongest thing that separates high-activity listings from low-activity ones.** It is a much bigger factor than borough, room type or price. A 1-night minimum gets about **2.0–2.3x** the reviews per month of a 4–7 night minimum, and about **3–4.4x** that of a 30+ night minimum. This was checked independently. The caveat is that this measures guest *turnover* (number of stays), not nights booked.
4. **Large operators (21+ listings) perform poorly on this data.** 45% of their listings have never been reviewed and only 35% are active. A company entering at scale should not assume portfolio size brings performance.
5. **The biggest risk is regulatory and is not visible in the data.** About 45% of all listings are entire homes offered for stays under 30 nights. That is the model NYC law restricts. The data is also from mid-2019, before COVID and before NYC's 2023 enforcement regime.

**Recommendation:** do not decide using this file alone. If the company goes ahead, the model the data and the law both support best is:
- compliant 30+ night furnished rentals, or host-present private rooms;
- in Midtown, Hell's Kitchen and the Financial District, or high-activity outer-borough areas such as Long Island City and East Harlem;
- priced at about the neighbourhood median.

Before committing capital, buy current listing and calendar data (for example a recent Inside Airbnb or AirDNA extract) and get legal advice.

---

## Data and method (read first)

- **What the data is.** One row per listing, 48,895 rows and 16 columns, with no duplicate IDs. The snapshot date is taken as **2019-07-08**, the latest review date in the file. It is a single snapshot, so nothing in it shows a trend.
- **There is no booking, occupancy or revenue column.** "Performance" therefore has to be inferred:
  - **Active**: has a review in the 180 days before the snapshot. This is the main measure of whether a listing is operating at all.
  - **Review velocity**: `reviews_per_month` for active listings with at least 3 reviews (n = 21,055). It measures *stays*, not nights.
  - **Estimated occupancy and revenue (an estimate, not a measurement)**:
    - nights/yr = reviews per month ÷ 0.5 (assumed share of guests who leave a review) × max(3, minimum nights) × 12, capped at 70% of the year;
    - revenue = nights × listed price.
    - Changing the review-rate assumption between 0.3 and 0.7 changes the dollar *levels* a lot. The *neighbourhood ranking* stays stable: Spearman rank correlation 0.86–0.92 against a version with no assumptions (reviews per month × price).
- **Data quality issues:**
  - 10,052 listings have no reviews, so `last_review` and `reviews_per_month` are null for them. I treated these as zero activity.
  - 11 listings have a price of $0 and 239 are priced above $1,000. I excluded these 250 from price and revenue work.
  - 36% of listings have `availability_365 = 0`. This could mean fully booked or blocked/dormant. 85% of them are inactive, so most look dormant.
  - `reviews_per_month` can be inflated for very new listings, which is why I required 3+ reviews.
  - Availability is partly an *outcome* (booked days reduce it), so I kept it out of the driver analysis.
- **Within-sample only.** "49% active" describes this file, not every Airbnb listing in NYC.

## Finding 1: half the listed supply is dormant

| | Listings | Share |
|---|---|---|
| All listings | 48,895 | 100% |
| Reviewed in the last 180 days ("active") | 24,131 | 49% |
| Reviewed, but not in the last 180 days | 14,712 | 30% |
| Never reviewed | 10,052 | 21% |
| Availability = 0 and inactive | 14,924 | 31% |

[OBS] Comparing yourself against the headline count overstates competition by about 2x. [HYP] The dormant listings are abandoned or blocked rather than booked off-platform. Calendar history would confirm this.

## Finding 2: borough sets price, not demand

Median values for active listings, with estimated revenue per listing per year:

| Borough / room type | Active n | Median price | Est. median revenue |
|---|---|---|---|
| Manhattan, entire home | 5,847 | $195 | $26.5k |
| Brooklyn, entire home | 5,097 | $145 | $19.9k |
| Queens, entire home | 1,275 | $120 | $19.2k |
| Manhattan, private room | 3,753 | $90 | $13.0k |
| Brooklyn, private room | 4,686 | $65 | $8.4k |
| Queens, private room | 1,937 | $58 | $8.8k |

- [OBS] In a regression of log review velocity on borough, room type, log price, minimum-stay band and host size, the borough effects are all within ±11% of the Bronx. Minimum stay outweighs them by a wide margin (see Finding 3).
- [OBS] Outer boroughs have higher *active shares* (Bronx 62%, Queens 59%, Staten Island 70%, against Manhattan 46% and Brooklyn 50%). This partly reflects mix: Manhattan has more 30-night and corporate listings. The gap persists among short-stay, non-corporate hosts, though (for example private rooms: Queens 59% vs Manhattan 48%).
- [CON] Manhattan's revenue lead comes from price. The outer boroughs are less saturated, but each listing earns less.

Top neighbourhoods for active entire homes with stays under 30 nights (at least 50 listings each, median reviews per month × price):

| Neighbourhood | n | Median price | Median reviews/month |
|---|---|---|---|
| Financial District | 225 | $230 | 2.3 |
| Hell's Kitchen | 446 | $213 | 2.7 |
| Midtown | 297 | $215 | 1.8 |
| SoHo | 95 | $245 | 1.3 |
| Chelsea | 257 | $215 | 1.7 |
| Long Island City | 86 | $154 | 2.5 |
| East Harlem | 242 | $158 | 2.1 |

The weakest areas on the same measure include Greenpoint, Prospect Heights and Flatbush (Brooklyn), and Washington Heights.

## Finding 3: what separates high- and low-performing listings

**Minimum stay** has by far the largest effect (regression on log reviews per month, n = 21,055, R² 0.20):

| Minimum nights | Active n | Median reviews/month | Effect vs 1 night (adjusted) |
|---|---|---|---|
| 1 | 5,846 | 2.76 | — |
| 2 | 6,378 | 2.07 | −23% |
| 3 | 3,851 | 1.63 | −40% |
| 4–7 | 3,349 | 1.10 | −57% |
| 8–29 | 641 | 0.53 | −76% |
| 30+ | 990 | 0.39 | −77% |

- **Independent check:** a separate analyst with no access to my reasoning reproduced this. Their verdict was **HOLDS WITH CAVEAT**.
  - Minimum stay alone explains R² 0.19. Borough, room type, price and host size each explain at most 0.02.
  - The pattern holds in every large borough × room-type cell, and under other samples and models: 1.96–2.30x for 4–7 nights and 3.0–4.4x for 30+ nights.
- **[CON] Caveat:** reviews count *stays*. A 30-night minimum caps a listing at about one stay a month, so the gap is partly built into the measure. Measured in nights, 30+ listings may book *more* nights (about 0.39 × 30 ≈ 12/month at one review per stay, against about 3 for 1-night listings). The evidence therefore supports "short minimums bring much higher turnover". It does not show that short minimums bring higher occupancy or revenue. That needs calendar data.

**Other differences:**
- **Host size:**
  - [OBS] Listings from hosts with 21+ listings get 34% fewer reviews per month after controls (coefficient −0.41). 45% of them have never been reviewed.
  - [OBS] Many of these operators (Blueground, Kara, Pranjal, Ken) have 30-night minimums and fewer than 10% of their listings active.
  - [OBS] Hosts with 2–20 listings have the *highest* active share (61–71%, against 43% for single-listing hosts).
  - [HYP] Small professional hosts manage their listings more actively, while large operators park inventory on Airbnb as one channel among several.
- **Price:**
  - [OBS] Within a market, demand responds only weakly to price: each 10% higher price goes with about 0.5% fewer reviews per month after controls.
  - [OBS] Relative to each listing's neighbourhood and room-type median, the *cheapest* fifth of listings has the lowest active share (63%, against 69–73% for the other fifths) and the lowest review velocity.
  - [HYP] Low prices signal low quality, not good value. So undercutting the market is not a lever.
- **Room type:** [OBS] has little effect on activity rates (about 49–50% active for every type). It mainly sets price, so entire homes earn about 2.3x private rooms (estimated median $22k vs $9.5k).

## Finding 4: risks

1. **Regulation (external context; not in the data).**
   - NYC's Multiple Dwelling Law generally bars renting a whole apartment for under 30 days unless the host is present.
   - Local Law 18 (registration, enforced from 2023) sharply cut this kind of listing.
   - In this file, 22,254 listings (45%) are entire homes with minimums under 30 nights. The "best performing" segment in Finding 2 is largely this exposed model.
2. **The data is old.** It is a mid-2019 snapshot: before COVID, before 2023 enforcement, and about 7 years before today. The supply levels, mix and prices shown here should be treated as out of date.
3. **Performance is inferred.** There is no occupancy or revenue data. The revenue figures are estimates that depend on assumptions. Rankings are more reliable than dollar levels.

## Recommendations

1. **Get current data before deciding:** a recent listing extract plus calendar or occupancy data (for example Inside Airbnb or AirDNA). This will show how far supply has shifted toward 30+ night stays since 2019, and will measure nights rather than reviews.
2. **Get legal sign-off on the operating model.** The models the data and the law both support are 30+ night furnished rentals and host-present private rooms.
3. **If entering, target:**
   - Midtown, Hell's Kitchen and the Financial District for high-priced, high-turnover stock;
   - Long Island City and East Harlem for cheaper buildings with strong activity.
   Avoid low-activity Brooklyn neighbourhoods such as Greenpoint and Prospect Heights.
4. **Operating rules:** price at about the neighbourhood median rather than undercutting, and keep the minimum stay as short as the law allows. Monitor dormant inventory, because big portfolios on this platform tend to sit unbooked.
5. **Use active listings, not the headline count, when sizing the competition** (about 24k, not 49k).
