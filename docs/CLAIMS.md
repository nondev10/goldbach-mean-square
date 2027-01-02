# CLAIMS — 逐条登记（PROVED / CITED / HEURISTIC / NUMERICAL / OPEN）

本文件的作用：把本仓库**说过的每一句话**标上状态，杜绝"看起来像证明"的表述。状态定义：

| 标记 | 含义 |
|---|---|
| **PROVED** | 有完整人工证明（论文里有 proof），且不依赖未陈述假设 |
| **LEAN** | 已形式化；括号里写可信边界（`kernel` = 只用内核；`ofReduceBool` = 含编译器信任） |
| **CITED** | 文献结果，**我没有独立验证**（写明作者/年份） |
| **HEURISTIC** | 启发式/模型论证，**不是定理** |
| **NUMERICAL** | 可复现的数值检查（命令 + 范围 + 结果） |
| **OPEN** | 未解决（不论是谁未解决） |

---

## A. 结构定理（本文的主要产出）

| # | 陈述 | 状态 | 位置 |
|---|---|---|---|
| A1 | `p + q = 2n ⇒ p ≤ n 或 q ≤ n` | PROVED | 论文 Lem 2.1 |
| A2 | `GB ⟺ ∀n≥2, ∃ p ≤ n, p,2n−p ∈ ℙ` | PROVED + LEAN(kernel) | `goldbach_iff_half` |
| A3 | `σ(p) = 2n − p` 是 `P(n)` 上的对合；`σ(P(n)) = P(n)`，`σ∘σ = id` | PROVED + LEAN(kernel) | `partner_involution` |
| A4 | `σ(p) = p ⟺ p = n` | PROVED + LEAN(kernel) | `partner_fixed_iff` |
| A5 | **奇偶性**：`R(n) ≡ [n ∈ ℙ] (mod 2)` | PROVED | 论文 Thm 3.3 |
| A6 | **计数恒等式**：`R(n) = 2G(n) − [n ∈ ℙ]`（Burnside） | PROVED | 论文 Cor 3.4 |
| A7 | **收紧形式**：`GB ⟺ ∀ 合数 n ≥ 2, R(n) ≥ 2` | PROVED | 论文 Cor 3.5 |
| A8 | **局部奇偶性**：`R(n;a) = R(n;2n−a)`；`2a ≡ 2n (mod m)` 时 `R(n;a) ≡ [n∈ℙ ∧ n≡a] (mod 2)` | PROVED | 论文 Thm 3.6 |
| A9 | **循环同余**：素数 `ℓ` 时 `\|A_ℓ(N)\| ≡ [N/ℓ ∈ ℙ] (mod ℓ)` | PROVED | 论文 Thm 4.2 |
| A10 | **代数形式**：`f * f ≡ 1_{2ℙ} (mod 2)` | PROVED（= A5 的改写） | 论文 §4 |
| A11 | **可满足性（no-go）**：全零赋值满足本文推出的全部约束 ⇒ 轨道方法无法证伪 | PROVED | 论文 Prop 9.2 |
| A12 | `E(x) ≤ x/2 − π(x/2)` | PROVED | 论文 Prop 9.1 |
| A13 | **渐近估计不能闭合缺口**：`E(x) = O(1)` 仍与"最终恒为非零常数"相容 | PROVED（逻辑论证） | 论文 §8 |
| A14 | 最小反例必是四素数之和（回收引理） | PROVED | `docs/ATTACK-LOG.md` §12 |
| A15 | 唯一偶素数 `p = 2`；故 `GB ⟺ 每个 2n ≥ 6 是两奇素数之和` | PROVED + LEAN(kernel) | `prime_of_even`、`goldbach_iff_odd_primes` |
| A16 | 强 ⇒ 弱 | PROVED + LEAN(kernel) | `strong_implies_weak` |
| A17 | `GB ⟺ ∀N, GB_{≤N}` | PROVED + LEAN(kernel) | `goldbach_iff_all_up_to` |

