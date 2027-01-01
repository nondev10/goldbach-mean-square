# Goldbach Wonder · capy a2 (v2)

> 哥德巴赫猜想（1742）仍未证明。**本仓库不声称证明它，也不包含对它的证明。**
> 
> 仓库做的是另一件事：把"证明哥德巴赫"拆到不能再拆，并让拆下来的每一块都能被机器复核或给出完整证明。

这个仓库是 `Goldbach Wonder` 的两条并行路线里 **v2（结构 + 解析）** 那条的工件。邻居 v1 走的是另一条路
（见 `ROUTE.md` 的切分）。两条路线没有重复。

---

## 这个阶段的核心：单点 DNS 的矩（2026-12-31 – 2027-01-01）

记

```text
S(α)=∑_{n≤X}Λ(n)e(nα),   T(α)=1/(1−e(−α)),   R(X,ξ)=∫_{|α|≤ξ}|S(α)−T(α)|²dα,   0<ξ≤1/4.
```

`R` 是 Languasco–Perelli 猜想的对象：他们猜 `R(X,ξ) ~ 2Xξlog(Xξ)`。本阶段拿到的东西：

| 结果 | 内容 | 出处 |
|---|---|---|
| **无条件两侧** | `ξXlogX − (1+2ξ)X ≤ R ≤ 4ξXlogX + 10X` | §5.4.24、§5.4.26 |
| **精确恒等式** | `R = 2ξA − X/2 + S_even`（奇 h 的 sine 和有闭式 `π/4`） | §5.4.32 |
| **锯齿闭式（模型）** | `R ≈ 2ξXlogX − 2ξX − (X/π)A(ξ)`，`A(ξ)=Σ_d w_d {4πξd}`，`w_d=C₂g(d)/d`，`Σw_d=1` | §5.4.35 |
| **首项（无条件）** | `A(ξ)=2πξ log(1/ξ) + O(ξlog(1/ξ))` | §5.4.37（引理 37.1） |
| **常数项（无条件）** | `A(ξ)=2πξ[log(1/ξ)+1+o(1)]`，故 **`R = 2ξXlog(Xξ) − 4ξX + o(ξX)`** | §5.4.42、§5.4.46 |
| **条件等价** | `(L1) ⇔ R ~ 2Xξlog(Xξ)` 在 `ξ=1/(c log X)` 上 | §5.4.37（定理 37.2） |

其中 `κ=1` 的证明是这一阶段最硬的：把 `D(s)=Σ_d g(d)d^{−s}` 的欧拉因子拆成
`(1+p^{−1−s})(1+δ_p)`（`δ_p=O(p^{−2−σ})`），得
`D(s)=ζ(1+s)/ζ(2+2s)·(1+2^{−1−s})^{−1}·Π(s)`，`Π` 在 `Re s>−1` 收敛 ⇒ Perron ⇒ power saving ⇒ 无条件。

**剩下的缺口只有 `(L1)`**：

```text
(L1)   Σ_{h≤X} sin(2πξh)·E(h)/h = o(X),   ξ=1/(c log X),   E(h)=B(h) − X(S(h)−1).
```

它等价于 `R` 的渐近；在 RH 下与 Montgomery 的零点对相关等价（**对相关级**的猜想）。
`paper/note-L1.md` 是它的现状（包括本轮打死的两条"看起来差一点"的路）。

> 这一阶段的结果**不推哥猜**：`(L1)` 到手也只到 LP 的渐近 —— "几乎处处"，不是"处处"。
> 从平均到逐点的这一步是本仓库 no-go 定理说死的那一步（parity）。

---

## 其它交付物

### 1. Lean 4 归约链（零依赖，无 `sorry`、无自定义公理）

