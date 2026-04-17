[[Latex 符号及公式#1. 逻辑符号|逻辑符号]]、[[Latex 符号及公式#2. 集合论符号|集合论符号]]、[[Latex 符号及公式#3. 关系符号|关系符号]]、[[Latex 符号及公式#4. 极限与分析符号|极限与分析符号]]、[[Latex 符号及公式#5. 函数与算子|函数与算子]]
[[Latex 符号及公式#6. 矩阵表示|矩阵表示]]、[[Latex 符号及公式#7. 希腊字母|希腊字母]]、[[Latex 符号及公式#8. 空格与格式|空格与格式]]、[[Latex 符号及公式#9. latex环境代码|latex环境代码]]

# 标签：
定义(概念): #def 
定理: #thm
性质: #prop
引理: #lemma 
讨论: #dis
从属关系: #a/b （b从属于a）
图谱中剪头表示上一级定理/概念

链接到某一笔记的某个标题：
如Α中标题“1.逻辑符号”,并将链接自定义命名：[[Latex 符号及公式#1. 逻辑符号|自定义名称]](Α#1. 逻辑符号|自定义名称)
\textcolor{#FF82B2}{}

# 字符和公式
## 1. 逻辑符号

| 符号                           | 语法 (用$...$包裹)           | 示例                           |
| ---------------------------- | ----------------------- | ---------------------------- |
| $\forall$                    | \forall                 | $\forall x \in \mathbb{R}$   |
| $\exists$                    | \exists                 | $\exists x > 0$              |
| $\exists!$                   | \exist!                 | $\exists! x \in A$           |
| $\nexists$                   | \nexists                | $\nexists x \in \varnothing$ |
| $\Rightarrow$<br>$\implies$  | \Rightarrow<br>\implies | $P \Rightarrow Q$            |
| $\Leftarrow$                 | \Leftarrow              | $P \Leftarrow Q$             |
| $\Leftrightarrow$ <br>$\iff$ | \Leftrightarrow<br>\iff | $P \iff Q$                   |
| $\neg$                       | \neg  或  \lnot          | $\neg P$                     |
| $\wedge$且                    | \wedge  或  \land        | $P \wedge Q$                 |
| $\vee$或                      | \vee  或  \lor           | $P \vee Q$                   |
| $\because$                   | \because                | $\because x > 0$             |
| $\therefore$                 | \therefore              | $\therefore f(x)>0$          |
## 2. 集合论符号

| 符号                                                                                 | 语法                                         | 示例                                                                              |
| ---------------------------------------------------------------------------------- | ------------------------------------------ | ------------------------------------------------------------------------------- |
| $\in$                                                                              | \in                                        | $x \in A$                                                                       |
| $\notin$                                                                           | \notin                                     | $x \notin A$                                                                    |
| $\ni$                                                                              | \ni                                        | $A \ni x$                                                                       |
| $\not\ni$                                                                          | \not\ni                                    | $A\not\ni x$                                                                    |
| $\subset$                                                                          | \subset                                    | $A \subset B$                                                                   |
| $\subseteq$                                                                        | \subseteq                                  | $A \subseteq B$                                                                 |
| $\supset$                                                                          | \supset                                    | $A \supset B$                                                                   |
| $\supseteq$                                                                        | \supseteq                                  | $A \supseteq B$                                                                 |
| $\cup$                                                                             | \cup                                       | $A \cup B$                                                                      |
|                                                                                    | \bigcup_{}^{}                              | $\bigcup\limits_{n=1}^{\infty} A_n;\quad \bigcup\limits_{n \in \mathbb{N}} A_n$ |
| $\cap$                                                                             | \cap                                       | $A \cap B$                                                                      |
|                                                                                    | \bigcap_{}^{}                              | $\bigcap\limits_{n=1}^{\infty} A_n;\quad \bigcap\limits_{n \in \mathbb{N}} A_n$ |
| $\setminus$差集                                                                      | \setminus                                  | $A \setminus B$                                                                 |
| $\emptyset$ <br>$\varnothing$                                                      | \emptyset<br>\varnothing                   | $A = \varnothing$                                                               |
| $\trianglelefteq\quad\trianglerighteq$<br>$\ntrianglelefteq\quad\ntrianglerighteq$ | \trianglelefteq(right)<br>\ntrianglelefteq | 正规子群                                                                            |
| $\triangleleft\quad\triangleright$                                                 | \triangleleft<br>\triangleright            | 非平凡正规子群&e                                                                       |
| $\mathbb{N}$空心加粗                                                                   | \mathbb{N}                                 | $\mathbb{1,2,a,b}$数集                                                            |
| $\mathbf{A,B}$符号加粗                                                                 | \mathbf{}                                  | $\mathbf{1,2,a,b}$向量、矩阵                                                         |
| $\mathcal{A,B}$花体加粗                                                                | \mathcal{}                                 | $\mathcal{1,2,a,b}$集合族、变换                                                       |
| $\textbf{文本加粗}$                                                                    | \textbf{}                                  | 定理、证明                                                                           |
|                                                                                    |                                            |                                                                                 |

## 3. 关系符号
| 符号        | 语法      | 示例                   |
| --------- | ------- | -------------------- |
| $=$       | =       | $a = b$              |
| $\neq$    | \neq    | $a \neq b$           |
| $\approx$ | \approx | $\pi \approx 3.14$   |
| $\equiv$  | \equiv  | $f(x) \equiv 0$      |
| $\sim$    | \sim    | $a_n \sim b_n$       |
| $\simeq$  | \simeq  |                      |
| $\cong$   | \cong   | $G\cong\overline{G}$ |
| $\propto$ | \propto | $y \propto x$        |
| $<$       | <       | $x < y$              |
| $>$       | >       | $x > y$              |
| $\leq$    | \leq    | $x \leq y$           |
| $\geq$    | \geq    | $x \geq y$           |
| $\ll$     | \ll     | $x \ll 1$            |
| $\gg$     | \gg     | $x \gg 1$            |
## 4. 极限与分析符号

| 符号                                    | 语法                      | 示例                              |
| ------------------------------------- | ----------------------- | ------------------------------- |
| $\to$                                 | \to                     | $x \to a$                       |
| $\infty$                              | \infty                  | $x \to \infty$                  |
| $\lim$                                | \lim                    | $\lim_{x \to a} f(x)$           |
| 趋向于放到$\lim$下面                         | \lim\limits             | $\lim\limits_{x \to a}f(x)$     |
| $\limsup$上极限                          | \limsup_{}              | $\limsup_{n \to \infty} a_n$    |
| $\liminf$ 下极限                         | \liminf                 | $\liminf_{n \to \infty} a_n$    |
| $\sup$                                | \sup                    | $\sup A$                        |
| $\inf$                                | \inf                    | $\inf A$                        |
| $\max$                                | \max                    | $\max f(x)$                     |
| $\min$                                | \min                    | $\min f(x)$                     |
| $'$                                   | '                       | $f'''(x)$                       |
| $\partial$  偏导                        | \partial                | $\frac{\partial f}{\partial x}$ |
| $\nabla$ 梯度                           | \nabla                  | $\nabla f$                      |
| $\Delta$ 差分                           | \Delta                  | $\Delta x$                      |
| $\int$<br>$\iint$二重积分<br>$\iiint$三重积分 | \int<br>\iint<br>\iiint | $\int_a^b f(x)dx$               |
| $\oint$ 围道积分                          | \oint                   | $\oint_C f(z)dz$                |
| $\sum$ 求和                             | \sum                    | $\sum\limits_{n=1}^\infty a_n$  |
| $\prod$ 求积                            | \prod\limits            | $\prod\limits_{n=1}^N a_n$      |
| $\coprod$余积                           | \coprod                 |                                 |
## 5. 函数与算子
| 符号                           | 语法                | 示例                    |
| ---------------------------- | ----------------- | --------------------- |
| $\circ$函数复合                  | \circ             | $(f \circ g)(x)$      |
| $\mapsto$映射                  | \mapsto           | $x \mapsto f(x)$      |
| $^\circ$ 角度                  | ^\circ            | $90^\circ$, $A^\circ$ |
| $\bar{}$  共轭、闭包              | \bar{}            | $\bar{z}$, $\bar{A}$  |
| $\overline{}$                | \overline{}       | $\overline{A \cup B}$ |
| $\hat{}$  估计值                | \hat{}            | $\hat{\theta}$        |
| $\tilde{}$  近似               | \tilde{}          | $\tilde{x}$           |
| $\vec{}$  向量                 | \vec{}            | $\vec{v}$             |
| $\overrightarrow{\qquad}$长向量 | \overrightarrow{} | $\overrightarrow{OP}$ |
| $\cdots$省略                   | \cdots            |                       |
| $\vdots$  竖省略                | \vdots            |                       |
| $\ddots$斜省略                  | \ddots            |                       |
| $\sqrt{a}$                   | \sqrt{}           |                       |
| $\sqrt[b]{a}$                | \sqrt[b]{a}       |                       |
| $\pm$                        | \pm               |                       |
| $\mp$                        | \mp               |                       |
| $\cdot$   点乘                 | \cdot             |                       |
| $\times$                     | \times            |                       |
| $\ast$  星号乘                  | \ast              |                       |
| $\bullet$                    | \bullet           | 并列条件列举                |
| $\square$                    | \square           |                       |
| $\blacksquare$               | \blacksquare      | 证明结束                  |
## 6. 矩阵表示
| 效果                                             | 环境      | 函数                                                       | 用途            |
| ---------------------------------------------- | ------- | -------------------------------------------------------- | ------------- |
| $\begin{matrix} a & b \\ c & d \end{matrix}$   | matrix  | \begin{matrix} <br>a & b \\ <br>c & d <br>\end{matrix}   | 矩阵作为其他表达式的一部分 |
| $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ | pmatrix | \begin{pmatrix} <br>a & b \\ <br>c & d<br>\end{pmatrix}  | 矩阵、置换、坐标向量    |
| $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ | bmatrix | \begin{bmatrix} <br>a & b \\<br>c & d <br>\end{bmatrix}  | 线性代数中的矩阵、行列向量 |
| $\begin{Bmatrix} a & b \\ c & d \end{Bmatrix}$ | Bmatrix | \begin{Bmatrix} <br>a & b \\ <br>c & d <br>\end{Bmatrix} | 特殊集合、特殊矩阵     |
| $\begin{vmatrix} a & b \\ c & d \end{vmatrix}$ | vmatrix | \begin{vmatrix} <br>a & b \\ <br>c & d<br>\end{vmatrix}  | 行列式           |
| $\begin{Vmatrix} a & b \\ c & d \end{Vmatrix}$ | Vmatrix | \begin{Vmatrix}<br>a & b \\<br>c & d <br>\end{Vmatrix}   | 范数            |

## 7. 希腊字母

| 大写         | LaTeX    | 小写                | LaTeX         | 主要用途         |
| ---------- | -------- | ----------------- | ------------- | ------------ |
|            |          | $\alpha$          | \alpha        | 角度、参数        |
|            |          | $\beta$           | \beta         | 角度、参数        |
| $\Gamma$   | \Gamma   | $\gamma$          | \gamma        | 伽马函数、曲线      |
| $\Delta$   | \Delta   | $\delta$          | \delta        | 增量、变分、ε-δ定义  |
|            |          | $\varepsilon$     | \varepsilon   | 任意小正数        |
|            |          | $\zeta$           | \zeta         | 黎曼$\zeta$函数  |
|            |          | $\eta$            | \eta          | 度量、参数        |
| $\Theta$   | \Theta   | $\theta$          | \theta        | 角度、极坐标       |
|            |          | $\iota$           | \iota         | 索引           |
|            |          | $\kappa$          | \kappa        | 曲率           |
| $\Lambda$  | \Lambda  | $\lambda$         | \lambda       | 特征值、勒贝格测度    |
|            |          | $\mu$             | \mu           | 测度           |
|            |          | $\nu$             | \nu           | 测度、频率        |
| $\Xi$      | \Xi      | $\xi$             | \xi           | 中间值、变量       |
|            |          | $o$               | o             | 无穷小量         |
| $\Pi$      | \Pi      | $\pi$             | \pi           | 圆周率、连乘       |
|            |          | $\rho$            | \rho          | 半径、密度        |
| $\Sigma$   | \Sigma   | $\sigma$          | \sigma        | 求和、标准差、西格玛代数 |
|            |          | $\tau$            | \tau          | 时间常数         |
| $\Upsilon$ | \Upsilon | $\upsilon$        | \upsilon      | 物理量          |
| $\Phi$     | \Phi     | $\phi$  $\varphi$ | \phi  \varphi | 函数、角度、特征函数   |
|            |          | $\chi$            | \chi          | 特征函数         |
| $\Psi$     | \Psi     | $\psi$            | \psi          | 函数、波函数       |
| $\Omega$   | \Omega   | $\omega$          | \omega        | 角速度、集合、微分形式  |
## 8. 空格与格式

| 符号                                   | 语法                                                 | 效果                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| ------------------------------------ | -------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 小空格                                  | \\,                                                | $a\,b$                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 中等空格                                 | \\:                                                | $a\:b$                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 大空格                                  | \\;                                                | $a\;b$                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| quad空格                               | \quad                                              | $a\quad b$                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 两个quad                               | \qquad                                             | $a\qquad b$                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| $\text{文字}$                          | \text{文字}                                          | 在公式中插入文字                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| $\frac{1}{f^2(2x)}$分式                | \frac{}{}                                          |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\tfrac{1}{f^2(2x)}$小分式              | \tfrac{}{}                                         |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\dfrac{1}{f^2(2x)}$大分式              | \dfrac{}{}                                         |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\left.  \middle/  \right.$          | \left.    \middle/    \right.                      | $\left. \lim\limits_{n \to \infty} a_n \middle/ \lim\limits_{n \to \infty} b_n \right.$                                                                                                                                                                                                                                                                                                                                                                                                       |
| $\binom{n}{k}$/$C_n^k$二项式系数          | \binom{n}{k}<br>\dbinom{}{}显示大小<br>\tbinom{}{}上标大小 |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 显示大小                                 |                                                    |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\tiny abcdefg$                      | \tiny                                              |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\scriptsize abcdefg$                | \scriptsize                                        | 上下标大小                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| $\small abcdefg$                     | \small                                             |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\normalsize abcdefglll$             | \normalsize                                        | 标准                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| $\large abcdefg$                     | \large                                             |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\huge abcdefg$                      | \huge                                              |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\displaystyle \int_0^1 sin\,x$      | \displaystyle                                      |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\textstyle \int_0^1 sin\,x$         | \textstyle                                         |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\scriptstyle \int_0^1 sin\,x$       | \scriptstyle                                       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\scriptscriptstyle \int_0^1 sin\,x$ | \scriptscriptstyle                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\left[和\right]$                     | \left\[ \right]                                    | $\displaystyle \left[\frac{\sum}{\prod}\right]$                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\big[和 \big]$                       | \big\[ \big]                                       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\Big[和\Big]$                        | \Big\[\Big]                                        |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\bigg[和 \bigg]$                     | \bigg\[ 和 \bigg]                                   |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\Bigg[ 和 \Bigg]$                    | \Bigg\[和 \Bigg]                                    |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| $\textcolor{gray}{注释颜色}$             | \textcolor{gray}{}<br>\textcolor{#RRGGBB}{}        | $\textcolor{red}{红色}      \textcolor{blue}{蓝色}     \textcolor{green}{绿色}    \textcolor{black}{黑色}     \textcolor{gray}{灰色}     \textcolor{white}{白色}$<br>$\textcolor{brown}{棕色}    \textcolor{violet}{浅紫}  \textcolor{purple}{紫色}    \textcolor{pink}{粉色}    \textcolor{orange}{橙色}  \textcolor{yellow}{黄色}$<br>$\textcolor{darkred}{深红} \textcolor{lightgreen}{浅绿} \textcolor{darkblue}{深蓝} \textcolor{lightblue}{浅蓝} \textcolor{cyan}{蓝绿}   \textcolor{magenta}{品红}   \textcolor{lime}{黄绿}$ |
| $\textcolor{#FF82B2}{things主题加粗字色}$  | \textcolor{#FF82B2}{}                              |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|                                      |                                                    |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
## 9. 环境代码
&用于对齐
行末\\\换行，后接$[n\;pt]$控制行间距，$1pt \approx 0.35mm$

**\begin{}+\end{}环境的不同情况**

| 环境       | 特点                                                                 | 场景                                                                                                                                                |
| -------- | ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| gather   | 每行各自居中                                                             | 公式列表、定理列举                                                                                                                                         |
| align    | 按指定位置对齐,独立成段                                                       | 推导过程、证明步骤                                                                                                                                         |
| align*   | 不产生编号的align                                                        |                                                                                                                                                   |
| aligned  | 不产生编号的align，可嵌入别的环境<br> [t]顶部对齐；[b]中心对齐                            | 可插入单行公式<br> 这是一行文字 $\begin{aligned}[t] xx &= y \\ a &= b \end{aligned}$ 顶部对齐。<br>这是一行文字 $\begin{aligned}[c] x &= y \\ a &= b \end{aligned}$ 中心对齐。 |
| multline | 单行很长公式                                                             | 超长公式换行                                                                                                                                            |
| cases    | 自带左侧大括号                                                            | 分段函数                                                                                                                                              |
| array    | 数学表格工具<br>制表`{c\|rcl}，\|`列网格线，`\hline`行网格线<br> `r`右对齐，`c`居中，`l`左对齐 | 分布列等制表<br>可插入单行公式                                                                                                                                 |
| 多个$$     | 完全独立                                                               | 重要公式强调                                                                                                                                            |
### 大括号
$$
sgn\;x = \begin{cases}
1 & x > 0 \\
0 & x = 0 \\
-1 & x < 0
\end{cases}
\quad (符号函数)
$$
$$
\begin{aligned}
&\biggl.
\begin{aligned}
x + y = 5& \\
2x - y = 1&
\end{aligned}
\biggr\} \quad \text{二元一次方程组}
\end{aligned}
$$
### 对齐
奇数位“&”所在代码块向左对齐；
偶数位“&”所在代码块向右对齐.
$$\begin{array}{rcl}  % 分别左对齐和右对齐
11 & 11 & 11\\
2222 & 2222 & 2222\\
333333 & 333333 & 333333
\end{array}$$
### 表格（分布列）
$$% 使用 array 环境排版分布列
X \sim \begin{array}{c|ccccc}
    X      & x_1   & x_2   & \cdots & x_n   \\ 
    \hline
    P(X=X) & p_1   & p_2   & \cdots & p_n
\end{array}
$$
-    `{c|ccccc}`：这定义了表格的“蓝图”。
	`c` 表示该列内容**居中对齐** (`l`左对齐，`r`右对齐)。
	`|` 表示在此处画一条**竖线**。
	`ccccc` 表示后面有5个居中对齐的列。
	`&` 表示**换列**（分隔同一行中的不同单元格）。
	`\hline` 表示在下一行前画一条**横线**。

| 需求         | 实现方法                                        | 示例代码片段（在array环境中）   |
| ---------- | ------------------------------------------- | ------------------- |
| **单元格内换行** | 使用 `\makecell` 命令（需`\usepackage{makecell}`） | `\makecell{联合\\分布}` |
| **自定义线型**  | 使用 `\hline`，`\cline{2-4}`（画2-4列的部分横线）       | `\cline{2-4}`       |
### 行尾标签\tag{}
$$G=a_1H\cup a_2H\cup\cdots\cup a_sH\tag{1}$$
