# When a photon count leaves the atoms entangled

**Halfway through a Dicke burst, the critical detector efficiency is two thirds.** Above it, the count selects an atomic state a nonvanishing trace distance from every fully separable state. At or below it, that distance tends to zero as the ensemble grows.

The dividing line moves through the burst. Start N fully excited atoms and retain only the total photon count at a fixed time in the burst window. If r detections at efficiency $`\eta`$ indicate an interior emitted fraction $`x\approx r/(N\eta)`$, the threshold is $`1/(2-x)`$.

| Inferred fraction emitted | Critical efficiency |
| ---: | ---: |
| 1/4 | 4/7 |
| 1/2 | 2/3 |
| 3/4 | 4/5 |

The count narrows the possible number of atoms left excited. A symmetric product state has a characteristic binomial spread. When the posterior is narrower, a central-window measurement detects the difference even against nonsymmetric separable alternatives. A broader posterior can be approximated by mixing nearby product states.

The analysis assumes a single ideal collective decay channel and independent thinning of the emitted photons. It gives an asymptotic distance from full separability. A finite ensemble can be entangled on either side of the threshold.

## Explore the result

Read the [model and proof](science/result.md) or follow the [30 learning milestones](learning/README.md). Run `python3 verification/check.py` with NumPy and SciPy for the [finite checks](verification/check.py).

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## A single rotation test after counting

At half emission the limiting single-test advantage over all separable probes starts above efficiency 0.89546731. A joint readout resolves an azimuth that the count alone discards.

[Derivation](science/count-threshold.md) · [Dicke-Rotation-Detection](https://github.com/GoGoKo699/Dicke-Rotation-Detection)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
