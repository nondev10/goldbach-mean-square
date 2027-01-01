# -*- coding: utf-8 -*-
import io

p = 'paper/stage1-report.md'
s = io.open(p, encoding='utf-8').read()
i = s.index('### 5.5 三张脸')
new = r'''### 5.4.53 第二十二轮：Mikawa 的 dyadic 版本把 `h>X^{1/3}` 的尾巴清掉（纸面）

**命题 53.1**（dyadic Mikawa 版）：`\xi=1/\log X`，则对任意 `A>0`

```text
2\sum_{X^{1/3}\log X\le h\le X}E(h)\frac{\sin(2\pi\xi h)}{\pi h}=O_A\big(X(\log X)^{-A}\big).
```

*证明*。以 `D` 跑遍 `X^{1/3}\le D\le X` 的 dyadic 块 `[D/2,D]`。
Mikawa（`X^{1/3+\varepsilon}\le H\le X`）：`\Psi(X,h)=X\mathfrak S(h)+O(XL^{-A})` 对所有但 `\ll HL^{-A}` 个偶 `h\le H`
（§5.4.31 引；`L=\log X`）。取 `H=D`：不论好坏，块内 `h\in[D/2,D]` 都满足
`|E(h)|\le C(h)+X\mathfrak S(h)\le X\log X`（用 `C(h)\le(\log X)\sum_{n\le X}\Lambda(n)=X\log X`，`\mathfrak S(h)\ll\log\log h`），
所以好 `h` 给 `\ll XL^{-A}\sum_{h\in[D/2,D]}1/h\ll XL^{-A}`，坏 `h` 给
`\ll X\log X\cdot\#\{\text{bad},[D/2,D]\}\cdot\frac2D\ll X\log X\cdot L^{-A}`。
每块 `O_A(XL^{-A}\log X)`，块数 `O(\log X)`，合计 `O_A(X(\log X)^2L^{-A})`。∎

**推论 53.1**：临界点的 `(L1)` 等价于它在短块上的版本：

```text
(L1)\ \Big|_{\rm crit}\iff2\sum_{h\le X^{1/3}\log X}E(h)\frac{\sin(2\pi\xi h)}{\pi h}=o(X).
```

**为什么这不是 §35**：§35 用的是单个 `H=X` 的"除 `\ll X L^{-A}` 个外"，例外集可能落在最小的 `h` 上，`\sum1/h` 可到 `\log X`；
dyadic 版在每个块内把例外数压到 `\ll DL^{-A}`，`\sum_{h\in[D/2,D]}1/h\asymp1` 平了因子 `\log X`——**尾巴就清掉了**。
反过来，`h\le X^{1/3}` 这一段 Mikawa 管不到：那里是孪生素数核心，`\Phi` 的数值主要贡献（`h\le12`）就在这一段里。

'''
s = s[:i] + new + s[i:]
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
