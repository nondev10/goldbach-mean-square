# R2 笔记：LWW 的 parity conjugacy 能不能用到 (L1) 上？

（2027-01-01 下午，读了 arXiv:2610.20242v2 的摘要、引言、§4 的片段）

## 他们证了什么

- Theorem 1: `Σ_{p≤x} μ(p+2) = o(π(x))`，等价 `Σ_{n≤x} Λ(n)μ(n+2)=o(x)`。
- 这是 Hardy–Littlewood–Chowla 猜想的最简情形（`k=ℓ=1`）；是 sieve parity 的"model case"（Hildebrand 1989）。
- 方法：`Type I` + `Type II` 估计；§4.2 的标题是 **"Prime-list operators and parity conjugacy"**。
- **Remark 3**：`h_1=2` 是"for simplicity"；一般 `h_1 ≍ x` 只在 **Quasi-RH for Dirichlet L-functions** 下能推广。

## 和 (L1) 的差别

- 他们的对象：**固定位移**（`h=2`）的 `Λ·μ` 相关。
- 我们要的 `(L1)`：**对所有 `h ≤ X` 求和**的 `Λ·Λ` 相关（带 `sin(2πξh)/h` 权），
  `E(h) = B(h) − X(S(h)−1)`，`B(h)=Σ_{m≤X−h}(Λ(m)−1)(Λ(m+h)−1)`。
- 两边"parity"的用法可能正相反：他们用 μ 那一边的 cancelation 证 `Λ·μ`；我们要的是 `Λ·Λ`。

## 初步判断

- 看不到直接把 `E(h)` 接到 LWW 的 parity conjugacy 上的接口：`E(h)` 里是两个 Λ，
  而 LWW 的定理只说明"Λ 乘 μ 相关小"。**从 `Λ·μ` 到 `Λ·Λ` 没有现成的桥。**
- 他们 Remark 3 也暗示：证的机制对"位移"不稳健（一般 shift 要 Quasi-RH）——
  而我们需要的正是"对所有 h 的求和"，比单个 shift 更强。
- **风险（草稿里写的）成真**：这条 R2 大概是错配。

## 记下来的可借之物

- "parity conjugacy"的用法（把 μ 那一边的 cancelation 通过一个双射/配对传过去）是个模板；
  若能造一个"把 `Λ` 换成 `μ`"的类似双射来处理 `B(h)`，那就能打；暂时没有。
- LWW 用到的 Type II 的 "prime-list operators" 的写法可能对别的平均有用，记个名。
