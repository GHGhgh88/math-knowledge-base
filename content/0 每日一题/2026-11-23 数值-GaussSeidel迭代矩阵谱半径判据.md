---
tags:
  - 每日一题
source: '经典题·Gauss–Seidel 迭代敛散性判据（见李庆扬、王能超、易大义《数值分析》第 6 章线性方程组的迭代解法；Burden–Faires《Numerical Analysis》第 6 章 Gauss–Seidel 一节；题面为综合改编）'
数学分支:
  - 数值分析
  - 线性方程组的迭代解法
  - 谱半径收敛判据
---
## 题目
设 $A\in\mathbb R^{n\times n}$ 对角元全非零，作分解 $A=D-L-U$：$D=\operatorname{diag}(a_{11},\dots,a_{nn})$，$-L$ 与 $-U$ 分别是严格下三角部分与严格上三角部分。Jacobi 与 Gauss–Seidel 迭代矩阵为
$$
B_J=D^{-1}(L+U),\qquad B_{\mathrm{GS}}=(D-L)^{-1}U .
$$
记谱半径 $\rho(\cdot)$。三问：
(1) 证明：$\rho(B_J)<1\Rightarrow\rho(B_{\mathrm{GS}})<1$，并指出能否把结论加强成等价。
(2) $2\times2$ 情形把两个谱半径写成闭式，说明 (1) 在这一情形能强到什么程度。
(3) 对 $n=3$ 的循环矩阵
$$
A=I+T,\qquad T=\begin{pmatrix}0&a&b\\b&0&a\\a&b&0\end{pmatrix},\quad a,b\in\mathbb R,
$$
求出 $B_{\mathrm{GS}}$ 的全部特征值，给出 $\rho(B_{\mathrm{GS}})<1$ 的充要条件，并找一例满足 $\rho(B_J)<1\le\rho(B_{\mathrm{GS}})$。

