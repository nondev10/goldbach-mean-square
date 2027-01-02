# -*- coding: utf-8 -*-
import math, gc, sys
import numpy as np
import scipy.fft as sf
C2 = 0.6601618158468696
X = int(float(sys.argv[1]))
isp = np.ones(X + 1, dtype=bool); isp[:2] = False
for i in range(2, int(X ** 0.5) + 1):
    if isp[i]: isp[i * i::i] = False
lam = np.zeros(X + 1, dtype=np.float32)
for p in np.nonzero(isp)[0]:
    q, lp = int(p), np.float32(math.log(p))
    while q <= X:
        lam[q] = lp; q *= int(p)
L = 1
while L < 2 * X: L <<= 1
f = np.zeros(L, dtype=np.float32); f[:X + 1] = lam
del lam; gc.collect()
F = sf.rfft(f); del f; gc.collect()
P = F * np.conj(F); del F; gc.collect()
ac = sf.irfft(P, n=L); del P; gc.collect()
xi = 1.0 / math.log(X)
C0 = float(ac[0])
h = np.arange(1, X + 1, dtype=np.float32)
ker = (np.sin(np.float32(2 * math.pi * xi) * h) / (np.float32(math.pi) * h)).astype(np.float64)
C = ac[1:X + 1].astype(np.float64)
del h; gc.collect()
S = 2 * xi * C0 + 2 * float(np.sum(C * ker))
Sh = np.zeros(X + 1, dtype=np.float32); Sh[2::2] = 1.0
for p in np.nonzero(isp)[0]:
    if p > 2: Sh[p::p] *= np.float32((p - 1) / (p - 2))
M = 2 * xi * C0 + 2 * float(np.sum(X * 2 * C2 * Sh[1:].astype(np.float64) * ker))
main = X * (1 + 2 * xi * math.log(X * xi))
print("X=%d  S/main=%.4f  (S-M)/X=%.5f  (M-main)/X=%.4f" % (X, S / main, (S - M) / X, (M - main) / X))
