# HANDOVER — v2 交接

> 更新时间：2026-12-19 17:55（第三次交接：工具链到位，构建转绿）

## 一句话现状

**猜想未证明。** 本仓库交付：一条**全机器检验的归约链** + 一个新定理（**伙伴数奇偶性**，及其 k 元推广）+ 一篇可读论文 + 数值证据。缺口被压到一行。

**验证状态：✅ `bash scripts/build.sh` 退出码 0；九个模块 + 根模块全部编译；`scripts/audit.lean` 的 19 条 `#print axioms` 只含 Lean 三条标准公理（无 `sorryAx`、无 `ofReduceBool`）。**

工具链（用户提供的 zip，已解压验证后删除 zip）：`D:\Lean\lean4\bin`（已在用户 PATH 里，新终端直接 `lean`），`Lean (version 4.37.1, x86_64-w64-windows-gnu, commit 6be762c4573d467cf3159beda61a8e74cc269a36, Release)`。`scripts/build.sh` 会自动定位；`LEAN_PATH` 必须经 `cygpath -w` 转成原生 Windows 路径，否则 Lean 报 `unknown module prefix 'Goldbach'`（踩过的坑）。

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

1. **构建已转绿。** 复现：`bash scripts/build.sh`（退出码 0）→ `LEAN_PATH="$(cygpath -w "$PWD/build/lib")" lean.exe scripts/audit.lean`。
2. **实测过的坑**（都已修，别再撞）：
   - core 里没有裸 `le_refl`/`le_trans`，要写 `Nat.le_refl`/`Nat.le_trans`；
   - core 里没有 `by_contra`/`push_neg`/`linarith`（全是 Mathlib）；
   - `LEAN_PATH` 必须是 `cygpath -w` 的原生路径；
   - `omega` 要先 `have h2 := hp.1` 才能吃 `IsPrime` 的投影；`Nat.sub` 目标先补一条界（如 `have hp2 : p ≤ 2*n := by omega`）再 `omega`；
   - 两个 `set_option ... in` 不能串联；写成 `section` + 无 `in` 的 `set_option` 即可；
   - docstring 不能直接挂在 `section` 上（要挂在 `theorem` 上）。
3. **形式化上界停在 200（有意为之）。** 纯内核 `decide` 实测：N=50 → 2.8 s，N=200 → 17.4 s，N=500 → >300 s；`native_decide` 在 N=500 上同样 >300 s（瓶颈是 reduction，不是代码生成）。所以本项目**不用** `native_decide`，`docs/STATUS.md` 有计时表。要推上界必须把试除换成布尔筛 + `Array` 查表（`docs/OBLIGATIONS.md` 里是正式的开放义务）。
4. **形式化计数推论**（现在只有集合形式）：`(allPartners n).length % 2 = 1 ↔ IsPrime n`。路线：`|allPartners| = |partners| + |H|`（`H = {p > n}`），`σ` 给出 `H ↔ partners \ {n | n 素}` 的双射。需要 `List.Nodup`、`filter` 长度、`map` 单射——零依赖下约 150 行，是本仓库最大的一块待办。
5. 把 `Goldbach/Partners.lean` 的对合与 `paper/` 的 Thm 3.3 编号对齐（论文 §9 的对照表已列出，编译后补 `#print axioms`）。

## 3. 坑与禁止事项

- **不要**用"半区间计数"去验证奇偶性定理——定理说的是**全区间** `R(n)`。我第一次就这么错了，跑出 143 个假反例，改进程里已修，论文里留了 remark。别再踩。
- **不要**为了编译通过删定理或弱化陈述；宁可 `sorry` 到临时分支也不要改陈述（这是"造假"的第一步）。
- **不要**碰 `v1/` 的文件（除了约定的 `MSG.md`）。v1 走内核 `decide` 的大区间阶梯 + Bertrand 分解，我走结构/对合/计数理论 + 一个 N=200 的信任地板，见 `ROUTE.md`。
- **不要**再花时间试 GitHub 镜像（gh-fast / gh-proxy / kkgithub / SJTU / USTC / TUNA 全部实测失败）。
- `references/` 只有 Vaughan 那本相关，其余四份是模形式/椭圆曲线计算，没有通往二元加法问题的已知通道（`docs/SURVEY.md` §6）。
- 论文里对 RH 的表述已核实：`arXiv:2608.13637` 的标题是"超过三分之二的 ζ 零点单重且位于临界线上"，是**部分结果**；社区声明页声明的是 17M 行的 Lean 库。**RH/GRH 都不蕴含二元哥德巴赫**，别把两条线混起来。

