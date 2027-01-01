# Note: the critical `S(X,\xi)` is a theorem

Let `\Lambda` be the von Mangoldt function,
`C(h)=\sum_{n\le X}\Lambda(n)\Lambda(n+h)` (`h\ge0`, `C(0)=\sum_{n\le X}\Lambda(n)^2`),
`\mathfrak S(h)=2C_2\prod_{p|h}\frac{p-1}{p-2}` for even `h` (`0` for odd `h`),
`E(h)=C(h)-X\mathfrak S(h)`, `w_d=C_2g(d)/d`, `g(d)=\prod_{p|d}(p-2)^{-1}` over odd squarefree `d`, so `\sum_d w_d=1`.

Define `S(X,\xi)=\int_{|\alpha|\le\xi}\Big|\sum_{n\le X}\Lambda(n)e(n\alpha)\Big|^2 d\alpha`.

## 1. Exact h-sum

For `0<\xi<\frac12`,

```
S(X,\xi)=2\xi C(0)+2\sum_{1\le h\le X}C(h)\frac{\sin(2\pi\xi h)}{\pi h}.
```

(expand the square, integrate `e(h\alpha)` over `[-\xi,\xi]`, and use `C(h)=0` for `h\ge X`).

## 2. Model h-sum

For `H\ge2`, `\xi\in(0,\frac12)`,

```
\sum_{2\le h\le H,\rm even}\mathfrak S(h)\frac{\sin(2\pi\xi h)}{h}
=C_2\sum_{d\le H,\ d\ \rm odd\ sqfree}\frac{g(d)}{d}F\Big(\Big\lfloor\frac H{2d}\Big\rfloor,4\pi\xi d\Big),
F(M,\varphi)=\sum_{m\le M}\frac{\sin(m\varphi)}{m}.
```

(`\mathfrak S(h)=2C_2\sum_{d|h}g(d)`, put `h=de`, `e=2m`).

## 3. Sawtooth error

For `\varphi\notin2\pi\mathbb Z`, `M\ge1`:

```
\Big|F(M,\varphi)-\frac{\pi-\{\varphi\}_{2\pi}}2\Big|\le\frac1{M|\sin(\varphi/2)|}.
```

(partial summation on `\sum_{m>M}\sin(m\varphi)/m`).

## 4. Evaluating the critical sum

For `\xi=\xi_X\in[X^{-1}\log^3X,\frac14]`,

```
\sum_{2\le h\le X,\rm even}\mathfrak S(h)\frac{\sin(2\pi\xi h)}{h}
=\frac\pi2-\frac12\sum_d w_d\{4\pi\xi d\}_{2\pi}+O\Big(\frac{\log^3X}{X}\Big).
```

Proof: insert 3 into 2; main term `C_2\sum_dg(d)/d\cdot(\pi-\{\}_{2\pi})/2` uses
`C_2\sum_{d\ \rm odd\ sqfree}g(d)/d=\prod_{p>2}(1+\frac1{p(p-2)})=C_2^{-1}`;
error `\ll X^{-1}\sum_{d\le X/2}g(d)/|\sin(2\pi\xi d)|\ll\log^3X/X` by dyadic counting of `\|2\xi d\|`.
(Numerically the error kernel is `\sum_dw_d/|\sin(2\pi\xi d)|=1.9,2.4,2.2` at `X=10^5,10^6,10^7`.)

## 5. Theorem (critical decomposition)

For fixed `m>0` and `\xi=m/\log X`:

```
S(X,\xi)=X(1+2\xi\log(X\xi))-4\xi X+2\sum_{1\le h\le X}E(h)\frac{\sin(2\pi\xi h)}{\pi h}+o(\xi X).
```

Proof: `S=2\xi C(0)+2X\sum\mathfrak S(h)\frac{\sin}{\pi h}+2\sum E(h)\frac{\sin}{\pi h}`;
by 4 (divided by `\pi`, with `\{4\pi\xi d\}_{2\pi}=2\pi\{2\xi d\}`),
`\sum\mathfrak S(h)\frac{\sin}{\pi h}=\frac12-\sum_d w_d\{2\xi d\}+O(\log^3X/X)`;
by `\kappa=1` (report 5.4.46) `\sum_dw_d\{2\xi d\}=\xi[\log(1/\xi)+1]+o(\xi)`;
and `C(0)=X\log X-X+o(X)`. Collect.

## 6. Corollary

At `\xi=m/\log X`:

```
(L1):   \sum_{h\le X}E(h)\frac{\sin(2\pi\xi h)}{\pi h}=o(X)
  <=>   S(X,\xi)=X(1+2\xi\log(X\xi))-4\xi X+o(X).
```

Since `-4\xi X=-4mX/\log X=o(X)`, the whole content of `(L1)` at the critical point is the fluctuation
`2\sum_hE(h)\sin(2\pi\xi h)/(\pi h)`; the deterministic part is `-4\xi X`.

## 7. Perron details for `\kappa=1`

`D(s)=\sum_d g(d)d^{-s}=\frac{\zeta(1+s)}{\zeta(2+2s)}\frac1{1+2^{-1-s}}\Pi(s)`, `\Pi` absolutely convergent for `\mathrm{Re}\,s>-1`.
Perron with `c\in(0,1)`, shift to `\mathrm{Re}\,s=-\sigma_0` (`0<\sigma_0<\frac12`): on that line
`|\zeta(1+s)|\ll T^{1/4+\varepsilon}`, `1/\zeta(2+2s)\ll\log T`, `|\Pi|\ll1`, so the vertical integral is
`\ll x^{-\sigma_0}T^{1/4+\varepsilon}\log T`; with `T=x^2` this is `O(x^{-\sigma_0})`. The residue at `s=0` gives
`\sum_{d\le x}g(d)=c\log x+c_1+O(x^{-\sigma_0})`, hence `\varepsilon(t)=-c/t+O(t^{-1-\sigma_0})` and the power saving.

(Open: the fluctuation. All tools tried in ATTACK-LOG 37–41 fall back to the parity wall.)


## 8. Tail clearing: dyadic Mikawa

For `\xi=1/\log X` and any `A>0`,

```
2\sum_{X^{1/3}\log X\le h\le X}E(h)\frac{\sin(2\pi\xi h)}{\pi h}=O_A\big(X(\log X)^{-A}\big).
```

Proof: dyadic blocks `[D/2,D]`, `X^{1/3}\le D\le X`. Mikawa: for `X^{1/3+\varepsilon}\le H\le X`
`\Psi(X,h)=X\mathfrak S(h)+O(XL^{-A})` for all but `\ll HL^{-A}` even `h\le H`. Take `H=D`.
Good `h` in the block: `|E(h)|\ll XL^{-A}`, contribution `\ll XL^{-A}\sum_{h\in[D/2,D]}1/h\ll XL^{-A}`.
Bad `h`: `|E(h)|\ll X\log X` and their number is `\ll DL^{-A}`, contribution `\ll X\log X\cdot L^{-A}`.
Per block `O(XL^{-A}\log X)`, `O(\log X)` blocks. Odd `h`: `\mathfrak S(h)=0`, `C(h)\ne0` needs one of `n,n+h` a power of 2, so `C(h)\ll\log X\log\log X`, negligible.

Hence at the critical point

```
(L1) <=> 2\sum_{h\le X^{1/3}\log X}E(h)\frac{\sin(2\pi\xi h)}{\pi h}=o(X).
```

The remaining range `h\le X^{1/3}` is the twin-prime core: no unconditional information
(Mikawa-Pintz's `H\ge X^{1/3+\varepsilon}` is the best range known).
