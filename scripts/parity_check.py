"""Numerical confirmation of the parity theorem for Goldbach partitions.

Theorem (v2, `Goldbach/Partners.lean`, paper Theorem 3.3):
    for every n >= 1, the number r(n) = #{p : p and 2n - p are both prime}
    satisfies r(n) = 1 (mod 2) if and only if n is prime.

This script checks that statement on a full range and on samples far beyond it.
It is evidence, not proof; the proof is the involution p |-> 2n - p.
"""

from __future__ import annotations

import argparse

import numpy as np


def sieve(limit: int) -> np.ndarray:
    s = np.ones(limit + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(limit**0.5) + 1):
        if s[i]:
            s[i * i :: i] = False
    return s


def r_of_n(s: np.ndarray, primes: np.ndarray, n: int) -> int:
    """Full-range count R(n) = #{p <= 2n : p and 2n - p are both prime}.

    This is the quantity the involution acts on: it is `allPartners n` in
    `Goldbach/Partners.lean`.  The half-range count is (R + [n prime]) / 2.
    """
    ps = primes[primes <= 2 * n]
    return int(s[2 * n - ps].sum())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", type=int, default=100000)
    ap.add_argument("--seed-limit", type=int, default=100000000)
    ap.add_argument("--samples", type=int, default=2000)
    args = ap.parse_args()

    # ---- full range check
    s_full = sieve(2 * args.full + 2)
    primes_full = np.nonzero(s_full)[0]
    bad = []
    rmax = (0, 0)
    for n in range(1, args.full + 1):
        r = r_of_n(s_full, primes_full, n)
        if r % 2 != (1 if s_full[n] else 0):
            bad.append((n, r, bool(s_full[n])))
        if r > rmax[0]:
            rmax = (r, n)
    print(f"full range 1..{args.full}: parity violations = {len(bad)}")
    comp_min = min(((r_of_n(s_full, primes_full, n), n) for n in range(4, args.full + 1)
                    if not s_full[n]), default=(0, 0))
    print(f"  min R(n) over composite n: {comp_min[0]} at n = {comp_min[1]} (2n = {2 * comp_min[1]})")
    if bad:
        print("  first violations:", bad[:5])
    print(f"  max r(n) = {rmax[0]} at n = {rmax[1]} (i.e. 2n = {2 * rmax[1]})")

    # ---- sampled check far beyond
    rng = np.random.default_rng(20261219)
    s_big = sieve(args.seed_limit)
    primes_big = np.nonzero(s_big)[0]
    bad2 = 0
    for _ in range(args.samples):
        n = int(rng.integers(2, args.seed_limit // 2))
        r = r_of_n(s_big, primes_big, n)
        if r % 2 != (1 if s_big[n] else 0):
            bad2 += 1
            print(f"  VIOLATION at n={n}: r={r}, n prime={bool(s_big[n])}")
    print(f"samples up to 2n <= {args.seed_limit}: {args.samples} draws, violations = {bad2}")


if __name__ == "__main__":
    main()
