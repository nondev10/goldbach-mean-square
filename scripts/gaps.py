"""Gaps between consecutive Goldbach numbers, versus the (log x)^2 theorem.

The unconditional theorem (Katai; Montgomery-Vaughan, RH-conditional until RH was
verified) says every interval [X, X + C(log X)^2] contains a Goldbach number, i.e.
g_{n+1} - g_n << (log g_n)^2.  Here we measure the actual maximal gap below X and
compare with log X and (log X)^2, for X up to 1e7.
"""
import sys
import math
import numpy as np


def sieve(n):
    bs = np.ones(n + 1, dtype=bool)
    bs[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = False
    return bs


def main(xmax=10000000):
    bs = sieve(2 * xmax)
    ind = bs.astype(np.float64)
    size = 1
    while size < 2 * len(ind):
        size *= 2
    f = np.fft.rfft(ind, size)
    conv = np.fft.irfft(f * f, size)
    good = []
    for n in range(1, xmax + 1):
        if round(conv[2 * n]) > 0:
            good.append(2 * n)
    gaps = [(good[i + 1] - good[i], good[i]) for i in range(len(good) - 1)]
    mx, where = max(gaps)
    print(f"xmax = {xmax}")
    print(f"#Goldbach numbers <= 2xmax : {len(good)}")
    print(f"max gap                    : {mx} at 2n = {where}")
    print(f"log(where)                 : {math.log(where):.2f}")
    print(f"(log(where))^2             : {math.log(where)**2:.2f}")
    print(f"max gap / log              : {mx/math.log(where):.3f}")
    # top 5 gaps
    for g, at in sorted(gaps, reverse=True)[:5]:
        print(f"   gap {g:4d} at 2n = {at:9d}  (log = {math.log(at):5.2f})")
    return 0


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 10000000))
