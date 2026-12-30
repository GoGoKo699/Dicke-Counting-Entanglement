# When a count improves a single rotation test

Start N excited atoms with only collective decay by the lowering operator $`J_-`$. Stop at $`Nt=\ln N+s`$ in single-emitter lifetime units, with s fixed. Retain each emitted photon independently with efficiency $`\eta\in(0,1)`$, with no dark counts. Condition on the total r, where $`r/(N\eta)\to1/2`$. With equal priors test the conditional state against its rotation by $`1/\sqrt N`$ about a **known** transverse axis, using one joint readout. Take that axis as y and use spin generators equal to half the summed Pauli matrices.

**The limiting optimum success is $`(1+D(\eta))/2`$**, where

```math
D(\eta)=\frac{2}{\pi}\int_0^{\pi/2}
\mathrm{erf}\left(\frac{\cos\phi}{4}\sqrt{\frac{\eta}{1-\eta}}\right)\,d\phi.
```

A strict asymptotic advantage over every fully separable probe occurs exactly above the unique solution of $`D(\eta_*)=\sqrt{1-e^{-1/4}}`$, approximately **0.89546731**. The threshold for robust entanglement at half emission is only $`2/3`$. The two thresholds answer different operational questions.

| Efficiency | Trace distance | Optimal success |
| --- | ---: | ---: |
| 0.75 | 0.29865505 | 0.64932752 |
| 0.95 | 0.62331614 | 0.81165807 |
| Best separable probe | 0.47031821 | 0.73515910 |

Indeed, for a pure product the squared overlap after rotation is at least $`\cos^{2N}(1/(2\sqrt N))`$, with equality for spins perpendicular to y. Convexity of trace distance extends the bound to all fully separable mixtures. The displayed integral is continuous and strictly increasing from zero to one, giving the stated comparison including equality.

## From a count to two observables

Let $`K=N/2-J_z`$ count atoms in the ground state and put $`c=r/\eta`$. On the symmetric spin space define

```math
A=(K-cI)/\sqrt N,\qquad U=e^{-iJ_y/\sqrt N},\qquad B=UAU^\dagger.
```

The [conditional histogram theorem](https://github.com/GoGoKo699/Dicke-Counting-Entanglement/blob/6231b75743114993041b944e9e335756dc668e10/science/result.md) applies at the moving center c, even if $`|c-N/2|`$ greatly exceeds $`\sqrt N`$. It gives a Dicke-diagonal state whose lattice histogram converges in $`L^1`$ to the centered normal density f of variance $`v=(1-\eta)/(2\eta)`$. Equivalently the unrotated and rotated states differ in trace norm by $`o(1)`$ from $`f(A)/\sqrt N`$ and $`f(B)/\sqrt N`$ respectively, by Riemann approximation and unitary invariance.

The [finite-angle argument](https://github.com/GoGoKo699/Dicke-Rotation-Detection/blob/8a5fac72a4ca10b85de7a4c8c354d5c4c13b7f16/science/finite-angles.md) identifies the transverse spin matrix that generates a cosine shift. Its change-of-count law alone would only analyze a count readout. For the optimal joint test one must control the trace norm **before** dropping the azimuth.

## Resolving count and azimuth together

Divide the Dicke ladder into consecutive windows of $`h=\lfloor N^{1/4}\rfloor`$ levels with a possible short remainder. On each complete window starting at a, take all orthonormal vectors

```math
w_{a,l}=h^{-1/2}\sum_{j=0}^{h-1} e^{ij\phi_l}|D_{a+j}\rangle,
\qquad \phi_l=2\pi l/h,\quad 0\le l\lt h .
```

Fix R and retain windows with $`|x_a|\le R`$ for $`x_a=(a-c)/\sqrt N`$. Let P project onto them. On every such vector w, uniformly,

```math
\|(A-x_a)w\|\le h/\sqrt N,\qquad
\|(B-x_a+\tfrac12\cos\phi_l)w\|=o(1).
```

In fact $`B-A=-J_x/N+O(N^{-1/2})`$ in operator norm by the rotation identity. The adjacent entry of $`J_x/N`$ is $`\sqrt{(k+1)(N-k)}/(2N)=1/4+o(1)`$ throughout these windows and one step beyond. Shifting a plane wave gives its Fourier multiplier except at the two ends, whose norm cost is $`O(h^{-1/2})`$. Summing the two shifts proves the second estimate.

For a self-adjoint T and a scalar t the spectral theorem bounds $`\|(f(T)-f(t))w\|`$ by the Lipschitz constant of f times $`\|(T-t)w\|`$. Thus within P replace each compressed density by a matrix diagonal in these vectors, with entries

```math
N^{-1/2}f(x_a),\qquad
N^{-1/2}f(x_a-\tfrac12\cos\phi_l).
```

At fixed R the trace-norm error tends to zero. Indeed the error in each column for the Gaussian matrices has norm $`o(N^{-1/2})`$ and the number of columns is $`O_R(\sqrt N)`$. Sum the trace norms of the rank-one column matrices and include the original histogram approximation.

Both retained traces tend to the corresponding integrals over $`|x|\le R`$ and uniform azimuth by Riemann sums. Each tends to one as R increases. For any state $`\sigma`$ and omitted mass $`u=\mathrm{Tr}((I-P)\sigma)`$, the trace norm of $`\sigma-P\sigma P`$ is at most $`2\sqrt u+u`$ by factoring the off-diagonal blocks through $`\sqrt\sigma`$ and applying Hilbert–Schmidt Cauchy–Schwarz. Taking N large first and then R large therefore recovers the full optimum. The same Fourier-window measurement with classical likelihood comparison attains the limit, since contributions from any omitted windows are nonnegative in total variation.

## Average the distances

Half the limiting trace norm is the uniform azimuth average of the total variation between f and f shifted by $`\cos\phi/2`$. Equal-variance normals separated by a have distance $`\mathrm{erf}(|a|/\sqrt{8v})`$ by splitting at their midpoint. This gives the formula above. Mixing shifts into one broadened count law first would discard a useful measurement coordinate.

This is a conditional advantage. A prescribed interior count has probability of order $`1/N`$. No yield-adjusted gain, time-resolved detector model or unknown-axis test is implied. For background see G. Tóth and I. Apellaniz, [*Quantum metrology from a quantum information science perspective*](https://arxiv.org/pdf/1405.4878), v4, §§2.3 and 4.2. The Dicke spin conventions carry over, while this decision criterion compares two finite states.

[Overview](../README.md)

[Companion analysis in Dicke-Rotation-Detection](https://github.com/GoGoKo699/Dicke-Rotation-Detection/blob/main/science/count-threshold.md). Estimate the transverse shift on a finite window of Fourier vectors. Compare averaging distances with mixing count distributions.

[Reproduce the finite checks](../verification/check_count_threshold.py). The calculation tests examples and constants. The asymptotic conclusions use the proof above.
