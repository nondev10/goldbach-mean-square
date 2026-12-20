"""Scale of the per-n Goldbach error with the *corrected* main term (report 7.4(b)).

Naive main term:      M(N)  = 2*C2 * prod_{p|N,p>2}(p-1)/(p-2) * N/log^2 N
Corrected model:      r2(N) ~ M(N) * (1 + C/log N)

Fitting a single constant c in r2 ~ c*M leaves a systematic +O(1/log N) drift inside the
residual, which inflates its standard deviation by roughly a factor 3 (a mistake of mine,
report 7.1 #6).  Fitting C in the 1/log N model removes it.

Output: fitted C, and per-decade std(E), std(E)/sqrt(N), std(E)/mean(M).
The claim the report makes is that std(E)/sqrt(N) stays bounded (the GRH scale) while
std(E)/mean(M) decays like log^2 N / sqrt(N).

Usage:  python scripts/mainterm.py [nmax]
"""
import sys
import math

import numpy as np

import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shortint import r2_all, main_term


def main(nmax=2000000):
    r, bs = r2_all(nmax)
    M = main_term(nmax, bs)
    even = np.arange(2, nmax + 1, 2)      # r[even] counts reps of 2*even
    re = r[even].astype(np.float64)
    Me = M[even - 1]
    N = 2.0 * even
    L = np.log(N)
    x = Me / L
    C = float(((re - Me) * x).sum() / (x * x).sum())
    print(f"nmax = {nmax};  fitted C = {C:.4f}   (r2 = M*(1 + C/log N))")
    print(f"{'N window':>22} {'std(E)':>10} {'std/sqrtN':>10} {'std/meanM':>10}")
    for lo, hi in ((10**3, 10**4), (10**4, 10**5), (10**5, 10**6), (10**6, 2 * 10**6)):
        m = (even >= lo) & (even <= hi)
        if not m.any():
            continue
        E = re[m] - Me[m] * (1.0 + C / L[m])
        print(f"{f'{lo}-{hi}':>22} {E.std():10.2f} {E.std() / math.sqrt(2 * hi):10.4f} "
              f"{E.std() / Me[m].mean() * 100:9.2f}%")
    return 0


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 2000000))
