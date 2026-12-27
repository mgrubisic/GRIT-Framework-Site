# GRIT Model

**Engine-independent structural models.**

Describes a structure once, in engineering terms, so that the same model can be analysed for every hazard and by more than one engine.

| Property | Value |
|---|---|
| Package | `grit-model` |
| Import | `grit.model` |
| Status | In development |
| Uses | GRIT Core |

## Scope

| Part | Responsibility |
|---|---|
| `geometry` | Nodes, members, storeys, regions, groups |
| `materials` | Concrete, reinforcement, structural steel, masonry, timber, soil; mean, characteristic and design values |
| `sections` | Fibre, layered and elastic sections |
| `components` | Beams, columns, walls, infills, joints, bearings, dampers, connections and bar slip |
| `foundations` | Fixed bases, springs, soil-structure interaction interfaces |
| `mass` | Mass, gravity loads and damping assumptions |
| `archetypes` | Parametric generators: RC frames, infilled frames, shear walls, masonry walls, steel trusses, bridges |
| `io` | Import and export (JSON first, other formats later) |

## Outside the scope

- Solver commands
- Load histories
- Code verification

## First milestone

Parametric RC frame archetype, followed by the masonry wall generator.
