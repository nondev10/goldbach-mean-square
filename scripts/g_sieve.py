# -*- coding: utf-8 -*-
"""Sieve for g(d)=prod_{p|d}1/(p-2) (d odd squarefree) and the summatory error E(x).

Usage: python scripts/g_sieve.py [N]
Prints A(x)=sum_{d<=x}g(d), E(x)=A(x)-c log x - c1 and x*E(x) at sample points.
"""
import math
import sys

import numpy as np

C2 = 0.660161815846869573927812110014
GAMMA = 0.57721566490153286060651209
c = 1.0 / (2 * C2)
c1 = (GAMMA + math.log(2)) / (2 * C2)


def main(n):
    g = np.ones(n + 1, dtype=np.float64)
    g[0] = 0
    g[2::2] = 0
    sieve = np.ones(n + 1, bool)
    sieve[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    primes = np.nonzero(sieve)[0]
    for p in primes[primes > 2]:
        pp = int(p)
        g[pp::pp] *= 1.0 / (pp - 2)
        q = pp * pp
        if q <= n:
            g[q::q] = 0.0
    A = np.cumsum(g)
    xs = [x for x in (10 ** 4, 3 * 10 ** 4, 10 ** 5, 3 * 10 ** 5, 10 ** 6,
                      3 * 10 ** 6, 10 ** 7, 2 * 10 ** 7) if x <= n]
    for x in xs:
        E = A[x] - c * math.log(x) - c1
        print('%9d  A=%.6f  E=%.3e  xE=%.2f' % (x, A[x], E, x * E))


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 7)
