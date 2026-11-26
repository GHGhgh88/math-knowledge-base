---
tags:
  - 随机过程
  - 核心
---
- [[8.1 MA模型、AR模型与ARMA模型]]
- [[8.2 ARMA模型的格林函数]]
- [[8.3 ARMA模型的逆函数]]
- [[8.4 ARMA系统的自相关函数]]
- [[8.5 ARMA系统的偏相关系数]]

# 代表习题
### 例 8.k001： ARMA(1,1) 的格林函数与逆函数递推式
**题目：** 已知 $X_t+0.3X_{t-1}=\varepsilon_t-0.4\varepsilon_{t-1}$，求格林函数与逆函数的递推表达式。
#### 解答：
ARMA(1,1) 模型的 B 算子形式为 $(1+0.3B)X_t=(1-0.4B)\varepsilon_t$，即 $\varphi_1=-0.3,\ \theta_1=0.4$。格林函数由初始条件 $G_0=1$、$G_1=\varphi_1-\theta_1=-0.7$ 及通式 $G_j=\varphi_1G_{j-1}=-0.3\,G_{j-1}\ (j\ge2)$ 给出。逆函数由 $I_0=-1$、$I_1=\theta_1-\varphi_1=0.7$ 及通式 $I_j=\theta_1I_{j-1}=0.4\,I_{j-1}\ (j\ge2)$ 给出。

### 例 8.k002： ARMA(2,1) 的格林函数显式
**题目：** 已知 $X_t-0.5X_{t-1}+0.6X_{t-2}=\varepsilon_t-0.5\varepsilon_{t-1}$，求格林函数与自相关系数的显式。
#### 解答：
自回归特征方程 $z^2-0.5z+0.6=0$，判别式 $0.25-2.4=-2.15<0$，有两共轭复根 $\lambda_{1,2}=0.25\pm i\sqrt{0.5375}=r e^{\pm i\theta}$，其中 $r=\sqrt{0.6}\approx0.7746$。格林函数显式为 $G_j=g_1\lambda_1^j+g_2\lambda_2^j$，由 $G_0=1$、$G_1=\varphi_1-\theta_1=0$ 定出系数，可写成 $G_j=r^j(\cos j\theta+c\sin j\theta)$ 形式。自相关系数 $\rho_k$ 满足 $(1-\varphi_1B-\varphi_2B^2)\rho(k)=0\ (k>q=1)$，与格林函数同型按负指数衰减（拖尾），初始由 $\rho(0)=1$、$\rho(1)=\dfrac{\varphi_1}{1-\varphi_2-\varphi_1\theta_1+\theta_1^2}$ 确定。

### 例 8.k003： 计算格林函数、逆函数与自相关系数
**题目：** 计算 $X_t-0.5X_{t-1}=\varepsilon_t-1.3\varepsilon_{t-1}+0.4\varepsilon_{t-2}$ 的格林函数 $G_j$、逆函数 $I_j$ 与前 5 个自相关系数 $\rho(k)$（$j,k=1,\dots,5$）。
#### 解答：
此模型非 ARMA(p,q) 标准形式（MA 部分 $\theta_1=1.3,\theta_2=-0.4$，AR 部分 $\varphi_1=0.5$）。将 $X_t=\sum G_jB^j\varepsilon_t$ 代入 $(1-0.5B)X_t=(1-1.3B+0.4B^2)\varepsilon_t$，比较系数：$G_0=1$，$G_1-0.5=1.3$ 得 $G_1=1.8$，$G_j=0.5\,G_{j-1}\ (j\ge2)$，故 $G_j=1.8\times0.5^{\,j-1}$。逆函数代 $\varepsilon_t=-\sum I_jB^jX_t$，$I_0=-1$，$I_1=\theta_1-\varphi_1=0.8$，$I_j=\varphi_1I_{j-1}=0.5\,I_{j-1}\ (j\ge2)$。自相关系数由 $R_0=\varphi_1R_1+(1-\theta_1G_1-\theta_2G_2)\sigma^2$ 与递推 $R_k=\varphi_1R_{k-1}\ (k>2)$ 求得。
