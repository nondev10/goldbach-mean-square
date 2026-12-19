# HANDOVER — v2 交接

> 更新时间：2026-12-19（首次交接）

## 一句话现状

**猜想未证明，也没有人能证明它。** 本仓库交付的是：一条**全机器检验的归约链**（反射对称、奇素数细化、局部⇒整体、强⇒弱、伙伴集对合）+ 一个**编译器背书的有限验证**，把缺口压缩到一行（`goldbach_iff_partners_nonempty` 的右端）。

**验证状态：待编译。** 见下面 §3 的阻塞项——Lean 工具链 992 MB，本机到 GitHub 的吞吐只有 30–50 KB/s，尚未下载完成。代码已全部写完（无 `sorry`），但**在工具链到位并跑通 `scripts/build.sh` 之前，不得声称"已通过 Lean 验证"**。

## 1. 已完成（离线可读）

```
v2/
  AGENTS.md                 工作约定（红线、工具链、构建）
  ROUTE.md                  与 v1 的路线切分
  Goldbach.lean             顶层 import
  Goldbach/
    Basic.lean              Even/Odd、IsPrime、唯一偶素数=2、素数非2则奇
    Statements.lean         5 个陈述：Goldbach / Half / UpTo / EvenUpTo / Weak
    Symmetry.lean           le_half_of_add_eq、goldbach_iff_half、local⇒global、mono
    Refine.lean             goldbach_iff_odd_primes（奇素数细化）
    ThreePrimes.lean        strong_implies_weak、threePrimesUpTo_of_goldbachUpTo
    Compute.lean            isPrimeB + isPrimeB_iff、goldbachSearch + 反射、goldbachCheck
    Partners.lean           partners/allPartners、partner_involution、self_mem、partner 形式
    Verified.lean           有限实例：GoldbachUpTo 20000（native_decide）
  scripts/
    build.sh                无 lake 编译（LEAN_PATH 手排）
    audit.lean              #print axioms 全清单
    verify.py               独立交叉验证（exact 镜像 / sieve 大范围证据）
  docs/
    OBLIGATIONS.md          证明义务图（核心智力产出）
    SURVEY.md               文献与方法边界（含对 references/ 的核对结论）
    ROUTE.md                （ROUTE.md 的副本，便于顶层可见）
    STATUS.md               审计输出（编译后填）
```

## 2. 下一步（按优先级）

1. **把工具链搞到手**（唯一硬阻塞）。三条路：
   - 等 `D:\Lean\v2-dl\retry_dl.sh` 的后台循环下完（`unzip -tq lean4371.zip` 通过即可）；
   - 用户手动把 `lean-4.37.1-windows.zip` 放到 `D:\Lean\v2-dl\lean4371.zip`；
   - 若都不行：改用 `elan`（`D:\Lean\v2-elan\elan-init.exe`）并让 `ELAN_HOME=D:\Lean\v2-elan`，同样受网络限制。
2. `unzip -q lean4371.zip -d D:/Lean/v2-toolchain` → 确认 `bin/lean.exe`。
3. `bash scripts/build.sh`，逐个修编译错误（预计集中在 `omega` 对 `Nat.sub` 的处理和 `List.all_eq_true` / `List.mem_filter` 的名字上）。
4. 把 `Goldbach/Verified.lean` 的 `20000` 往上推：先测 `10^5`，记录 `native_decide` 耗时到 `docs/STATUS.md`。理论上限受 `isPrimeB` 的 `O(n)` 扫描限制（`N=10^5` 约 3×10^10 次基本操作）。
5. 跑 `scripts/audit.lean`，把输出贴进 `docs/STATUS.md`。**检查是否出现 `sorryAx`**。
6. `git add -A && git commit`（首个提交应包含"未验证"的诚实声明，第二个提交改为"已验证"）。

## 3. 阻塞项与坑

- **网络**：这台机器到 GitHub 的吞吐 30–50 KB/s，`gh-proxy`/`ghfast`/`kkgithub`/`java` 代理全部超时；`127.0.0.1:7897` 的代理端口在监听但走它下载 GitHub 也 0 字节。**不要重复尝试镜像，浪费时间。**
- **并发**：v1 也在下同一个 zip（`D:\lean\lean-windows.zip`，aria2 16 线程）。两个 16 线程任务会互相抢带宽。若我这边长期下不动，可以考虑和 v1 协商"谁先下完共享解压"。
- **磁盘**：D 盘剩 28 GB，E 盘剩 9.2 GB。工具链解压约 3 GB，Mathlib 不要想（2–4 GB olean + 首次构建数小时）。
- **`native_decide`**：会给定理带来 `Lean.ofReduceBool` 依赖。这是**有意为之**（换取大范围验证），但必须在 `docs/STATUS.md` 里显式写出，别让读者以为它是纯内核结论。

## 4. 别做的事

- 不要试图"再包装一次等价命题"当作进展（见 `docs/OBLIGATIONS.md` §5 的判据）。
- 不要 import Mathlib 来偷 `Nat.Prime`：网络下不来，而且会破坏 `ROUTE.md` 的切分。
- 不要把 `IsPrime` 改成 `Mathlib` 风格的定义；`isPrimeB_iff` 的整个证明依赖当前形式。
- 不要删除 `docs/SURVEY.md` 里关于 `references/` 的那段核对结论——那是花时间查过的、别人会重复踩的坑。
