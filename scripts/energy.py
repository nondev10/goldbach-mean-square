"""The second moment of R, written as an energy over prime differences.

For a shift d let
    P_d = { p prime : p + d is prime, p, p+d <= 2x }.
Then, exactly,
    sum_{n<=x} R(n)^2
      = sum_{d in Z} #{(p,r) in P_d x P_d :
                        r + d >= 2,  p + r + d <= 2x,  p + r + d even}.

All three side conditions matter.  Dropping `even` inflates the count (at x=12
it gives 165 instead of 137), because the common sum p+q of a pair of
representations is 2n and therefore even; the prime 2 is the only one that can
pair with an odd prime there.

Reason: a pair of representations of the same 2n is a quadruple
(p,q,p',q') of primes with p+q = p'+q' <= 2x; putting d = p' - p gives
q' = q - d, so the quadruple is determined by (p,q,d) with p, p+d, q, q-d
prime.  Regrouping by d turns the count into the displayed energy.

This script checks the identity exactly, and reports the size of the support
(the number of shifts that occur at all), which is the quantity one would have
to control to beat the trivial second-moment bound.
"""
import sys
from collections import defaultdict


def sieve(n):
    bs = bytearray([1]) * (n + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = bytearray(len(bs[i * i::i]))
    return bs


def main(limit=400):
    ymax = 2 * limit
    bs = sieve(ymax + 1)
    primes = [i for i, v in enumerate(bs) if v]
    pset = set(primes)

    R = [0] * (limit + 1)
    for n in range(1, limit + 1):
        c = 0
        for p in primes:
            if p > 2 * n:
                break
            if (2 * n - p) in pset:
                c += 1
        R[n] = c
    s2 = sum(r * r for r in R[1:])

    total = 0
    support = 0
    for d in range(-ymax, ymax + 1):
        Pd = [p for p in primes
              if p <= ymax and 0 <= p + d <= ymax and (p + d) in pset]
        if not Pd:
            continue
        support += 1
        c = 0
        for p in Pd:
            for r in Pd:
                if p + r + d > ymax:
                    break
                if r + d >= 2 and (p + r + d) % 2 == 0:
                    c += 1
        total += c

    print(f"x                     = {limit}")
    print(f"sum R(n)^2            = {s2}")
    print(f"sum_d |{{(p,r) in P_d^2 : r+d>=2, p+r+d<=2x, even}}| = {total}")
    print(f"match                 = {s2 == total}")
    print(f"#shifts with P_d != 0 = {support}  (out of {2*ymax+1})")
    return 0


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 400))