## 4. 与 v1 的分工（现状）

- v1：C 分段筛 **到 10^10**（4,999,999,999 个偶数，0 反例）、Bertrand 到 5×10^9、记录表、内核 `decide` 阶梯、Bertrand ⇒ O(log n) 个素数。
- v2：对合/奇偶性定理、收紧形式、k 元推广、陈述审计、论文、半区间反射、N=200 的纯内核信任地板（已编译、已审计）。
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

**计数形式已于 18:15 形式化**（见 §9），所以剩下的只有工程性的一项：用布尔筛替换试除以抬高形式化上界（`docs/OBLIGATIONS.md`）。

## 8. 17:55 追加：构建转绿

| 项 | 结果 |
|---|---|
| `bash scripts/build.sh` | 退出码 0，`build/lib/Goldbach/*.olean` 九个模块 + 根模块齐全 |
| `scripts/audit.lean` | 19 条 `#print axioms` 全部只有 `[propext, Classical.choice, Quot.sound]`（`goldbach_iff_all_up_to` 甚至零公理） |
| `Verified.lean` | `goldbach_up_to_200`（内核 `decide`）、`even_sum_of_two_primes`（≤400）、`three_primes_up_to_403`、`partners_nonempty_200` |
| 卫生检查 | `Goldbach/*.lean` 无 `sorry`/`admit`/自定义 `axiom`/`unsafe`/`native_decide` |

## 9. 18:15 追加：奇偶性定理的计数形式已形式化

`Goldbach/Counting.lean`（新模块，已进 `scripts/build.sh` 与根模块）现在包含：

| 定理 | 内容 |
|---|---|
| `orbit_parity` | **通用轨道引理**：若 `σ` 是对合、`l` 无重且对 `σ` 封闭，则 `l.length % 2 = (l.filter (σ· == ·)).length % 2`。证明靠整条轨道删除（不动点单独删，非不动点连同 `σ` 像一起 `List.erase`），`termination_by l.length` |
| `reflect`、`reflect_involutive` | `p ↦ 2n − p` 在 `[0, 2n]` 上定义、外面取恒等，于是是 `Nat` 上的全局对合 |
| `mem_allPartners_reflect` | 伙伴集在反射下封闭 |
| `reflect_fixed_iff`、`fix_length` | 伙伴集内的不动点恰为 `n`；不动点个数 `= if isPrimeB n then 1 else 0` |
| `allPartners_length_parity` | **`(allPartners n).length % 2 = 1 ↔ IsPrime n`**（`n ≥ 2`） |

`scripts/audit.lean` 已加四行 `#print axioms`，全部只含 `[propext, Classical.choice, Quot.sound]`。这就是论文 Theorem 3.3 / Corollary 3.5 的机检版本——**至此论文里所有初等/结构定理都有了 Lean 对应物**。

**新增待办**：`docs/CLAIMS.md` 现在有 21 条 PROVED、9 条 NUMERICAL、7 条 CITED、2 条 HEURISTIC、4 条 OPEN——任何新结论都必须先进这张表再进论文。

## 10. 20:xx 追加：一阶段报告已成型

**`paper/stage1-report.md`** 是本目录现在的主交付物（Markdown，不用 LaTeX）。它是完整的阶段论文：
摘要、验收标准、结构理论（含计数形式与 no-go）、矩理论（两条精确恒等式 + 无条件下界）、
缺口的三种坐标系（矩/例外集/圆法 + 短区间指数溯源）、RH/GRH 状态与无条件化清单、
**完整的试错记录（我自己的四个错 + 十条被写死的路线 + 一次失败的数值实验）**、形式化状态、精确死点表、复现命令、参考文献。

之后接手的人**先读这一份**，再按需下钻到 `docs/*.md`。

## 11. 2026-12-20 04:00 交接（第四次）

**环境事故**：2026-12-19 18:20 UTC 起，这台机器（DESKTOP-M1E9BR9）的**进程启动器坏了**——
`echo ok`、`cmd /c echo ok`、`true`、`execution: detached` 四种方式全部超时，报错固定为
`Process tree termination could not be confirmed: the process listing failed before the kill`；
而**文件读写正常**（`read`/`write`/`edit` 全通）。用户重启后仍然如此（03:45 复测）。
⇒ 这一轮的全部工作只能落**文件**，不能跑脚本、不能 commit。**接手第一件事就是补做下面两件。**

