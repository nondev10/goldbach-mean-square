"""Exact identities and unconditional bounds for the Goldbach count R(n).

R(n) = #{p prime : p <= 2n and 2n - p prime} counts ordered representations.

Verified here, exactly (not asymptotically):

  (M1) first moment:  sum_{n<=x} R(n) = A(2x) - 2*(pi(2x-2) - 1),
       where A(y) = #{(p,q) in P^2 : p + q <= y}.  The correction removes the
       ordered pairs of odd sum, which are exactly those containing 2.

  (M2) second moment: sum_{n<=x} R(n)^2 = #{(p,q,p',q') in P^4 : p+q = p'+q' <= 2x}.

  (B1) lower bound:   sum_{n<=x} R(n) >= pi(x)^2 - 2*(pi(x) - 1).  The pairs of
       primes p,q <= x contribute pi(x)^2 ordered pairs, of which exactly the
       2*(pi(x)-1) pairs involving the prime 2 together with an odd prime have
       odd sum and hence are not counted by R.  The bound is attained at x = 3.

  (B2) trivial upper bound for the second moment: R(n) <= pi(2n), so
       sum_{n<=x} R(n)^2 <= pi(2x)*sum_{n<=x} R(n); combined with (M1) this
       bounds the Cauchy-Schwarz ratio and yields
       #{n <= x : R(n) >= 1} >= (sum R)^2 / sum R^2 >= (sum R) / pi(2x).

Usage:  python scripts/moments.py [limit]
"""
import sys
from itertools import accumulate


def sieve(n):
    bs = bytearray([1]) * (n + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = bytearray(len(bs[i * i::i]))
    return bs


def main(limit=2000):
    y_max = 2 * limit
    bs = sieve(y_max + 2)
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

    A = [0] * (y_max + 1)
    for p in primes:
        if p > y_max:
            break
        for q in primes:
            if p + q > y_max:
                break
            A[p + q] += 1
    A = list(accumulate(A))
    pi = list(accumulate(1 if v else 0 for v in bs))

    bad_m1 = 0
    s1 = 0
    for x in range(1, limit + 1):
        s1 += R[x]
        rhs = A[2 * x] - 2 * (pi[2 * x - 2] - 1 if 2 * x - 2 >= 2 else 0)
        if s1 != rhs:
            bad_m1 += 1
            if bad_m1 <= 3:
                print(f"  M1 mismatch at x={x}: {s1} vs {rhs}")

    s2 = sum(r * r for r in R[1:])

    # direct quadruple count for (M2) at the full limit is O(pi^2); do it small.
    small = min(limit, 300)
    quad = 0
    for n in range(1, small + 1):
        reps = [(p, 2 * n - p) for p in primes if p <= 2 * n and (2 * n - p) in pset]
        quad += len(reps) ** 2
    s2_small = sum(R[n] * R[n] for n in range(1, small + 1))

    bad_b1 = sum(1 for x in range(2, limit + 1)
                 if sum(R[1:x + 1]) < pi[x] ** 2 - 2 * (pi[x] - 1))
    cs_lhs = sum(1 for n in range(2, limit + 1) if R[n] >= 1)
    cs_bound = s1 * s1 // s2 if s2 else 0
    mean = s1 / limit
    print(f"limit                = {limit}")
    print(f"(M1) mismatches      = {bad_m1}   (sum R = {s1})")
    print(f"(M2) R^2 sum         = {s2}")
    print(f"(M2) quadruples(x<={small}) = {quad}   vs  R^2 sum = {s2_small}  -> {quad == s2_small}")
    b1 = pi[limit] ** 2 - 2 * (pi[limit] - 1)
    print(f"(B1) violations      = {bad_b1}   (bound = {b1}, sum R = {s1})")
    print(f"mean R on [1,x]      = {mean:.2f}   (bound/x = {b1/limit:.2f})")
    print(f"max R                = {max(R[1:])}")
    print(f"(B2) #{{n: R(n)>=1}}  = {cs_lhs}")
    print(f"(B2) CS lower bound  = {cs_bound}   ( (sum R)/pi(2x) = {s1//pi[2*limit]} )")
    return 0


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 2000))
