# GRIT Risk

**From response to damage, loss and recovery.**

Turns engineering response into consequences: damage states, fragility, loss, risk and recovery, for one structure first and for groups of structures later.

| Property | Value |
|---|---|
| Package | `grit-risk` |
| Import | `grit.risk` |
| Status | In development |
| Uses | GRIT Core |

## Scope

| Part | Responsibility |
|---|---|
| `damage` | Damage indices and damage states from response |
| `fragility` | Fragility fitting, including fragility that depends on earlier damage |
| `loss` | Repair cost, downtime and other consequences |
| `hazard_integration` | Annual rates by combining fragility with hazard curves |
| `recovery` | Functionality and recovery over time |
| `portfolio` | Groups of buildings and regional studies (later phase) |

## Outside the scope

- Structural analysis
- Hazard modelling

## First milestone

State-dependent fragility curves from the mainshock-aftershock study.
