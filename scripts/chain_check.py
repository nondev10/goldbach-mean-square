# -*- coding: utf-8 -*-
"""chain_check.py -- 数值走一遍 §5.4.24 的不等式链。

X=10^6, eta=1/logX.  w(h)=eta*sinc^2(pi*eta*h) (h>=1).
算  A=sum (Lam-1)^2,  B(h),  Lambda_2(h;X),  S(h);
打印  sum w B,  sum w Lambda_2,  X*sum w S,  以及各项比值.
"""
import numpy as np

X = 10 ** 6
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
A = float(np.dot(c, c))

C2 = 0.6601618158468696
def S(h):
    if h % 2:
        return 0.0
    r = 2 * C2
    n = h; p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            if p > 2:
                r *= (p - 1) / (p - 2)
        p += 1
    if n > 2:
        r *= (n - 1) / (n - 2)
    return r

eta = 1.0 / np.log(X)
H = 600
hs = np.arange(1, H + 1)
w = eta * np.sinc(eta * hs) ** 2   # np.sinc(x)=sin(pi x)/(pi x)

SW = 0.0; SWB = 0.0; SWL = 0.0; SWS = 0.0
rows = []
for h in hs:
    if h >= X:
        break
    L2 = float(np.dot(lam[:X - h], lam[h:X]))
    Bh = float(np.dot(c[:X - h], c[h:X]))
    sh = S(h)
    ww = float(w[h - 1])
    SWB += ww * Bh; SWL += ww * L2; SWS += ww * sh; SW += ww
    if h in (1, 2, 10, 100, 200, 400, 600):
        rows.append((h, Bh, L2, sh, ww))

print(f'X={X}  eta={eta:.5f}  H={H}')
print(f'A                = {A:16.4f}')
print(f'eta*A            = {eta*A:16.4f}')
print(f'sum w            = {SW:16.6f}')
print(f'sum w S          = {SWS:16.6f}')
print(f'sum w Lam2       = {SWL:16.4f}')
print(f'X * sum w S      = {X*SWS:16.4f}')
print(f'sum w B          = {SWB:16.4f}')
print(f'eta A + 2 sum wB = {eta*A + 2*SWB:16.4f}')
print(f'ratio  sum w Lam2 / (X sum wS) = {SWL/(X*SWS):.4f}   (needed <= 1+eps)')
print(f'ratio  sum w B     / (X sum wS) = {SWB/(X*SWS):.4f}')
print(f'ratio 4X sum wS / sum w B = {4*X*SWS/SWB:.4f}')
print()
print('   h        B(h)        Lam2(h)      S(h)          w(h)')
for h, Bh, L2, sh, ww in rows:
    print(f'{h:5d} {Bh:14.4f} {L2:14.4f} {sh:12.4f} {ww:12.6f}')
