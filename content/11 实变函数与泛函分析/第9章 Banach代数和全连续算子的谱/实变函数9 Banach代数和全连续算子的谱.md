---
tags:
  - 实变函数
  - 核心
---
- [[9.1 Banach代数]]
- [[9.2 全连续算子方程]]
- [[9.3 全连续算子的谱]]

# 代表习题
### 1. 谱半径的基本性质
设 $A$ 为 Banach 代数，$x,y\in A$，证明：$\rho(xy)=\rho(yx)$，且 $\rho(x^n)=\rho(x)^n$（$n\in\mathbb{N}$）。
#### 解答：
对任一整数 $k\ge 1$ 有 $(xy)^k=x(yx)^{k-1}y$，故 $\|(xy)^k\|\le\|x\|\,\|(yx)^{k-1}\|\,\|y\|$，开 $k$ 次方令 $k\to\infty$ 得 $\rho(xy)\le\rho(yx)$；对称即得相反不等式，故 $\rho(xy)=\rho(yx)$。又由谱半径公式及谱映射性质 $\sigma(x^n)=\sigma(x)^n$ 得 $\rho(x^n)=\sup\{|\lambda|^n:\lambda\in\sigma(x)\}=\rho(x)^n$。
$\textcolor{yellow}{\blacksquare}$

### 2. 有限维空间中的全连续算子
设 $X$ 为有限维赋范线性空间，$T\in B(X,X)$。证明：$0\notin\sigma(T)$ 当且仅当 $N(T)=\{0\}$。
#### 解答：
有限维空间中一切线性算子全连续，且 $T$ 的核为零空间当且仅当 $T$ 单射，此时因 $\dim X<\infty$ 亦为满射，故 $T^{-1}$ 存在且有界（有限维空间上线性算子的连续性），即 $0\notin\sigma(T)$。反之若 $0\notin\sigma(T)$，则 $T^{-1}$ 存在，故 $N(T)=\{0\}$。
$\textcolor{yellow}{\blacksquare}$

### 3. 特征值的谱性质
设 $X$ 为 Banach 空间，$T\in C(X,X)$，证明：若 $\lambda\in\sigma_p(T)$ 且 $\lambda\neq 0$，则 $\bar\lambda\in\sigma(T^{\times})$。
#### 解答：
由定理 9.3.1，$\lambda\in\sigma_p(T)\setminus\{0\}=\sigma(T^{\times})\setminus\{0\}$，即 $\lambda\in\sigma(T^{\times})$。注意到 $\sigma(T^{\times})=\overline{\sigma(T)}$（谱的共轭对称性），故 $\bar\lambda\in\sigma(T^{\times})$。
$\textcolor{yellow}{\blacksquare}$