### 11.0 2026-12-20 05:20 更新：机器恢复，上面的事都补完了

用户重启 Windows 后 shell 恢复（坏的是 Windows 的进程枚举，不是 Capy）。

- **已提交前状态**：`zeros_probe.py`、`zeros_corr.py`、`mainterm.py`、报告与三份 docs 全部落盘，本轮一次性 commit。
- **第 2 项（复核 `c`）结论：`c = 1.1674` 不是 bug，是我的模型太粗。** 它等于实测比值
  `r₂/(M)`；而 `(c−1)log N` 在四个十倍段上是 2.51、2.49、2.43、2.39 —— 近似常数，
  说明那个常数在吸收已知的 `1/log N` 修正。改成 `r₂ = M(1+C/log N)`、`C = 2.351` 之后
  `std(E)/√N` 从 0.15–0.18 降到 **0.058–0.075**。报告 §7.4(b) 已按新表重写（旧表作废）。
- **`zeros_corr.py` 结论：关闭（方法不可判定）。** `K ≤ 200`、`n ≤ 2·10⁵`：
  `std(Z_K)/std(E)` = 0.071, 0.174, 0.342, 0.677；外推全零点幅度比 **1.00**；`corr < 0.033`。
  即 **尺度是零点的，形状不是可截断的**（逐点和只有条件收敛，`Σ1/γ = ∞`）。
  报告 §6.6.3 已改写为这次失败的完整记录（含我用固定 `n` 窗口滤波的错误，§7.1 第 7 条）。

### 11.1 待补做的两件事（已由 §11.0 解决，保留原文以备核对）

1. `git add -A && git commit`：未提交的内容是
   `scripts/zeros_probe.py`（Fujii 验证，§6.5）、`scripts/zeros_corr.py`（§6.6.3 的相关性实验，**未跑过**）、
   `paper/stage1-report.md` 新增的 §6.5/§6.6 + §9.3 两行 + §10 命令，
   以及 `HANDOVER.md`/`docs/ATTACK-LOG.md`/`docs/OBLIGATIONS.md` 的本轮增补。
2. 复算 `std(E)` 表（§7.4(b)）并**核对 `c`**：论文写的是"拟合 `c = 1.1674`"，但按 `shortint.py` 的
   `M(n) = S(n)·2n/log²(2n)` 与 `S(n)` 的初始化（`2·P2`，**缺** `∏_{p>2}(1−1/(p−1)²)` 因子），
   量级推算给的 `c` 应在 `0.5–0.9` 之间而不是 `1.167`。两种可能：(a) 当时的拟合基不是这条 `M`；
   (b) 表里的 `std(E)` 混入了系统性偏差。**在核对前，§7.4(b) 与 §6.5 的常数结论都要标成待复核。**

### 11.2 本轮新增的数学内容（已写入论文）

| 内容 | 位置 | 性质 |
|---|---|---|
| Fujii 显式公式的数值复现（残差 `/(N log³N)` = 0.0011, −0.0003, 0.0071） | §6.5 | 已算成（脚本在盘上，未提交），**不是**对定理的证明 |
| 推论 6.1：逐点显式界 ⇒ 大 `n` 哥德巴赫（含显式 `N₀`） | §6.6.1 | 条件命题，证明在本报告内，**不是**新定理 |
| 逐点死点的解析版（与定理 3.11 同构：平均信息 ⇒ 无法排除单个零点） | §6.6.2 | 论证，已写死 |
| 相关性实验设计（`E(n)` vs 截断零点和 `Z_K(n)`） | §6.6.3 + `scripts/zeros_corr.py` | **未跑**，是本阶段第一优先 |

### 11.3 我对下一阶段判断

- **不要**再往"平均/矩/例外集"方向加东西：定理 3.11 与 §5 已经写死这条路。
- 唯一还有结构的路是 **§6.6.1 的显式常数清单**：`Δ(n)` 的逐点显式界。它要么给出一个新定理
  （"GRH + 显式常数 ⇒ 大 `n` 哥德巴赫"，即便 `N₀` 大到 `10^{100}` 也是有内容的），
  要么在推导中撞到与 §5.3 同一个 `log n` 缺口——两种结局都值得做完。
- `zeros_corr.py` 的结果决定 6.6.1 的地基是否成立，**先跑它**。

