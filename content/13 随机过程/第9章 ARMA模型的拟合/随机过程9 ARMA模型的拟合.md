---
tags:
  - 随机过程
  - 核心
---
- [[9.1 AR模型、MA模型和ARMA模型的识别与初步定阶]]
- [[9.2 AR模型、MA模型和ARMA模型参数的矩估计]]
- [[9.3 ARMA模型的B－J建模]]

# 代表习题
### 例 9.k001： MA(2) 过程的自协方差与方差
**题目：** 已知 $\{X_t\}$ 是 MA(2) 过程 $X_t=\varepsilon_t-0.7\varepsilon_{t-1}+0.4\varepsilon_{t-2}$，其中 $\varepsilon_t\sim NID(0,\sigma^2)$，求 $DX_t$ 与 $Cov(X_t,X_{t+k})$。
#### 解答：
由 MA(q) 自相关函数公式，$R_0=(1+\theta_1^2+\theta_2^2)\sigma^2=(1+0.49+0.16)\sigma^2=1.65\sigma^2$，故 $DX_t=R_0=1.65\sigma^2$。又 $R_1=(-\theta_1+\theta_2\theta_1)\sigma^2=-(0.7)(1-0.4)\sigma^2=-0.42\sigma^2$，$R_2=\theta_2\sigma^2=0.4\sigma^2$，$R_k=0\ (k>2)$。

### 例 9.k002： AR(2) 过程的尤尔-瓦尔克方程与方差
**题目：** 已知 $\{X_t\}$ 是 AR(2) 过程 $X_t-0.5X_{t-1}+0.8X_{t-2}=\varepsilon_t$，$\varepsilon_t\sim NID(0,0.8)$。写出尤尔-瓦尔克方程并解出 $\rho_1,\rho_2$，再计算 $DX_t$。
#### 解答：
尤尔-瓦尔克方程为 $\rho_1=0.5\rho_0-0.8\rho_1$、$\rho_2=0.5\rho_1-0.8\rho_0$，即 $\rho_1=\dfrac{\varphi_1}{1-\varphi_2}=\dfrac{0.5}{1-(-0.8)}=\dfrac{5}{18}$，$\rho_2=\varphi_1\rho_1+\varphi_2=\dfrac{5}{36}-0.8=\dfrac{-119}{180}$。又 $R_0=\dfrac{\sigma^2}{1-\varphi_1\rho_1-\varphi_2\rho_2}$，代入得 $DX_t=R_0=\dfrac{0.8}{1-0.5\cdot\tfrac{5}{18}+0.8\cdot\tfrac{119}{180}}$。

### 例 9.k003： ARMA(1,1) 参数的矩估计
**题目：** 由平稳序列实测数据确定拟合模型为 ARMA(1,1)，求得 $\hat{R}(0)=1.25,\ \hat{R}(1)=0.5,\ \hat{R}(2)=0.4$，求 $\theta_1,\varphi_1,\sigma^2$ 的估计。
#### 解答：
先由自回归差分方程求 $\varphi_1$：当 $k>q=1$ 时 $\rho_k=\varphi_1\rho_{k-1}$，故 $\hat{\varphi}_1=\dfrac{\hat{R}(2)}{\hat{R}(1)}=\dfrac{0.4}{0.5}=0.8$。令 $Y_t=X_t-0.8X_{t-1}$，其自相关函数 $R_0(Y)=(1+0.8^2)R_0-2\times0.8R_1=1.64\times1.25-0.8=1.25$，$R_1(Y)=-0.8R_0+(1+0.8^2)R_1=-1+1.64\times0.5=-0.18$。因 $Y_t$ 近似 MA(1)，由 $R_0(Y)=(1+\theta_1^2)\sigma^2,\ R_1(Y)=-\theta_1\sigma^2$ 解得 $\hat{\theta}_1\approx0.15,\ \hat{\sigma}^2\approx1.22$。
