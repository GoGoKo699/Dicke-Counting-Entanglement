"""Quadrature and finite-burst trace distances. Requires NumPy and SciPy."""
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.special import erf
from scipy.stats import binom


def limit(eta):
    a = np.sqrt(eta / (1 - eta)) / 4
    return 2 / np.pi * quad(lambda t: erf(a * np.cos(t)), 0, np.pi/2)[0]


def finite(n, eta):
    k = np.arange(n + 1)
    rate = (n - k) * (k + 1)
    generator = np.diag(rate[:-1], -1) - np.diag(rate)
    prior = expm(generator * (np.log(n) / n))[:, 0]
    r = round(n * eta / 2)
    posterior = prior * binom.pmf(r, k, eta)
    rho = np.diag(posterior / posterior.sum())
    lowering = np.diag(np.sqrt(rate[:-1]), -1)
    u = expm((lowering - lowering.T) / (2 * np.sqrt(n)))
    delta = rho - u @ rho @ u.T
    joint = np.abs(np.linalg.eigvalsh(delta)).sum() / 2
    count = np.abs(np.diag(delta)).sum() / 2
    assert 0 <= count <= joint + 1e-12 <= 1 + 1e-10
    return joint, count


if __name__ == "__main__":
    baseline = np.sqrt(1 - np.exp(-.25))
    threshold = brentq(lambda x: limit(x) - baseline, .75, .95)
    assert abs(threshold - .89546730705) < 1e-10
    print("separable distance, threshold", baseline, threshold)
    for eta in [.75, .95]:
        print("efficiency, limit, N=160 (joint, count)", eta, limit(eta), finite(160, eta))
