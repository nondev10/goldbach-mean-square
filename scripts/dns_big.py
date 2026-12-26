"""DNS at large U = 2 pi N xi, using a merged zero table (mpmath 1000 + siegel zeros + Platt window).

T(xi) = 2 int_0^xi |sum_rho c_rho|^2 da ,  c_rho = Gamma(1-rho) s^{rho-1},  s = 1/N - 2 pi i a
D(xi) = 2 sum_{gamma>0} |B_gamma|^2 K(gamma,gamma)  (closed form: N xi [log(N xi) - log 2 - 1 - gamma_E])
Both computed in log-domain to avoid overflow.
"""
import numpy as np
from scipy.special import loggamma
from scipy.integrate import quad

GAMMA_E = 0.5772156649015329


def table():
    lo = np.load('.zeros1000.npy')
    mid = np.load('.zeros_mid.npy')
    hi = np.load('.zeros236k.npy')
    g = np.concatenate([lo[lo <= mid[0]], mid, hi[hi > mid[-1]]])
    return g


def make_T(N, xi, g, nal=60):
    gg = g[g <= 40.0 / (2 * np.pi * xi) + 50]  # zeros beyond ~ 20*(1/delta_min) are negligible
    lg = loggamma(0.5 - 1j * gg) + gg * np.pi / 2

    def f(a):
        s = 1.0 / N - 2j * np.pi * a
        ls = np.log(abs(s)); th = np.angle(s)
        c = np.exp(lg) * abs(s) ** -0.5 * np.exp(-gg * (th + np.pi / 2)) * np.exp(1j * (gg * ls - th / 2))
        return abs(c.sum()) ** 2

    a = np.linspace(0, xi, nal)
    v = np.array([f(x) for x in a])
    return 2 * np.trapz(v, a)


def D_closed(N, xi):
    x = N * xi
    return x * (np.log(x) - np.log(2) - 1 - GAMMA_E)


if __name__ == '__main__':
    g = table()
    print(f'merged table: {len(g)} zeros, first {g[0]:.4f}, last {g[-1]:.4f}')
    print(f'index check: zeros <= 236000 -> {(g <= 236000).sum()} (Platt says 358093)')
    for N, xi in [(20000, 1e-3), (20000, 1e-2), (20000, 1e-1), (20000, 0.2), (20000, 0.5), (20000, 0.8)]:
        U = 2 * np.pi * N * xi
        T = make_T(N, xi, g)
        D = D_closed(N, xi)
        print(f'N={N:6d} xi={xi:6.3f} U={U:9.1f} Nxi={N*xi:8.0f}  T={T:14.6g}  D_closed={D:14.6g}  T/D={T/D:8.4f}')
