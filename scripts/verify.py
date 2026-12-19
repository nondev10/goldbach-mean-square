"""Independent cross-check for the Lean development in this repository.

Two jobs, kept strictly separate:

1.  `--exact` mode re-implements, in Python, *exactly* the definitions of
    `Goldbach/Basic.lean` and `Goldbach/Compute.lean` (trial division over the
    full range, witness search from 2 upwards, half range only) and checks the
    same predicate that `goldbachCheck` evaluates.  This is the mode whose output
    can be compared against `goldbach_up_to` in `Goldbach/Verified.lean`.

2.  `--sieve` mode verifies the number-theoretic claim far beyond what the
    formal proof attempts, using an Eratosthenes sieve.  It is *evidence*, not a
    theorem: nothing in Lean depends on it.

Usage:
    python scripts/verify.py exact --limit 20000
    python scripts/verify.py sieve --limit 100000000
"""

from __future__ import annotations

import argparse
import functools
import hashlib
import sys


# ---------------------------------------------------------------- Lean mirrors

@functools.lru_cache(maxsize=None)
def is_prime_lean(n: int) -> bool:
    """Mirror of `Goldbach.IsPrime` / `Goldbach.isPrimeB` (trial division, 2 <= m < n)."""
    if n < 2:
        return False
    for m in range(2, n):
        if n % m == 0:
            return False
    return True


def goldbach_witness(n: int) -> tuple[int, int] | None:
    """Mirror of `Goldbach.goldbachWitness`: search p = 2, 3, ..., n."""
    for p in range(2, n + 1):
        if is_prime_lean(p) and is_prime_lean(2 * n - p):
            return (p, 2 * n - p)
    return None


def goldbach_check(limit: int) -> tuple[bool, int, list[tuple[int, int, int]]]:
    """Mirror of `Goldbach.goldbachCheck limit`, returning failures and a witness table."""
    failures = []
    table = []
    for n in range(2, limit + 1):
        w = goldbach_witness(n)
        if w is None:
            failures.append((n, 2 * n))
        elif n <= 200:
            table.append((n, w[0], w[1]))
    return (not failures, limit, table)


# ---------------------------------------------------------------- sieve mode

def sieve(limit: int) -> bytearray:
    """Eratosthenes sieve; `s[i] == 1` iff `i` is prime, for `i <= limit`."""
    s = bytearray([1]) * (limit + 1)
    s[0] = 0
    if limit >= 1:
        s[1] = 0
    i = 2
    while i * i <= limit:
        if s[i]:
            s[i * i :: i] = bytearray(len(range(i * i, limit + 1, i)))
        i += 1
    return s


def sieve_verify(limit: int) -> tuple[int, int, int, str]:
    """Verify every even `2n <= limit` is a sum of two primes; return statistics."""
    s = sieve(limit)
    primes = [i for i in range(2, limit + 1) if s[i]]
    worst = (0, 0)   # (number of trials needed, 2n)
    total = 0
    h = hashlib.sha256()
    for n in range(2, limit // 2 + 1):
        e = 2 * n
        trials = 0
        found = False
        for p in primes:
            if p > n:
                break
            trials += 1
            if s[e - p]:
                found = True
                h.update(f"{e}:{p}\n".encode())
                break
        if not found:
            raise SystemExit(f"COUNTEREXAMPLE: {e}")
        total += trials
        if trials > worst[0]:
            worst = (trials, e)
    return (limit, len(primes), total, worst[1], h.hexdigest()[:16])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["exact", "sieve"])
    ap.add_argument("--limit", type=int, default=20000)
    args = ap.parse_args()

    if args.mode == "exact":
        ok, limit, table = goldbach_check(args.limit)
        print(f"exact-mirror limit={limit} ok={ok}")
        print("first rows (n, p, q):")
        for row in table[:25]:
            print(f"  {row[0]:3d} -> {row[1]:3d} + {row[2]:3d}")
        if not ok:
            sys.exit(1)
    else:
        limit, nprimes, total, worst_e, digest = sieve_verify(args.limit)
        print(f"sieve limit={limit}")
        print(f"primes up to limit: {nprimes}")
        print(f"total witness trials: {total}")
        print(f"worst case: 2n={worst_e}")
        print(f"witness-table sha256 (first 16): {digest}")


if __name__ == "__main__":
    main()