| A18 | **伙伴与半互素**：`p + q = 2n` 且 `p | n` ⇒ `p = q = n`；故合数 `n` 的伙伴全部与 `n` 互素 | PROVED | 论文 Thm 10.1 |
| A19 | **允许余类（局部因子）**：`ℓ \| N` 时允许余类 `ℓ−1` 个，`ℓ ∤ N` 时 `ℓ−2` 个 ⇒ 比值 `(ℓ−1)/(ℓ−2)` = 奇异级数的局部因子 | PROVED | 论文 Cor 10.2 |
| A20 | **Burnside 恒等式（k=2,3）**：`2G = R + δ`；`6U = T + 3F₂ + 2F₃` | PROVED | 论文 Thm 9.x |
| A21 | **局部 Burnside**：稳定余类上 `R(n;a) = 2G_a(n) − δ_a` | PROVED | 论文 Thm 3.7(iii) |

## B. 有限实例

| # | 陈述 | 状态 |
|---|---|---|
| A8 | `R(n) ≡ [n ∈ ℙ] (mod 2)`（计数形式） | LEAN 机器检验：`Goldbach.allPartners_length_parity`，经通用轨道引理 `orbit_parity`；已编译、已审计 |
| B1 | `GB_{≤200}` | LEAN(kernel only, `by decide`)；已编译、已审计 |
| B2 | `GB_{≤400}`（消费者形式 `even_sum_of_two_primes`）、`3P_{≤403}`、`partners_nonempty_200` | LEAN(kernel only)；已编译、已审计 |
| B3 | 所有偶数 `≤ 2×10^8` 有表示 | NUMERICAL：`python scripts/verify.py sieve --limit 100000000`（素数 5,761,455；步数 486,023,789；sha256 `a4fb9e56…`） |
| B4 | 所有偶数 `≤ 10^10` 有表示 | CITED（本工作区 v1 的独立 C 实现，非我的结果） |
| B5 | 所有偶数 `≤ 4×10^18` 有表示 | CITED（Oliveira e Silva–Herzog–Pardi 2014） |

## C. 定理的数值确认（辅助，不是证明）

| # | 陈述 | 状态 |
|---|---|---|
| C1 | A5 在 `1 ≤ n ≤ 2×10^6` 全量成立 | NUMERICAL：`scripts/parity_fft.py`（FFT 卷积，0 反例） |
| C2 | A5 在 `2n ≤ 10^8` 随机 500 个成立 | NUMERICAL：`scripts/parity_check.py` |
| C3 | A6 在 `n ≤ 20000` 全量成立 | NUMERICAL：见 `docs/STATUS.md`（计数形式尚未形式化） |
| C4 | A8 在 `m ∈ {2,3,4,5,6,8,12}`、`n ≤ 2000` 全量成立 | NUMERICAL |
| C5 | A9 在 `ℓ = 3,5,7`、`m ≤ 400` 全量成立（精确整数） | NUMERICAL |
| C6 | A7 的紧缩性：合数半上 `min R = 2` 仅在 `n = 4,6` | NUMERICAL（`n ≤ 2×10^6`） |
| C7 | A18：合数 `n ≤ 3000` 的全部伙伴都与 `n` 互素（0 例外；素数 `n` 时 `p = n` 正是定理允许的例外） | NUMERICAL |
| C8 | A20 三元版 `6U = T + 3F₂ + 2F₃`：`6 ≤ m ≤ 200`（0 例外） | NUMERICAL |
| C9 | A21：`m ∈ {2..6}`、`n ≤ 1500`（0 例外） | NUMERICAL |

## D. 文献（我未独立验证）

| # | 陈述 | 状态 |
|---|---|---|
| D1 | 三素数定理（全部奇数 `≥ 7`） | CITED（Helfgott 2013；小范围依赖 Platt 的 GRH 数值验证） |
| D2 | `2n = p + P₂` 对充分大偶数 | CITED（Chen 1966/1973） |
| D3 | 偶数是至多 6 个素数之和 | CITED（Ramaré 1995） |
| D4 | 大于 1 的奇数是至多 5 个素数之和 | CITED（Tao 2012） |
| D5 | `E(x) ≪ x^{1−δ}` | CITED（Montgomery–Vaughan 1975 起） |
| D6 | 线性筛的奇偶性障碍 | CITED（Selberg–Bombieri 传统；"不可区分 Ω=1 与 Ω=2"是已被证明的不可能性） |
| D7 | `calr3/ternary-goldbach`（三元定理的 Lean 形式化） | CITED（仓库存在，我核过 API；内部未审） |

## E. 启发式

