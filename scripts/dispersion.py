"""Numeric probe of the dispersion step behind the conditional density theorem.

With r(n) = R(n) and the Hardy-Littlewood main term

    M(n) = S(n) * 2n / log^2(2n),      S(n) = 2*Pi2 * prod_{p|n, p>2} (p-1)/(p-2),

the conditional route to a positive proportion of representable even numbers is

    sum_{n<=x} (r(n) - M(n))^2  <<  x^3 / log^4 x        (dispersion + BV)
 => sum_{n<=x} r(n)^2 <= C (sum_{n<=x} r(n))^2 / x
 => #{n<=x : r(n) >= 1} >= x/C.

This script measures the two ratios that decide whether that route is numerically
sane:

    R1 = sum (r - M)^2 / sum M^2        (should decay)
    R2 = sum r^2 / ((sum r)^2 / x)      (should stay bounded)

r(n) is obtained by FFT self-convolution of the prime indicator, so x = 1e6 is
cheap.
"""
import sys
import numpy as np


def sieve(n):
    bs = np.ones(n + 1, dtype=bool)
    bs[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = False
    return bs


def main(limit=100000):
    two_x = 2 * limit
    bs = sieve(two_x)
    ind = bs.astype(np.float64)
    size = 1
    while size < len(ind) * 2:
        size *= 2
    f = np.fft.rfft(ind, size)
    conv = np.fft.irfft(f * f, size)
    r = np.zeros(limit + 1, dtype=np.int64)
    for n in range(1, limit + 1):
        r[n] = int(round(conv[2 * n]))

    # singular series S(n)
    P2 = 0.6601618158468696
    S = np.full(limit + 1, 2 * P2)
    for p in range(3, limit + 1, 2):
        if bs[p]:
            for m in range(p, limit + 1, p):
                S[m] *= (p - 1) / (p - 2)

    n_arr = np.arange(1, limit + 1, dtype=np.float64)
    M = S[1:] * n_arr * 2.0 / np.log(2.0 * n_arr) ** 2

    rv = r[1:].astype(np.float64)
    s2 = float(np.sum(rv * rv))
    s1 = float(np.sum(rv))
    e2 = float(np.sum((rv - M) ** 2))
    m2 = float(np.sum(M * M))
    print(f"x            = {limit}")
    print(f"sum r        = {s1:.4e}")
    print(f"sum r^2      = {s2:.4e}")
    print(f"sum M^2      = {m2:.4e}")
    print(f"R1 = E/M     = {e2/m2:.4f}   (decays if the dispersion step is real)")
    print(f"R2 = s2/(s1^2/x) = {s2/(s1*s1/limit):.4f}   (bounded => density bound holds)")
    print(f"CS density bound = {s1*s1/s2:.1f}  vs  true G = {int(np.sum(rv>0))}")
    return 0


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 100000))