## 12. 2026-12-25 追加（第五次交接）

提交到 `93e06d3` 为止。本轮三件事，全部已核可复现：

| 新东西 | 位置 | 性质 |
|---|---|---|
| 窗口化（Cesàro）显式公式的数值核对：残差/误差界 ≤ 0.033（`N=5·10⁴, 2·10⁵`，`H=50..10⁴`，20/100 个零点） | `scripts/cesaro_probe.py`，报告 §5.4⁗ | 已算；并由此解出阈值 `c>2`（`H=c log²N`） |
| `r₂(n)` 主项的**两阶展开**：`r₂ = 𝔖 n/log²n·(1 + 2/log n + 4.355/log²n + …)`，`C=2` 由 `E[log t]=−1` 推出、`D=4.355` 由 `2−π²/6` 推出 | 报告 §5.4⁵/7.4(e) | 推导+数值（二参拟合回 `(2.047, 4.498)`） |
| 逐点零点和实验关闭（上一轮），以及三段分解（引理 6.2） | 报告 §6.6.3/6.6.4 | 已写死 |

**下一步（按价值排序）**

1. **义务 D1 唯一未做的部分**：把 §6.6.3 那个条件收敛的单和换成一个**收敛**的表述。
   现在有三条候选：窗口化（`§5.4⁗` 已验证可用）、Cesàro 平均、或 `log n` 平均。
   评价标准很简单：写出来之后能不能给出**显式常数**。
2. **显式常数的现实检查**：`§5.4⁗` 的墙 `c > 2` 是从 LZ-2017 的 `O(·)` 里解出来的，而那个 `O` 没有显式常数。
   若要走"GRH ⇒ 大 `n` 哥德巴赫"，第一件实事是把 LZ-2017 的推导用显式常数重做一遍——
   这是一篇论文的工作量，但每一环都是已知技术。
3. 不要再碰：平均/矩、例外集、对合结构（已写死，见 `docs/ATTACK-LOG.md` §14–17 与定理 3.11）。

## 13. 2026-12-26 追加：三处自我更正 + 一处文献对上号

提交到 `2b903e6`。这一轮没有新算，是把上一轮的三处**过强/错误**的表述改正，并补上文献核对：

1. **§6.6.2 原文错**：我写过"GRH ⇒ 大 `n` 的哥德巴赫是文献中的标准启发式"。**不是。**
   GRH 对二元问题的标准后果是**平均的** `E(X) ≪ X^{1/2+ε}`（Hardy–Littlewood 1924）；
   没有任何文献声称 RH/GRH 蕴含大 `n` 的二元哥德巴赫。条件性路线是 Linnik 的"加 `K` 个 2 的幂"
   （`K=6` 无条件、`K=5` 在 GRH 下），或在 GRH 上再加谱假设。所以推论 6.1 是**自设条件命题**，不是引用。
2. **§6.6.3 的"外推 1.00"错**：`Σ_{γ>0}1/|ρ|² ≈ 0.0231`，200 个零点已覆盖 91%（`0.0210`），
   外推系数是 `√(0.0231/0.0210) ≈ 1.05`，不是 `√(0.0462/0.0210) ≈ 1.48`——我把含共轭对的全和
   `0.0462` 与只含正 `γ` 的 `0.0210` 混用了。改正后的说法：同一滤波下全零点振荡的典型幅度
   是残差的 **约 0.7 倍**（不是恰好 1）。
3. **§6.6.3 引用的旧数字**（`|corr| < 0.001`）来自坏掉的第一版脚本，已换成改正后的 `< 0.033`。

**文献对上号（重要，避免把重发现当新结果）**：Languasco–Zaccagnini（arXiv:1606.00869）的**无条件** Cesàro 恒等式
含一个**双重零点和** `Σ_{ρ₁,ρ₂} Γ(ρ₁)Γ(ρ₂)/Γ(ρ₁+ρ₂+k+1)·N^{ρ₁+ρ₂}`，模长 `N^{Re(ρ₁+ρ₂)} = N`——
这正是引理 6.2 第三项（实测双和 `≍ n`）的**平均版本**。所以 §6.6.4 的三段分解是已知恒等式的
`k→0` 逐点影子，不是新结果；报告已加这句话。

**下一步不变**：义务 D1（把 §6.6.3 的条件收敛单和换成收敛表述）；以及用显式常数重做 LZ-2017 的 `O(·)`。