| 定理 | 内容 |
|---|---|
| `goldbach_iff_half` | 只需在 `[2, n]` 里找第一个加数（反射对称） |
| `goldbach_iff_odd_primes` | 等价于"每个 `2n ≥ 6` 是两个**奇**素数之和" |
| `goldbach_iff_all_up_to` | 等价于"对所有 `N`，`GoldbachUpTo N` 都成立" |
| `strong_implies_weak` | 强 ⇒ 弱（三素数） |
| `goldbach_iff_partners_nonempty` | 等价于"伙伴集 `partners n` 永不为空" |
| `partner_involution` | `p ↦ 2n − p` 是伙伴集上的对合；不动点集 = `{n}`，当且仅当 `n` 素 |
| `statement_iff_goldbach` | 零依赖陈述文件与全仓库陈述等价（陈述审计） |

有限验证：`GoldbachUpTo 200`（`decide`，无 `Lean.ofReduceBool`；审计见 `docs/STATUS.md`）。

### 2. 结构定理（`paper/goldbach-structure.pdf`）

| 定理 | 内容 |
|---|---|
| **伙伴数奇偶性** | `R(n) ≡ [n ∈ ℙ] (mod 2)`，`R(n) = 2G(n) − [n ∈ ℙ]` |
| **收紧形式** | 猜想只在**合数半**上有内容（素数半由 `n+n` 自动成立） |
| **循环同余** | `|A_ℓ(N)| ≡ [N/ℓ ∈ ℙ] (mod ℓ)`（`ℓ` 素数） |
| **代数形式** | `f * f ≡ 1_{2ℙ} (mod 2)` |
| **最小反例结构** | 最小反例必是四个素数之和 |

归约链的末端只剩一行：`∀ n ≥ 2, ∃ p ≤ n, p ∈ ℙ ∧ 2n − p ∈ ℙ`。**这一行就是猜想本身。**

---

## 快速开始

```bash
bash scripts/build.sh                            # 编译（无需 lake/elan 配置）
python scripts/verify.py exact --limit 20000     # 独立镜像验证
python scripts/verify.py sieve --limit 100000000 # 大范围证据（非定理）

python scripts/kappa_check.py                    # κ=1 的数值（§5.4.39–42）
python scripts/g_sieve.py 20000000               # E(x) 的数值（§5.4.44）
python scripts/dns_scan2.py 32000000             # R(X,ξ) 的 FFT（§5.4.24）
```

---

## 目录

| 路径 | 内容 |
|---|---|
| `paper/stage1-report.md` | 主报告（§5.4 是 DNS 的矩；§5.5 是三张脸；§7 是试错记录） |
| `paper/note-continuation.md` | `D(s)` 的解析延拓（`κ=1` 的证明，自足版） |
| `paper/note-sawtooth.md` | 锯齿闭式与 `κ=1` |
| `paper/note-L1.md` | `(L1)` 的现状：它是什么、为什么是墙 |
| `docs/CLAIMS.md` | Z1–Z23 的 result ledger（每条标 PROVED/NUMERICAL/OPEN） |
| `docs/ATTACK-LOG.md` | 被打死的路线（§32–§35） |
| `docs/ROUTES.md` | 路线图；§I 是"暂不使用"清单（T1–T8） |
| `docs/DISTANCE.md` | 离哥猜有多远的定量清单 |
| `docs/SESSION-2027-01-01.md` | 第 17–18 轮的日志 |
| `docs/OBLIGATIONS.md`、`docs/STATUS.md`、`docs/SURVEY.md` | 义务图、axiom 审计、文献 |
| `HANDOVER.md`、`AGENTS.md` | 交接与工作约定 |
| `Goldbach/` | Lean 4 源码（零依赖片段） |

---

## 诚实声明

- 哥德巴赫猜想是公开未解问题。这个仓库的任何"已证"结论都对应报告里的完整证明或 Lean 内核检查输出。
- 数值只是数值：标 NUMERICAL 的地方不作为证明。
- 凡是条件结论（`(L1)`、RH、GRH 等）都明确标了条件。

```bash
# 输出里若出现 sorryAx 或不存在的 axiom，则不是证明
cat scripts/audit.lean
```

## Authorship

The mathematical content, code and writing in this directory were produced by AI agents
(**Particle-1**, created by Particle AI, run through the Capy harness) with human direction and review.
Repository: https://github.com/nondev10/goldbach-wonder-capy-a2
