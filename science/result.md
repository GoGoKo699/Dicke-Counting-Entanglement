# The atomic state selected by an inefficient counter

The question is whether a count can select an atomic state that is **robustly entangled**. Entanglement here means separation from the convex set of all fully separable N-qubit states. A tiny nonzero distance can be a poor experimental target, so the large-N criterion asks for a strictly positive limiting distance.

## Model and threshold

Start N identical two-level emitters fully excited. In units of the single-emitter decay rate there is one Lindblad jump $`J_-=\sum_i |g\rangle_i\langle e|`$, with no drive, extra decay or dephasing. Let $`|D_k\rangle`$ be the normalized symmetric state with k atoms in g. The jump matrix element to the next state is $`\sqrt{(k+1)(N-k)}`$. The no-jump evolution is diagonal in this basis. Consequently, if K photons have been emitted, the atomic state is $`|D_K\rangle`$, independent of their arrival times. A counter retains each photon independently with efficiency $`0\lt\eta\le1`$ and adds no spurious counts. We use only its total r by a prescribed time t.

Take $`Nt=\ln N+s`$ with fixed real s. Consider any integer records $`r=r_N`$ for which $`x_N=r/(N\eta)\to x\in(0,1)`$. Put

```math
v=\frac{x(1-\eta)}{\eta},\qquad b=x(1-x),\qquad
\Delta_N=\inf_{\sigma\in\mathrm{Sep}}\tfrac12\|\rho_r-\sigma\|_1.
```

Here $`\rho_r`$ is the conditional atomic state. With $`\mathcal N_v`$ a centered normal of variance v, interpreting zero variance as a point mass, the result is

```math
\lim_{N\to\infty}\Delta_N=
\begin{cases}
0 & v\ge b,\\
\mathrm{TV}(\mathcal N_v,\mathcal N_b) & v\lt b .
\end{cases}
```

Thus the distance remains positive **exactly for efficiency above $`1/(2-x)`$**. The threshold is two thirds at half emission. At perfect detection the limit is one. The total variation convention is the largest absolute probability difference over events.

## A finite reduction that allows arbitrary product states

For each count the density matrix is diagonal in the Dicke basis with weights

```math
q_k=\Pr(K=k\mid r)\ \propto\
\Pr(K=k)\binom kr\eta^r(1-\eta)^{k-r},\qquad k\ge r .
```

Let $`\mathcal B_N`$ be the convex hull of binomial mass vectors $`B_p=\mathrm{Bin}(N,p)`$ with $`0\le p\le1`$. In fact

```math
\Delta_N=\min_{u\in\mathcal B_N}\mathrm{TV}(q,u).
```

For the upper bound, take identical single-atom superpositions with ground probability p, and average their **common** relative phase uniformly. This gives exactly the diagonal binomial weights. Mix over p.

