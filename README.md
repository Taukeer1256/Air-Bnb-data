# Airbnb Multi-City BI & AI Analytics

**Status:** supports the uploaded multi-city listings and reviews extracts in `Airbnb+Data/`, as well as the synthetic demo and separate Inside Airbnb snapshots. The uploaded files do not include source URLs or snapshot dates. No actual bookings, occupancy, revenue or market findings are claimed. Native PBIX is not included.

The public repository intentionally excludes the uploaded source extracts and generated listing-, host-, and review-level tables. Place the files locally under `Airbnb+Data/` to run the uploaded-data workflow. The `Screenshots/` folder contains illustrative dashboard mockups only; their example figures are not verified findings and were not generated from the uploaded data.

## Run on Windows
1. Install Python and Power BI Desktop. Open a terminal in this folder.
2. `python -m pip install -r requirements.txt`
3. To analyze the supplied real-data extracts, confirm `Airbnb+Data/Listings.csv` and `Airbnb+Data/Reviews.csv` are present, then run `python scripts/prepare.py --uploaded` and `python scripts/analyze.py`. This processes all ten cities present in the listings file.
4. To run the synthetic example instead, use `python scripts/prepare.py --demo` then `python scripts/analyze.py`.
5. To use separate Inside Airbnb snapshots, visit https://insideairbnb.com/get-the-data/ and choose comparable snapshot dates for New York, London and Paris. Download detailed listings, calendar and reviews CSV.gz files into the paths in data/sources.csv. Record dates and source URLs. Run `python scripts/prepare.py` then `python scripts/analyze.py`. Schema variations may require adjustments. Do not mix demo and real inputs.
6. In Power BI, create DataFolder text parameter with the absolute processed folder path. Use powerbi/power_query.m to create the six queries. Set types as shown. Apply changes.
7. Create single-direction one-to-many relationships: Locations[location_key] -> Listings[location_key]; Hosts[host_key] -> Listings[host_key]; Listings[listing_key] -> Calendar[listing_key] and Reviews[listing_key]; Dates[date] -> Calendar[date] and Reviews[date]. Mark Dates as date table. Do not connect Dates to Listings snapshot. Hide duplicate neighborhood/city fields in Listings where appropriate; use Locations for geography and Listings[currency] for currency slicer.
8. Add each measure separately via New measure (powerbi/measures.dax). Import theme.json via View > Themes > Browse. Follow report guide. Save as Airbnb.pbix locally.

## Limitations
Currency-specific measures return blank for mixed currencies; no FX conversion. The uploaded extracts have no calendar data, so calendar-derived availability counts are zero and rates/prices are blank; review dates are not a substitute. Reviews are not bookings. Snapshot listing counts cannot establish historical growth. Scenario gross potential assumes 50% occupancy and 365 days, not actual revenue. Demo coordinates intentionally absent; use real data for maps. Model predicts asking prices, not realized prices. Host-group holdout reduces leakage but does not prove future accuracy.

## Portfolio
After implementing and validating real data, describe actual scope and findings. Do not claim a completed Power BI report before building it in Desktop.
