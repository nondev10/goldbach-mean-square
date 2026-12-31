# Note: the DNS upper bound is unconditional

2026-12-31. Self-contained statement of §5.4.24 of `stage1-report.md`.

## Setting

`S(α)=Σ_{n≤X}Λ(n)e(nα)`, `T(α)=Σ_{n≤X}e(nα)`, `R(X,ξ)=∫_{−ξ}^{ξ}|S−T|²dα`.

In the zero form (§5.4.5) `D(ξ)=Σ_{γ>0}∫_{−ξ}^{ξ}|c_ρ|²dα = Nξ[log(Nξ)−log2−1−γ_E]+O(log²(Nξ))`
and the gap recorded there was

```
DNS:   | Σ_{ρ₁≠ρ₂} ∫_{−ξ}^{ξ} c_{ρ₁} \bar c_{ρ₂} dα | ≤ C·D(ξ).
```

## Theorem

For `0<ξ≤1/4`:
```
R(X,ξ) ≤ 4ξXlogX + C₀X,   and   R(X,ξ) ≥ ξXlogX − CX .
```
Hence at `ξ=1/(c logX)` (c fixed): `R(X,ξ) ≍ X/c ≍ D(ξ)`, i.e. DNS holds (unconditionally).

## Proof

1. **Tent identity** (§5.4.18). With `R̃(X,η)=(1/η)∫₀^η R(X,t)dt`:
   `R̃(X,η) = ηA + 2Σ_{h≥1} w(h)B(h)`, `w(h)=η(sin(πηh)/(πηh))² ≥ 0`,
   `A=Σ_{n≤X}(Λ(n)−1)²`, `B(h)=Σ_{m≤X−h}(Λ(m)−1)(Λ(m+h)−1)`.
2. **Sieve.** `B(h) ≤ Λ₂(h;X)+X ≤ KXS(h)+X` (Selberg two-dimensional upper-bound sieve, uniform in h;
   `S(h)=2C₂Π_{p|h,p>2}(p−1)/(p−2)`, `S(h)=0` for odd h). Also `Σ_{h≤H}S(h)=H+O(logH)` (§5.4.17, proved).
3. **Sums.** `Σ_h w(h)S(h) ≤ 1+o(1)` and `Σ_h w(h) ≤ 1/2` ⇒ `R̃(X,η) ≤ ηXlogX + CX`.
4. **Monotonicity.** `R(X,ξ) ≤ (1/ξ)∫_ξ^{2ξ}R ≤ 2R̃(X,2ξ) ≤ 4ξXlogX + CX`.

Lower bound: `R(ξ) ≥ R̃(ξ) ≥ ξA − 2X`.

## Numbers (X=10⁵, ξ=1/logX)

`R/(ξXlogX)=1.206`; tent identity reproduces `R̃`: 56 965.9 vs 56 960.4 (FFT);
`Σ_h w(h)S(h)=0.331`, `Σ_h w(h)=0.457`; `R/T=2.10` (N=2·10⁴, ξ=0.1).

## What is not proved

The constant `2` of LP's asymptotic `R ~ 2Xξlog(Xξ)`: the ledger (§5.4.25) is
`hXlogX − Xh² ≤ T(h) ≤ hXlogX + (K−2)Xh²` with `K=4`.
Getting `K→2` means `Σ_{δ<h}(1−δ/h)Λ₂(δ;X) = Xh/2(1+o)` (averaged twin primes) — parity barrier.
Correspondingly the bound is only informative for `h ≲ logX`, which is exactly the critical scale.
