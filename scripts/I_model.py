"""Closed-form model for I(xi, N) = int_{|alpha|<=xi} |S_tilde(alpha) - 1/z|^2 dalpha.

From the Mellin residue expansion (report 5.4.2)

    S_tilde(alpha) = 1/s - log(2 pi) - sum_rho Gamma(1-rho) s^{rho-1} + ...

with s = 1/N - 2 pi i alpha, the diagonal of the zero sum dominates, and

    |Gamma(1-rho) s^{rho-1}|^2 = (2 pi / |s|) exp(-2 gamma delta),
        delta = pi/2 - |arg s| = arctan(1/(2 pi alpha N))   (alpha > 0).

Summing over the zeros with N(t) = (t/2 pi) log(t/(2 pi e)) gives, by partial summation,

    sum_gamma exp(-2 gamma delta) = (1/(4 pi delta)) [log(1/(4 pi delta)) - gamma_E] + ...

so the model is

    I(xi) ~ 2 int_0^xi (2 pi/|s|) * (1/(4 pi delta)) [log(1/(4 pi delta)) - gamma_E]_+ dalpha.

The script compares this against a direct FFT computation of I(xi) from the definition.
Measured agreement at N = 2e4: 18.07 vs 18.5 (xi = 1e-3), 609 vs 628 (xi = 1e-2).

Usage:  python scripts/I_model.py [N]
"""
import sys
import math

import numpy as np

GAMMA_E = 0.5772156649015329


def sieve(n):
    bs = np.ones(n + 1, dtype=bool)
    bs[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = False
    return bs


def direct(N, factor=60, bits=23):
    nmax = factor * N
    bs = sieve(nmax)
    lam = np.zeros(nmax + 1)
    for p in np.nonzero(bs)[0]:
        lp = math.log(int(p))
        pk = int(p)
        while pk <= nmax:
            lam[pk] = lp
            pk *= int(p)
    w = lam * np.exp(-np.arange(nmax + 1) / N)
    M = 1 << bits
    S = np.conj(np.fft.fft(w, M))
    al = np.arange(M) / M
    al = np.where(al < 0.5, al, al - 1.0)
    z = 1.0 / N - 2j * math.pi * al
    err = np.abs(S - 1.0 / z) ** 2
    return {xi: float(err[np.abs(al) <= xi].sum() / M) for xi in (1e-3, 1e-2)}


def model(N, xi, points=4001):
    al = np.linspace(1e-12, xi, points)
    s = np.abs(1.0 / N - 2j * math.pi * al)
    delta = np.arctan(1.0 / (2 * math.pi * al * N))
    S = (1.0 / (4 * math.pi * delta)) * (np.log(1.0 / (4 * math.pi * delta)) - GAMMA_E)
    S = np.maximum(S, 0.0)
    return float(2 * np.trapz(2 * math.pi / s * S, al))


def main(N=20000):
    d = direct(N)
    print(f"N = {N}")
    print(f"{'xi':>10} {'direct':>14} {'model':>14} {'ratio':>8}")
    for xi in (1e-3, 1e-2):
        m = model(N, xi)
        print(f"{xi:>10.0e} {d[xi]:>14.4e} {m:>14.4e} {m / d[xi]:>8.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 20000))
