---
tags:
  - 每日一题
source: 第十四届 CMC 数学A类 预赛 第四题
数学分支:
  - 数学分析
  - [[1 数学分析/13.傅里叶级数/13.2 Fourier级数的收敛性]]
  - [[1 数学分析/8.定积分/8.5 积分不等式]]
---
## 题目
设 $f\in C^2[0,\pi]$，且满足 $f(0)=f(\pi)=0$。证明：
$$
\int_{0}^{\pi}[f''(x)]^{2}\,\mathrm{d}x
\geqslant \int_{0}^{\pi}[f(x)]^{2}\,\mathrm{d}x,
$$
并确定等号成立的条件。

## 解答
**思路：** 利用 Fourier 正弦级数展开，将积分不等式转化为系数不等式。这是 Wirtinger 型不等式的二阶推广。

#### 解答：
**第一步：奇延拓与 Fourier 展开。** 将 $f$ 奇延拓到 $[-\pi,\pi]$，由于 $f(0)=f(\pi)=0$ 且 $f\in C^2$，延拓后仍是光滑的。在 $[0,\pi]$ 上，$f$ 可展开为正弦级数
$$
f(x)=\sum_{n=1}^{\infty}b_n\sin nx,
$$
其中
$$
b_n=\frac{2}{\pi}\int_{0}^{\pi}f(x)\sin nx\,\mathrm{d}x.
$$
**第二步：导数与系数的关系。** 分部积分两次：
$$
\begin{align*}
b_n &=\frac{2}{\pi}\int_{0}^{\pi}f(x)\sin nx\,\mathrm{d}x \\
&=-\frac{2}{n\pi}\int_{0}^{\pi}f'(x)\cos nx\,\mathrm{d}x \\
&=-\frac{2}{n^{2}\pi}\int_{0}^{\pi}f''(x)\sin nx\,\mathrm{d}x
=-\frac{c_n}{n^{2}},
\end{align*}
$$
其中 $c_n=\frac{2}{\pi}\int_{0}^{\pi}f''(x)\sin nx\,\mathrm{d}x$ 是 $f''$ 的正弦系数。当 $n\geqslant 1$ 时，$|b_n|=|c_n|/n^{2}\leqslant |c_n|$。

**第三步：Parseval 等式两端比较。** 对 $f$ 和 $f''$ 分别应用 Parseval 等式：
$$
\begin{align*}
\int_{0}^{\pi}[f(x)]^{2}\,\mathrm{d}x
&=\frac{\pi}{2}\sum_{n=1}^{\infty} b_n^{2}, \\
\int_{0}^{\pi}[f''(x)]^{2}\,\mathrm{d}x
&=\frac{\pi}{2}\sum_{n=1}^{\infty} c_n^{2}.
\end{align*}
$$
由第二步得 $c_n^{2}=n^{4}b_n^{2}$，代入第二式：
$$
\int_{0}^{\pi}[f''(x)]^{2}\,\mathrm{d}x
=\frac{\pi}{2}\sum_{n=1}^{\infty} n^{4}b_n^{2}
\geqslant \frac{\pi}{2}\sum_{n=1}^{\infty} b_n^{2}
=\int_{0}^{\pi}[f(x)]^{2}\,\mathrm{d}x,
$$
不等式得证。等号成立当且仅当对所有 $n\geqslant 2$ 有 $b_n=0$，即 $f(x)=A\sin x$。代入边界条件 $f(0)=f(\pi)=0$ 自动满足，故等号成立条件为 $f(x)=c\sin x\;(c\in\mathbb{R})$。

$\textcolor{yellow}{\blacksquare}$

## 典型规律与思考方向
**Wirtinger 不等式族。** 本题是经典 Wirtinger 不等式 $\int_{0}^{\pi}[f']^{2}\geqslant\int_{0}^{\pi}f^{2}$（其中 $f(0)=f(\pi)=0$）的二阶推广。更一般的形态：
- **一阶：** $\displaystyle\int_{0}^{\pi}[f']^{2}\geqslant\int_{0}^{\pi}f^{2}$，极值函数 $f(x)=\sin x$
- **二阶：** $\displaystyle\int_{0}^{\pi}[f'']^{2}\geqslant\int_{0}^{\pi}f^{2}$，极值函数 $f(x)=\sin x$
- **一般形式：** 若 $\int_{0}^{\pi}f=0$ 且 $f$ 周期延拓为 $C^{k}$，则 $\int\|f^{(k)}\|^{2}\geqslant k\int\|f\|^{2}$

**核心技巧：Fourier 系数方法。** 证明这类不等式的统一套路：
1. 用正交基（正弦或余弦级数）展开函数
2. 分部积分建立导数系数与原函数系数的关系
3. 利用 Parseval 等式将积分不等式化为级数系数不等式
4. 根据系数关系得出不等式，由某项为零得到极值条件

**等号特征**：等号对应于“能量集中在最低频率”——这是 Fourier 方法给出的通用结论。

