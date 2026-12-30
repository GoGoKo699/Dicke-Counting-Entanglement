"""Exact finite generator evolution and a central-window witness."""
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.stats import binom

for n in (120,480,960):
    k=np.arange(n+1)
    rates=(k+1)*(n-k)/n
    G=diags([-rates,rates[:-1]],[0,-1],format="csr")
    initial=np.zeros(n+1)
    initial[0]=1
    prior=expm_multiply(np.log(n)*G,initial)
    assert abs(prior.sum()-1)<1e-9
    window=np.abs(k-n/2)<=np.sqrt(n)/3
    # A symmetric central window has its largest binomial mass at p=1/2.
    # Differentiate its binomial sum: the derivative is n times the lower
    # adjacent boundary mass minus the upper one, for n-1 trials.
    baseline=binom.pmf(k,n,.5)[window].sum()
    for eta in (.5,2/3,.8,1.):
        r=round(n*eta*.5)
        q=prior*binom.pmf(r,k,eta)
        q/=q.sum()
        var=q@((k-q@k)**2)/n
        delta=q[window].sum()-baseline
        print(f"N={n} efficiency={eta:.4f} variance/N={var:.6f} gap={delta:.6f}")
        assert abs(var-.5*(1-eta)/eta)<.02
        if eta==.8:
            assert delta>.10
        if eta==.5:
            assert delta<-.06
