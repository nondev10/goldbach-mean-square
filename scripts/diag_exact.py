"""Exact closed form for the DIAGONAL of the zero sum in  int_{-xi}^{xi} |S~(a)-1/z|^2 da.

On RH, rho = 1/2 + i gamma, s = 1/N - 2 pi i a, u = 2 pi a N in [-U, U], U = 2 pi xi N:

    |Gamma(1-rho) s^{rho-1}|^2 d a  =  2 pi N (1+u^2)^{-1/2} e^{-2 gamma arccot(u)} / (1 + e^{-2 pi gamma})  * (du/(2 pi N)) ...

so the diagonal is

    D(xi) = 2 pi N * (2/(2 pi N)) * int_0^U (1+u^2)^{-1/2} Sigma_gamma e^{-2 gamma arccot u} / (1+e^{-2 pi gamma}) du
          = 2 * int_0^U du/sqrt(1+u^2) * Sigma_gamma e^{-2 gamma arccot u} / (1+e^{-2 pi gamma}) ,

and using the zero-weight lemma  Sigma_{gamma>0} e^{-2 gamma delta} = (1/(4 pi delta))[log(1/(4 pi delta)) - gamma_E] + O(log(1/delta))
with delta = arccot u it becomes the closed form  I(xi)  of scripts/I_model.py (up to the O(log(1/delta)) term).

This script (a) checks the algebra of |Gamma(1/2-i gamma)|^2 and the phase by direct complex arithmetic,
(b) integrates D by numerical quadrature in u against the zero sum, (c) compares to I_model's closed form.
"""
import numpy as np
from scipy.special import gamma as Gamma
from scipy.integrate import quad

GAMMA_E = 0.5772156649015329

def zeros():
    return np.load('.zeros.npy') if __import__('os').path.exists('.zeros.npy') else np.load('scripts/.zeros.npy')

def direct_diag(N, xi, g, nquad=400):
    """Integrate sum_gamma |Gamma(1-rho) s^{rho-1}|^2 over a in [-xi, xi] by brute force."""
    # use symmetry: integrand even in a
    def f(a):
        s = 1.0 / N - 2j * np.pi * a
        tot = 0.0
        for gam in g:
            rho = 0.5 + 1j * gam
            c = Gamma(1 - rho) * s ** (rho - 1)
            tot += abs(c) ** 2
        return tot
    a = np.linspace(0, xi, nquad)
    vals = np.array([f(x) for x in a])
    return 2 * np.trapz(vals, a)

def closed_diag(N, xi, g):
    """The closed form: 2 pi N * int_{-xi}^{xi} (1+u^2)^{-1/2} sum_gamma e^{-2 gam arccot u}/(1+e^{-2 pi gam}) da, exact."""
    U = 2 * np.pi * xi * N
    def integrand(u):
        delta = np.arctan2(1.0, u)   # arccot u for u > 0
        w = np.exp(-2 * g * delta) / (1 + np.exp(-2 * np.pi * g))
        return w.sum() / np.sqrt(1 + u * u)
    val, _ = quad(integrand, 0, U, limit=200)
    return 2 * val   # 4 pi N * (du/(2 pi N)) = 2 du

def lemma_closed(N, xi, g):
    """Closed form of I_model: replace the zero sum by the main term of the lemma."""
    U = 2 * np.pi * xi * N
    def integrand(u):
        delta = np.arctan2(1.0, u)
        x = 1.0 / (4 * np.pi * delta)
        return x * max(np.log(x) - GAMMA_E, 0.0) / np.sqrt(1 + u * u)
    val, _ = quad(integrand, 0, U, limit=200)
    return 2 * val

if __name__ == '__main__':
    g = zeros()
    print(f'{len(g)} zeros, first {g[0]:.3f}, last {g[-1]:.3f}')
    print(f'{"N":>10} {"xi":>10} {"U=2pi xi N":>12} {"direct":>12} {"closed":>12} {"ratio":>8} {"lemma":>12} {"lemma/closed":>12}')
    for N, xi in [(2000, 1e-3), (20000, 1e-3), (20000, 1e-4), (100000, 1e-4),
                  (20000, 1e-2), (100000, 1e-3), (20000, 0.05), (20000, 0.2)]:
        d = direct_diag(N, xi, g)
        c = closed_diag(N, xi, g)
        lm = lemma_closed(N, xi, g)
        print(f'{N:10d} {xi:10.1e} {2*np.pi*xi*N:12.2f} {d:12.4g} {c:12.4g} {c/d:8.4f} {lm:12.4g} {lm/c:12.4f}')
