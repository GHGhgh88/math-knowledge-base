---
tags:
  - 每日一题
source: CMC 数学类·经典积分不等式
数学分支:
  - 数学分析
  - 积分不等式
  - 重积分换序
---
## 题目
设 $f,g$ 在 $[0,1]$ 上连续且**同向单调**（即二者同为单调递增，或同为单调递减）。证明
$$
\int_0^1 f(x)g(x)\,\mathrm{d}x \geqslant \int_0^1 f(x)\,\mathrm{d}x\cdot\int_0^1 g(x)\,\mathrm{d}x.
$$
## 解答
#### 解答：
关键在于把两个单重积分之差写成**二重积分**，使“同向单调”这一条件在逐点意义下发挥作用。
由 Fubini 定理，$\displaystyle\int_0^1 f(x)\,\mathrm{d}x\cdot\int_0^1 g(x)\,\mathrm{d}x=\int_0^1\!\!\int_0^1 f(x)g(y)\,\mathrm{d}x\,\mathrm{d}y$，故
$$
\begin{aligned}
\int_0^1 f g -\int_0^1 f\cdot\int_0^1 g
&=\int_0^1\!\!\int_0^1 f(x)g(x)\,\mathrm{d}x\,\mathrm{d}y-\int_0^1\!\!\int_0^1 f(x)g(y)\,\mathrm{d}x\,\mathrm{d}y \\[5pt]
&=\frac12\int_0^1\!\!\int_0^1\bigl[f(x)-f(y)\bigr]\bigl[g(x)-g(y)\bigr]\,\mathrm{d}x\,\mathrm{d}y,
\end{aligned}
$$
最后一步用到了被积函数关于 $x,y$ 交换对称——把 $x$ 与 $y$ 互换后积分值不变，故
$$
\int_0^1\!\!\int_0^1 \bigl[f(x)g(x)-f(x)g(y)\bigr]\,\mathrm{d}x\,\mathrm{d}y
=\frac12\int_0^1\!\!\int_0^1\bigl[f(x)-f(y)\bigr]\bigl[g(x)-g(y)\bigr]\,\mathrm{d}x\,\mathrm{d}y.
$$
现在估计被积函数。由于 $f,g$ 同向单调，任取 $x,y$：
- 若 $x\geqslant y$，则由 $f,g$ 同增得 $f(x)-f(y)$ 与 $g(x)-g(y)$ 或同时 $\geqslant0$，或同时 $\leqslant0$；
- 若 $x<y$ 同理，$f(x)-f(y)$ 与 $g(x)-g(y)$ 仍同号。
于是恒有
$$
\bigl[f(x)-f(y)\bigr]\bigl[g(x)-g(y)\bigr]\geqslant 0,\qquad \forall\, x,y\in[0,1].
$$
它在零测集外几乎处处成立且连续，故二重积分非负，即
$$
\int_0^1 f g -\int_0^1 f\cdot\int_0^1 g\geqslant 0,
$$
移项即得所证不等式。$\textcolor{yellow}{\blacksquare}$

## 典型规律与思考方向
1. **积分不等式的“对称化”套路**：凡形如 $\int fg$ 与 $\int f\int g$ 的比较，先把右边写成二重积分 $\iint f(x)g(y)$，与左边相减后化为 $\tfrac12\iint[f(x)-f(y)][g(x)-g(y)]$，把整体比较转成逐点符号判定——这一步是 Chebyshev 不等式、方差非负、协方差等一整套结论的共同根源。
2. **单调性条件的作用方式**：$f,g$ 同向单调是一切的关键，它保证 $[f(x)-f(y)][g(x)-g(y)]\geqslant0$ 点点成立。若一增一减，符号不定，不等式方向翻转（反向 Chebyshev）。
3. **方差非负**：取 $g=f$（$f$ 单调），立即得到 $\int f^2\geqslant(\int f)^2$，这正是 Cauchy–Schwarz 在常量权下的特例，也是概率中 $E[X^2]\geqslant(E X)^2$ 的连续版本。
4. **可推广到一般区间与权**：把 $[0,1]$ 换成 $[a,b]$、并引入非负权 $w$，同一对称化论证给出加权形式 $\int w f g\int w\geqslant\int wf\int wg$，可见论证与区间长度无关，只依赖同向单调。
