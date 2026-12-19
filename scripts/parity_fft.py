"""Full-range confirmation of the parity theorem via FFT convolution.

The paper's identity is  R(n) = (f * f)(2n)  with f the prime indicator, so a single
FFT convolution yields R(n) for *all* n at once.  This is an independent method from
`parity_check.py` (which counts per n), and it also exercises the algebraic form
f * f = f (mod 2) directly.

Usage: python scripts/parity_fft.py --max-n 2000000
"""

from __future__ import annotations

import argparse

import numpy as np


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-n", type=int, default=2_000_000)
    args = ap.parse_args()
    X = args.max_n

    # prime indicator up to 2X
    lim = 2 * X
    f = np.ones(lim + 1, dtype=np.float64)
    f[:2] = 0.0
    for i in range(2, int(lim**0.5) + 1):
        if f[i]:
            f[i * i :: i] = 0.0

    n_fft = 1 << int(np.ceil(np.log2(2 * lim + 1)))
    F = np.fft.rfft(f, n_fft)
    conv = np.fft.irfft(F * F, n_fft)
    R = np.rint(conv[: lim + 1]).astype(np.int64)

    for i in range(2, int(lim**0.5) + 1):
        if f[i]:
            pass  # already sieved

    ns = np.arange(1, X + 1)
    parity = R[2 * ns] % 2
    expect = (f[ns] > 0).astype(np.int64)
    bad = np.nonzero(parity != expect)[0]
    print(f"max n = {X} (so 2n <= {lim})")
    print(f"parity violations: {bad.size}")
    if bad.size:
        for k in bad[:5]:
            print(f"  n={int(ns[k])} R={int(R[2*ns[k]])} prime(n)={expect[k]}")
    mask = (expect == 0) & (ns >= 4)
    print(f"min R over composite 4 <= n <= {X}: {int(R[2*ns][mask].min())}"
          f" at n={int(ns[mask][np.argmin(R[2*ns][mask])])}")
    print(f"max R: {int(R[2*ns].max())} at n={int(ns[np.argmax(R[2*ns])])}")


if __name__ == "__main__":
    main()
