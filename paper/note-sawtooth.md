# Note: `R(X,ξ)` and a sawtooth average

2026-12-31, v2. Self-contained write-up of §5.4.32–§5.4.36 of `stage1-report.md`.

## Setting

`S(α) = Σ_{n≤X} Λ(n) e(nα)`, `T(α) = Σ_{n≤X} e(nα)`, `c(n) = Λ(n) − 1`,
`A = Σ_{n≤X} c(n)² = X log X − 2X + o(X)`,
`R(X,ξ) = ∫_{−ξ}^{ξ} |S − T|² dα`.

Let `S(h) = 2C₂ Π_{p|h, p>2} (p−1)/(p−2)` be the twin-prime singular series (`S(h)=0` for odd `h`) and
`C₂ = 0.66016…`.

## 1. The exact identity (§5.4.16)

```
R(X,ξ) = 2ξA + (2/π) Σ_{h≥1} sin(2πξh) B(h)/h ,
B(h) = Σ_{m≤X−h} c(m) c(m+h) .
```

## 2. The odd part is a closed form (§5.4.32)

For odd `h`, `m` and `m+h` have opposite parity, so the even one is a power of 2:
`Λ₂(h;X) = Σ_{m≤X} Λ(m)Λ(m+h) ≪ (log X)²`. Hence `B(h) = −X(1+o(1))` for odd `h`.

Since `Σ_{h≥1} sin(hθ)/h = (π−θ)/2` and `Σ_{h even} sin(hθ)/h = (π−2θ)/4` (`0<θ<2π`),

```
Σ_{h odd} sin(2πξh)/h = π/4,
```

so the odd part is exactly `−(2/π)(π/4)X = −X/2`:

```
R(X,ξ) = 2ξA − X/2 + S_even(1+o),      S_even = (2/π) Σ_{h even} sin(2πξh) B(h)/h .
```

Numerically (`X=10⁶`, `ξ=3/log X`): `S_odd(2000) = −499 613` vs `−X/2 = −500 000`.

## 3. The singular-series model of the even part (§5.4.32–§5.4.35)

`B(h) ≈ X(S(h)−1)` for even `h`; numerically the model reproduces `S_even` to 1%
(153 277 vs 151 643 at `X=10⁶`, `H=2000`).

**Divisor expansion.** `S(h) = 2C₂ Σ_{d|h, d odd squarefree} g(d)`, `g(d)=Π_{p|d} 1/(p−2)`, hence

```
Σ_{h≤H, even} S(h) sin(2πξh)/h = C₂ Σ_{d≤H, odd sqfree} (g(d)/d) F(⌊H/2d⌋, 4πξd),
F(M,φ) = Σ_{m≤M} sin(mφ)/m .
```

**Weights.** `Σ_{d odd sqfree} g(d)/d = 1/C₂` (because `Π_{p>2}(1 + 1/(p(p−2))) = Π (p−1)²/((p−1)²−1) = 1/C₂`),
so `w_d = C₂ g(d)/d` is a probability distribution on odd squarefree `d` (numerically 1.000000).

**Closed form.**

```
S_even^model = X[ 1/2 + 2ξ − (1/π) A(ξ) ],   A(ξ) = Σ_d w_d {4πξd},
```

and, using also `A = X logX − 2X + o(X)`,

```
R(X,ξ) ≈ 2ξ X log X − 2ξ X − (X/π) A(ξ) .        (★)
```

Numerics: `X=10⁶, ξ=3/logX`: `A(ξ)=2.452`, (★) gives `4.785·10⁶` vs `R=4.779·10⁶`.

## 4. Asymptotics of `A(ξ)` and LP's conjecture (§5.4.36)

`Σ_{d≤D, odd sqfree} g(d) ∼ c log D` with `c = 1/(2C₂) = 0.7574`
(Dirichlet series `D(s)=Π_{p>2}(1+1/((p−2)p^s))`, `lim_{s→0⁺} sD(s) = (1−½)Π_{p>2}(1+1/(p−2))(1−1/p) = 1/(2C₂)`).
Hence `A(ξ) ≈ 4πξ C₂ · (1/(2C₂)) log(1/ξ) = 2πξ log(1/ξ)`.

Comparing (★) with LP's `R ∼ 2ξ X log(Xξ)`:

```
LP  ⟺  A(ξ) = 2πξ ( log(1/ξ) − 1 ) + o(ξ) .
```

The leading coefficient is proved; the constant `−1` is the content. Numerically
`A/(2πξ log(1/ξ)) = 1.20, 1.18, 1.16, 1.15` at `ξ = 0.01, 0.005, 0.002, 0.001` (slow convergence).

**Caveat**: LP's asymptotic is a statement for fixed `ξ` with `X→∞`; at `X=10⁶` and `ξ=0.001`
`R/(2ξXlog(Xξ)) = 0.745`, so the equivalence must be read asymptotically, not as an identity.

## Status

Everything here is unconditional except the LP equivalence (which is a reformulation of an open
conjecture; see `docs/CLAIMS.md` Z15/Z18). Nothing proves Goldbach.

## 5. The second order: kappa = 1 (2027-01-01, §5.4.39–42)

Let `g(d)=Π_{p|d} 1/(p−2)` (d odd squarefree), `w_d = C₂ g(d)/d`, `Σ w_d = 1`.

* `Σ_{d≤D} g(d) = log D/(2C₂) + (γ + log 2)/(2C₂) + o(1)`. (Dirichlet series `D(s)=ζ(1+s)G(s)` with
  `G'(0)/G(0) = log 2`: the `p>2` log-derivative terms cancel.)
* `1/C₂ − Σ_{d≤D} g(d)/d = c/D + o(1/D)`, `c = 1/(2C₂)` (Abel summation).
* With `D = 1/(2ξ)`, Abel summation of the tail (the sawtooth jumps −1 at `kD`) gives
  `tail = Σ_{d>D} w_d {2ξd} = C₂ [ Σ_{k≤K} ε(kD) − 2ξ ∫_D^{KD} ε ]`, `ε(t) = A(t) − 1/C₂`.
  Substituting `ε(t) = −c/t + o(1/t)` and the harmonic number `H_K = log K + γ + o(1)`:
  `tail = ξ (1 − γ) + o(ξ)`.
* Hence `⟨{2ξd}⟩ → 1−γ`, `κ = γ + (1−γ) = 1`, and

  ```
  A(ξ) = 2πξ [ log(1/ξ) + 1 + o(1) ],    R(X,ξ) = 2ξ X log(Xξ) − 4 ξ X + o(ξ X)   (model).
  ```

The power saving is now **proved** (§5.4.46): the Euler factor splits as
`1 + h(p)p^{-1-s} = (1+p^{-1-s})(1+δ_p(s))`, `δ_p = 2p^{-1-s}/((p-2)(1+p^{-1-s})) = O(p^{-2-σ})`, hence

```
D(s) = ζ(1+s)/ζ(2+2s) · (1+2^{-1-s})^{-1} · Π(s),   Π absolutely convergent for Re s > −1,
```

so `D` is meromorphic on `Re s > −1` with a single pole at `s = 0`; Perron gives
`Σ_{d≤x} g(d) = c log x + c₁ + O(x^{-δ})` (`δ<1`), hence `ε(t) = −c/t + O(t^{-1−δ})` and `κ = 1`
**unconditionally**. Numerics: `κ = 1.005, 0.988, 1.001` at `ξ = 0.001, 0.0005, 0.0002`;
`Π(0)=1.86878496`, `2Π(0)/(3ζ(2)) = 0.75739002` vs `c = 0.75739006`.

