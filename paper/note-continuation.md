# A note on `D(s)=\sum_{d\ \mathrm{odd\ sqfree}}g(d)d^{-s}`

(v2, 2027-01-01; supports `paper/stage1-report.md` §5.4.46)

`g(d)=\prod_{p\mid d}\frac1{p-2}` (`g(1)=1`), `h(p)=\frac p{p-2}=1+\frac2{p-2}`, `C_2=0.66016...`.

## 1. The continuation

**Theorem.** For `\mathrm{Re}\,s>0`,

```text
D(s)=\prod_{p>2}\Big(1+\frac{h(p)}{p^{1+s}}\Big)
    =\frac{\zeta(1+s)}{\zeta(2+2s)}\cdot\frac1{1+2^{-1-s}}\cdot\Pi(s),
\qquad \Pi(s)=\prod_{p>2}\big(1+\delta_p(s)\big),
```

where

```text
\delta_p(s)=\frac{p^{-1-s}(h(p)-1)}{1+p^{-1-s}}=\frac{2p^{-1-s}}{(p-2)(1+p^{-1-s})}=O\big(p^{-2-\sigma}\big)\quad(\sigma=\mathrm{Re}\,s).
```

Hence `\Pi` converges absolutely, and is analytic, in `\mathrm{Re}\,s>-1` (`|p^{-1-s}|<1` there), and
`D` extends meromorphically to `\mathrm{Re}\,s>-1`; in `\mathrm{Re}\,s>-\frac12` its only singularity is the simple pole at `s=0`.

*Proof.* For `\mathrm{Re}\,s>0` the Euler product converges absolutely. Pointwise

```text
1+\frac{h(p)}{p^{1+s}}=(1+p^{-1-s})(1+\delta_p(s)),
```

and `\prod_{p>2}(1+p^{-1-s})=\zeta(1+s)/\zeta(2+2s)\cdot(1+2^{-1-s})^{-1}` because `\prod_p(1+p^{-w})=\zeta(w)/\zeta(2w)`.
For `\sigma>-1`: `|\delta_p|\le 2p^{-1-\sigma}/((p-2)(1-p^{-1-\sigma}))\ll p^{-2-\sigma}` and the product converges.
In `\mathrm{Re}\,s>-\frac12` we have `\mathrm{Re}(2+2s)>1`, so `1/\zeta(2+2s)` is analytic; `\zeta(1+s)` is analytic except
at `s=0`, and `1+2^{-1-s}\neq0` (its zeros satisfy `\mathrm{Re}\,s=-1`). ∎

**Residue and constant.** `D(s)=c/s+d_0+O(s)` with

```text
c=\frac{2\Pi(0)}{3\zeta(2)}=\frac1{2C_2}=0.75739006...,\qquad
d_0=c\Big[\gamma-2\frac{\zeta'(2)}{\zeta(2)}+\frac{\log2}3+\frac{\Pi'(0)}{\Pi(0)}\Big]=c(\gamma+\log2).
```

Numbers (`p\le2\cdot10^6`): `\Pi(0)=1.86878496`, `2\Pi(0)/(3\zeta(2))=0.75739002`; `d_0/c=\gamma+0.693139` vs `\gamma+\log2=\gamma+0.693147`.

## 1'. The Perron lemma being invoked

**Lemma.** Let `F(s)=\sum_{n\ge1}a_nn^{-s}` converge for `\mathrm{Re}\,s>0`, extend meromorphically to
`\mathrm{Re}\,s\ge-\delta` (`\delta>0`) with the only singularity there a simple pole at `s=0` of residue `c` and
`F(s)=c/s+d_0+O(1)` near `0`, and satisfy `|F(s)|\ll|t|^A` on that half-plane for large `|t|`. Then for every
`0<\delta'<\delta`

```text
\sum_{n\le x}a_n=c\log x+d_0+O(x^{-\delta'}).
```

*Sketch.* Perron's formula `\frac1{2\pi i}\int_{\sigma_0-iT}^{\sigma_0+iT}F(s)x^s\frac{ds}{s}` (`\sigma_0=1`), shift the line
to `\mathrm{Re}\,s=-\delta'`; the residue at `s=0` is `c\log x+d_0`; the remaining integral is `O(x^{-\delta'}T^{A})` plus the
standard horizontal/truncation errors `\ll x^{1+\sigma_0}T^{-1}` and `\ll x^{-\delta'}T^{-1}` (since `|a_n|\le...` is not
needed separately: one takes `T` large, e.g. `T\to\infty` with the usual `O(x^{-\delta'})` bookkeeping). ∎

We apply this with `\delta=\frac12` (indeed `D` is analytic on `\mathrm{Re}\,s>-\frac12` except `s=0`).

## 2. Consequence (power saving)

With Perron's formula and the vertical line `\mathrm{Re}\,s=-\delta`, `0<\delta<\frac12` (polynomial growth of `\zeta(1+s)`
on the line, `\Pi` bounded there):

```text
\sum_{d\le x}g(d)=c\log x+c_1+O(x^{-\delta})\qquad(\text{any }\delta<\tfrac12),\quad c_1=c(\gamma+\log2)=\frac{\gamma+\log2}{2C_2}.
```

And by Abel summation `\sum_{d>D}\frac{g(d)}{d}=\frac cD+O(D^{-1-\delta})`, i.e.
`\varepsilon(t):=\sum_{d\le t}\frac{g(d)}d-\frac1{C_2}=-\frac ct+O(t^{-1-\delta})`.

## 3. Where it is used

`\kappa=1`: with `D_0=1/(2\xi)` and `\varepsilon` as above,

```text
\mathrm{tail}:=\sum_{d>D_0}w_d\{2\xi d\}=C_2\Big[\sum_{k\le K}\varepsilon(kD_0)-2\xi\int_{D_0}^{KD_0}\varepsilon\Big]
=\xi(1-\gamma)+O(\xi^{1+\delta}),
```

so `\langle\{2\xi d\}\rangle\to1-\gamma`, `A(\xi)=2\pi\xi[\log(1/\xi)+1+o(1)]`, and
`R(X,\xi)=2\xi X\log(X\xi)-4\xi X+o(\xi X)` (`\kappa=1+O(\xi^{1/2-\varepsilon})`).
See `paper/stage1-report.md` §5.4.42 and §5.4.46; numerical checks in §5.4.46.

**This does not prove Goldbach.** The remaining gap is `(L1)` (averaged twin primes at `H=\log X`) / the parity barrier.
