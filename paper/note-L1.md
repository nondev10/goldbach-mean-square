# A note on `(L1)` — the last wall of the v2 route

(v2, 2027-01-01, round 18)

## Statement

`\xi=1/(c\log X)`, `B(h)=\sum_{m\le X-h}(\Lambda(m)-1)(\Lambda(m+h)-1)`, `E(h)=B(h)-X(S(h)-1)`,
`S(h)=2C_2\prod_{p\mid h,\,p>2}(1+\frac1{p-2})` for even `h`, `S(h)=0` for odd `h`. Then

```text
(L1)\qquad \sum_{h\le X}\frac{\sin(2\pi\xi h)}{h}\,E(h)=o(X).
```

`(L1)` (plus the elementary `(L2)`, `\Delta_{\rm even}(H)=O(\log H)`) implies `R(X,\xi)=2\xi X\log(X\xi)(1+o(1))`
(report §5.4.37, Thm 37.2) — i.e. the Languasco–Perelli asymptotic `R\sim 2X\xi\log(X\xi)` on the whole range
`\xi\ge1/(c\log X)`.

## What is known / proved (unconditional)

Nothing on this sum: as the erratum §5.4.22 of the report records, both ranges are hard.

* `h \lesssim 1/\xi \asymp \log X`: this range contains `h=2`, i.e. `E(2)=\Lambda_2(2;X)-XS(2)` — the twin-prime
  sum. Its asymptotic is the "short-gap prime pairs `=X c\log X+o(X)`" statement (average over `h\le c\log X`),
  weaker than twin primes but far beyond current technology (Maynard gives only lower bounds).
* `h\le X^{1/2-\varepsilon}`: a "twin-average BDH" of the shape `\sum_{\delta\le H}|E(\delta)|\ll XH L^{-C}`
  would, with `H=\log^A X`, imply `|E(2)|\le X L^{A-C}` and hence twin primes. So that average must be false
  (or at least cannot hold in that range) — the erratum §5.4.22.
* `X^{1/2}<h\le X`: no unconditional theorem (the wall).

## Why the obvious shortcuts fail (round 18)

* Abel summation from a bound `|F(M)|\le \omega(M) XM`, `F(M)=\sum_{h\le M}E(h)`: the resulting bound is
  `O(\xi X\sum_{M\le X}\omega(M))`; to get `o(X)` one needs `\sum_{M\le X}\omega(M)=o(1/\xi)=o(\log X)`,
  i.e. an *average* `\omega` of size `o(\log X/X)` (ATTACK-LOG §34). Mikawa's range only gives `\omega\to0`.
* Mikawa–Perelli–Pintz's "for all but `O(H L^{-A})` `h`": the exceptions' `1/h`-weight is at most `\log K`,
  no `L^{-A}` factor ⇒ the exceptional contribution is `O(X\log^2 X)` (ATTACK-LOG §35).
* Cauchy–Schwarz: `|\sum w E|\le(\sum E^2)^{1/2}(\sum w^2)^{1/2}`; numerically `\sum_{h\le X}E(h)^2\asymp X^3`
  (`\mathrm{rms}\asymp X`), so this gives `O(X)`, not `o(X)` (§5.4.49).

## Numerical shape (X = 10^5 … 5·10^6)

* `\sum wE/X=-0.0090,-0.0047,-0.0043,-0.0039,+0.0028,+0.0014,+0.0040` (`X=10^5..7\cdot10^6`;`+0.0020,+0.0005` 为 `6,7\cdot10^6`) → consistent with `(L1)`
  but no visible decay of the ratio (it sits at `\pm0.004`), so numerics neither prove nor refute `o(X)`.
* The sum is concentrated on `h\lesssim1/\xi`: block `[1,100]` gives the whole value, every other block is
  `\le4\cdot10^{-5}` (§5.4.49); partial sums saturate by `H\approx 1/\xi`.
* `\max_M |F(M)|/(XM)` per decade drops from `2\cdot10^{-3}` to `1.6\cdot10^{-6}` at `M=X`.

## What would break the wall

A bound (or cancellation) for `\sum_{h>c\log X}w(h)E(h)` — the tail is numerically negligible but there is no
theorem saying it is small. Equivalently an averaged twin-prime theorem on the range `h \gtrsim \log X` with the
`1/h` weight; the `1/h` weight is exactly what makes the "almost all `h`" theorems insufficient.
