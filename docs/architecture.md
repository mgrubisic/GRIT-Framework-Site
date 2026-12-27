# Architecture

The framework is a set of Python packages that share one name, `grit`, and one small vocabulary. Each package can be developed, verified and published separately.

## From hazard to consequences

1. **Hazard.** An intensity and a site are turned into an event with one or more actions.
2. **Structure.** The actions meet a structural model and its current state, which may include earlier damage.
3. **Analysis.** The engine translates both for the solver and controls the solution.
4. **Response.** Drifts, deformations, forces and temperatures are returned in a standard form.
5. **Consequences.** Response becomes damage, fragility, loss and recovery, with uncertainty.

After step 4 the new state returns to step 2 and the next event begins.

## Three kinds of interaction

| Interaction | Meaning | Examples |
|---|---|---|
| Concurrent | Hazards act at the same time | Wind and snow |
| Triggered | One hazard causes another | Earthquake and fire, earthquake and liquefaction, flood and scour |
| Cumulative | Damage builds up over time | Mainshock and aftershocks, corrosion and earthquake |

The categories can overlap. Aftershocks, for example, are triggered by the mainshock and also add to its damage.

## Carrying damage between events

| Method | How it works | Typical use |
|---|---|---|
| Continuous | The next event runs in the same analysis session | Reference solution |
| Checkpoint | The analysis is saved and later restored | Long or branching sequences |
| Condensed | Residual deformation and reduced properties are applied to a new model | Large numbers of scenarios |

The method is stored with the result. If any step of a sequence was approximate, the final state is marked as approximate too.

## Actions

| Action | Describes | Used by |
|---|---|---|
| Force | Static or time-varying loads | Wind, water, snow, impact |
| Ground motion | Base acceleration | Earthquake |
| Thermal | Temperature over time | Fire, climatic temperature |
| Support | Displacement or loss of stiffness at supports | Scour, settlement, liquefaction |
| Degradation | Loss of area, strength or stiffness | Corrosion, fatigue |

## Package dependencies

| Package | Uses |
|---|---|
| [GRIT Core](modules/core.md) | No other GRIT package |
| [GRIT Model](modules/model.md) | GRIT Core |
| [GRIT Data](modules/data.md) | GRIT Core |
| [GRIT Hazards](modules/hazards.md) | GRIT Core, GRIT Data |
| [GRIT Engine](modules/engine.md) | GRIT Core, GRIT Model |
| [GRIT Cascade](modules/cascade.md) | GRIT Core |
| [GRIT UQ](modules/uq.md) | GRIT Core |
| [GRIT Risk](modules/risk.md) | GRIT Core |
| [GRIT Eurocodes](modules/eurocodes.md) | GRIT Core |

All values exchanged between packages are in SI units: N, m, kg, s, K and Pa.
