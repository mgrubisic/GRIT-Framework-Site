# GRIT Framework

:::{admonition} The GRIT Framework is developed and maintained by
:class: note grit-owner

```{image} _static/grit/grit-logo-light.png
:class: light-only grit-logo
:alt: GRIT Engineering
:target: https://grit.hr
:width: 320px
```

```{image} _static/grit/grit-logo-dark.png
:class: dark-only grit-logo
:alt: GRIT Engineering
:target: https://grit.hr
:width: 320px
```

**GRIT Engineering**, Osijek, Croatia

Prof. **Marin Grubišić**, MEng, PhD

E: [marin.grubisic@grit.hr](mailto:marin.grubisic@grit.hr)\
W: [maringrubisic.com](https://maringrubisic.com)\
L: [linkedin.com/in/mgrubisic](https://www.linkedin.com/in/mgrubisic/)

Latest updates: **December 27, 2026.**
:::

**A Python framework for the analysis of structures under multiple natural hazards, one after another or together.**

Structures rarely face one hazard in isolation. An earthquake is followed by aftershocks or fire. A flood removes the soil around a foundation that later has to resist wind. Corrosion reduces the capacity on which an earlier assessment relied. The GRIT Framework is being developed to analyse such cases as a sequence, in which **the damage from one event is the starting point of the next**.

It is built in Python, with [OpenSeesPy](https://opensees.grit.hr) as its primary analysis engine.

```{raw} html
<div class="grit-flow"><svg class="wide" viewBox="0 0 800 150" role="img" aria-label="Framework chain. A hazard acts on a structure, which is analysed to give a response and then consequences. The state after each event returns to the structure."><defs><marker id="a1" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="currentColor"/></marker></defs><rect class="box" x="2" y="6" width="136" height="62" rx="6"/><text x="70.0" y="33">Hazard</text><text class="sub" x="70.0" y="52">Hazards, Data</text><path class="line" d="M139 37H165" marker-end="url(#a1)"/><rect class="key" x="167" y="6" width="136" height="62" rx="6"/><text x="235.0" y="33">Structure</text><text class="sub" x="235.0" y="52">Model + state</text><path class="line" d="M304 37H330" marker-end="url(#a1)"/><rect class="box" x="332" y="6" width="136" height="62" rx="6"/><text x="400.0" y="33">Analysis</text><text class="sub" x="400.0" y="52">Engine</text><path class="line" d="M469 37H495" marker-end="url(#a1)"/><rect class="box" x="497" y="6" width="136" height="62" rx="6"/><text x="565.0" y="33">Response</text><text class="sub" x="565.0" y="52">Core</text><path class="line" d="M634 37H660" marker-end="url(#a1)"/><rect class="box" x="662" y="6" width="136" height="62" rx="6"/><text x="730.0" y="33">Consequences</text><text class="sub" x="730.0" y="52">Risk, UQ</text><path class="back" d="M565 70V112H235V72" marker-end="url(#a1)"/><text class="backtext" x="400" y="134">Cascade: the state after each event becomes the start of the next</text></svg><svg class="tall" viewBox="0 0 320 450" role="img" aria-label="Framework chain from hazard to consequences, with the state after each event returned to the structure."><defs><marker id="a2" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="currentColor"/></marker></defs><rect class="box" x="4" y="4" width="190" height="62" rx="6"/><text x="99.0" y="31">Hazard</text><text class="sub" x="99.0" y="50">Hazards, Data</text><path class="line" d="M99 67V93" marker-end="url(#a2)"/><rect class="key" x="4" y="96" width="190" height="62" rx="6"/><text x="99.0" y="123">Structure</text><text class="sub" x="99.0" y="142">Model + state</text><path class="line" d="M99 159V185" marker-end="url(#a2)"/><rect class="box" x="4" y="188" width="190" height="62" rx="6"/><text x="99.0" y="215">Analysis</text><text class="sub" x="99.0" y="234">Engine</text><path class="line" d="M99 251V277" marker-end="url(#a2)"/><rect class="box" x="4" y="280" width="190" height="62" rx="6"/><text x="99.0" y="307">Response</text><text class="sub" x="99.0" y="326">Core</text><path class="line" d="M99 343V369" marker-end="url(#a2)"/><rect class="box" x="4" y="372" width="190" height="62" rx="6"/><text x="99.0" y="399">Consequences</text><text class="sub" x="99.0" y="418">Risk, UQ</text><path class="back" d="M195 311H226V127H197" marker-end="url(#a2)"/><text class="backtext" x="274" y="212">Cascade:</text><text class="backtext" x="274" y="230">state is</text><text class="backtext" x="274" y="248">carried on</text></svg></div>
```

:::{admonition} Status
:class: note

The framework is in early development for academic research. The code is not public yet. Parts will be released together with the scientific papers that describe and verify them, and listed under [Publications](publications.md).
:::

## Modules

::::{grid} 1 2 3 3
:gutter: 3

:::{grid-item-card} GRIT Core
:link: modules/core
:link-type: doc

The shared language of the framework.
:::

:::{grid-item-card} GRIT Model
:link: modules/model
:link-type: doc

Engine-independent structural models.
:::

:::{grid-item-card} GRIT Data
:link: modules/data
:link-type: doc

Records, experiments and catalogues.
:::

:::{grid-item-card} GRIT Hazards
:link: modules/hazards
:link-type: doc

Turns natural hazards into structural actions.
:::

:::{grid-item-card} GRIT Engine
:link: modules/engine
:link-type: doc

Runs the analysis and returns response and state.
:::

:::{grid-item-card} GRIT Cascade
:link: modules/cascade
:link-type: doc

Sequences, interactions and accumulated damage.
:::

:::{grid-item-card} GRIT UQ
:link: modules/uq
:link-type: doc

Uncertainty, reliability and optimisation.
:::

:::{grid-item-card} GRIT Risk
:link: modules/risk
:link-type: doc

From response to damage, loss and recovery.
:::

:::{grid-item-card} GRIT Eurocodes
:link: modules/eurocodes
:link-type: doc

First and second generation, side by side.
:::

::::

## Design principles

These rules guide the development. Current progress is shown in the [roadmap](roadmap.md).

**One structure, every hazard.** A structure is described once and used for all hazards.

**State is never lost silently.** An analysis receives the current state of the structure and returns a new one, with a record of how accurately it was transferred.

**Hazards and solvers are independent.** A hazard module describes forces, motion, temperature or changes of support. It does not contain solver commands.

**Results can be traced.** A result is kept together with its inputs, software versions and random seeds. A Eurocode function names the clause it implements.

```{toctree}
:hidden:
:caption: Contents

Home <self>
architecture
modules/index
roadmap
publications
related
```
