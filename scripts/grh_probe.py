"""Independent, falsifiable numerical probe of GRH for real Dirichlet characters.

GRH for a real primitive character chi mod q implies, for x >= 2,

    |psi(x, chi)| = |sum_{n<=x} chi(n) Lambda(n)| << sqrt(x) log^2(q x).

We compute psi(x, chi) exactly from a von Mangoldt table and report
max_{x<=X} |psi(x,chi)| / (sqrt(x) log^2(qx)).  A failure at accessible height would
be decisive evidence against GRH; a pass is only evidence for it.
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


def jacobi(a, n):
    """Jacobi symbol (a/n) for odd n >= 1."""
    assert n > 0 and n % 2 == 1
    a %= n
    result = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def real_char_odd(d):
    """chi_d(n) = (d/n) for odd d (Kronecker symbol via Jacobi)."""
    def chi(n):
        if n == 0:
            return 0
        if n % 2 == 0:
            if d % 2 == 0:
                raise ValueError("only odd d here")
            return jacobi(d, 1) if False else _even_place(d, n)
        return jacobi(d % n if n else 0, n)
    def _even_place(d, n):
        # (d/n) for even n with d odd: Kronecker symbol, n = 2^k m
        k = 0
        m = n
        while m > 0 and m % 2 == 0:
            m //= 2
            k += 1
        val = jacobi(d, m) if m > 1 else 1
        if d % 8 in (3, 5):
            val = -val if k % 2 else val
        return val
    return chi


def chi_mod4(n):
    return 0 if n % 2 == 0 else (1 if n % 4 == 1 else -1)


def chi_mod8(n):
    if n % 2 == 0:
        return 0
    r = n % 8
    return 1 if r in (1, 7) else -1


def chi_mod12(n):
    r = n % 12
    if r in (1, 11):
        return 1
    if r in (5, 7):
        return -1
    return 0


def chi_mod5(n):
    r = n % 5
    if r == 0:
        return 0
    return 1 if r in (1, 4) else -1


def main(n=200000):
    lam = von_mangoldt(n)
    chars = {
        "chi_-3": real_char_odd(-3),
        "chi_5": chi_mod5,
        "chi_-4": chi_mod4,
        "chi_8": chi_mod8,
        "chi_12": chi_mod12,
        "chi_-7": real_char_odd(-7),
        "chi_13": real_char_odd(13),
        "chi_17": real_char_odd(17),
    }
    qs = {"chi_-3": 3, "chi_5": 5, "chi_-4": 4, "chi_8": 8, "chi_12": 12,
          "chi_-7": 7, "chi_13": 13, "chi_17": 17}
    print(f"n = {n}   ratio = |psi(x,chi)| / (sqrt(x) log^2(qx))")
    print(f"{'char':9s} {'q':>3s} {'max x>=100':>11s} {'max x>=1e4':>11s} {'max all x':>10s}")
    for name, f in chars.items():
        q = qs[name]
        chi = np.array([f(i) for i in range(n + 1)], dtype=np.float64)
        psi = np.cumsum(chi * lam)
        xv = np.arange(n + 1, dtype=np.float64)[2:]
        ratio = np.abs(psi[2:]) / (np.sqrt(xv) * np.log(q * xv) ** 2)
        def mx(lo):
            sel = xv >= lo
            return float(ratio[sel].max()) if sel.any() else float("nan")
        print(f"{name:9s} {q:3d} {mx(100):11.4f} {mx(10000):11.4f} {float(ratio.max()):10.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 200000))
