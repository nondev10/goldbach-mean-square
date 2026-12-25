"""Check the windowed (Cesaro) explicit formula for Goldbach numbers against real zeros.

Languasco-Zaccagnini (PAMS 145 (2017) 4175-4186, arXiv:1606.00869), under RH:

  sum_{n=N-H}^{N+H} R(n) (1 - |n-N|/H)
      = H*N
        - (2/H) sum_rho [ (N+H)^{rho+2} - 2 N^{rho+2} + (N-H)^{rho+2} ]
                        / ( rho (rho+1) (rho+2) )
        + O( N (log(2N/H))^2 + H (log N)^2 log(2H) ),

with R(n) = sum_{h+k=n} Lambda(h) Lambda(k).

The point of checking it numerically (report 5.4''') is that this is the only *windowed*
explicit formula we have, and its error term is the place where the (log N)^2 wall lives:
at H = (log N)^2 the error N(log(2N/H))^2 is of the same order as the main term H*N.

Usage:  python scripts/cesaro_probe.py [N] [K]
"""
import os
import sys
import math

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, ".zeros.npy")


def sieve(n):
    bs = np.ones(n + 1, dtype=bool)
    bs[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = False
    return bs


def R_table(nmax):
    bs = sieve(nmax)
    lam = np.zeros(nmax + 1)
    for p in np.nonzero(bs)[0]:
        lp = math.log(int(p))
        pk = int(p)
        while pk <= nmax:
            lam[pk] = lp
            pk *= int(p)
    size = 1
    while size < 2 * len(lam):
        size *= 2
    f = np.fft.rfft(lam, size)
    conv = np.fft.irfft(f * f, size)
    return conv[: nmax + 1]


def zeros(count):
    if os.path.exists(CACHE) and len(np.load(CACHE)) >= count:
        return np.load(CACHE)[:count]
    from mpmath import mp, zetazero, im
    mp.dps = 15
    return np.array([float(im(zetazero(k))) for k in range(1, count + 1)])


def tent_sum(R, N, H):
    n = np.arange(N - H, N + H + 1)
    w = 1.0 - np.abs(n - N) / H
    return float((R[n] * w).sum())


def zero_term(N, H, gammas):
    tot = 0.0
    for gam in gammas:
        rho = 0.5 + 1j * gam
        num = (N + H) ** (rho + 2) - 2 * N ** (rho + 2) + (N - H) ** (rho + 2)
        tot += (num / (rho * (rho + 1) * (rho + 2))).real
    return -2.0 / H * tot


def main(N=50000, K=20):
    nmax = int(N * 2.2)
    R = R_table(nmax)
    g = zeros(K)
    print(f"N = {N}, zeros = {K}")
    print(f"{'H':>7} {'tent sum':>16} {'H*N':>14} {'zero term':>14} {'residual':>14} "
          f"{'bound':>16} {'ratio':>8}")
    for H in (50, 200, 1000, 5000, 10000):
        if N - H < 2 or N + H > nmax:
            continue
        S = tent_sum(R, N, H)
        Z = zero_term(N, H, g)
        res = S - H * N - Z
        bound = N * math.log(2 * N / H) ** 2 + H * math.log(N) ** 2 * math.log(2 * H)
        print(f"{H:>7} {S:16.1f} {H * N:14.1f} {Z:14.1f} {res:14.1f} {bound:16.1f} "
              f"{abs(res) / bound:8.4f}")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    sys.exit(main(int(a[0]) if a else 50000, int(a[1]) if len(a) > 1 else 20))
