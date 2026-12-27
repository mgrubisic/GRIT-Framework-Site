# GRIT Core

**The shared language of the framework.**

Defines the objects that every other package exchanges, and nothing else. It contains no mechanics, no hazard science and no code provisions, so it can stay small and stable.

| Property | Value |
|---|---|
| Package | `grit-core` |
| Import | `grit.core` |
| Status | In development |
| Uses | No other GRIT package |

## Scope

| Part | Responsibility |
|---|---|
| `units` | SI base units at every interface, with explicit conversion helpers |
| `actions` | Neutral descriptions of what a hazard does to a structure: forces, ground motion, temperature, support change, degradation |
| `state` | Structural state carried from one event to the next, with its fidelity level |
| `response` | Engineering demand parameters returned by an analysis |
| `events` | A single hazard event and its place in a sequence |
| `spectrum` | Neutral response-spectrum container |
| `protocols` | Interfaces that hazard sources, engines and limit states must satisfy |
| `provenance` | Run manifest: versions, inputs, random seeds |

## Outside the scope

- Finite element calls
- Design code rules
- File formats of external databases

## First milestone

Contracts frozen as version 0.1 after the first complete mainshock-aftershock example.
