# GRIT Data

**Records, experiments and catalogues.**

Gives every other package clean, documented input data and stores results so that they can be found and reproduced.

| Property | Value |
|---|---|
| Package | `grit-data` |
| Import | `grit.data` |
| Status | In development |
| Uses | GRIT Core |

## Scope

| Part | Responsibility |
|---|---|
| `records` | Ground motion, wind and water-level time series in a common format |
| `experiments` | Published tests used for calibration and validation |
| `catalogues` | Materials, steel sections, product data |
| `sites` | Site, soil and exposure information |
| `results` | Storage of large analysis campaigns (Parquet and HDF5) |
| `sources` | Readers for external databases, with licence and citation stored next to the data |

## Outside the scope

- Redistribution of third-party databases
- Interpretation of the data

## First milestone

Common record format with readers for the ground-motion formats already in use.
