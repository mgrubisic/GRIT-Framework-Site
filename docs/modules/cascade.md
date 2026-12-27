# GRIT Cascade

**Sequences, interactions and accumulated damage.**

The scientific centre of the framework. It combines hazards into scenarios and carries the damaged state of the structure from one event to the next.

| Property | Value |
|---|---|
| Package | `grit-cascade` |
| Import | `grit.cascade` |
| Status | In development |
| Uses | GRIT Core |

## Scope

| Part | Responsibility |
|---|---|
| `scenario` | Ordered and branching descriptions of multi-hazard scenarios |
| `runner` | Runs a scenario through any engine and records the state after each event |
| `concurrent` | Hazards acting together, such as wind and snow |
| `triggered` | One hazard causing another: earthquake and fire, earthquake and liquefaction, flood and scour |
| `cumulative` | Damage accumulation: mainshock and aftershocks, corrosion and earthquake |
| `trees` | Event trees and occurrence probabilities |
| `sequences` | Generation and selection of realistic event sequences |

## Outside the scope

- Physics of a single hazard
- Solver commands

## First milestone

Mainshock-aftershock scenario for one RC frame, compared with the undamaged case.
