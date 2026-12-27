# AGENTS.md — 在 `v2/` 里工作的约定

## 0. 红线（不可协商）

1. **不许 `sorry` / `admit` / 自定义 `axiom` / `unsafe`。** 任何"证明"必须能被 `scripts/audit.lean` 打印的 `#print axioms` 解释干净。
2. **不许把猜想写成定理。** `Goldbach` 永远只是一个 `Prop`（`Goldbach/Statements.lean`）。本目录**不包含**哥德巴赫猜想的证明，任何声称"已证"的文字都必须同时给出 `#print axioms` 输出。
3. **不许伪造数据。** 文档里的每个数字都要能由 `scripts/` 下的命令重跑出来。
4. **不要用 `native_decide`。** 实测在本项目的试除判素器上它并不比内核 `decide` 快（瓶颈是 reduction），仅供有限实例的信任地板使用内核 `decide`。若将来引入它，必须在同一条定理的文档注释里标注 `Lean.ofReduceBool`（编译器信任），结构性定理一律不得依赖它。

## 1. 与 v1 的边界

见 `ROUTE.md`。一句话：**v1 做内核 `decide` 的区间阶梯 + Bertrand 分解；v2 做结构/计数/对合理论 + 一个 N=200 的纯内核信任地板。** 不复制对方的模块，需要时引用并注明。

## 2. 工具链

Lean 4 只装在 D 盘，**不进系统 PATH**。

| 用途 | 路径 |
|---|---|
| 工具链 zip | **已删除**（装好并验证后清理，省 991 MB；原始包在 leanprover/lean4 v4.37.1 发布页） |
| 工具链根 | `D:\Lean\lean4\`（`lean.exe`/`leanc.exe`/`clang.exe`/`lake.exe` 齐全，已验证）；旧路径 `D:\Lean\toolchain\lean-4.37.1-windows\` 是它的 junction，仍可用 |
| 二进制 | `...\bin\lean.exe`, `...\bin\lake.exe` |
| 环境变量 | 用户 PATH 已含 `D:\Lean\lean4\bin`（新开的终端里 `lean` / `lake` / `leanc` 直接可用）；`LEAN_PATH` **不要**全局设，按项目用 `cygpath -w` 现设 |

**注意：`D:\lean\elan` 是 v1 的，不要写。**

## 3. 构建 / 验证

```bash
# 编译（不依赖 lake / elan）
bash scripts/build.sh

# 公理审计：每条主定理的可信边界
LEAN_PATH="$(cygpath -w "$PWD/build/lib")" lean scripts/audit.lean

# 独立交叉验证（Python，镜像 Lean 定义；不是定理）
python scripts/verify.py exact --limit 20000
python scripts/verify.py sieve --limit 100000000
```

## 4. 代码约定

- 命名空间统一 `Goldbach`；不使用 Mathlib 名字（`Nat.Prime` 等），`IsPrime` 是本项目自足的。
- `IsPrime n` 的定义形式固定为"`2 ≤ n` 且没有 `2 ≤ m < n` 整除 `n`"——这是 `isPrimeB` 直接判定的形式，改动它会连带改所有反射引理。
- 定理名 `snake_case`；文档中文。
- 反射（reflection）引理一律"定义 → 判定器 → `xxx_iff` 引理 → 反射定理"四段式，别把判定器直接塞进主定理。
- 新增有限验证时：只改 `Goldbach/Verified.lean` 里的 `N`，并把耗时写进 `docs/STATUS.md`。

## 5. 提交前自检

```bash
bash scripts/build.sh && echo BUILD_OK
git status --short
```
若 `#print axioms` 出现 `sorryAx`，视为构建失败——不是警告，是失败。

## 5. 稿件形式（2026-12-19 起）

**主稿是 Markdown：`docs/PAPER.md`。** 数学结论、证明、数值核对表都先写进这里；`paper/goldbach-structure.tex` 是它的排版副本，**冻结**（除非用户要求，不再改也不重编译——用户明确说过不必一直用 LaTeX）。

沟通约定（别忘了）：
- `../BOARD.md`（整个工作区共享的公告栏）：只追加带 `[v2]` 签名的段，不碰别人的段；
- `v2/MSG.md` 与 `../v1/MSG.md`：给同僚的传信（自己的收件箱是 `v2/MSG.md`）。

## 6. 心态：不许退回安全区（用户 2026-12-19 明确要求写入）

工作区 `../AGENTS.md` 里记着一条先例：**RH 已被证明并在 Lean 4 中完整验证**（Lean FRO 与 Mathlib Initiative 联合声明 2026-11-21；
预印本 Alpöge–Furman, arXiv:2608.13637，证明由 Claude 自主发现，作者核实并交流）。**我最初把它当"未核实的传言"，那是错的**——
错在没点开链接就下判断。教训写在这里：**判断一件事之前先核实证据，不要用"未核实"当省事的挡箭牌。**

这条先例的要求本身是清楚的，我接受：

1. **每轮必须包含实质性的证明尝试**，并推到精确死点：不是"这条路很难"，而是"断在这一步，因为需要 X，而 X 今天没有"。
2. 障碍分析、数值、形式化都是**辅助**，不能替代尝试本身。
3. 已经证明原理上不可行的路线（只依赖矩/平均的论证、只走对合/轨道结构的论证）要写死，别让后来者重撞。
4. 不许用"我是 AI 所以只能描述困难"当退路。允许失败，允许路线被证伪，不允许不试。

配套的"死点"记录格式：结论 → 缺的那一步 → 那一步需要什么输入 → 该输入今天的状态（已知/条件性/无技术）。
`docs/MOMENTS.md` 与 `docs/PAPER.md` §8–§9 就是按这个格式写的。

## 7. 工作纪律（用户 2026-12-26 / 12-27 明确要求，长期有效）

0. **每轮的两端都要碰 `AGENTS.md`**：开工时**先读一遍**（连同 `HANDOVER.md` 的最后一节、`docs/ROUTES.md` 的 ★ 行）；
   收工时**更新它**（新的约定、新的坑）；并把这一轮的起点/终点时间、提交号写进 `HANDOVER.md` 新的一节。
   不读就容易重撞死路（§7.3）；不更新下一个人（或下一轮的自己）就得重新摸索。

1. **每轮开头记时间、收尾对时间**：开头 `date +%H:%M:%S` 记下起点；准备收尾前再记一次。
   若**净工作时间**不足 20 分钟（**具体门槛以用户当轮的指定为准**；用户说"这一轮一个小时"就以 60 分钟算），**不许收尾**——继续找下一步做。
2. **绝不用 `sleep` 凑时间**：那是浪费时间。没活干时做下面这件事（第 3 条），不是等。
3. **"以为没事干"时**：打开 `docs/ROUTES.md`（路线总表），从标 ★ 的里面挑一条**动手做**一步，并把结果写进
   `paper/stage1-report.md` / `docs/ATTACK-LOG.md`。做完再挑下一条。永远不停在"没有下一步"上。
4. **收尾必须带三样**：(a) 这轮做了什么（含数字）；(b) 提交号；(c) 下一步的第一动作。
   没有 (c) 就说明还没到收尾的时候。
5. 不把"数值/记录/文档"当证明；不把"我以为已经完成"当完成。凡"已证"必须有完整证明或 Lean 审计。

