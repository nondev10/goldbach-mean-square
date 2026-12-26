"""Explicit Gram quadratic form for T(xi) = int_{-xi}^{xi} |sum_rho c_rho|^2 da.

Derivation (exact, see paper 5.4.6):
  s = 1/N - 2 pi i a = (1/N) sec(phi) e^{i phi},   phi = -arctan(u), u = 2 pi a N, phi in [-phi0, phi0],
  phi0 = arctan(U), U = 2 pi N xi,  d a = du/(2 pi N) = sec^2(phi) d phi/(2 pi N).
  c_rho = Gamma(1-rho) s^{rho-1}
        = Gamma(1-rho) N^{1/2-i gamma} sec(phi)^{-1/2} e^{-gamma phi} e^{i gamma log sec phi} e^{-i phi/2}.
  Hence  T(xi) = (1/(2 pi N)) int_{-phi0}^{phi0} |sum_rho B_rho e^{gamma z(phi)}|^2 sec(phi) d phi,
  where B_rho = Gamma(1-rho) N^{1/2-i gamma} e^{-i phi/2} and  z(phi) = -phi + i log sec(phi).

  K(g1,g2) = (1/(2 pi N)) int_{-phi0}^{phi0} sec(phi) e^{-(g1+g2) phi} e^{i (g1-g2) log sec(phi)} d phi.
  D(xi)    = sum_rho |B_rho|^2 K(gamma,gamma)      (this is the diagonal, already proved closed-form)
  T(xi)    = sum_{rho1,rho2} B_rho1 conj(B_rho2) K(gamma1,gamma2)

DNS  <=>  the normalized Gram matrix M_jk = K_jk/sqrt(K_jj K_kk) has bounded operator norm.
Here we compute M_jk (normalized to avoid the e^{gamma phi0} overflow) and its Schur sums.
"""
import numpy as np
from scipy.special import loggamma
from scipy.integrate import quad

GAMMA_E = 0.5772156649015329

def zeros(path='.zeros1000.npy'):
    return np.load(path)

def phi0_of(N, xi):
    return np.arctan(2 * np.pi * N * xi)

def K_norm(g1, g2, p0, nquad=200):
    """K(g1,g2) * e^{-(g1+g2) p0}, i.e. all factors exp(-(g1+g2)t) with t = phi+p0 in [0, 2p0]."""
    g1 = np.asarray(g1, float); g2 = np.asarray(g2, float)
    s = g1 + g2
    def f(t):
        phi = -p0 + t
        return np.cos(phi) ** -1 * np.exp(-s * t) * np.exp(1j * (g1 - g2) * np.log(1 / np.cos(phi)))
    # real integrand in t; depend on (g1-g2) only through the oscillation
    return f

def main():
    g = zeros()
    for N, xi in [(20000, 1e-3), (20000, 1e-2), (100000, 1e-3)]:
        U = 2 * np.pi * N * xi
        p0 = np.arctan(U)
        # keep zeros with gamma <= ~4U only (the rest is exponentially small)
        m = g <= 6 * U + 200
        gg = g[m]
        K = np.zeros((len(gg), len(gg)))
        for i in range(len(gg)):
            for j in range(i, len(gg)):
                s = gg[i] + gg[j]
                d = gg[i] - gg[j]
                # integrate over t = phi+p0 in [0, 2p0]; integrand ~ exp(-s t)
                # use a substitution to resolve oscillations: do it by direct quad with scaled variable
                def f(t, s=s, d=d):
                    phi = -p0 + t
                    return (1 / np.cos(phi)) * np.exp(-s * t) * np.cos(d * np.log(1 / np.cos(phi)))
                val = quad(f, 0, 2 * p0, limit=200)[0]
                K[i, j] = K[j, i] = val
        Kd = np.sqrt(np.abs(np.diag(K)))
        M = K / np.outer(Kd, Kd)
        S = np.abs(M).sum(axis=1)
        print(f'N={N} xi={xi} U={U:.1f} phi0={p0:.4f}  zeros used {len(gg)} (gamma<= {gg[-1]:.1f})')
        print(f'   diagonal of M = {np.round(np.diag(M),3)[:6]}')
        print(f'   |M_jk| Schur sums: max {S.max():.3f}, median {np.median(S):.3f};  eigenvalues: {np.linalg.eigvalsh(M)[[0,-1]].round(3)}')
        # decay of |M| with the zero distance
        for j in [0, 10, 30]:
            k = np.argsort(np.abs(gg - gg[j]))[:6]
            print('   nearest to gamma=%.2f:' % gg[j], [(round(gg[q],2), round(M[j,q],3)) for q in k])

if __name__ == '__main__':
    main()
