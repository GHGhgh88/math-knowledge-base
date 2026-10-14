---
tags:
  - 每日一题
source: CMC 2019 决赛 数学类低年级组
数学分支:
  - 数学分析
---
## 题目
设 $f$ 在 $[0,1]$ 上 Riemann 可积。令

$$
a_n=\int_0^1 f(x)\sin(n\pi x)\,\mathrm{d}x,\quad n=1,2,\ldots
$$

证明：$\displaystyle\lim_{n\to\infty}a_n=0$。

（CMC 2019 决赛 数学类低年级组）

## 解答
#### 解答：
思路：先用阶梯函数逼近可积函数，化归对特征区间直接计算。

**第一步：对阶梯函数验证。**

设 $g$ 是 $[0,1]$ 上的阶梯函数，即存在分划 $0=t_0<t_1<\cdots<t_m=1$ 及常数 $c_1,\ldots,c_m$ 使得

$$
g(x)=c_k,\quad x\in(t_{k-1},t_k),\;k=1,\ldots,m
$$

则

$$
\begin{aligned}
\int_0^1 g(x)\sin(n\pi x)\,\mathrm{d}x
&=\sum_{k=1}^{m}c_k\int_{t_{k-1}}^{t_k}\sin(n\pi x)\,\mathrm{d}x \\[5pt]
&=\sum_{k=1}^{m}c_k\cdot\frac{\cos(n\pi t_{k-1})-\cos(n\pi t_k)}{n\pi}
\end{aligned}
$$

因此

$$
\left|\int_0^1 g(x)\sin(n\pi x)\,\mathrm{d}x\right|
\leqslant\sum_{k=1}^{m}|c_k|\cdot\frac{2}{n\pi}
=\frac{2}{n\pi}\sum_{k=1}^{m}|c_k|\to0\quad(n\to\infty)
$$

即结论对阶梯函数成立。

**第二步：** 用阶梯函数逼近 $\textcolor{#FF82B2}{f}$。

由于 $f$ 在 $[0,1]$ 上 Riemann 可积，对任意 $\varepsilon>0$，存在阶梯函数 $g$ 使得

$$
\int_0^1|f(x)-g(x)|\,\mathrm{d}x<\varepsilon
$$

（这是 Riemann 可积的 Darboux 等价刻画：上、下积分相等意味着存在阶梯函数的逼近。）

**第三步：估计原积分。**

对任意 $n$，

$$
\begin{aligned}
|a_n|&=\left|\int_0^1 f(x)\sin(n\pi x)\,\mathrm{d}x\right| \\[5pt]
&\leqslant\left|\int_0^1 g(x)\sin(n\pi x)\,\mathrm{d}x\right|
+\int_0^1|f(x)-g(x)|\cdot|\sin(n\pi x)|\,\mathrm{d}x \\[5pt]
&\leqslant\left|\int_0^1 g(x)\sin(n\pi x)\,\mathrm{d}x\right|
+\int_0^1|f(x)-g(x)|\,\mathrm{d}x \\[5pt]
&<\left|\int_0^1 g(x)\sin(n\pi x)\,\mathrm{d}x\right|+\varepsilon
\end{aligned}
$$

由第一步，存在 $N$ 使得当 $n>N$ 时第一项 $<\varepsilon$。于是当 $n>N$ 时 $|a_n|<2\varepsilon$。

由 $\varepsilon$ 的任意性即得 $\displaystyle\lim_{n\to\infty}a_n=0$。QED $\textcolor{yellow}{\blacksquare}$

## 典型规律与思考方向
**1. 逼近法的威力。** Riemann–Lebesgue 引理的证明体现了分析学中「对简单函数验证→逼近一般函数」的标准范式。这不是技巧性的规避，而是 Riemann 积分定义本身的内在结构：可积性等价于可用阶梯函数以 $L^1$ 范数逼近。

**2. 振荡积分的抵消。** 对特征区间 $[a,b]$ 上的常数函数 $c$，有

$$
\int_a^b c\sin(n\pi x)\,\mathrm{d}x
=c\cdot\frac{\cos(n\pi a)-\cos(n\pi b)}{n\pi}=O\!\left(\frac1n\right)
$$

高频振荡使正负部分近乎完全抵消。这是 Riemann–Lebesgue 现象的本质：被积函数的「光滑部分」在高频下平均为零。

**3. 推广。** 将 $\sin(n\pi x)$ 替换为 $\cos(n\pi x)$ 或更一般的 $\mathrm{e}^{\mathrm{i}n\pi x}$，结论同样成立。对任意 $[a,b]$ 上可积的 $f$，有

$$
\lim_{\lambda\to+\infty}\int_a^b f(x)\sin(\lambda x)\,\mathrm{d}x
=\lim_{\lambda\to+\infty}\int_a^b f(x)\cos(\lambda x)\,\mathrm{d}x=0
$$

这是 $L^1$ 理论中 Fourier 系数趋于零的最初等形式。

**4. 竞赛中的定位。** 作为 CMC 决赛低年级组题目，它比初赛题多了一层「从定义出发构造性证明」的要求——不依赖 Fourier 级数的现成理论，而是直接驾驭 Riemann 可积的 $\varepsilon$-$\delta$ 语言。这种回归定义的能力是决赛考察的重点。

