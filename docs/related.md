# Related work

## NHERI SimCenter

The [NHERI SimCenter](https://simcenter.designsafe-ci.org) develops open-source applications for natural hazards engineering, and is the main reference for the organisation of this framework.

| SimCenter | Topic | Closest GRIT module |
|---|---|---|
| EE-UQ, WE-UQ, HydroUQ | Response to earthquake, wind and water | [GRIT Hazards](modules/hazards.md) |
| quoFEM | Uncertainty quantification and optimisation | [GRIT UQ](modules/uq.md) |
| PBE, Pelicun | Performance, damage and loss | [GRIT Risk](modules/risk.md) |
| R2D | Regional studies | [GRIT Risk](modules/risk.md), later phase |

GRIT is an independent project and is not affiliated with SimCenter. Its own focus is the transfer of damage through sequences of events, and the two generations of the Eurocodes.

## OpenSees and OpenSeesPy

[OpenSees](https://opensees.berkeley.edu) is developed at the University of California, Berkeley, and OpenSeesPy is its Python interface. GRIT uses them as an analysis engine and does not include them. They have their own licence terms.

Documentation of the OpenSeesPy build maintained by GRIT Engineering is available at [opensees.grit.hr](https://opensees.grit.hr).
