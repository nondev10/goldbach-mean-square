# 验证状态（STATUS）

**当前状态：`bash scripts/build.sh` 退出码 0；九个模块 + 根模块全部编译通过；`scripts/audit.lean` 的 `#print axioms` 干净。**

哥德巴赫猜想本身仍未证明（公开未解问题），本目录交付的是**围绕猜想的结构定理**加上**有限范围内的真定理**。下面的每条结论都能用一条命令复现。

```
$ lean --version
Lean (version 4.37.1, x86_64-w64-windows-gnu, commit 6be762c4573d467cf3159beda61a8e74cc269a36, Release)
```

工具链位置（本机，D 盘）：`D:\Lean\toolchain\lean-4.37.1-windows\bin`（`lean.exe`、`leanc.exe`、`clang.exe`、`lake.exe` 齐全）。`scripts/build.sh` 会自动在 `/d/Lean/toolchain` 与 `/d/lean/toolchain` 下找 `lean.exe`。

## 状态标记

| 状态 | 含义 |
|---|---|
| ✅ | `lean` 编译通过，`#print axioms` 只含 Lean 标准公理 |
| 🟡 | 代码落盘且无 `sorry`，但未编译过 |
| ❌ | 公开未解问题本身 |

## 模块状态

| 模块 | 内容 | 状态 |
|---|---|---|
| `Goldbach/Statement.lean` | 猜想的原始陈述（零依赖基线） | ✅ |
| `Goldbach/Basic.lean` | 奇偶性、`IsPrime`、唯一偶素数 | ✅ |
| `Goldbach/Statements.lean` | 五个等价/蕴含陈述 | ✅ |
| `Goldbach/Symmetry.lean` | 反射对称 `p ↦ 2n−p`，局部 ⇒ 整体 | ✅ |
| `Goldbach/Refine.lean` | 奇素数细化 | ✅ |
| `Goldbach/ThreePrimes.lean` | 强 ⇒ 弱（二元 ⇒ 三元） | ✅ |
| `Goldbach/Compute.lean` | `isPrimeB` 及其反射引理、见证搜索、`goldbachCheck`、`goldbachUpTo_of_check` | ✅ |
| `Goldbach/Partners.lean` | 伙伴集、对合、唯一不动点、与猜想的等价 | ✅ |
| `Goldbach/Counting.lean` | **计数形式**：`orbit_parity`（对合在 Nodup 封闭列表上的奇偶性）→ `reflect` 对合 → `allPartners_length_parity`（`R(n)` 奇 ⇔ `n` 素） | ✅ |
| `Goldbach/Verified.lean` | `GoldbachUpTo 200`（内核 `decide`）、`even_sum_of_two_primes`（≤ 400）、`three_primes_up_to_403`、`partners_nonempty_200` | ✅ |
| 猜想本体 | — | ❌ |

## `#print axioms` 真实输出

23 条主定理全部只依赖 Lean 的三条标准公理，**没有 `sorryAx`，没有 `Lean.ofReduceBool`，没有自定义 `axiom`，没有 `unsafe`**：

```
'Goldbach.statement_iff_goldbach' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.goldbach_iff_half' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.le_half_of_add_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.goldbach_iff_odd_primes' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.goldbach_iff_all_up_to' does not depend on any axioms
'Goldbach.goldbachEvenUpTo_iff_upTo' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.strong_implies_weak' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.threePrimesUpTo_of_goldbachUpTo' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.isPrimeB_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.goldbachWitness_spec' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.goldbachUpTo_of_check' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.partner_involution' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.self_mem_allPartners' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.goldbach_iff_partners_nonempty' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.goldbach_up_to_200' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.even_sum_of_two_primes' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.three_primes_up_to_403' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.partners_nonempty_200' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.goldbachEvenUpTo_400' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.orbit_parity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.reflect_involutive' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.fix_length' depends on axioms: [propext, Classical.choice, Quot.sound]
'Goldbach.allPartners_length_parity' depends on axioms: [propext, Classical.choice, Quot.sound]
```

复现：

```bash
bash scripts/build.sh                                   # 退出码 0
LEAN_PATH="$(cygpath -w "$PWD/build/lib")" lean.exe scripts/audit.lean
```

## 形式化上界为什么止于 200

`goldbachCheck N` 用试除判素，内核 reduction 的代价近似三次增长。本机 Lean 4.37.1 实测（`decide`，纯内核）：

| N | 时间 |
|---|---|
| 50 | 2.8 s |
| 200 | 17.4 s |
| 500 | > 300 s（放弃） |

`native_decide` 在 N = 500 上同样没能在 300 s 内完成——瓶颈是 reduction 而不是代码生成，所以换编译器没用。**结论：把上界推到 2·10⁴ 并写成定理，在 4.37.1 的现成判素器上不划算。** 改进途径（写成正式义务）见 `docs/OBLIGATIONS.md`：把试除换成布尔筛（`Array` 查表），使总代价从 O(N²) 次 `Nat` 取余降到 O(N log log N) 次数组写入 + 每偶数常数次查表；代价是要额外证明筛的可靠性（`sieve_get_iff`），估计 150–300 行零依赖算术。

## 数值证据（非定理，与 Lean 无依赖）

| 命令 | 结果 |
|---|---|
| `python scripts/verify.py exact --limit 20000` | `ok=True`：复刻 Lean 定义（同一试除、同一半区间搜索）确认 4..40000 全部分解（现在形式化上界是 400，这条仍按原样保留，用于交叉核对判定器语义） |
| `python scripts/verify.py sieve --limit 100000000` | `primes up to limit: 5761455`，总搜索步数 `486023789`，最坏情形 `2n = 60119912`，见证表 sha256 前 16 位 `a4fb9e56419ec38a` |
| `python scripts/parity_fft.py` | 奇偶性 `R(n) ≡ [n ∈ ℙ] (mod 2)` 全区间 n ≤ 2·10⁶，0 反例 |
| `python scripts/parity_check.py` | 局部奇偶性 m ∈ {2,3,4,5,6,8,12} 到 n ≤ 2000，计数恒等式到 n ≤ 20000，循环性 ℓ=3,5,7 到 m ≤ 400，伙伴互素到 n ≤ 3000，S₃ Burnside 到 m ≤ 200 |

这些数字**支撑理论但不构成证明**，Lean 中没有任何结论依赖它们。上文的形式化上界 200 是唯一的"定理级"上界。

## 一句话总结

结构理论全部形式化并通过内核检查（23 条主定理，公理集干净），**包括奇偶性定理的计数形式** `(allPartners n).length % 2 = 1 ↔ IsPrime n`（`Goldbach/Counting.lean`）；猜想本身未证明；形式上界 200 是诚实的信任地板，更大的数值边界只以数值证据形式报告。
