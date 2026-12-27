# GRIT Engine

**Runs the analysis and returns response and state.**

Translates a GRIT model, state and set of actions into solver commands, controls the solution and returns a standard response. OpenSeesPy is the primary engine; only this package may import it.

| Property | Value |
|---|---|
| Package | `grit-engine` |
| Import | `grit.engine` |
| Status | In development |
| Uses | GRIT Core, GRIT Model |

## Scope

| Part | Responsibility |
|---|---|
| `opensees` | OpenSeesPy adapter: materials, sections, elements, patterns, recorders |
| `analysis` | Gravity, modal, pushover, cyclic, response history, IDA, thermal-mechanical |
| `convergence` | Adaptive step size, algorithm and tolerance strategies, with a full log of what was used |
| `recorders` | Standard output of displacements, forces, fibre and continuum results |
| `restart` | State transfer between events: continuous, checkpoint or condensed |
| `parallel` | One analysis per process; workstation pools and HPC job arrays |
| `reference` | Small linear engine used only to verify the interfaces |

## Outside the scope

- Hazard definition
- Fragility and loss
- Design code rules

## First milestone

Nonlinear response history of an RC frame with damage carried into a second event.
