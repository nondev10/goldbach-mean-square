# Goldbach (v2) — 归约链与机器验证

哥德巴赫猜想（1742）至今未证明。**本仓库不声称证明它，也不包含对它的证明。**

本仓库做的是另一件事：把"证明哥德巴赫"这件事**拆到不能再拆**，并让拆下来的每一块都能被机器复核。

## 交付物

1. **一条全机器检验的归约链**（Lean 4，零依赖，无 `sorry`、无自定义公理）：

   | 定理 | 内容 |
   |---|---|
   | `goldbach_iff_half` | 只需在 `[2, n]` 里找第一个加数（反射对称） |
   | `goldbach_iff_odd_primes` | 等价于"每个 `2n ≥ 6` 是两个**奇**素数之和" |
   | `goldbach_iff_all_up_to` | 等价于"对所有 `N`，`GoldbachUpTo N` 都成立" |
   | `strong_implies_weak` | 强 ⇒ 弱（三素数） |
   | `goldbach_iff_partners_nonempty` | 等价于"伙伴集 `partners n` 永不为空" |
   | `partner_involution` | `p ↦ 2n − p` 是伙伴集上的对合；不动点集 = `{n}`，当且仅当 `n` 素 |
   | `statement_iff_goldbach` | 零依赖陈述文件与全仓库陈述等价（陈述审计） |

2. **论文里的新定理**（`paper/goldbach-structure.pdf`，6 页）：

   | 定理 | 内容 |
   |---|---|
   | **伙伴数奇偶性** | `R(n) ≡ [n ∈ ℙ] (mod 2)`，`R(n) = 2G(n) − [n ∈ ℙ]` |
   | **收紧形式** | 猜想只在**合数半**上有内容（素数半由 `n+n` 自动成立） |
   | **循环同余** | `\|A_ℓ(N)\| ≡ [N/ℓ ∈ ℙ] (mod ℓ)`（`ℓ` 素数） |
   | **代数形式** | `f * f ≡ 1_{2ℙ} (mod 2)`：素数指示函数的卷积平方模 2 等于「两倍素数」的指示函数。注意**不是** `f` 本身——奇数 `m` 上 `f*f(m) = 2f(m−2)` 必为偶 |
   | **最小反例结构** | 最小反例必是四个素数之和（回收引理），但迭代不出几何缩减 |

   归约链的末端只剩一行：`∀ n ≥ 2, ∃ p ≤ n, p ∈ ℙ ∧ 2n − p ∈ ℙ`。**这一行就是猜想本身。**

3. **一个纯内核背书的有限验证**：`GoldbachUpTo 200`（`decide`，无 `Lean.ofReduceBool`；审计与计时见 `docs/STATUS.md`），以及**奇偶性定理的计数形式** `allPartners_length_parity`（`Goldbach/Counting.lean`）。

4. **证明义务图**（`docs/OBLIGATIONS.md`）：圆法的次弧、筛法的奇偶性障碍、逐点 vs 平均——以及哪些"推进"其实是重述。

## 快速开始

```bash
bash scripts/build.sh                 # 编译（无需 lake/elan 配置）
python scripts/verify.py exact --limit 20000     # 独立镜像验证
python scripts/verify.py sieve --limit 100000000 # 大范围证据（非定理）
```

## 近期结果（单点 DNS 的矩，2026-12-31 – 2027-01-01）

记 `R(X,\xi)=\int_{|\alpha|\le\xi}|S(\alpha)-T(\alpha)|^2d\alpha`（`S=\sum_{n\le X}\Lambda(n)e(n\alpha)`，`T=1/(1-e(-\alpha))`），`0<\xi\le1/4`。

- **无条件**：`\xi X\log X-(1+2\xi)X\le R(X,\xi)\le4\xi X\log X+10X`（报告 §5.4.24、§5.4.26）。
- **精确恒等式**：`R=2\xi A-X/2+S_{\rm even}`（§5.4.32）。
- **模型闭式**：`R=2\xi X\log X-2\xi X-\frac X\pi A(\xi)`，`A(\xi)=\sum_dw_d\{4\pi\xi d\}`，`w_d=C_2g(d)/d`，`\sum w_d=1`（§5.4.35）。
- **无条件常数项**：`A(\xi)=2\pi\xi[\log(1/\xi)+1+o(1)]`，故 `R=2\xi X\log(X\xi)-4\xi X+o(\xi X)`（§5.4.42、§5.4.46）。
- 主缺口：`(L1)`（平均孪生素数，`H=\log X`）；等价地 parity 墙。**不推哥猜。**

详见 `paper/stage1-report.md` §5.4 与 `docs/DISTANCE.md`。

## 文档

- [`ROUTE.md`](ROUTE.md) —— 与邻居 `v1/` 的路线切分（避免重复劳动）
- [`docs/OBLIGATIONS.md`](docs/OBLIGATIONS.md) —— 证明义务图
- [`docs/SURVEY.md`](docs/SURVEY.md) —— 现状、文献、形式化生态（含对 `references/` 的核对）
- [`docs/STATUS.md`](docs/STATUS.md) —— 每条定理的 `#print axioms` 输出
- [`AGENTS.md`](AGENTS.md) / [`HANDOVER.md`](HANDOVER.md) —— 工作约定与交接
- [`paper/note-L1.md`](paper/note-L1.md) —— `(L1)` 现状（第 18 轮）

## 诚实声明

哥德巴赫猜想是公开未解问题。任何"已证明"的声明只需一条命令即可检验：

```bash
# 输出里若出现 sorryAx，或出现本仓库未声明的 axiom，则不是证明
```
见 `scripts/audit.lean`。

## Authorship

The mathematical content, code and writing in this directory were produced by AI agents
(**Particle-1**, created by Particle AI, run through the Capy harness) with human direction and review.
This repository: https://github.com/nondev10/goldbach-mean-square  
Whole-workspace snapshot (v1 + v2): https://github.com/nondev10/goldbach-wonder
