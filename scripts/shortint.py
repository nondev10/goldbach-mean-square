"""Empirical scale of the short-interval error for the Goldbach count.

For windows [N, N+H] we compare the actual number of representations with the
Hardy-Littlewood main term summed over the same window,

    M(n) = S(n) * n * 2 / log^2(2n),   S(n) = 2*Pi2 * prod_{p|n, p>2} (p-1)/(p-2),

and report the deviation normalised two ways: by H*log N (the scale a
(log N)^{2-delta} short-interval theorem would have to beat) and by sqrt(H)*M (the
scale a square-root fluctuation would give).  Which normalisation stays bounded is
what decides how a proof would have to argue.
"""
import sys
import math
import numpy as np


def sieve(n):
    bs = np.ones(n + 1, dtype=bool)
    bs[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = False
    return bs


def r2_all(nmax):
    bs = sieve(2 * nmax)          # primes up to 2*nmax are needed
    ind = bs.astype(np.float64)   # length 2*nmax+1
    size = 1
    while size < 2 * len(ind):    # need >= 2*len-1 to avoid cyclic wrap-around
        size *= 2
    f = np.fft.rfft(ind, size)
    conv = np.fft.irfft(f * f, size)
    return np.array([int(round(conv[2 * n])) for n in range(nmax + 1)]), bs


def main_term(nmax, bs):
    P2 = 0.6601618158468696
    S = np.full(nmax + 1, 2 * P2)
    for p in range(3, nmax + 1, 2):
        if bs[p]:
            S[p::p] *= (p - 1) / (p - 2)
    n = np.arange(1, nmax + 1, dtype=np.float64)
    M = S[1:] * n * 2.0 / np.log(2.0 * n) ** 2
    return M


def main(nmax=1000000):
    r, bs = r2_all(nmax)
    M = main_term(nmax, bs)
    E = r[1:].astype(np.float64) - M          # E[n-1] = r2(n) - M(n)
    print(f"nmax = {nmax}; r2 vs main term")
    for N in (100000, 300000, 600000, 900000):
        print(f"-- N = {N}")
        for H in (10, 30, 100, 300, 1000, 3000, 10000):
            if N + H > nmax:
                continue
            block = E[N - 1:N + H - 1]
            dev = abs(block.sum())
            hl = dev / (H * math.log(N))
            sr = dev / (math.sqrt(H) * M[N - 1])
            print(f"   H={H:6d} |sum(r2-M)|={dev:9.1f}  /(H logN)={hl:8.3f}  /(sqrtH M)={sr:7.3f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 1000000))
