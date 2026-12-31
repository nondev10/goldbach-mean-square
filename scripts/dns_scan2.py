# -*- coding: utf-8 -*-
"""dns_scan2.py -- 更大 X 的 R(X,xi)/(xi X log X)（rfft 省一半内存）。

用法: python scripts/dns_scan2.py 16000000 [,32000000 ...]
"""
import sys
import numpy as np

def Lam(X):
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
    return lam

def run(X):
    lam = Lam(X)
    c = (lam - 1.0).astype(np.float64); c[0] = 0.0
    L = 1
    while L < 4 * X:
        L <<= 1
    a = np.zeros(L, np.float64); a[:X + 1] = c
    A = np.fft.rfft(a)
    del a
    p = (A.real.astype(np.float64) ** 2 + A.imag.astype(np.float64) ** 2)
    del A
    cs = np.cumsum(p) / L
    del p
    for mult in (1, 2, 4):
        xi = mult / np.log(X)
        k = int(xi * L)
        R = 2 * cs[k]
        ref = xi * X * np.log(X)
        print(f'X={X:10d} xi={xi:9.5f} R={R:14.5e} ref={ref:14.5e} ratio={R/ref:8.3f}', flush=True)

if __name__ == '__main__':
    for v in sys.argv[1].split(','):
        run(int(v))
