# docs/ 索引

**当前状态**：哥德巴赫猜想仍未证明。**最新工作**（2027-01-01，第 24 轮）见
`paper/stage1-report.md` 的 §5.4.24–§5.4.55 与 `docs/SESSION-2027-01-01.md`。
下面按"现在还有效"和"历史归档"分开。

## 一、现在还有效的（以 2027-01-01 为准）

| 文件 | 是什么 | 状态 |
|---|---|---|
| `paper/stage1-report.md` | **主报告**（唯一的"活"文档）。§5.4.24–§5.4.55 是 2026-12-31 到 2027-01-01 的结果 | 活 |
| `paper/note-criticalS.md` | 临界 `S(X,\xi)` 定理（§5.4.51–51.4.53）的独立短稿 | 活 |
| `paper/note-L1.md` | `(L1)` 的定义、死点、数值形状 | 活 |
| `paper/note-sawtooth.md` | 锯齿和 `A(\xi)` 与 `\kappa=1` 的推导 | 活 |
| `paper/note-continuation.md` | §5.4.36–§5.4.46 的推导细节 | 活 |
| `docs/CLAIMS.md` | **逐条登记**（Z1–Z26）：每句话标 PROVED/HEURISTIC/NUMERICAL/OPEN | 活 |
| `docs/ATTACK-LOG.md` | 失败记录 §1–§44（每条都有死点） | 活 |
| `docs/ROUTES.md` | 路线清单（A/B/…/§I 暂不使用） | 活 |
| `docs/DISTANCE.md` | 离哥猜还差多远（距离表） | 活 |
| `docs/SESSION-2027-01-01.md` | 2027-01-01 的逐轮工作日志（第 17–24 轮） | 活 |
| `docs/IDEAS.md` | 想法碎片 | 活（未整理） |
| `docs/DREAM-2027-01-01.md` | 大方向草案 | 活（未整理） |
| `docs/NOTE-charfun-2027-01-01.md` | `w_d` 特征函数 `1−ReF(α)∼π²|α|/2` | 活 |
| `docs/ROUTE-DRAFT-2027-01-01.md`, `ROUTE-R1-note.md`, `ROUTE-R2-LWW.md` | 路线草案与两条读文献笔记 | 活（草稿） |
| `HANDOVER.md`（根目录） | 交接：§1–§33，按轮次记 | 活 |
| `AGENTS.md`（根目录） | 规则 + 教训 1–17 | 活 |

## 二、历史归档（2026-12-31 之前，仅供溯源）

这些文件里的事实仍然成立，但**结论已被 `paper/stage1-report.md` 与 `CLAIMS.md` 覆盖**；
引用它们时以 `CLAIMS.md` 的编号为准。

| 文件 | 是什么 | 备注 |
|---|---|---|
| `docs/PAPER.md` | 最早期（2026-12-20）的"结构论文"草稿 | 归档；对应 `CLAIMS.md` A 系列 |
| `docs/OBLIGATIONS.md` | 证明义务图（2026-12-26） | 归档 |
| `docs/MOMENTS.md` | 矩方法细节（2026-12-20） | 归档 |
| `docs/STATUS.md` | 形式化审计（2026-12-19） | 归档 |
| `docs/SURVEY.md` | 文献综述（2026-12-19） | 归档 |
| `docs/ROADMAP-FORMALIZATION.md` | Lean 形式化路线（2026-12-19） | 归档（Lean 被用户禁用） |
| `docs/ROUTE.md` | 与 v1 的分工（2026-12-19） | 归档 |
| `docs/SESSION-2026-12-31.md` | 前一天（2026-12-31）的会话日志 | 归档 |

## 三、一句话现状（2027-01-01 19:45）

- **无条件的**：`R(X,\xi)\le4\xi X\log X+C_0X`（§5.4.24）、`\kappa=1`（§5.4.46）、
  临界 `S` 的定理（§5.4.51，推论 51.1：`(L1)`⇔`\Phi=o(X)`）、dyadic Mikawa 清掉 `h>X^{1/3}` 尾巴（§5.4.53）。
- **唯一的硬点**：`\Phi(X)=\sum_{h\le X^{1/3}\log X}E(h)\frac{\sin(2\pi\xi h)}{\pi h}=o(X)`，
  即固定小位移 `\Lambda\Lambda` 相关（孪生素数核心 / parity）。
- `\Phi=O(X)` 无条件（LP 的 (10)），要的是 `o(X)`。
