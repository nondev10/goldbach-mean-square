# -*- coding: utf-8 -*-
"""dns_profile.py -- X=6.4e7 的 R(xi)/(xi X log X) 剖面（§5.4.24/§5.4.27）。

用法: python scripts/dns_profile.py [X]
"""
import sys
import numpy as np

def main(X=64_000_000):
    isp = np.ones(X + 1, bool); isp[:2] = False
    for i in range(2, int(X ** 0.5) + 1):
        if isp[i]:
            isp[i * i::i] = False
    lam = np.zeros(X + 1)
    for p in np.nonzero(isp)[0]:
        q = p
        while q <= X:
            lam[q] = np.log(p)
            q *= p
    c = lam - 1.0; c[0] = 0.0
    del lam, isp
    L = 1
    while L < 4 * X:
        L <<= 1
    a = np.zeros(L); a[:X + 1] = c
    del c
    A = np.fft.rfft(a)
    del a
    p = A.real ** 2 + A.imag ** 2
    del A
    cs = np.cumsum(p) / L
    del p
    logX = np.log(X)
    grid = [m / logX for m in (1, 1.5, 2, 3, 5)] + [0.05, 0.1, 0.15, 0.2, 0.25]
    grid = [g for g in grid if g <= 0.5]
    print(f'X={X}  L={L}')
    print('   xi         R            R/(xi X logX)')
    for xi in grid:
        k = int(xi * L)
        R = 2 * cs[k]
        print(f'{xi:9.5f} {R:14.5e} {R/(xi*X*logX):10.4f}', flush=True)

if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 64_000_000)
