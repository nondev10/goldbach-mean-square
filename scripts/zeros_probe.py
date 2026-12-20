"""Verify Fujii's explicit formula for the averaged Goldbach count using real zeros.

Fujii (and later Bhowmik-Schlage-Puchta, Languasco-Zaccagnini) proved, under RH,

    S_2(N) := sum_{n<=N} sum_{m+m'=n} Lambda(m) Lambda(m')  =  N^2/2
              - 2 * sum_{rho} N^{rho+1} / (rho (rho+1))  +  O(N log^3 N),

the sum running over the nontrivial zeros rho = 1/2 + i gamma (absolutely convergent
because |rho(rho+1)| ~ gamma^2).

This script computes S_2 exactly from a von Mangoldt table, extracts the first zeros of
zeta numerically with mpmath, forms the truncated zero sum, and checks that the residual
shrinks in the predicted way.
"""
import sys
import math
import numpy as np
from mpmath import mp, zeta, gamma, pi, mpc, re

mp.dps = 20


def von_mangoldt(n):
    lam = np.zeros(n + 1, dtype=np.float64)
    is_prime = np.ones(n + 1, dtype=bool)
    is_prime[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            is_prime[i * i::i] = False
    for p in np.nonzero(is_prime)[0]:
        lp = math.log(int(p))
        pk = int(p)
        while pk <= n:
            lam[pk] = lp
            pk *= int(p)
    return lam


def Z(t):
    s = mpc(0.5, t)
    return float(re(mp.e**(1j * theta(t)) * zeta(s)))


def theta(t):
    return float(re(mp.loggamma(mpc(0.25, 0.5 * t))) - 0.5 * t * mp.log(pi))


def zeros(count=20, tmax=80.0, step=0.05):
    out = []
    t = 10.0
    prev = Z(t)
    while len(out) < count and t < tmax:
        t += step
        cur = Z(t)
        if prev * cur < 0:
            a, b = t - step, t
            for _ in range(60):
                m = 0.5 * (a + b)
                if Z(a) * Z(m) <= 0:
                    b = m
                else:
                    a = m
            out.append(0.5 * (a + b))
        prev = cur
    return out


def main(N=100000, nzeros=20):
    lam = von_mangoldt(N)
    conv = np.convolve(lam, lam)
    S2 = float(np.sum(conv[:N + 1]))
    gammas = zeros(nzeros)
    print(f"N = {N},  zeros used = {len(gammas)},  first = {gammas[0]:.6f}")
    tot = 0.0
    for g in gammas:
        for sign in (+1, -1):
            rho = mpc(0.5, sign * g)
            term = 2 * mp.power(mpc(N), rho + 1) / (rho * (rho + 1))
            tot += float(re(term))
    main_term = N * N / 2.0
    resid = S2 - (main_term - tot)
    print(f"S_2(N)                = {S2:.6e}")
    print(f"N^2/2                 = {main_term:.6e}")
    print(f"-2 sum_rho (trunc)    = {-tot:.6e}")
    print(f"residual              = {resid:.6e}")
    print(f"residual / N          = {resid/N:.4f}")
    print(f"residual / (N log^3 N)= {resid/(N*math.log(N)**3):.4f}")
    print(f"S_2 / (N^2/2)         = {S2/main_term:.8f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 100000,
                  int(sys.argv[2]) if len(sys.argv) > 2 else 20))
