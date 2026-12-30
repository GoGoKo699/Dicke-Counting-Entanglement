# Which information survives inefficient counting?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with M. B. Plenio and P. L. Knight, [*The quantum jump approach to dissipative dynamics in quantum optics*](https://arxiv.org/pdf/quant-ph/9702007v1), §IV A and C.

A jump lowers the excitation number by one. With ideal monitoring the number of jumps fixes that number exactly. Thin the record before conditioning and the state becomes a mixture on a ladder. Its width must now be compared with separable spin fluctuations.

The first 8 steps establish the objects needed to ask **which information survives inefficient counting?** The remaining 22 develop the argument for **how narrow can a separable count distribution be?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Label symmetric atomic states by emitted excitations.

**M02** · Count basis strings at fixed ground-state occupation.

**M03** · Derive the collective lowering matrix element.

**M04** · Compute the no-jump rate at each rung.

**M05** · Construct the classical birth generator from those rates.

**M06** · Write the waiting time to the kth photon as a sum.

**M07** · Separate the two harmonic terms in each waiting time.

**M08** · Identify the exponential maximum in the leading sum.

## How narrow can a separable count distribution be?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M09** · Bound fluctuations of the remaining harmonic term.

**M10** · Find the shifted Gumbel arrival law.

**M11** · Prove a uniform density bound from the first two jumps.

**M12** · Integrate the waiting density through the next holding time.

**M13** · Normalize the limiting emitted-fraction density.

**M14** · Distinguish counter loss from independent atomic decay.

**M15** · Form the count-conditioned Dicke probabilities.

**M16** · Average one common phase to obtain a binomial mixture.

**M17** · Express trace distance between diagonal states as total variation.

**M18** · Maximize a symmetric positive test on product inputs.

**M19** · Apply convex minimax to identify the nearest-mixture distance.

**M20** · Test exact separability when the record contains a photon.

**M21** · Normalize the count likelihood by a geometric waiting law.

**M22** · Control the prior reweighting on the interior.

**M23** · Calculate the posterior variance in scaled coordinates.

**M24** · Expand the likelihood on a central window using Stirling’s formula.

**M25** · Evaluate the width of a spin-coherent product at the same fraction.

**M26** · Mix nearby coherent fractions to absorb excess variance.

**M27** · Locate the crossing of two centered normal densities.

**M28** · Prove that offset binomials cannot increase limiting central mass.

**M29** · Handle perfect efficiency by bounding a single binomial atom.

**M30** · Compute the limiting yield of a band of individually retained records.

**Application.** Convert the conditional Dicke histogram into a trace-norm approximation at the moving count center. [Check the argument](../science/count-threshold.md).

[Return to the result](../README.md)

## A single rotation test after counting

Read G. Tóth and I. Apellaniz, [*Quantum metrology from a quantum information science perspective*](https://arxiv.org/pdf/1405.4878), v4, §§2.3 and 4.2. Convert the conditional Dicke histogram into a trace-norm approximation at the moving count center. Then follow the [joint argument](../science/count-threshold.md).