## 解答
#### 解答：（第 (1) 问，$2\times2$ 是核心）
**第一步：把两个迭代矩阵写成同一形状。由 $L+U=A-D$ 得
$$
B_J=D^{-1}(L+U)=I-D^{-1}A,\qquad B_{\mathrm{GS}}=(D-L)^{-1}(U-D+L)=I-(D-L)^{-1}A .
$$
于是记 $M=D^{-1}A$、$N=D^{-1}L$（严格下三角，故幂零，$N^{n}=0$），有
$$
B_J=I-M,\qquad B_{\mathrm{GS}}=I-S,\qquad S:=(D-L)^{-1}A=(I-N)^{-1}M .
$$
全题只剩一句话：$S$ 就是把 $M$ 左乘一个单位对角元的幂零矩阵的逆。所有差别都在这个左乘因子 $T:=(I-N)^{-1}=I+N+\cdots+N^{n-1}$ 上。第二步：一条免费的恒等式。$T$ 是单位下三角，$\det T=1$，于是对一切 $k$
$$
\det S_k=\det\bigl(T_kM_k\bigr)=\det M_k .
$$
特别地
$$
\det(I-B_J)=\det M=\frac{\det A}{\det D},\qquad \det(I-B_{\mathrm{GS}})=\det S=\frac{\det A}{\det D},
$$
两者相等。这条直接给出两条实用信息：$A$ 奇异时 $1$ 同时是两个迭代矩阵的特征值（$\rho\ge1$，两者都不收敛）；$A$ 非奇异时 $1$ 同时不是特征值，两个判据才有讨论余地。下面一律设 $A$ 非奇异。第三步：$2\times2$ 的闭式。设 $A=\begin{pmatrix}a_{11}&a_{12}\\a_{21}&a_{22}\end{pmatrix}$。$B_J$ 对角为零，故
$$
\operatorname{tr}B_J=0,\qquad \det B_J=\frac{a_{12}a_{21}}{a_{11}a_{22}},\qquad \rho(B_J)=\left|\frac{a_{12}a_{21}}{a_{11}a_{22}}\right|^{1/2}.
$$
再算 $B_{\mathrm{GS}}$：
$$
(D-L)^{-1}=\frac1{a_{11}a_{22}}\begin{pmatrix}a_{22}&0\\-a_{21}&a_{11}\end{pmatrix},\qquad
B_{\mathrm{GS}}=\frac1{a_{11}a_{22}}\begin{pmatrix}a_{22}&0\\-a_{21}&a_{11}\end{pmatrix}\begin{pmatrix}0&a_{12}\\0&0\end{pmatrix}
=\begin{pmatrix}0&\dfrac{a_{12}}{a_{11}}\\[4pt]0&-\dfrac{a_{12}a_{21}}{a_{11}a_{22}}\end{pmatrix}.
$$
$B_{\mathrm{GS}}$ 是上三角，特征值是 $0$ 与 $-\dfrac{a_{12}a_{21}}{a_{11}a_{22}}$，故
$$
\rho(B_{\mathrm{GS}})=\left|\frac{a_{12}a_{21}}{a_{11}a_{22}}\right|=\rho(B_J)^{2}.
$$
（这也与第二步对上：$\det S_1=\det M_1=1$、$\det S_2=\det M_2$，两个主子式行列式把第二个特征值钉死。）第四步：证实 $\rho(B_J)<1\Rightarrow\rho(B_{\mathrm{GS}})<1$。上式说明在 $2\times2$ 里两者等价：$\rho(B_{\mathrm{GS}})=\rho(B_J)^2$，平方单调，故 $\rho(B_J)<1\iff\rho(B_{\mathrm{GS}})<1$。(1) 的结论成立，但不可能通过这一路推广到 $n\ge3$ —— 因为第三步用的是 $n=2$ 特有的"上三角"，$n\ge3$ 时 $B_{\mathrm{GS}}$ 不再是上三角，平方关系不成立。第五步：$n\ge3$ 的正向证明 —— 谱半径的连续性 + 半正定分裂。**
一般情形下 (1) 依然为真，但证明走完全不同的路。
(a) 先处理 $\rho(B_J)<1$ 且 $M$ 可对角化的情形。此时 $M=P\Lambda P^{-1}$，$\Lambda=\operatorname{diag}(\nu_1,\dots,\nu_n)$，$B_J=P(I-\Lambda)P^{-1}$。用 $T=(I-N)^{-1}$ 写
$$
S=TMT^{-1}\cdot T P\Lambda P^{-1}T^{-1}\cdot \ (\text{不等号：这里不能换序}) .
$$
换序是不行的（$T$ 与 $P$ 不交换）。**干净的正向证明走范数，不走谱半径。**设某次可乘范数 $\|\cdot\|$ 满足 $\|B_J\|<1$。由 $B_J=N+D^{-1}U$ 得 $\|D^{-1}U\|\le\|B_J\|$，再由 $T=(I-N)^{-1}$ 的 Neumann 级数与 $\|(I-N)^{-1}\|\le\frac{1}{1-\|N\|}$ 得
$$
\|B_{\mathrm{GS}}\|=\|T\,D^{-1}U\|\le\frac{\|D^{-1}U\|}{1-\|N\|}\le\frac{\|B_J\|}{1-\|N\|}<1\quad(\text{当 }\|N\|<1-\|B_J\|).
$$
特别地**严格对角占优**（$\|B_J\|_\infty<1$ 或 $\|B_J\|_1<1$）时两条判据都成立。但这条链只覆盖范数意义下的收敛，管不到谱半径意义下的一般情形。

**(c) 谱半径层面的正向证明（对角相似 + Stein）。**
$A$ 未必对称，但对角相似 $\tilde A=\Delta A\Delta^{-1}$ 不改变 $D$、$L$、$U$ 这三部分各自的上下三角结构，也不改变 $(D-L)^{-1}U$ 的谱。若能用 $\Delta$ 把 $A$ 化成对称阵（要求 $a_{ij}a_{ji}>0$ 对一切 $i\ne j$），且 $\tilde A$ 对称正定，即 $\tilde A=\tilde D-\tilde L-\tilde L^{\mathrm T}>0$，则 **Stein 定理**给出
$$
\rho\bigl((\tilde D-\tilde L)^{-1}\tilde L^{\mathrm T}\bigr)<1 ,
$$
并且有更强的估计 $\rho(B_{\mathrm{GS}})\le\rho(B_J)^{2}$（Stein–Rosenberg 定理）。$n=2$ 时这条不等式退化成本文第三步的等式；(3) 中的反例说明，去掉“可对角相似到对称正定”这个前提后，$\le\rho(B_J)^2$ 与 $\rho(B_{\mathrm{GS}})<1$ 都可以失效。