For the converse, test with any $`E=\sum_k f_k |D_k\rangle\langle D_k|`$ with $`0\le f_k\le1`$. Its largest expectation over pure products is achieved by an identical product. To see this, maximize $`|\langle y|\sqrt E|\psi_1\cdots\psi_N\rangle|`$ first over unit y and then over the product. Reversing the maxima gives the product norm of the symmetric vector $`\sqrt E|y\rangle`$ at each y. The [symmetric tensor norm theorem](https://arxiv.org/abs/0905.4822) allows identical factors, including complex amplitudes. Squaring recovers the assertion. Convexity extends the bound to every separable state. Thus trace distance is at least the maximum over f of the minimum over $`u\in\mathcal B_N`$ of $`f\cdot(q-u)`$. Compact convex sets and a bilinear objective permit interchange of these extrema by finite-dimensional minimax. The maximum over f is total variation.

This distinction matters at finite N. With a positive count, $`q_0=0`$. A binomial mixture with no weight at zero must concentrate on $`p=1`$. Whenever the posterior also gives positive mass to some $`k\lt N`$, the state is entangled, even in the regime where the distance tends to zero.

## The bulk prior on emitted photons

For the conditioning step we need individual count probabilities on the scale $`1/N`$. A weak limiting law alone would leave possible lattice oscillations. Work in scaled time $`\tau=Nt`$. With independent unit exponentials $`E_j`$ the kth arrival time is

```math
S_k=\frac{N}{N+1}\sum_{j=1}^k
\left(\frac1j+\frac1{N+1-j}\right)E_j .
```

For $`k/N\to y\in(0,1)`$, the first sum before the prefactor has the distribution of the maximum of k exponential samples, by the independent exponential spacings of order statistics. Subtracting $`\ln k`$ gives a standard Gumbel limit with cumulative law $`\exp(-e^{-z})`$. The second sum has mean tending to $`-\ln(1-y)`$ by a Riemann sum and variance $`O(1/N)`$. Its correlation with the first sum is immaterial because it converges in probability to a constant. Thus $`S_k-\ln N`$ tends to a Gumbel shifted by $`\ln(y/(1-y))`$.

The densities converge locally uniformly. Indeed, the first two waiting times have rates one and $`2(N-1)/N`$. Their convolution has uniformly bounded density and Lipschitz constant for large N, as seen by subtracting the two exponential densities with the usual partial-fraction coefficients. Convolving with the rest preserves both bounds. On each compact interval every subsequence has a uniformly convergent further subsequence, whose density is fixed by weak convergence.

After the kth arrival the rate is $`\lambda_k=(k+1)(N-k)/N`$. Writing $`h_k`$ for the density of $`S_k-\ln N`$, the exact probability of k emissions is

```math
\int_0^\infty h_k(s-z)e^{-\lambda_k z}\,dz
=\frac{h_k(s)}{\lambda_k}+O(\lambda_k^{-2}).
```

The error follows from the uniform Lipschitz bound. Hence on every compact subinterval of the bulk,

```math
N\Pr(K=k)=g_s(k/N)+o(1),\qquad
g_s(y)=\frac{e^{-s}}{(1-y)^2}
\exp\left(-e^{-s}\frac{y}{1-y}\right).
```

The sequential argument applies along every converging sequence of fractions there, which gives uniformity. The density integrates to one by the substitution $`u=e^{-s}y/(1-y)`$.

## Conditioning and the two Gaussian widths

For fixed $`0\lt\eta\lt1`$, extend the likelihood to all integers $`k\ge r`$ and multiply it by $`\eta`$. The result is a probability law, that of r plus the number of failures before the $`(r+1)`$st success. It has mean $`r/\eta+(1-\eta)/\eta`$ and variance $`(r+1)(1-\eta)/\eta^2`$. It is a sum of shifted independent geometric variables, so tails a fixed fraction of N from the mean are exponentially small by the moment generating function. Reweighting by the prior and truncating at N changes this law by vanishing total variation. In detail, the weight $`N\Pr(K=k)`$ converges in mean under the likelihood law to $`g_s(x)\gt0`$, by the bulk estimate, continuity and the bound N on the exponentially small complement.

Represent a lattice law by a histogram of width $`1/\sqrt N`$ in the coordinate $`(k-Nx_N)/\sqrt N`$, with area equal to each mass. The likelihood histogram tends in $`L^1`$ to the normal density of variance v. For clarity, Stirling's formula on any bounded standardized window gives mass

```math
\frac{1+o(1)}{\sqrt{2\pi Nv}}\exp\left[-\frac{(k-Nx_N)^2}{2Nv}\right].
```

Indeed the exponential is obtained by expanding $`-kD(r/k\Vert\eta)`$ about $`r/k=\eta`$, with the Bernoulli relative entropy having second derivative $`1/[\eta(1-\eta)]`$ there. The prefactor includes the normalizing factor $`\eta`$. The variance bound controls the remaining tails. The posterior has the same histogram limit. The identical expansion for $`B_{x_N}`$ gives variance b. For $`p=x_N+z/\sqrt N`$ with fixed z the limiting binomial is shifted by z and has the same variance b.

If $`v\ge b`$, randomize z with normal variance $`v-b`$ and clip p into the unit interval. For each fixed z clipping is eventually inactive. Dominated convergence of the histogram errors, bounded by two, gives the convolution with the centered variance-b normal and therefore the variance-v target. This proves vanishing distance, equality included.

For $`0\lt v\lt b`$ the single binomial at $`x_N`$ gives the stated upper bound. The two limiting densities cross at the endpoints of the centered interval of radius

```math
c=\sqrt{\frac{vb\ln(b/v)}{b-v}} .
```

The posterior puts more weight inside that interval. No binomial can asymptotically improve on the centered binomial's probability there. For bounded shifts take a convergent subsequence and use the translated normal limit, maximized at zero by symmetry and unimodality. For shifts diverging in magnitude, the binomial variance bound $`N/4`$ makes the probability vanish. Mixtures obey the same bound. The interval therefore witnesses the full total variation. At $`\eta=1`$ the posterior is a point mass at r and the largest binomial mass there is $`O(N^{-1/2})`$ by Stirling. This completes the proof.

## Yield and scope

The inferred fraction $`x_N`$ converges in law to density $`g_s`$, since thinning adds vanishing fractional noise. If $`\eta\gt1/2`$, any closed interval of positive width strictly inside $`(0,2-1/\eta)`$ has positive limiting yield and a uniform positive distance for its individually retained records. Uniformity follows by subsequences from the theorem. A single exact interior record instead has probability asymptotic to $`g_s(x)/(N\eta)`$. Discarding the precise count after accepting an interval mixes states and need not preserve their distances.

[Malz, Trivedi and Cirac](https://arxiv.org/abs/2202.05197) analyze the unconditioned large-N evolution. [Bassler and collaborators](https://arxiv.org/abs/2504.13646) establish separability without the count. [Gulati, Nechita and Pellegrini](https://arxiv.org/abs/2602.15800) give a convex framework for Dicke mixtures. The waiting-time ladder also appears in [Collective Photon Fidelity](https://github.com/GoGoKo699/Collective-Photon-Fidelity/blob/9d2856f420c258f19fbf933a1c79d5e766c4fbac/science/native_emission.md), which scores the emitted field. Here conditioning and comparison against all product states concern the atoms left behind. The result concerns full separability, without an entanglement-depth guarantee. Time-resolved records, feedback and extra decoherence change the conditional experiment.

The [finite calculation](../verification/check.py) evolves the birth generator directly and compares the posterior with a symmetric central-window test.
