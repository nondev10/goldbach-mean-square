"""Is the per-n Goldbach error carried by the zeta zeros?  (report 6.6.3)

Average version (Fujii):   sum_{n<=N} R(n) = N^2/2 - 2 sum_rho N^{rho+1}/(rho(rho+1)) + O(N log^3 N).
Because sum_{n<=N} n^rho ~ N^{rho+1}/(rho+1), the term-by-term pointwise model of the same
identity is

     R(n) = A * S(n) * n  -  2 Re sum_rho n^rho / rho  +  (whatever is left),

with R(n) = sum_{h+k=n} Lambda(h) Lambda(k), S(n) = prod_{p|n, p>2} (p-1)/(p-2) the divisor
factor of the singular series and A a constant fitted by least squares (the singular series
averages to a constant over even n; we do not need its exact value to correlate).

Both sides are high-passed (minus a centred moving average) before correlating, so the smooth
main term cannot manufacture a correlation.  K = 20, 50, 100, 200, 400 zeros are tried.

Reading the output:

  corr rises with K and stabilises well above 0  ->  the pointwise error is carried by these
      zeros; the dead point of the report is "control these phases";
  corr stays near 0 for every K                  ->  the residual has a component that is not
      the zero sum, and the reduction in report 6.6.1 needs its premise fixed first.

Usage:  python scripts/zeros_corr.py [nmax] [maxK]
"""
import os
import sys
import math

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CACHE = os.path.join(HERE, ".zeros.npy")


def sieve(n):
    bs = np.ones(n + 1, dtype=bool)
    bs[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = False
    return bs


def von_mangoldt(nmax, bs):
    lam = np.zeros(2 * nmax + 1, dtype=np.float64)
    for p in np.nonzero(bs[: 2 * nmax + 1])[0]:
        lp = math.log(int(p))
        pk = int(p)
        while pk <= 2 * nmax:
            lam[pk] = lp
            pk *= int(p)
    return lam


def R_all(nmax, bs):
    lam = von_mangoldt(nmax, bs)
    size = 1
    while size < 2 * len(lam):
        size *= 2
    f = np.fft.rfft(lam, size)
    conv = np.fft.irfft(f * f, size)
    return np.array([conv[2 * n] for n in range(nmax + 1)])


def divisor_factor(nmax, bs):
    S = np.ones(nmax + 1)
    for p in range(3, nmax + 1, 2):
        if bs[p]:
            S[p::p] *= (p - 1) / (p - 2)
    return S


def zeros(count):
    if os.path.exists(CACHE):
        g = np.load(CACHE)
        if len(g) >= count:
            return g[:count]
        start = len(g)
        out = list(g)
    else:
        out, start = [], 0
    from mpmath import mp, zetazero, im
    mp.dps = 15
    for k in range(start + 1, count + 1):
        out.append(float(im(zetazero(k))))
        if k % 50 == 0:
            print(f"   zero {k}: gamma = {out[-1]:.3f}", flush=True)
    g = np.array(out, dtype=np.float64)
    np.save(CACHE, g)
    return g


def highpass(x, logs, eps=0.01):
    """Remove a moving average taken over a *multiplicative* window [n/(1+eps), n*(1+eps)].

    The window must be multiplicative: n^{i gamma} is periodic in log n, with wavelength
    2*pi*n/gamma in n but a constant 2*pi/gamma in log n.  A fixed window in n (my first
    version) filters out every zero with gamma up to ~400 and fakes a zero-sized signal
    (std 54.7 -> 2.19 on the raw zero sum).
    """
    lo = np.searchsorted(logs, logs - np.log1p(eps))
    hi = np.searchsorted(logs, logs + np.log1p(eps))
    cs = np.concatenate([[0.0], np.cumsum(x)])
    return x - (cs[hi] - cs[lo]) / np.maximum(hi - lo, 1)


def main(nmax=200000, maxK=200):
    print(f"nmax = {nmax}, maxK = {maxK}")
    bs = sieve(2 * nmax)
    R = R_all(nmax, bs)
    S = divisor_factor(nmax, bs)
    even = np.arange(2, nmax + 1, 2)
    Re_ = R[even]
    base = S[even] * even.astype(np.float64)
    A = float((Re_ * base).sum() / (base * base).sum())
    E = Re_ - A * base
    print(f"fitted A = {A:.4f}   mean(S*1) check A vs 1/2: {A:.4f}")
    print(f"std(E) over even n = {E.std():.3f}")

    g = zeros(maxK)
    logn = np.log(2.0 * even.astype(np.float64))
    sqn = np.sqrt(2.0 * even.astype(np.float64))
    lo = int(0.1 * len(even))
    Ef = highpass(E, logn)
    sE = float(np.std(Ef[lo:]))
    print(f"\n1% log-window high pass; correlating on n >= {2 * even[lo]}; std(E) there = {sE:.2f}")
    print(f"{'K':>6} {'std(Z_K)/std(E)':>16} {'corr(E, Z_K)':>14}")
    Ks = [k for k in (20, 50, 100, 200, 400, 800) if k <= len(g)]
    for K in Ks:
        Z = np.zeros(len(even))
        for gam in g[:K]:
            rho = 0.5 + 1j * gam
            Z += (sqn * np.exp(1j * gam * logn) / rho).real
        Z *= -2.0
        Zf = highpass(Z, logn)
        cc = float(np.corrcoef(Ef[lo:], Zf[lo:])[0, 1])
        print(f"{K:>6} {Zf[lo:].std() / sE:>16.4f} {cc:>+14.4f}")

    # (b) unweighted count r2 with the corrected main term M*(1+C/log N); this is the variant
    # the report's table quotes, because the coarse A*S(n)*n leaves an O(n/log n) residue that
    # dwarfs both the zeros and the fluctuation we want to look at.
    from shortint import r2_all, main_term
    r, _ = r2_all(nmax)
    M = main_term(nmax, bs)
    r2 = r[even].astype(np.float64)
    mm = M[even - 1]
    C = float(((r2 - mm) * (mm / logn)).sum() / ((mm / logn) ** 2).sum())
    E2 = r2 - mm * (1.0 + C / logn)
    E2f = highpass(E2, logn)
    s2 = float(np.std(E2f[lo:]))
    print(f"\nunweighted r2, main term M*(1+{C:.3f}/log N): std(E) = {s2:.2f}")
    print(f"{'K':>6} {'std(Z_K)/std(E)':>16} {'corr(E, Z_K)':>14}")
    for K in Ks:
        Z = np.zeros(len(even))
        for gam in g[:K]:
            rho = 0.5 + 1j * gam
            Z += (sqn * np.exp(1j * gam * logn) / rho).real
        Z *= -2.0
        Zf = highpass(Z, logn)
        cc = float(np.corrcoef(E2f[lo:], Zf[lo:])[0, 1])
        print(f"{K:>6} {Zf[lo:].std() / s2:>16.4f} {cc:>+14.4f}")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    sys.exit(main(int(a[0]) if a else 200000, int(a[1]) if len(a) > 1 else 200))