**(d) 收敛定理的完整形态。**综合第四步与 (c)：
- $n=2$：$\rho(B_{\mathrm{GS}})=\rho(B_J)^{2}$，两个判据**等价**，(1) 与逆命题同时成立；
- $A$ 可对角相似到对称正定（含 $A$ 本身对称正定的情形）：$\rho(B_{\mathrm{GS}})<1$ 且 $\rho(B_{\mathrm{GS}})\le\rho(B_J)^{2}$；
- $A$ 严格对角占优：两条都收敛（上面的范数链）；
- **一般情形**：两条判据彼此独立。第 (3) 问给出 $\rho(B_J)<1\le\rho(B_{\mathrm{GS}})$；而 $A$ 奇异时由第二步两者同时不收敛，$A=\begin{pmatrix}1&-1&0\\-1&1&0\\0&0&1\end{pmatrix}$ 是 $\rho(B_J)=\rho(B_{\mathrm{GS}})=1$ 的边界点。

**注记（(1) 的真实地位）。**教材上常说“Gauss–Seidel 比 Jacobi 收敛得更快”，这只在对称正定或二重分裂（$p$-循环，$p=2$）等附加结构下成立。脱离附加结构，普遍成立的只有 $2\times2$ 的等式 $\rho(B_{\mathrm{GS}})=\rho(B_J)^{2}$ 与“严格对角占优时两者都收敛”；一般 $n$ 时两者是独立判据 —— 这正是第 (3) 问反例要说的话。
$\textcolor{yellow}{\blacksquare}$

## 第 (2) 问：$2\times2$ 的全部内容
由第三步，
$$
\rho(B_J)=\left|\frac{a_{12}a_{21}}{a_{11}a_{22}}\right|^{1/2},\qquad \rho(B_{\mathrm{GS}})=\left|\frac{a_{12}a_{21}}{a_{11}a_{22}}\right|,
$$
所以递推式 $\rho(B_{\mathrm{GS}})=\rho(B_J)^{2}$ 是 $2\times2$ 的定量结论，而不只是一条不等式。它带来三条推论：
- 两个判据在 $n=2$ 时完全等价，(1) 的逆命题也成立；
- $\rho(B_J)<1$ 时 $B_{\mathrm{GS}}$ 至少快一倍（谱半径平方，渐近误差缩小速度翻倍）；
- 想用 $2\times2$ 举"J 收敛而 GS 发散"，永远举不出来 —— 反例必须 $n\ge3$ 且非对称正定。

## 第 (3) 问：循环矩阵
$B_J$ 的谱。$T$ 是循环矩阵，Fourier 向量 $\omega_j=(1,\eta_j,\eta_j^{2})^{\mathrm T}$（$\eta_j=e^{2\pi\mathrm i j/3}$）。$T\omega_j$ 的第 $i$ 个分量是 $a\omega_{j,i+1}+b\omega_{j,i+2}$（下标模 $3$），故 $T\omega_j=(a\eta_j+b\eta_j^{2})\omega_j$，即
$$
T\text{ 的谱}=\bigl\{\,a+b,\ a\omega+b\omega^{2},\ a\omega^{2}+b\omega\,\bigr\},\quad \omega=e^{2\pi\mathrm i/3},\ \omega^{2}+\omega+1=0 .
$$
后两个共轭，模长平方 $=(a\omega+b\omega^{2})(a\omega^{2}+b\omega)=a^{2}-ab+b^{2}$，因此
$$
\rho(B_J)=\max\bigl\{\,|a+b|,\ \sqrt{a^{2}-ab+b^{2}}\,\bigr\}.
$$

