# 验证状态（STATUS）

**当前状态：代码已完成，尚未编译。**

这台机器到 GitHub 的吞吐只有约 40 KB/s（16 线程 `aria2` 与 16 路并行 `curl` 分块实测一致，均为 39–49 KB/s），Lean 4 的 Windows 工具链是 992 MB 的单个文件，因此工具链在本次会话内没有下载完成。

**在 `scripts/build.sh` 通过之前，本文档不声称任何 Lean 结论。** 下面区分三种状态：

| 状态 | 含义 |
|---|---|
| ✅ 已验证 | `lean` 编译通过，`#print axioms` 干净 |
| 🟡 已写完，未编译 | 代码落盘，无 `sorry`，但没经过编译器 |
| ❌ 未证明 | 公开未解问题本身 |

## 文件状态

| 模块 | 内容 | 状态 |
|---|---|---|
| `Goldbach/Basic.lean` | 奇偶性、`IsPrime`、唯一偶素数 | 🟡 |
| `Goldbach/Statements.lean` | 五个陈述的定义 | 🟡 |
| `Goldbach/Symmetry.lean` | 反射对称、局部⇒整体 | 🟡 |
| `Goldbach/Refine.lean` | 奇素数细化 | 🟡 |
| `Goldbach/ThreePrimes.lean` | 强 ⇒ 弱 | 🟡 |
| `Goldbach/Compute.lean` | `isPrimeB` + 反射、见证搜索 + 反射、`goldbachCheck` | 🟡 |
| `Goldbach/Partners.lean` | 伙伴集、对合、不动点 | 🟡 |
| `Goldbach/Verified.lean` | `GoldbachUpTo 20000`（`native_decide`） | 🟡 |
| `Goldbach`（猜想本体） | — | ❌ |

## 编译后要填的内容

```
$ bash scripts/build.sh
<lean --version 输出>
<每个模块的编译结果>

$ LEAN_PATH=$PWD/build/lib lean.exe scripts/audit.lean
<#print axioms 的完整输出>
```

判据：

- 结构性定理的 axiom 集应为空或仅 `propext`；
- `goldbach_up_to_20000` / `even_sum_of_two_primes` / `three_primes_up_to_40003` 会带 `Lean.ofReduceBool`（`native_decide` 的编译器信任）——**这是设计选择，不是事故**，必须在 PR/报告里显式说明；
- 出现 `sorryAx` = 构建失败。

## 独立证据（非定理，但数字是真的）

已跑出的结果（本机，2026-12-19）：

| 命令 | 结果 |
|---|---|
| `python scripts/verify.py exact --limit 20000` | `ok=True` —— 复刻 Lean 定义（试除 + 半区间搜索）确认 4..40000 的每个偶数都是两素数之和 |
| `python scripts/verify.py sieve --limit 100000000` | 通过：`primes up to limit: 5761455`，总搜索步数 `486023789`，最坏情形 `2n = 60119912`，见证表 sha256 前 16 位 `a4fb9e56419ec38a` |

把 `exact` 那行和 `Goldbach/Verified.lean` 的 `N` 对齐，是为了让"Lean 里的判定器"和"Python 里的同一份定义"互相校对——两者若不是同一件事，比较无意义。

## 独立证据说明

`python scripts/verify.py exact --limit 20000` 用 Python 复刻 Lean 的定义（同样的试除、同样的见证搜索、同样的半区间），用于交叉核对 `goldbachCheck` 的语义；`python scripts/verify.py sieve --limit 100000000` 用埃氏筛把数值证据推到 10^8。这两条**不构成定理**，Lean 中没有任何结论依赖它们。

## 论文

`paper/goldbach-structure.pdf`（xelatex，5 页）——把归约链与对合/奇偶性定理写成可读的数学论文，含数值确认表与形式化对照表。重编：

```bash
cd paper && xelatex goldbach-structure.tex && xelatex goldbach-structure.tex
```

`parity_check.py` 的结果（定理 3.3 的数值确认）：`1..20000` 全量 0 反例（最大 r = 2158 @ 2n = 39270）；`1..100000` 全量 0 反例（最大 r = 7862 @ 2n = 196350）；`2n ≤ 10^8` 随机 500 个 0 反例。

**一次真实的自我纠错**：第一版 `parity_check.py` 把"半区间计数"当成了 `R(n)`，跑出 143 个"反例"。定理说的是**全区间**计数 `R(n)`（`allPartners`），半区间计数是 `(R + [n 素])/2`，两者奇偶性不同。改对之后 0 反例。这条也写进了论文的 remark——因为它正是"实现与陈述不是同一件事"的典型。
