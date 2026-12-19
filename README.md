Recorded shipping through the Strait of Hormuz has almost stopped. About 90 ships a day passed through it in 2023-25; from 1 March 2026 recorded transits fell within days to 2 or 3 a day, and the monthly average has stayed below 13 a day since. This dataset counts the ships and estimates the cargo passing each day through 28 maritime chokepoints, from the Suez and Panama canals to the straits of Malacca, Taiwan and Dover, since January 2019, from IMF PortWatch's satellite ship-tracking.

## What stands out

- **Recorded Hormuz transits went from about 90 a day to 3.** Daily transits were 94 on 20 February 2026, 20 on 1 March and 0 on 4 March. Monthly averages since then range from 3 to 13 a day, against yearly averages of 85 to 92 a day in 2023, 2024 and 2025.
- **The Red Sea route has been half-empty since 2024.** After attacks on shipping began in late 2023, traffic through Bab el-Mandeb fell from about 75 ships a day to about 33 (March 2024 to December 2025), and through Suez from 74 to 39. Ships went round Africa instead: the Cape of Good Hope went from 49 a day to 89.
- **The busiest chokepoints are in Asia.** The Taiwan, Korea and Malacca straits each saw 70,000 to 90,000 transits a year in 2019-24, and the Bohai Strait 64,000, far more than Suez (20,000) or Panama (11,000).

## Data

- `data/monthly.csv`: average ships per day (all ships, tankers, other cargo ships) and estimated tonnes of cargo per day, one row per chokepoint and month (2,688 rows).
- `data/daily.csv`: transits and estimated cargo by ship type (container, dry bulk, general cargo, ro-ro, tanker), one row per chokepoint and day, 1 January 2019 to 13 December 2026 (81,312 rows).
- `data/chokepoints.csv`: the 28 chokepoints, with location, PortWatch's average yearly transits for 2019-24 and the three biggest traded industries.

PortWatch counts a transit when a ship's AIS transponder signal crosses the chokepoint boundary, counting the same ship again only after 48 hours. Cargo is an estimate from each ship's size, draught and capacity, not a customs figure. Ships that switch off their transponders, as some do in conflict zones such as the Gulf and the Red Sea, are missed, so counts there can understate real traffic. Our changes to PortWatch's data: columns renamed, chokepoint id as a number, and the monthly averages added. Only commercial ships of the five types are counted.

## Source and licence

[IMF PortWatch](https://portwatch.imf.org/) (International Monetary Fund with the University of Oxford): [Daily Chokepoints Data](https://portwatch.imf.org/datasets/3da2b9ca97684916b75c4013f95d18ab) and [Chokepoints](https://portwatch.imf.org/datasets/fa9a5800b0ee4855af8b2944ab1e07af). Method: Arslanalp, Koepke and Verschuur (2021), [Tracking Trade from Space](https://www.imf.org/en/Publications/WP/Issues/2021/08/20/Tracking-Trade-from-Space-An-Application-to-Pacific-Island-Countries-464345), IMF Working Paper 2021/225.

The [IMF terms](https://www.imf.org/en/About/copyright-and-terms) govern this data and take precedence over our label. Their special terms for statistical data let anyone download, copy, publish and distribute it with attribution to the IMF as the source; for any commercial reuse you must email copyright@imf.org to request permission. The general terms also bar implying IMF endorsement and bulk downloading by automated means without permission (use this copy rather than scraping PortWatch). We label the package CC-BY-4.0 for the attribution requirement. Please credit IMF PortWatch.

## Upkeep

Frozen snapshot of all rows, retrieved on 19 December 2026 (data to 13 December 2026). PortWatch updates the data weekly. The raw layers are kept in `archive/` with their checksums in `datapackage.json`; `python3 scripts/build.py` rebuilds the three CSVs from them.
