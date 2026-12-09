# Synthetic catastrophe portfolio – practice dataset

**All data is synthetic.** It was generated with `make_data.py` (fixed random seed) and does not come from any company, client or real portfolio. It is built to practise SQL for catastrophe-modelling work: exposure checks, AAL, building attributes, a reinsurance layer and comparing two model versions.

## Files

| File | Content |
|---|---|
| `cat_portfolio.db` | SQLite database with all four tables (open in DB Browser for SQLite) |
| `locations.csv` | Exposure: ~2,000 buildings in 8 German federal states |
| `events.csv` | Event catalogue: 600 simulated flood, windstorm and hail events |
| `event_losses.csv` | Event loss table, model version 1 (~29,000 rows) |
| `event_losses_v2.csv` | Same events and buildings, model version 2 (updated vulnerability) |
| `make_data.py` | Python script that generates the data (reproducible) |

## Tables

### locations

| Column | Type | Meaning |
|---|---|---|
| loc_id | text | Building ID |
| region | text | German federal state |
| occupancy | text | Residential, Commercial, Industrial |
| construction | text | Masonry, Reinforced concrete, Timber, Steel |
| storeys | integer | Number of storeys |
| basement | text | Yes / No |
| year_built | integer | Construction year |
| tiv | real | Total insured value (EUR) |

### events

| Column | Type | Meaning |
|---|---|---|
| event_id | text | Event ID |
| peril | text | Flood, Windstorm, Hail |
| annual_rate | real | Expected occurrences per year |

### event_losses / event_losses_v2

| Column | Type | Meaning |
|---|---|---|
| event_id | text | Event ID |
| loc_id | text | Building ID |
| loss | real | Modelled ground-up loss (EUR) |

## Notes

- The exposure table contains deliberate data-quality problems, as real client files do. Finding them is part of the exercises.
- Version 2 changes the vulnerability for some building types. The comparison exercise asks you to find where and why the AAL changed.
- Queries and results: see [`README.md`](README.md).
