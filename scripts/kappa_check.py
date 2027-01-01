# -*- coding: utf-8 -*-
"""kappa_check.py -- reproduce the numbers of §5.4.39-§5.4.42.

  A(xi) = sum_d w_d {4 pi xi d},  w_d = C2 g(d)/d
  kappa = (A(xi) - 2 pi xi log(1/xi)) / (2 pi xi)
  <{2 xi d}>_tail  (weighted average over d > D = 1/(2 xi))
  t*(1/C2 - A(t))   (should -> c = 1/(2C2))
"""
import sys
import numpy as np

C2 = 0.6601618158468696
c = 1.0 / (2 * C2)


def gd(d):
    if d % 2 == 0:
        return 0.0
    n = d
    r = 1.0
    p = 3
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0.0
            r /= (p - 2)
        p += 2
    if n > 1:
        r /= (n - 2)
    return r


def main(H=400000):
    ds = np.arange(1, H + 1, 2)
    gv = np.array([gd(int(d)) for d in ds])
    ws = C2 * gv / ds
    print('sum_d w_d (up to H) =', round(float(ws.sum()), 6))
    A = np.cumsum(gv / ds)
    for t in (10**3, 10**4, 10**5):
        print(f't={t:8d}  t*(1/C2-A(t)) = {t * (1 / C2 - A[t // 2]):.5f}   (c={c:.5f})')
    for xi in (0.002, 0.001, 0.0005, 0.0002):
        D = int(1 / (2 * xi))
        tot = float(np.sum(ws * ((4 * np.pi * xi * ds) % (2 * np.pi))))
        sel = ds > D
        mass = float(ws[sel].sum())
        avg = float((ws[sel] * ((2 * xi * ds[sel]) % 1.0)).sum() / mass)
        kap = (tot - 2 * np.pi * xi * np.log(1 / xi)) / (2 * np.pi * xi)
        print(f'xi={xi:8.4f}  A={tot:.5f}  kappa={kap:.4f}  mass/xi={mass/xi:.4f}  <frac>={avg:.4f}')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 400000)
