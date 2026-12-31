# -*- coding: utf-8 -*-
"""identity_check.py -- 在 X=6.4e7 上核对 §5.4.16/§5.4.32 的恒等式 R=2xiA - X/2 + S_even。

用法: python scripts/identity_check.py [X]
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
    del isp
    c = lam - 1.0; c[0] = 0.0
    del lam
    A = float(np.dot(c, c))
    L = 1
    while L < 2 * X:
        L <<= 1
    a = np.zeros(L); a[:X + 1] = c
    del c
    F = np.fft.rfft(a)
    del a
    p = F.real ** 2 + F.imag ** 2
    del F
    cs = np.cumsum(p) / L
    xi = 1.0 / np.log(X)
    R = 2 * cs[int(xi * L)]
    del cs
    ac = np.fft.irfft(p)[:4001]
    del p
    H = 4000
    h = np.arange(1, H + 1)
    B = ac[1:H + 1]
    s = np.sin(2 * np.pi * xi * h) / h
    S_odd = float((2 / np.pi) * np.sum(s * B * (h % 2 == 1)))
    S_even = float((2 / np.pi) * np.sum(s * B * (h % 2 == 0)))
    print(f'X={X}  A={A:.4e}  2xiA={2*xi*A:.6e}')
    print(f'R (FFT)            = {R:.6e}')
    print(f'S_odd  (h<= {H}) = {S_odd:.6e}   (-X/2 = {-X/2:.6e})')
    print(f'S_even (h<= {H}) = {S_even:.6e}')
    print(f'2xiA + S_odd+S_even = {2*xi*A+S_odd+S_even:.6e}   ratio to R = {(2*xi*A+S_odd+S_even)/R:.6f}')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 64_000_000)
