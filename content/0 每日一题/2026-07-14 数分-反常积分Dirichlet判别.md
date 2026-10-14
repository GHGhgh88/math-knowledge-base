---
tags:
  - 每日一题
source: CMC 2018 预赛 数学类
数学分支:
  - 数学分析
  - 反常积分
  - Dirichlet判别法
---
## 题目
讨论反常积分 $\displaystyle \int_{0}^{+\infty}\frac{\sin\left(x+\frac{1}{x}\right)}{x}\,\mathrm{d}x$ 的敛散性。

## 解答
#### 解答：
记 $I=\displaystyle\int_{0}^{+\infty}\frac{\sin\left(x+\frac{1}{x}\right)}{x}\,\mathrm{d}x$。由于 $x=0$ 和 $x=+\infty$ 均为奇点，故将积分拆分为 $I=I_1+I_2$，其中
$$
I_1=\int_{0}^{1}\frac{\sin\left(x+\frac{1}{x}\right)}{x}\,\mathrm{d}x,\qquad I_2=\int_{1}^{+\infty}\frac{\sin\left(x+\frac{1}{x}\right)}{x}\,\mathrm{d}x.
$$

**第一步：** $\textcolor{#FF82B2}{I_1}$ 的敛散性。 作变量替换 $t=\frac{1}{x}$，则当 $x\to 0^+$ 时 $t\to +\infty$，且 $\mathrm{d}x=-\frac{1}{t^2}\,\mathrm{d}t$。于是
$$
I_1=\int_{+\infty}^{1}\frac{\sin\left(\frac{1}{t}+t\right)}{\frac{1}{t}}\cdot\left(-\frac{1}{t^2}\right)\mathrm{d}t=\int_{1}^{+\infty}\frac{\sin\left(t+\frac{1}{t}\right)}{t}\,\mathrm{d}t=I_2.
$$
因此 $I_1$ 与 $I_2$ 敛散性完全相同，只需讨论 $I_2$。

**第二步：** $\textcolor{#FF82B2}{I_2}$ 的收敛性。 利用 Dirichlet 判别法。将 $I_2$ 写为
$$
I_2=\int_{1}^{+\infty}\sin\!\left(x+\frac{1}{x}\right)\cdot\frac{1}{x}\,\mathrm{d}x.
$$
令 $g(x)=\frac{1}{x}$，则 $g$ 在 $[1,+\infty)$ 上单调递减且 $\displaystyle\lim_{x\to+\infty}g(x)=0$。需验证 $\displaystyle\int_{1}^{A}\sin\!\left(x+\frac{1}{x}\right)\mathrm{d}x$ 对 $A$ 一致有界。

注意到
$$
\int_{1}^{A}\sin\!\left(x+\frac{1}{x}\right)\mathrm{d}x=\int_{1}^{A}\left(\sin x\cos\frac{1}{x}+\cos x\sin\frac{1}{x}\right)\mathrm{d}x.
$$
当 $x\geq 1$ 时，$\cos\frac{1}{x}$ 和 $\sin\frac{1}{x}$ 单调（因 $\frac{1}{x}$ 单调递减至 $0$，而 $\cos$ 在 $[0,1]$ 单调递减，$\sin$ 在 $[0,1]$ 单调递增）。由此可分别对每一项应用积分第二中值定理。

但更直接的方法是利用变量替换。设 $u=x+\frac{1}{x}$，则 $x\geq 1$ 时，$u$ 从 $2$ 单调增至 $+\infty$，且
$$
\mathrm{d}u=\left(1-\frac{1}{x^2}\right)\!\mathrm{d}x,\qquad \mathrm{d}x=\frac{x^2}{x^2-1}\,\mathrm{d}u=\left(1+\frac{1}{x^2-1}\right)\!\mathrm{d}u.
$$
于是
$$
I_2=\int_{2}^{+\infty}\frac{\sin u}{x(u)}\cdot\frac{x(u)^2}{x(u)^2-1}\,\mathrm{d}u=\int_{2}^{+\infty}\sin u\cdot\frac{x(u)}{x(u)^2-1}\,\mathrm{d}u.
$$
由 $u=x+\frac{1}{x}$ 解得 $x=\frac{u+\sqrt{u^2-4}}{2}$（因 $x\geq 1$ 取正号），当 $u\to +\infty$ 时 $x\sim u$，故
$$
\frac{x(u)}{x(u)^2-1}\sim\frac{1}{u}\quad(u\to+\infty).
$$
由于 $\frac{1}{u}$ 在 $[2,+\infty)$ 上单调递减趋于 $0$，且 $\int_{2}^{A}\sin u\,\mathrm{d}u$ 一致有界（不超过 $2$），由 Dirichlet 判别法知 $I_2$ 收敛。

**第三步：** $\textcolor{#FF82B2}{I_2}$ 不是绝对收敛的。 需证 $\displaystyle\int_{1}^{+\infty}\frac{|\sin(x+\frac{1}{x})|}{x}\,\mathrm{d}x=+\infty$。当 $x$ 充分大时，令 $u=x+\frac{1}{x}\sim x$，则
$$
\frac{|\sin(x+\frac{1}{x})|}{x}\sim\frac{|\sin u|}{u}.
$$
而熟知 $\displaystyle\int^{+\infty}\frac{|\sin u|}{u}\,\mathrm{d}u$ 发散，由比较判别法的极限形式即知 $I_2$ 条件收敛。

**第四步：** $\textcolor{#FF82B2}{I_1}$ 同理。 由第一步知 $I_1$ 的绝对收敛性与 $I_2$ 相同，故 $I_1$ 也条件收敛。

**结论：** 原反常积分条件收敛。

QED $\textcolor{yellow}{\blacksquare}$

## 典型规律与思考方向
本题的核心技术是**化无穷区间为 Dirichlet 判别法**：

1. **拆分双奇点**：$0$ 和 $+\infty$ 都是奇点，必须拆分处理。
2. **对称性利用**：$t=\frac{1}{x}$ 将 $(0,1]$ 上的积分化为 $[1,+\infty)$ 上同形式的积分，只需分析一半。
3. **Dirichlet 判别法的两种路径**：
   - 直接法：将 $\sin(x+\frac{1}{x})$ 展开，分别用积分第二中值定理或分部积分。
   - 变量替换法：作 $u=x+\frac{1}{x}$ 消除相位扰动，使被积函数变为标准 $\frac{\sin u}{u}$ 型，再应用 Dirichlet 判别法。后者在书写上更清晰。
4. **条件收敛 vs 绝对收敛**：不仅要判收敛，还需区分条件/绝对收敛。对于 $|\sin u|/u$ 型，熟知发散（每周期面积约为常数）。