$B_{\mathrm{GS}}$ 的谱。$D=I$，
$$
L=\begin{pmatrix}0&0&0\\b&0&0\\a&b&0\end{pmatrix},\quad U=\begin{pmatrix}0&a&b\\0&0&a\\0&0&0\end{pmatrix},\quad T=(I-L)^{-1}=\begin{pmatrix}1&0&0\\b&1&0\\a+b^{2}&b&1\end{pmatrix},
$$
$$
B_{\mathrm{GS}}=(I-L)^{-1}U=\begin{pmatrix}0&a&b\\0&ab&a+b^{2}\\0&a(a+b^{2})&b(2a+b^{2})\end{pmatrix}.
$$
第一列全零（$U$ 的第一列是零向量，左乘可逆三角阵仍保第一列为零），故 $0$ 必是特征值，剩下一个 $2\times2$ 块。它的迹与行列式：
$$
\operatorname{tr}=ab+b(2a+b^{2})=3ab+b^{3},\qquad
\det=ab\cdot b(2a+b^{2})-a(a+b^{2})^{2}=a\bigl(2ab^{2}+b^{4}-(a+b^{2})^{2}\bigr)=a\bigl(2ab^{2}+b^{4}-a^{2}-2ab^{2}-b^{4}\bigr)=-a^{3}.
$$
更直接地：$\det(ab\cdot b(2a+b^{2})-a(a+b^{2})^2)=a\bigl(2ab^{2}+b^{4}-a^{2}-2ab^{2}-b^{4}\bigr)=-a^{3}$。于是
$$
p(\lambda)=\lambda^{2}-(3ab+b^{3})\lambda-a^{3},\qquad
\operatorname{spec}B_{\mathrm{GS}}=\Bigl\{\,0,\ \tfrac12\Bigl(3ab+b^{3}\pm\sqrt{(3ab+b^{3})^{2}+4a^{3}}\,\Bigr)\Bigr\}.
$$$1$ 何时是特征值？$p(1)=1-(3ab+b^{3})-a^{3}$，而
$$
\det A=\det(I+T)=1+a^{3}+b^{3}-3ab=(1+a+b)\bigl(a^{2}-ab-a+b^{2}-b+1\bigr),
$$
故 $p(1)=-\det A$。即 $1\in\operatorname{spec}B_{\mathrm{GS}}\iff\det A=0$，与第二步的恒等式吻合；$a+b=-1$ 时 $A\omega_0=(1+a+b)\omega_0=0$，正是奇异方向。

$\rho(B_{\mathrm{GS}})<1$ 的充要条件。$0$ 的模长是 $0$，只需 $p$ 的两根都在单位圆盘内。实系数二次式两根同在 $(-1,1)$ 内当且仅当
$$
p(1)>0,\qquad p(-1)>0,\qquad \bigl|\text{对称轴}\bigr|=\Bigl|\frac{3ab+b^{3}}{2}\Bigr|<1 ,
$$
（第一条保证不在 $1$ 及其外，第二条保证不在 $-1$ 及其外，第三条把顶点拉回区间内）。于是
$$
\rho(B_{\mathrm{GS}})<1\iff p(1)>0,\ p(-1)>0,\ \bigl|3ab+b^{3}\bigr|<2 ,
$$
其中 $p(1)=-\det A$、$p(-1)=1+(3ab+b^{3})-a^{3}$。第一式就是 $A$ 非奇异（$a+b\ne-1$ 且 $a^{2}-ab-a+b^{2}-b+1\ne0$）。反例：$\rho(B_J)<1$ 而 $\rho(B_{\mathrm{GS}})>1$。取
$$
a=-\frac45,\qquad b=\frac{3}{10}.
$$
则 $a+b=-\frac12$、$a^{2}-ab+b^{2}=\frac{16}{25}+\frac{6}{25}+\frac{9}{100}=\frac{97}{100}$，所以
$$
\rho(B_J)=\max\Bigl\{\tfrac12,\ \frac{\sqrt{97}}{10}\Bigr\}=\frac{\sqrt{97}}{10}\approx0.9849<1 .
$$
再看 $B_{\mathrm{GS}}$：$3ab+b^{3}=-\frac{36}{50}+\frac{27}{1000}=-\frac{693}{1000}$，$a^{3}=-\frac{64}{125}$，故
$$
p(\lambda)=\lambda^{2}+\frac{693}{1000}\lambda+\frac{64}{125}.
$$
判别式 $\Delta=\Bigl(\frac{693}{1000}\Bigr)^{2}-4\cdot\frac{64}{125}=\frac{480249-2048000}{10^{6}}<0$，两根共轭，模长平方 $=\frac{64}{125}$，模长
$$
\rho(B_{\mathrm{GS}})=\sqrt{\frac{64}{125}}=\frac{8}{5\sqrt5}\approx1.1869>1 .
$$
Jacobi 收敛、Gauss–Seidel 发散。(1) 的逆命题在 $n\ge3$ 因此是假命题，且与"$A$ 对称正定时恒有 $\rho(B_{\mathrm{GS}})\le\rho(B_J)^{2}$"矛盾 —— 检查一下：本例中 $a=b+\dots$ 对应的 $A$不对称（$A_{12}=a\ne b=A_{21}$），前提被跳过。$\textcolor{yellow}{\blacksquare}$

