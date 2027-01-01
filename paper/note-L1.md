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

* `h\le 1/\xi\asymp\log X`: pointwise circle method gives `E(h)=O(X L^{-C})` ⇒ this part is `o(X)`.
* `h\le X^{1/2-\varepsilon}`: Bombieri–Vinogradov / Barban–Davenport–Halberstadt give the dyadic sums; this part is `o(X)` (§5.4.17).
* `X^{1/2}<h\le X`: no unconditional theorem (this is the wall).

## Why the obvious shortcuts fail (round 18)

* Abel summation from a bound `|F(M)|\le \omega(M) XM`, `F(M)=\sum_{h\le M}E(h)`: the resulting bound is
  `O(\xi X\sum_{M\le X}\omega(M))`; to get `o(X)` one needs `\sum_{M\le X}\omega(M)=o(1/\xi)=o(\log X)`,
  i.e. an *average* `\omega` of size `o(\log X/X)` (ATTACK-LOG §34). Mikawa's range only gives `\omega\to0`.
* Mikawa–Perelli–Pintz's "for all but `O(H L^{-A})` `h`": the exceptions' `1/h`-weight is at most `\log K`,
  no `L^{-A}` factor ⇒ the exceptional contribution is `O(X\log^2 X)` (ATTACK-LOG §35).
* Cauchy–Schwarz: `|\sum w E|\le(\sum E^2)^{1/2}(\sum w^2)^{1/2}`; numerically `\sum_{h\le X}E(h)^2\asymp X^3`
  (`\mathrm{rms}\asymp X`), so this gives `O(X)`, not `o(X)` (§5.4.49).

## Numerical shape (X = 10^5 … 3·10^6)

* `\sum wE/X=-0.0090,-0.0047,-0.0043,-0.0039,+0.0028,+0.0014` → `(L1)` holds numerically.
* The sum is concentrated on `h\lesssim1/\xi`: block `[1,100]` gives the whole value, every other block is
  `\le4\cdot10^{-5}` (§5.4.49); partial sums saturate by `H\approx 1/\xi`.
* `\max_M |F(M)|/(XM)` per decade drops from `2\cdot10^{-3}` to `1.6\cdot10^{-6}` at `M=X`.

## What would break the wall

A bound (or cancellation) for `\sum_{h>c\log X}w(h)E(h)` — the tail is numerically negligible but there is no
theorem saying it is small. Equivalently an averaged twin-prime theorem on the range `h \gtrsim \log X` with the
`1/h` weight; the `1/h` weight is exactly what makes the "almost all `h`" theorems insufficient.
