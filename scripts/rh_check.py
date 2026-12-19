"""Numerical sanity check of an RH-equivalent statement on the Goldbach side.

Nguyen (arXiv:2409.13368, Thm 1.4): for fixed k >= 2,
    RH  <=>  S_k(X) = X^k/k! + O_k(X^{k-1/2+eps}),
where S_k(X) = sum_{n<=X} sum_{m_1+...+m_k=n} Lambda(m_1)...Lambda(m_k).

RH is now machine-verified, so this predictor must hold.  We compute S_2 and S_3
exactly from a von Mangoldt table and report err(X)/X^{k-1/2}, which under RH grows
at most like a power of log X.  Evidence only: finite X cannot verify an
asymptotic statement.
"""
import sys
import math
import numpy as np


def von_mangoldt(n):
    lam = np.zeros(n + 1, dtype=np.float64)
    is_prime = np.ones(n + 1, dtype=bool)
    is_prime[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            is_prime[i * i::i] = False
    for p in np.nonzero(is_prime)[0]:
        lp = math.log(p)
        pk = int(p)
        while pk <= n:
            lam[pk] = lp
            pk *= int(p)
    return lam


def main(xmax=200000, k_max=3):
    lam = von_mangoldt(xmax)
    # S_k(X) = sum_{s<=X} (Lambda^{*k})(s), obtained by FFT convolution
    size = 1
    while size < (k_max + 1) * xmax:
        size *= 2
    f = np.fft.rfft(lam, size)
    for k in range(2, k_max + 1):
        conv = np.fft.irfft(f ** k, size)
        S = np.cumsum(conv[: xmax + 1])
        for X in (1000, 5000, 20000, 100000):
            if X > xmax:
                continue
            main_term = X ** k / math.factorial(k)
            err = abs(S[X] - main_term)
            print(f"k={k} X={X:7d}  S_{k}={S[X]:14.6e}  X^{k}/{math.factorial(k)}={main_term:14.6e}  "
                  f"err/X^{k-1/2}={err / X**(k - 0.5):9.4f}  err/X^{k}={err/X**k:.2e}")
    return 0


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 100000))
