# GRIT UQ

**Uncertainty, reliability and optimisation.**

Treats any GRIT analysis as a function with uncertain inputs. Independent of the hazard and of the engine.

| Property | Value |
|---|---|
| Package | `grit-uq` |
| Import | `grit.uq` |
| Status | In development |
| Uses | GRIT Core |

## Scope

| Part | Responsibility |
|---|---|
| `variables` | Random variables, dependence, random fields |
| `sampling` | Monte Carlo, Latin hypercube, quasi-random sequences |
| `reliability` | FORM, SORM, importance sampling, subset simulation |
| `sensitivity` | Local derivatives, screening and variance-based indices |
| `surrogate` | Response surfaces, Gaussian processes, polynomial chaos |
| `bayes` | Calibration and model updating from tests and monitoring |
| `optimise` | Deterministic, reliability-based and robust design optimisation |

## Outside the scope

- Loss and recovery
- Partial-factor design

## First milestone

FORM and importance sampling on an engine-based limit state, verified against published examples.
