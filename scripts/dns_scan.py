# -*- coding: utf-8 -*-
"""dns_scan.py -- 逐点扫描 R(X,xi)/(xi X log X) 与界 4 的贴边程度（§5.4.24 / §5.4.26）。

用法:  python scripts/dns_scan.py [Xlist]
默认  X = 10^6, 2*10^6, 4*10^6, 8*10^6.
输出: 每个 X 在 xi = 1/logX, 2/logX, 4/logX 的比值; 并打印 max 比值 (应 <= 4).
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
    c = lam - 1.0; c[0] = 0.0
    L = 1
    while L < 4 * X:
        L <<= 1
    a = np.zeros(L); a[:X + 1] = c
    A = np.fft.fft(a)
    p = A.real ** 2 + A.imag ** 2          # |S(alpha_k)|^2
    # R(xi) = 2 * (1/L) * sum_{k<=xi L} |A_k|^2
    cs = np.cumsum(p) / L
    out = []
    for mult in (1, 2, 4):
        xi = mult / np.log(X)
        k = int(xi * L)
        R = 2 * cs[k]
        ref = xi * X * np.log(X)
        out.append((xi, R, R / ref))
        print(f'X={X:9d} xi={xi:9.5f} R={R:14.5e} ref={ref:14.5e} ratio={R/ref:8.3f}', flush=True)
    del a, A, p, cs, lam, c
    return out

if __name__ == '__main__':
    Xs = [10 ** 6, 2 * 10 ** 6, 4 * 10 ** 6, 8 * 10 ** 6]
    if len(sys.argv) > 1:
        Xs = [int(v) for v in sys.argv[1].split(',')]
    worst = 0.0
    for X in Xs:
        for xi, R, r in run(X):
            worst = max(worst, r)
    print('max ratio =', round(worst, 4), ' (bound 4)')
