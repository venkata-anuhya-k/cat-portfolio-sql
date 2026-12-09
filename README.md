# Catastrophe portfolio analysis in SQL

SQL queries on a synthetic property portfolio and event loss table, covering the everyday tasks of catastrophe-modelling and exposure work: data-quality checks, average annual loss (AAL), the effect of a building attribute on flood loss, a simple excess-of-loss layer, and a comparison of two model versions.

**All data is synthetic** (generated with `make_data.py`, fixed seed). It does not come from any company, client or real portfolio.

Built with SQLite and DB Browser for SQLite as a self-study project.

## Data

| Table | Content |
|---|---|
| `locations` | ~2,000 buildings in 8 German federal states: occupancy, construction, storeys, basement, year built, total insured value (TIV) |
| `events` | 600 simulated flood, windstorm and hail events with annual rates |
| `event_losses` | Event loss table, model version 1 (loss per event and building) |
| `event_losses_v2` | Same events and buildings, model version 2 (updated vulnerability) |

Table details: [`DATA_README.md`](DATA_README.md)

## Queries

| # | File | Question | Main SQL used |
|---|---|---|---|
| 1 | `01_bavaria_basement.sql` | Buildings in Bavaria with a basement, largest TIV first | `WHERE`, `ORDER BY` |
| 2 | `02_count_value_by_occupancy.sql` | Number of buildings and TIV per occupancy type | `GROUP BY`, `COUNT`, `SUM` |
| 3 | `03_top5_regions_by_tiv.sql` | Five regions with the highest TIV | `GROUP BY`, `ORDER BY`, `LIMIT` |
| 4 | `04_missing_construction.sql` | Buildings with no construction type | `IS NULL` |
| 5 | `05_duplicate_ids.sql` | Duplicate building IDs | `HAVING` |
| 6 | `06_portfolio_aal.sql` | Portfolio AAL | `JOIN`, `SUM(loss × annual_rate)` |
| 7 | `07_aal_by_peril.sql` | AAL by peril | `JOIN`, `GROUP BY` |
| 8 | `08_flood_loss_rate_basement.sql` | Flood loss rate (‰ of TIV) with and without a basement | CTE, `LEFT JOIN`, `COALESCE` |
| 9 | `09_top10_events.sql` | Ten largest events by total loss | `GROUP BY`, `LIMIT` |
| 10 | `10_xl_layer_10xs5.sql` | Expected annual loss to a 10m xs 5m layer | CTE, `MIN`/`MAX` |
| 11 | `11_model_version_comparison.sql` | AAL change between model versions by region | two CTEs, % change |
| 12 | `12_top3_buildings_per_region.sql` | Three buildings with the highest AAL in each region | window function `RANK() OVER (PARTITION BY …)` |
| 13 | `13_implausible_values.sql` | Buildings with impossible values (TIV ≤ 0, storeys, year built) | `WHERE` with `OR`, `NOT BETWEEN` |

## Key results

**Data quality (queries 2, 4, 5, 13)**
- 100 buildings have no construction type and 40 have no occupancy type.
- 8 building IDs appear twice.
- 8 buildings have impossible values: 4 with a TIV of zero or below, 2 with 0 or 150 storeys, and 2 built in 1650 or 2031.

**Average annual loss (queries 6, 7)**
- Portfolio AAL: **€5.26m**.
- Flood €3.19m (about 60 %), windstorm €1.79m, hail €0.28m.

**Basement effect (query 8)**
- Flood loss rate: **1.60 ‰** of TIV with a basement, **0.83 ‰** without, roughly twice as high.
- Loss rates, not AAL, are compared because the two groups differ in number and value of buildings.

**Largest events and reinsurance layer (queries 9, 10)**
- All ten largest events are floods; the largest causes about €11.9m.
- A 10m xs 5m excess-of-loss layer (applied per event) has an expected annual loss of about **€315k**, roughly 6 % of the portfolio AAL. 28 events reach the layer.

**Model version comparison (query 11)**
- Version 2 raises AAL in every region, by about 10–16 %.
- The largest increase is in Rhineland-Palatinate (+16 %), the smallest in Hamburg and Baden-Württemberg (about +10 %).

**Highest-AAL buildings (query 12)**
- The single largest contributor is one building in Rhineland-Palatinate (AAL about €84k), about twice the next building in that region.

## Notes and limitations

- AAL is calculated as the sum of loss × annual rate from the event loss table; no secondary uncertainty and no financial terms other than the layer in query 10.
- The 8 duplicate building IDs found in query 5 were not removed before queries 8, 11 and 12. In a real workflow they would be cleaned first; in this data the effect on the results is small.

## How to run

1. Open `cat_portfolio.db` in [DB Browser for SQLite](https://sqlitebrowser.org/) (or any SQLite client).
2. Open a `.sql` file in the *Execute SQL* tab and run it.

To regenerate the data: `python make_data.py`.
