# GRIT Eurocodes

**First and second generation, side by side.**

Implements selected Eurocode rules for both generations with one interface, so that the effect of the transition can be studied directly. Every function names the standard, edition and clause it implements.

| Property | Value |
|---|---|
| Package | `grit-eurocodes` |
| Import | `grit.eurocodes` |
| Status | In development |
| Uses | GRIT Core |

## Scope

| Part | Responsibility |
|---|---|
| `clause` | Traceability: standard, edition, clause and generation attached to every function |
| `gen1` | First generation, by part: en1990, en1991, en1992, en1993, en1996, en1998 |
| `gen2` | Second generation, with the same structure as gen1 |
| `annexes` | Nationally determined parameters as versioned data, starting with Croatia |
| `compare` | The same structure checked to both generations, with differences reported by clause |
| `report` | Calculation summaries with clause references |

## Outside the scope

- Text, tables or figures copied from the standards
- Nonlinear analysis

## First milestone

Elastic response spectra of EN 1998-1-1 in both generations, then EN 1990 combinations.

## Why two generations

The first and second generations of the Eurocodes exist side by side during the transition. According to the [European Commission's Joint Research Centre](https://eurocodes.jrc.ec.europa.eu/second-generation-eurocodes), national publication is due by 30 September 2027 and conflicting national standards, including the first generation, are to be withdrawn by 30 March 2028.

The first generation remains relevant after that date for understanding and assessing structures designed to it.

:::{note}
This module is a research tool. It does not replace the standards and does not reproduce their text.
:::
