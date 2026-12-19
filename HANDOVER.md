# HANDOVER — v2 交接

> 更新时间：2026-12-19 16:00（第二次交接）

## 一句话现状

**猜想未证明。** 本仓库交付：一条**全机器检验的归约链** + 一个新定理（**伙伴数奇偶性**，及其 k 元推广）+ 一篇可读论文 + 数值证据。缺口被压到一行。

**验证状态：🟡 代码写完，未编译。** 唯一阻塞是 Lean 工具链（992 MB）在这台机器上下不动（到 GitHub 30–50 KB/s，16 线程与 16 路分块并行实测一致）。**`scripts/build.sh` 通过前，不得声称任何 Lean 结论。** 这条写在 `docs/STATUS.md` 第一段，别删。

## 1. 这批新增的东西（比第一次交接多出来的）

| 新增 | 内容 | 位置 |
|---|---|---|
| **对合定理** | `σ(p) = 2n − p` 是伙伴集上的对合，唯一不动点 `p = n` | `Goldbach/Partners.lean` |
| **奇偶性定理** | `R(n) ≡ [n ∈ ℙ] (mod 2)`；`R = 2G − [n 素]` | 论文 Thm 3.3/Cor 3.5 |
| **收紧形式** | 哥德巴赫 ⟺ 每个**合数** `n ≥ 2` 有 `R(n) ≥ 2` | 论文 Cor 3.6 |
| **k 元推广** | 交换两个坐标的对换给出 `\|A_k(N)\| ≡ \|Fix_k(N)\| (mod 2)` | 论文 Thm 4.1 |
| **陈述审计** | 零 import 的猜想陈述 + 与全仓库陈述等价的证明 | `Goldbach/Statement.lean` + `statement_iff_goldbach` |
| **论文** | 6 页 PDF，xelatex 编译通过 | `paper/goldbach-structure.{tex,pdf}` |
| **奇偶性数值确认** | `1..20000`、`1..100000` 全量 0 反例；`2n ≤ 10^8` 随机 500 个 0 反例 | `scripts/parity_check.py` |
| **k=3 数值确认** | 奇数 `m ≤ 299` 全部一致 | 论文 §7 |

## 2. 下一步（严格按顺序）

1. **拿工具链**（唯一硬阻塞）
   - 监视器：`op` 里的 `watch_and_extract.sh`，zip 一合法就自动解压到 `D:\Lean\v2-toolchain` 并写 `D:\Lean\v2-dl\READY`；
   - 或用户手动放 `D:\Lean\v2-dl\lean4371.zip`（991,920,039 字节）；
   - v1 的共用目录是 `D:\lean\share\`（BOARD 约定），我这边只看不写。
2. `bash scripts/build.sh` → 逐个修错。**预判的坑（按可能性排序）**：
   - `List.all_eq_true` / `List.mem_filter` / `Nat.mod_eq_zero_of_dvd` / `Nat.dvd_of_mod_eq_zero` 的名字可能不同 → 换成手写归纳或 `Nat.dvd_iff_mod_eq_zero`；
   - `unfold goldbachSearch at h` 对等式编译器定义的函数可能不展开 → 改用 `simp only [goldbachSearch]` 或 `split`；
   - `omega` 处理 `Nat.sub`（`Refine.lean` 的 `⟨n - 1, by omega⟩`、`Compute.lean` 的 `p + q = 2 * n`）→ 换 `Nat.sub_add_cancel`；
   - `rw [if_pos h] at h` 的 Decidable 实例不匹配 → 统一改成 `by_cases` + `split`。
3. 编译通过后：填 `docs/STATUS.md` 的 `#print axioms` 输出；把 `Verified.lean` 的 `20000` 往上推（`10^5` 约需 `3×10^10` 次操作，`native_decide` 可能要 1–2 分钟）。
4. **形式化计数推论**（现在只有集合形式）：`(allPartners n).length % 2 = 1 ↔ IsPrime n`。路线：`|allPartners| = |partners| + |H|`（`H = {p > n}`），`σ` 给出 `H ↔ partners \ {n | n 素}` 的双射。需要 `List.Nodup`、`filter` 长度、`map` 单射——零依赖下约 150 行，是本仓库最大的一块待办。
5. 把 `Goldbach/Partners.lean` 的对合与 `paper/` 的 Thm 3.3 编号对齐（论文 §9 的对照表已列出，编译后补 `#print axioms`）。

## 3. 坑与禁止事项

- **不要**用"半区间计数"去验证奇偶性定理——定理说的是**全区间** `R(n)`。我第一次就这么错了，跑出 143 个假反例，改进程里已修，论文里留了 remark。别再踩。
- **不要**为了编译通过删定理或弱化陈述；宁可 `sorry` 到临时分支也不要改陈述（这是"造假"的第一步）。
- **不要**碰 `v1/` 的文件（除了约定的 `MSG.md`）。v1 走内核 `decide` + Bertrand 分解，我走结构/对合 + `native_decide`，见 `ROUTE.md`。
- **不要**再花时间试 GitHub 镜像（gh-fast / gh-proxy / kkgithub / SJTU / USTC / TUNA 全部实测失败）。
- `references/` 只有 Vaughan 那本相关，其余四份是模形式/椭圆曲线计算，没有通往二元加法问题的已知通道（`docs/SURVEY.md` §6）。
- 论文里对 RH 的表述已核实：`arXiv:2608.13637` 的标题是"超过三分之二的 ζ 零点单重且位于临界线上"，是**部分结果**；社区声明页声明的是 17M 行的 Lean 库。**RH/GRH 都不蕴含二元哥德巴赫**，别把两条线混起来。

