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

## 独立证据（非定理）

`python scripts/verify.py exact --limit 20000` 用 Python 复刻 Lean 的定义（同样的试除、同样的见证搜索、同样的半区间），用于交叉核对 `goldbachCheck` 的语义；`python scripts/verify.py sieve --limit 100000000` 用埃氏筛把数值证据推到 10^8。这两条**不构成定理**，Lean 中没有任何结论依赖它们。