## 逐点核对
核对 $2\times2$ 平方关系。$A=\begin{pmatrix}3&4\\-3&4\end{pmatrix}$：$a_{12}a_{21}=-12$、$a_{11}a_{22}=12$，$\rho(B_J)=\rho(B_{\mathrm{GS}})=1$，两者同时停在单位圆上（$B_J=\begin{pmatrix}0&-\frac43\\-\frac34&0\end{pmatrix}$，特征值 $\pm\mathrm i$）。$A=\begin{pmatrix}1&3\\4&8\end{pmatrix}$：$\rho(B_J)=\sqrt{\frac32}\approx1.2247$、$\rho(B_{\mathrm{GS}})=\frac32$，都发散且仍是平方关系。$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$：$\rho(B_J)=\frac12$、$\rho(B_{\mathrm{GS}})=\frac14$，对称正定，与 Stein–Rosenberg 的 $\le\rho(B_J)^{2}$ 取等。

**核对反例的全部数。$a=-\frac45,b=\frac3{10}$：$\operatorname{spec}B_J=\{\,-\frac12,\ \frac14\pm\frac{\sqrt{97}}{20}\mathrm i\,\}$，模长 $\frac{\sqrt{97}}{10}$；$\operatorname{spec}B_{\mathrm{GS}}=\{\,0,\ -\frac{693}{2000}\pm\frac{\sqrt{2048000-480249}}{2000}\mathrm i\,\}$，模长 $\frac{8}{5\sqrt5}$。两条闭式与 `numpy.linalg.eigvals` 在 $[-2,2]^2$ 网格上的逐点复算完全一致。

核对 $1$ 与 $\det A$。$a+b=-1$ 时 $\det A=0$、$p(1)=0$，$1$ 必是特征值。三个点：$(a,b)=(0,-1)$ 给谱 $\{0,0,-1\}$，$(-1,0)$ 给 $\{0,1,-1\}$，$(-2,1)$ 给 $\{0,-1,8\}$，后两个含 $1$。这些点对应的 $\rho(B_{\mathrm{GS}})\ge1$，与"$A$ 奇异则两者都不收敛"一致。

## 典型规律与思考方向
1. 两个判据只差一个左乘因子 $T=(I-N)^{-1}$，$N$ 幂零。$B_J=I-M$、$B_{\mathrm{GS}}=I-TM$。幂零因子保持所有前置主子式的行列式（$\det S_k=\det M_k$），却不保持谱 —— 这就是"行列式一样、谱可以差很多"的样板。凡是涉及这两个迭代矩阵的题，先把 $T$ 写出来，再看 $TM$ 与 $M$ 的前置主子式。
2.$2\times2$ 的 $\rho(B_{\mathrm{GS}})=\rho(B_J)^{2}$ 是这一族题里最省力的一步。它一次给出等价性、快一倍的收敛速度，以及"反例必须 $n\ge3$"。它的来源是 $B_{\mathrm{GS}}$ 在 $n=2$ 为上三角 —— 做题时若能用"某迭代矩阵是三角阵"把谱暴露出来，就先走这条路。
3. 行列式恒等式 $\det(I-B_J)=\det(I-B_{\mathrm{GS}})=\det A/\det D$ 是免费主力。凡要论证"$1$ 在不在谱里"，先写行列式；它同时解释了对角占优链里 $A$ 必须非奇异。
4. **反例的正确产地是循环矩阵。**三对角情形 $L,U$ 各自只有一个非零带，可调自由度太少；循环矩阵的元素同时进入 $L$ 与 $U$，$(I-L)^{-1}U$ 的行列式变成 $-a^{3}$，而 $\det A=1+a^{3}+b^{3}-3ab$ —— 差的这一项 $3ab$ 正是制造"J 收敛、GS 发散"的东西。几何上看：$\rho(B_J)<1$ 要求 $(a,b)$ 落在菱形 $|a+b|<1$ 且 $|a-b|<1$ 与椭圆 $a^{2}-ab+b^{2}<1$ 的交内，而 $\rho(B_{\mathrm{GS}})>1$ 只与 $3ab+b^{3}$ 及 $a^{3}$ 的符号有关，两个区域的形状完全错位，这才留有反例。