| # | 陈述 | 状态 |
|---|---|---|
| E1 | `R(n) ≈ 2𝔖(2n)·2n/(log 2n)²` | HEURISTIC（Hardy–Littlewood；本文未形式化，只作为动机） |
| E2 | 局部因子出现的原因与 A8 的对称同源 | HEURISTIC（解释性 remark，不是定理） |

## F. 开放

| # | 陈述 | 状态 |
|---|---|---|
| F1 | 二元哥德巴赫猜想本身 | **OPEN** |
| F2 | "每个合数 `n` 有 `R(n) ≥ 2`" | OPEN（= F1，见 A7） |
| F3 | 逐点（非平均）的素数对下界 | OPEN（今日无任何技术） |
| F4 | 形式化 A5/A6 的**计数形式**（`length` 版） | 未完成（见 HANDOVER §2 第 4 条） |

---

## 一句话

本仓库**证了的**是：结构与同余（A 全部）、有限实例（B1/B2，已编译并审计）。
**没证的**是：猜想（F1）。**C/D/E 三类不是证明**，标出来就是为了不被误读。


## Z. 2026-12-26 新增（`I(ξ)` 的定阶那批）

| # | 陈述 | 状态 | 位置 |
|---|---|---|---|
| Z1 | `S̃(α) = 1/s − log(2π) − Σ_ρ Γ(1−ρ)s^{ρ−1} + (平凡零点项)`（`s = 1/N − 2πiα`） | HEURISTIC（Mellin 留数，围线移动未严格化）+ NUMERICAL（0.1% 吻合） | 报告 §5.4.2；note §2 |
| Z2 | `|Γ(1−ρ)s^{ρ−1}| = |s|^{−1/2}|Γ(1/2−iγ)|e^{−γθ}`，有效零点数 `T ≈ 2παN` | PROVED（恒等式）+ NUMERICAL | note §3 |
| Z3 | `Σ_{γ>0} e^{−2γδ} = (1/(4πδ))[log(1/(4πδ)) − γ_E] + O(log(1/δ))` | PROVED（部分求和 + `N(t)` 渐近）；2026-12-27 用 Platt 真零点核到 `δ = 2·10⁻⁶`（高度 10⁶），比 1.00000–1.0010 | note §5；报告 §5.4.5 |
| Z4 | 对角主导：`I(ξ) = (1+o(1))Σ_ρ∫|c_ρ|²` | OPEN（数值 0.79–0.86；交叉项 97% 抵消，三角不等式无用） | note §4 |
| Z5 | `I(ξ) ≍ Nξ log(Nξ)` | HEURISTIC（由 Z2–Z4 + Z3）；NUMERICAL 到 2–3%（`N=2·10⁴..3·10⁵`，`ξ=10⁻³..10⁻¹`） | note §6 |
| Z6 | 若 Z4–Z5 成立且 `ξ↔H` 换算成立，短区间阈值从 `c log²N` 降到 `2 log N` | HEURISTIC；2026-12-26 换算已自洽核对：`ξ = 1/H`（由 `N log²(2N/H) = H·I(ξ)` 逐项比对，`2Nξ ↔ 2N/H`） | note §7；报告 §5.4.2 |
| Z7 | 逐点残差不是零点信号（零点振幅换算到 `r₂` 单位后比残差小 40 倍，且残差无自相关） | NUMERICAL | 报告 §6.6.3 |
| Z8 | 逐点残差均值随 `ω(N)` 单调上升（`corr = 0.171`） | NUMERICAL | 报告 §6.6.3(iv) |
| Z9 | `r₂(n) = 𝔖(n)n/log²n·(1 + 2/log n + 4.355/log²n + …)` | HEURISTIC（展开）+ NUMERICAL（拟合回 `(2.05, 4.50)`） | 报告 §7.4(e) |
| Z10 | 对角项闭式（RH）：`D(ξ) = Σ_{γ>0}∫_{−ξ}^{ξ}|c_ρ|² = Nξ[log(Nξ) − log2 − 1 − γ_E] + O(log²(Nξ))` | PROVED（由 Z2 + Z3，误差 `O(log²)`） | 报告 §5.4.5；`scripts/diag_exact.py` |
| Z11 | `T(ξ) = Σ_{ρ₁ρ₂}B_{ρ₁}\bar B_{ρ₂}K(γ₁,γ₂)`（Gram 表示），`B_γ = Γ(1/2−iγ)N^{1/2−iγ}`，`K(γ₁,γ₂)=(1/(2πN))∫_{−φ₀}^{φ₀}secφ e^{−(γ₁+γ₂)φ}e^{i(γ₁−γ₂)log secφ}dφ` | PROVED（初等换元）；NUMERICAL 核过 | 报告 §5.4.6 |
| Z12 | 归一化 Gram `M_jk` 的范数 `> 5` 且随零点数增长（`n=25: 2.89, n=40: 5.45`），Schur 和 6.25 | NUMERICAL（⇒ `DNS` 不能由范数估计得到） | 报告 §5.4.6 |
| Z13 | 平均 DNS：`∫_X^{2X}T(N)dN = X·D + O(Δ^{−1}D)`，`ξ_N = U₀/(2πN)`（RH；Montgomery–Vaughan）⇒ 除比例 `O(1/(XΔ))` 的 `N` 外 `T(N) ≤ (1+ε)D(N)` | PROVED（proof sketch：MV 均方 + `N` 只以相位 `N^{−iγ}` 出现）；数值均值 1.033 @ `U₀=12566` | 报告 §5.4.7 |
| Z14 | 推论：对几乎所有 `N ∈ [X,2X]`，加权 Cesàro 误差 `N log(2N/H) + H log²N log 2H`，阈值 `H = 2 log N(1+δ)` | PROVED（依赖 Z13 + LZ (29) 的放法） | 报告 §5.4.7′ |
| Z15 | 单点 DNS `T(ξ) ≤ C D(ξ)`（等价地 `T ~ D` 型渐近）**等价于** Languasco–Perelli 的 `R(X,ξ) ~ 2Xξ log Xξ`，而后者在 RH 下与 `J(X,h) ~ hX log(X/h)` 及 Montgomery 对相关 `F(X,T) ~ (T/2π)log min(X,T)` **等价** | **渐近 OPEN**（已命名 40 年的猜想，RH 下等价于对相关）；**上界已于 12-31 无条件证明（Z18）**：`T(\xi)\le C D(\xi)`、`I(\xi)\asymp D(\xi)`；常数区间 `[1,4]`（LP 猜 2） | 报告 §5.4.10、§5.4.24；arXiv:1212.5704 引言 |
| Z16 | **恒等式**：`R(X,ξ) = 2ξA(X) + (2/π)Σ_{h<X} sin(2πξh)/h·B(h)`，`A=Σ_{n≤X}(Λ(n)−1)²`，`B(h)=Σ_{m≤X−h}(Λ(m)−1)(Λ(m+h)−1)`；模型 `B(h)≈X(S(h)−1)` 复现实测 `R` 到 **0.2–0.7%**（`X=2·10⁴,10⁵`，6 个 `ξ`）。推论：偶/奇相消后 `R = 2XξlogX − 6Xξ + (2X/π)Σ_{h even}(S(h)−2)sin(2πξh)/h + 小`，**LP 的 `O(X)` 是三角不等式丢的，不是真的** | 恒等式 PROVED（一行）；模型 NUMERICAL | 报告 §5.4.16 |
| Z17 | 由 Z16：`R(X,ξ) ~ 2Xξlog(Xξ)` 在 `ξ=1/(c log X)`（任意常数 `c>0`）上**应当成立**（模型外推：`R/main` = 0.745, 0.771, 0.841, 0.837 @ `X`=10⁴,10⁵,10⁶,3·10⁶，`c=1`；`1−R/main ≈ 0.84 loglog X/log X`）。**要证只需 (L1) 孪生平均 + (L2) `Δ_even(c log X)=o(log X)`** | (L1)(L2) OPEN；模型 NUMERICAL | 报告 §5.4.16 |
| Z18 | **DNS 上界（无条件）**：`R(X,\xi)\le 4\xi X\log X+C_0X`（tent 恒等式 + Selberg 上界筛 `\Lambda_2(h;X)\le KXS(h)` + `\sum_{h\le H}S(h)=H+O(\log H)` + 单调性）；下界 `R\ge \xi X\log X-O(X)` ⇒ 双侧 `\xi X\log X-CX\le R\le4\xi X\log X+C'X`。`\xi=1/(c\log X)`：`T(\xi)\le CD(\xi)`，且 `T\asymp D`（c 小）；常数只到 `[1,4]`（LP 猜 2） | PROVED（无条件） | 报告 §5.4.24 |
| Z19 | **§5.4.24 的补丁与常数实测**：奇数 `h` 不满足 `\Lambda_2\le KXS(h)`（`S(h)=0`），但 `\Lambda_2(h;X)\ll(\log X)^2`（一奇一偶 ⇒ 偶侧为 `2` 的幂），总贡献 `O((\log X)^2)`；逐点式应为 `B(h)\le 4XS(h)+O(X)+O((\log X)^2)\mathbf 1_{2\nmid h}`。实测 `\Lambda_2(h;X)/(XS(h))\in[0.991,1.003]`（`X=10^6`, `h\le500`）⇒ sieve 的 4 松 4 倍；链子 `\sum w\Lambda_2/(X\sum wS)=0.9958`；跨 `X` 的 `R/(\xi X\log X)`（`\xi=1/\log X`）1.358→1.459（10⁶→6.4·10⁷） | PROVED（奇数 `h` 的界）+ NUMERICAL | 报告 §5.4.26 |
| Z20 | **`R` 的锯齿闭式**：`R(X,\xi)\approx 2\xi X\log X-2\xi X-\frac X\pi A(\xi)`，`A(\xi)=\sum_d w_d\{4\pi\xi d\}`，`w_d=C_2g(d)/d`（`\sum w_d=1`）；**引理 37.1（无条件）**`A(\xi)=2\pi\xi\log(1/\xi)+O(\xi\log(1/\xi))`；**定理 37.2（条件）**`(L1)\Rightarrow R=2\xi X\log(X\xi)(1+o)` | 闭式=MODEL（1% 数值）；37.1 PROVED；37.2 CONDITIONAL on (L1) | 报告 §5.4.35–37；`paper/note-sawtooth.md` |
| Z21 | **`c_1` 的闭式**：`\sum_{d\le D}g(d)=\frac{\log D}{2C_2}+\frac{\gamma+\log2}{2C_2}+o(1)`（`D(s)=zeta(1+s)G(s)`, `G'(0)/G(0)=\log2`——`p>2` 的 log 导数相消）；⇒ `\kappa=\gamma+\langle\{2\xi d\}\rangle_{\rm tail}`，数值 `\langle\{2\xi d\}\rangle\approx0.4228=1-\gamma` ⇒ `\kappa\approx1`，`A(\xi)=2\pi\xi[\log(1/\xi)+1+o(1)]`；`\sum_{d>D}w_d=\xi(1+o(1))` | PROVED（c₁ 的闭式、tail 质量）；`\langle\{2\xi d\}\rangle\to1-\gamma` NUMERICAL（未证） | 报告 §5.4.39 |
| Z22 | **`\kappa=1`（无条件）**：`\langle\{2\xi d\}\rangle\to1-\gamma`，故 `A(\xi)=2\pi\xi[\log(1/\xi)+1+o(1)]`，`R=2\xi X\log(X\xi)-4\xi X+o(\xi X)`（模型） | **PROVED**：§5.4.46 给 `D(s)=\frac{\zeta(1+s)}{\zeta(2+2s)}\frac1{1+2^{-1-s}}\Pi(s)`，`\Pi` 在 `\mathrm{Re}\,s>-1` 收敛 ⇒ 延拓 + Perron ⇒ power saving | 报告 §5.4.42、§5.4.46 |
| Z23 | **`E(x)` 的零点展开（启发式）**：`E(x)=\sum_\rho A(\rho/2-1)x^{\rho/2-1}/(2\zeta'(\rho)(\rho/2-1))+O(x^{-3/4})`，`A(s)=\zeta(1+s)(1+2^{-1-s})^{-1}\Pi(s)` | HEURISTIC + NUMERICAL（只到量级一致；截断误差 `O(x^{-3/4})`） | 报告 §5.4.47 |
| Z24 | **临界 `\xi=1/\log X` 上 `S(X,\xi)` 的精确 h-和**：`S=\sum_h C(h)\frac{\sin(2\pi\xi h)}{\pi h}`（`C(h)` 用 `L=2X` 自相关，`h\le X`）。数值 `S/\mathrm{main}=0.857,0.882,0.900,0.899,0.903,0.905,0.911` @ `10^5..3\cdot10^7`；`\Delta/X=-0.368,\dots,-0.238\approx-4/\log X`。**分解**：`C(h)\to XS(h)` 得 `M`，`M-\mathrm{main}=2\xi(C_0/X-\log X)-2\xi\approx-4X/\log X`（由 §5.4.35 恒等式 + `\kappa=1`）；涨落 `S-M=-0.005X,-0.003X`（`10^5,10^6`）。**FFT 加窗版（`L=4X`）有 padding 假象（差 `0.24X`），旧表作废** | 确定性部分 = 恒等式 + `\kappa=1`（数值 10%）；涨落 NUMERICAL（OPEN） | 报告 §5.4.50 |
| Z25 | **临界 `S(X,\xi)` 的定理**（§5.4.51）：对 `\xi=m/\log X`，**无条件** `S(X,\xi)=X(1+2\xi\log(X\xi))-4\xi X+2\sum_{h\le X}E(h)\frac{\sin(2\pi\xi h)}{\pi h}+o(\xi X)`；推论：`(L1)`（临界点）⇔ 涨落 `\sum_h E(h)\sin(2\pi\xi h)/(\pi h)=o(X)`。构件：引理 51.1（h-和恒等式）、51.2（模型 h-和）、51.3（锯齿误差）、51.4（求值）、51.5（`\kappa=1` 的 Perron 细节）、51.6（`C(0)=X\log X-X+o(X)`） | PROVED（纸面，conditional on §5.4.46 的 `\kappa=1`） | 报告 §5.4.51 |
| Z26 | **dyadic Mikawa 清掉大 `h` 尾巴**（§5.4.53）：`\xi=1/\log X`，对任意 `A>0`，`2\sum_{X^{1/3}\log X\le h\le X}E(h)\frac{\sin(2\pi\xi h)}{\pi h}=O_A(X(\log X)^{-A})`；**推论**：临界点的 `(L1)` ⇔ `2\sum_{h\le X^{1/3}\log X}E(h)\frac{\sin(2\pi\xi h)}{\pi h}=o(X)`。要点：dyadic 块内例外数 `\ll DL^{-A}` 把 `\sum1/h` 的 `\log X` 因子平掉（修了 ATTACK-LOG §35 的悲观估计） | PROVED（纸面；引 Mikawa `X^{1/3+\varepsilon}\le H\le X`） | 报告 §5.4.53；ATTACK-LOG §43 |
| Z27 | **`\log`-带免费**（§5.4.59）：在 Selberg 型输入 `\sum_{h\le u}E(h)=O_{A}(XuL^{-A})`（一致 `L^{2+\varepsilon}\le u\le X^{1/3}`）下，对每个固定 `C>0` 与 `A>C+1`，`2\sum_{L^{2+\varepsilon}\le h\le L^C}E(h)\frac{\sin(2\pi\xi h)}{\pi h}=O_A(XL^{C-A-1})=o(X)`（分部求和 + `|w(u)-w(u+1)|\le2\xi/u+u^{-2}`）。**注意**：差段 `[L^C,X^{1/3}]` 清不掉（`H_2\xi` 因子），`h\sim c\log X` 的窗口未推进 | **勘误**：其"输入"（`\Lambda`-权平均 `\sum_{h\le u}C(h)=Xu(1+o)`，`u\le X^{1/3}`）是平均孪生素数级（parity），**不可得 ⇒ 不构成归约**；仅作反面教材 | 报告 §5.4.59 勘误段 |
| Z28 | **阈值 `1/3\to8/33`**（§5.4.61）：用 MRT（arXiv:1707.01315）的"几乎所有 `h`"范围内的 `\sigma=8/33` 代入 §5.4.53 的 dyadic 论证：`2\sum_{X^{8/33+\varepsilon}\le h\le X}E(h)\sin(2\pi\xi h)/(\pi h)=O_A(X(\log X)^{2-A})`；推论：临界 `(L1)` ⇔ `2\sum_{h\le X^{8/33+\varepsilon}}E(h)\sin/(\pi h)=o(X)` | PROVED（纸面，引 MRT Thm 1.1） | 报告 §5.4.61 |
