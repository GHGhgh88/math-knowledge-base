---
tags:
  - 每日一题
source: CMC 2025 决赛 数学类高年级组
数学分支:
  - 概率论
---
## 题目
设 $\{X_n\}_{n\geq 1}$ 是独立随机变量序列，$P(X_n = 1) = p_n$，$P(X_n = 0) = 1-p_n$，其中 $0 < p_n < 1$。证明：

1. 若 $\displaystyle \sum_{n=1}^{\infty} p_n < \infty$，则 $P(X_n \to 0) = 1$。
2. 若 $\displaystyle \sum_{n=1}^{\infty} p_n = \infty$，则 $P(X_n \to 0) = 0$。

## 解答
### (1) $\sum p_n < \infty$ 情形
记 $A_n = \{X_n = 1\}$，则 $P(A_n) = p_n$。由条件 $\displaystyle \sum_{n=1}^{\infty} P(A_n) < \infty$，根据 **Borel-Cantelli 引理（第一部分）**，有

$$
P\left(\limsup_{n\to\infty} A_n\right) = 0
$$

即 $P(A_n \text{ 发生无穷多次}) = 0$。这意味着以概率 $1$，事件 $A_n$ 只发生有限多次。因此存在随机变量 $N(\omega) < \infty$ a.s.，使得当 $n > N(\omega)$ 时 $X_n(\omega) = 0$。从而 $X_n(\omega) \to 0$ a.s.，即 $P(X_n \to 0) = 1$。

### (2) $\sum p_n = \infty$ 情形
仍记 $A_n = \{X_n = 1\}$。由独立性，对 $m < n$ 有
$$
P(A_m^c \cap A_n^c) = (1-p_m)(1-p_n)
$$

更一般地，对任意 $m$，事件族 $\{A_n\}_{n \geq m}$ 相互独立。

由 $\displaystyle \sum_{n=1}^{\infty} p_n = \infty$ 及独立性，根据 **Borel-Cantelli 引理（第二部分）**，有

$$
P\left(\limsup_{n\to\infty} A_n\right) = 1
$$

即 $P(A_n \text{ 发生无穷多次}) = 1$。这意味着以概率 $1$，存在子列 $n_k \to \infty$ 使得 $X_{n_k} = 1$。因此 $X_n$ 不以概率 $1$ 收敛到 $0$，即 $P(X_n \to 0) = 0$。

#### 解答：
（上述综合了 (1)(2) 的证明）
以上解答完整展示了 Borel-Cantelli 引理两部分的典型应用——第一部分用级数收敛性得出"几乎必然有限次发生"，第二部分用独立性和级数发散性得出"几乎必然无穷次发生"，由此推导出 $X_n \to 0$ 的概率。

QED $\textcolor{yellow}{\blacksquare}$

## 典型规律与思考方向
- Borel-Cantelli 引理是处理"事件无穷次发生概率"的核心工具。第一部分只需 $\sum P(A_n) < \infty$，第二部分额外需要事件相互独立。
- 本题中 $\{X_n\}$ 是 Bernoulli 序列但概率 $p_n$ 可变——这本质上等价于分析"稀有事件"是否无限次发生的经典设定。
- 推广：若 $X_n$ 取值不限于 $\{0,1\}$，可考虑 $\{X_n > \varepsilon\}$ 事件族，用类似方法分析 $X_n \to 0$ a.s. 的条件。
- 关联知识：**强大数定律**（Kolmogorov）、**三级数定理**处理独立随机变量级数收敛时也依赖 Borel-Cantelli 引理。