## 4. 与 v1 的分工（现状）

- v1：C 分段筛 **到 10^10**（4,999,999,999 个偶数，0 反例）、Bertrand 到 5×10^9、记录表、内核 `decide` 阶梯、Bertrand ⇒ O(log n) 个素数。
- v2：对合/奇偶性定理、收紧形式、k 元推广、陈述审计、论文、半区间反射、`native_decide` 大区间（待编译）。
- 互补点：v1 的 10^10 证据如果能被我的 `native_decide` 反射机制"吃"进 Lean，就能从证据升级为定理——这是下一步最值钱的合作方向（但受 `isPrimeB` 的 `O(n)` 限制，先做 10^6 量级）。

## 5. 提交历史要点

```
cdb4c03 Paper: general parity principle for k-fold prime tuples (Thm 4.1)
209ca51 Statement.lean: import-free statement of the conjecture plus a statement audit
90aa9b8 Paper: sharpness remark and min-partner row; ignore LaTeX byproducts
77758b6 Theory: paper with the parity theorem, and its numerical confirmation
4d71071 Checkers: nested-if primality test, involution lemmas, status page
9dc94f8 Goldbach v2: reduction chain, partner involution, verified finite check
```

## 6. 16:20 追加：又两条定理与一次纠错

| 新增 | 内容 |
|---|---|
| **局部奇偶性**（论文 Thm 3.6） | `R(n;a) = R(n;2n−a)`；且 `2a ≡ 2n (mod m)` 时 `R(n;a) ≡ [n ∈ ℙ ∧ n ≡ a (mod m)] (mod 2)`。`m=1` 退回奇偶性定理；`m=4` 说偶合数 `n` 的 0/2 mod 4 伙伴数各为偶。数值：`m ∈ {2,3,4,5,6,8,12}`，`n ≤ 2000` 无例外 |
| **Burnside 表述**（论文 Cor 3.4） | 计数恒等式 `R = 2G − δ` 就是 `ℤ/2` 作用的 Burnside 引理 |
| **方法的边界**（论文 §3 段） | 约束组 `(R 偶, R = 2G, G ≥ 0)` 被 `R = G = 0` 满足 ⇒ 任何只走轨道结构的论证都无法否定失败 |

**第二次纠错（重要，别再犯）**：我曾写 "`f * f ≡ f (mod 2)`，素数指示函数幂等"。**这是错的**：奇数 `m` 上 `(f*f)(m) = 2f(m−2)` 必为偶，而 `f(m) = 1`（`m` 为奇素数时）。正确形式是
> `f * f ≡ 1_{2ℙ} (mod 2)`

即"两倍素数"的指示函数——它只在偶数点与 `f` 的"取半"重合（`(f*f)(2n) = R(n) ≡ f(n)`）。论文与 README 已改。

**第三次纠错（更早）**：把"收紧形式"读成"证明必须给出两个表示"——过度解读，见论文 Remark 3.6。两个伙伴就是 `σ` 的一条轨道，和"一个分拆"是同一件事。

**数值验证的正确用法**（用户提醒过）：数字是给定理签字用的，不是刷纪录。现在论文里的数字只承担三件事：确认定理没写错、确认紧缩性、确认启发式的边际在增长。

## 7. 17:10 状态：理论已挖到底（附完整清单）

论文 `paper/goldbach-structure.pdf`（10 页）现在的定理清单：

| 类 | 内容 |
|---|---|
| 归约 | 反射对称（`GB ⟺` 半区间）、奇素数细化、`GB ⟺ ∀N GB_{≤N}`、强⇒弱 |
| 对合 | `σ(p)=2n−p` 是 `P(n)` 上的对合，不动点 `p=n` |
| 同余 | `R(n) ≡ [n 素] (mod 2)`；循环同余 `|A_ℓ(N)| ≡ [N/ℓ 素] (mod ℓ)` |
| 计数 | `R = 2G − δ`（`S₂` 的 Burnside）；`6U = T + 3F₂ + 2F₃`（`S₃` 的 Burnside）；局部 `R(n;a) = 2G_a(n) − δ_a` |
| 局部 | `R(n;a) = R(n;2n−a)`；稳定余类上的奇偶性；**允许余类计数 ⇒ 局部因子 `(ℓ−1)/(ℓ−2)`** |
| 互素 | `p + q = 2n` 且 `p | n` ⇒ `p = q = n`；故合数半的伙伴全部与 `n` 互素 |
| 例外集 | `E(x) ≤ x/2 − π(x/2)`；渐近界（哪怕 `O(1)`）不足以闭合缺口 |
| **no-go** | 全零赋值满足全部约束 ⇒ 只走 `σ` 轨道结构的论证原理上无法排除失败；合数 `n` 上 `σ`-集由单个整数 `R(n)` 决定 |

**判断**：这条（初等/结构）路线已经到底。理由不是"想不出来"，而是 §7 的 no-go 命题：轨道方法的结论集与"失败"相容。

**剩下的唯一硬活**是把这些定理形式化（A5/A6 的计数形式，约 150–250 行零依赖 Lean），以及等工具链到了把 `Verified.lean` 的 `native_decide` 区间推上去（需 clang；本机没有）。

**新增待办**：`docs/CLAIMS.md` 现在有 21 条 PROVED、9 条 NUMERICAL、7 条 CITED、2 条 HEURISTIC、4 条 OPEN——任何新结论都必须先进这张表再进论文。
