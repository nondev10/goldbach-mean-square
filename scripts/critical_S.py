# -*- coding: utf-8 -*-
"""Exact S(X, xi) at the critical xi = m/log X, versus its deterministic model.

    S(X, xi) = sum_h C(h) sin(2 pi xi h)/(pi h) + 2 xi C(0),   h = 1..X,
    C(h) = sum_{n<=X} Lambda(n) Lambda(n+h),  C(0) = sum_{p^k<=X} (log p)^2.

The naive FFT-windowed version (2/L) sum_{k<=xi L} |S_hat(k)|^2 is NOT S(X,xi):
it converges to it only as L/X -> infinity (padding artefact, see report 5.4.50).

Usage: python scripts/critical_S.py 1000000 [m ...]
"""
import math
import sys

import numpy as np


def sieve_lambda(X):
    isp = np.ones(X + 1, bool)
    isp[:2] = False
    for i in range(2, int(X ** 0.5) + 1):
        if isp[i]:
            isp[i * i::i] = False
    lam = np.zeros(X + 1)
    for p in np.nonzero(isp)[0]:
        q, lp = p, math.log(p)
        while q <= X:
            lam[q] = lp
            q *= p
    return lam, isp


def run(X, m=1.0):
    C2 = 0.6601618158468696
    lam, isp = sieve_lambda(X)
    L = 1
    while L < 2 * X:
        L <<= 1
    f = np.zeros(L)
    f[:X + 1] = lam
    F = np.fft.rfft(f)
    ac = np.fft.irfft(F * np.conj(F), L)
    C0 = float((lam ** 2).sum())
    Sh = np.zeros(X + 1)
    Sh[2::2] = 1.0
    for p in np.nonzero(isp)[0]:
        if p > 2:
            Sh[p::p] *= (p - 1) / (p - 2)
    xi = m / math.log(X)
    h = np.arange(1, X + 1, dtype=np.float64)
    ker = np.sin(2 * np.pi * xi * h) / (np.pi * h)
    S = 2 * xi * C0 + 2 * np.sum(ac[1:X + 1] * ker)
    M = 2 * xi * C0 + 2 * np.sum(X * 2 * C2 * Sh[1:] * ker)
    main = X * (1 + 2 * xi * math.log(X * xi))
    print('X=%d m=%.2f  S/main=%.4f  (S-M)/X=%.5f  (M-main)/X=%.4f'
          % (X, m, S / main, (S - M) / X, (M - main) / X))


if __name__ == '__main__':
    X = int(sys.argv[1])
    for mm in (sys.argv[2:] or ['1']):
        run(X, float(mm))
