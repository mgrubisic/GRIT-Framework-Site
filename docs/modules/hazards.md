# GRIT Hazards

**Turns natural hazards into structural actions.**

One package with one subpackage per hazard. Each converts an intensity and site description into neutral actions. Hazard subpackages never call a solver and never depend on each other.

| Property | Value |
|---|---|
| Package | `grit-hazards` |
| Import | `grit.hazards` |
| Status | In development |
| Uses | GRIT Core, GRIT Data |

## Scope

| Part | Responsibility |
|---|---|
| `earthquake` | Record selection and scaling, spectral matching, simulated motions, fault displacement |
| `wind` | Synoptic wind, bora, downburst and tornado; equivalent static loads, then time histories |
| `water` | River and flash flood, wave, tsunami, debris; hydrostatic and hydrodynamic loads |
| `ground` | Liquefaction, landslide, settlement and scour, as changes of support conditions |
| `snow` | Snow, drift and ice |
| `thermal` | Climatic temperature actions |
| `fire` | Fire curves, heat transfer and temperature fields, including fire after earthquake |
| `ageing` | Corrosion, fatigue and other degradation, as changes of the structure |
| `impact` | Debris impact, blast and sudden member loss (accidental actions, later phase) |

## Outside the scope

- Combining several hazards (GRIT Cascade)
- Code-prescribed loads (GRIT Eurocodes)
- Raw databases (GRIT Data)

## First milestone

Earthquake subpackage, followed by wind.
