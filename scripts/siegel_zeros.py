"""Zeros of zeta by Riemann-Siegel main sum + first correction, vectorised in numpy.

Z(t) = 2 sum_{n<=N} n^{-1/2} cos(theta(t) - t log n) + (-1)^{N-1} (t/2pi)^{-1/4} C0(p)
with N = floor(sqrt(t/2pi)), p = sqrt(t/2pi) - N, C0(p) = cos(2pi(p^2 - p - 1/16))/cos(2pi p),
theta(t) = Im log Gamma(1/4 + it/2) - (t/2) log pi.
Error of this truncation is O(t^{-3/4}); zeros are then refined by bisection on the same Z
so the error in gamma is ~1e-3 at t ~ 2e5 (checked against the exact tables).
"""
import numpy as np
from math import pi
from scipy.special import loggamma


def theta(t):
    return np.imag(loggamma(0.25 + 0.5j * t)) - 0.5 * t * np.log(np.pi)


def zval(t, corr=True, chunk=20000):
    """Z(t) for an array t."""
    t = np.atleast_1d(np.asarray(t, float))
    out = np.empty_like(t)
    for i in range(0, len(t), chunk):
        tt = t[i:i + chunk]
        N = np.floor(np.sqrt(tt / (2 * np.pi))).astype(int)
        th = theta(tt)
        s = np.zeros_like(tt)
        for n in range(1, N.max() + 1):
            m = N >= n
            s[m] += np.cos(th[m] - tt[m] * np.log(n)) / np.sqrt(n)
        s *= 2
        if corr:
            p = np.sqrt(tt / (2 * np.pi)) - N
            C0 = np.cos(2 * np.pi * (p * p - p - 1 / 16)) / np.cos(2 * np.pi * p)
            s += (-1.0) ** (N - 1) * (tt / (2 * np.pi)) ** -0.25 * C0
        out[i:i + chunk] = s
    return out


def zeros_in(a, b, step=0.08, refine=40):
    ts = np.arange(a, b, step)
    vs = zval(ts)
    idx = np.where(np.sign(vs[:-1]) * np.sign(vs[1:]) < 0)[0]
    out = []
    for i in idx:
        lo, hi = ts[i], ts[i + 1]
        flo = vs[i]
        for _ in range(refine):
            mid = 0.5 * (lo + hi)
            fm = zval([mid])[0]
            if flo * fm <= 0:
                hi = mid
            else:
                lo, flo = mid, fm
        out.append(0.5 * (lo + hi))
    return np.array(out)


if __name__ == '__main__':
    import sys
    a, b = float(sys.argv[1]), float(sys.argv[2])
    z = zeros_in(a, b)
    print(len(z), z[:3], z[-3:])


def refine_all(lo, hi, flo, nsteps=45):
    """Vectorised bisection for arrays of brackets."""
    lo = np.array(lo, float); hi = np.array(hi, float); flo = np.array(flo, float)
    for _ in range(nsteps):
        mid = 0.5 * (lo + hi)
        fm = zval(mid)
        left = flo * fm <= 0
        hi = np.where(left, mid, hi)
        lo = np.where(left, lo, mid)
        flo = np.where(left, flo, fm)
    return 0.5 * (lo + hi)


def zeros_fast(a, b, step=0.08, chunk=200000):
    out = []
    ts = np.arange(a, b, step)
    for i in range(0, len(ts) - 1, chunk):
        tt = ts[i:min(i + chunk + 1, len(ts))]
        vv = zval(tt)
        k = np.where(np.sign(vv[:-1]) * np.sign(vv[1:]) < 0)[0]
        if len(k):
            out.append(refine_all(tt[k], tt[k + 1], vv[k]))
    return np.concatenate(out) if out else np.array([])
