# Report build guide
Use 1280 x 720 canvas, header 70 px, slicer row 70 px, KPI row 100 px, remaining area for 2–4 visuals. Use city and room type slicers across pages; single-select currency for price pages. Add source_type card to each page. Use Insert > Buttons > Navigator > Page navigator. Use View > Sync slicers. Add reset bookmark with data enabled after clearing filters. Configure report tooltip page and listing drill-through using listing_key.

The uploaded listings/reviews extract has no calendar file. Its Calendar table is empty, so calendar-derived counts are zero and rates/prices are blank. Do not build calendar availability, weekday pricing, or seasonality visuals from these files. Dates filter review facts only.

| Page | KPI cards | Main visuals | Decision |
|---|---|---|---|
| Executive | Total Listings, Total Hosts, Average Rating, Rated Listings | City bar (Total Listings), room type donut, neighborhood matrix | Market mix |
| Pricing | Median Nightly Price, Price per Guest | Neighborhood bar, room type price bar | Compare local asking prices within currency |
| Geography | Total Listings, Neighborhood Share | Azure Maps latitude/longitude, neighborhood matrix, city bar | Supply concentration |
| Hosts | Listings per Host, Superhost Listing Share | Host key bar Top N 10, room type matrix, rating histogram via bins | Host concentration |
| Reviews | Total Reviews, Average Rating, Review MoM | Monthly review line, rating distribution, room type matrix | Customer feedback patterns |

Create numeric what-if parameter Occupancy from 0 to 1 step .05 default .5. Replace fixed scenario measure with SUMX(Listings, Listings[price]*365*[Occupancy Value]) inside single-currency guard. Label hypothetical gross potential. Add drillthrough detail table, tooltip with listing count and median price, conditional formatting on matrix. Verify slicers and cross-filtering manually. Dates slicer applies only to review facts; label snapshot KPIs accordingly. The uploaded review rating is on a 0–100 scale.

## Validation
Compare city counts with outputs/city_summary.csv; verify mixed-currency price cards blank; confirm Calendar-based measures are blank for the uploaded extract; review dates filter reviews; host and location filters propagate to facts; reset restores filters; no synthetic data presented as real.
