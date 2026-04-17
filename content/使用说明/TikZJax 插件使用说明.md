> [!info] 插件简介
> **TikZJax** 是一款允许你在 Obsidian 笔记中直接渲染 LaTeX 和 TikZ 绘图的强大插件。
> 它支持绘制各种专业的图形，包括数学函数图、几何图形、电路图、化学结构式以及交换图等。

## 支持的宏包
该插件在底层的 LaTeX 环境中预装了以下常用宏包，你可以通过 `\usepackage{}` 直接调用它们：
- `chemfig` (化学结构式)
- `tikz-cd` (交换图)
- `circuitikz` (电路图)
- `pgfplots` (高质量函数图表)
- `array` (数组与表格)
- `amsmath`, `amstext`, `amsfonts`, `amssymb` (AMS 数学公式及符号全家桶)
- `tikz-3dplot` (3D 坐标系与绘图)

## 基础使用规范
1. **代码块标识**：所有的绘图代码必须包裹在标识符为 `tikz` 的代码块中。
2. **文档结构**：
    - 必须包含 `\begin{document}` 和 `\end{document}`。
    - 系统默认使用独立文档类 (`\documentclass{standalone}`)，无需手动声明。
3. **调用宏包**：如果绘图需要特定功能（如画电路），必须在 `\begin{document}` **之前**使用 `\usepackage{宏包名}` 进行声明。

## 官方示例库
以下是该插件支持的各类图形代码示例，可直接复制到笔记中进行测试和修改。
> [!example] 示例 1：平面直角坐标系与多条函数曲线 (原生 TikZ)
> 
> 绘制了带有网格线、坐标轴的 $f(x)=x$, $f(x)=\sin x$, 以及 $f(x)=\frac{1}{20}\mathrm{e}^x$ 三条不同颜色的曲线。
> ```
> \begin{document}
>   \begin{tikzpicture}[domain=0:4]
>     \draw[very thin,color=gray] (-0.1,-1.1) grid (3.9,3.9);
>     \draw[->] (-0.2,0) -- (4.2,0) node[right] {$x$};
>     \draw[->] (0,-1.2) -- (0,4.2) node[above] {$f(x)$};
>     \draw[color=red]    plot (\x,\x)             node[right] {$f(x) =x$};
>     \draw[color=green]   plot (\x,{sin(\x r)})    node[right] {$f(x) = \sin x$};
>     \draw[color=orange] plot (\x,{0.05*exp(\x)}) node[right] {$f(x) = \frac{1}{20} \mathrm e^x$};
>   \end{tikzpicture}
> \end{document}
> ```
```tikz
\begin{document}
  \begin{tikzpicture}[domain=0:4]
    \draw[very thin,color=gray] (-0.1,-1.1) grid (3.9,3.9);
    \draw[->] (-0.2,0) -- (4.2,0) node[right] {$x$};
    \draw[->] (0,-1.2) -- (0,4.2) node[above] {$f(x)$};
    \draw[color=red]    plot (\x,\x)             node[right] {$f(x) =x$};
    \draw[color=green]   plot (\x,{sin(\x r)})    node[right] {$f(x) = \sin x$};
    \draw[color=orange] plot (\x,{0.05*exp(\x)}) node[right] {$f(x) = \frac{1}{20} \mathrm e^x$};
  \end{tikzpicture}
\end{document}
```

> [!example] 示例 2：标准电路图 (使用 `circuitikz` 宏包)
> 包含电流源、电阻、节点及电压/电流标注的闭合电路。
> ```
> \usepackage{circuitikz}
> \begin{document}
> \begin{circuitikz}[american, voltage shift=0.5]
> \draw (0,0)
> to[isource, l=$I_0$, v=$V_0$] (0,3)
> to[short, -_, i=$I_0$] (2,3) to[R=$R_1$, i>_=$i_1$] (2,0) -- (0,0);
> \draw (2,3) -- (4,3)
> to[R=$R_2$, i>_=$i_2$] (4,0) to[short, -_] (2,0);
> \end{circuitikz}
> \end{document}
> ```
```tikz
\usepackage{circuitikz}
\begin{document}
\begin{circuitikz}[american, voltage shift=0.5]
\draw (0,0)
to[isource, l=$I_0$, v=$V_0$] (0,3)
to[short, -_, i=$I_0$] (2,3) to[R=$R_1$, i>_=$i_1$] (2,0) -- (0,0);
\draw (2,3) -- (4,3)
to[R=$R_2$, i>_=$i_2$] (4,0) to[short, -_] (2,0);
\end{circuitikz}
\end{document}
```

> [!example] 示例 3：3D 渐变曲面图 (使用 `pgfplots` 宏包)
> 绘制三维空间中的曲面 $z = x \cdot \exp(-x^2-y^2)$，并带有 viridis 伪彩映射。
> ```
> \usepackage{pgfplots}
> \pgfplotsset{compat=1.16}
> \begin{document}
> \begin{tikzpicture}
> \begin{axis}[colormap/viridis]
> \addplot3[
> surf,
> samples=18,
> domain=-3:3
> ]
> {exp(-x^2-y^2)*x};
> \end{axis}
> \end{tikzpicture}
> \end{document}
> ```
```tikz
\usepackage{pgfplots}
\pgfplotsset{compat=1.16}
\begin{document}
\begin{tikzpicture}
\begin{axis}[colormap/viridis]
\addplot3[
surf,
samples=18,
domain=-3:3
]
{exp(-x^2-y^2)*x};
\end{axis}
\end{tikzpicture}
\end{document}
```

> [!example] 示例 4：范畴论/同调代数交换图 (使用 `tikz-cd` 宏包)
> 包含复杂的节点映射、弯曲箭头（bend）、虚线箭头以及交叉箭头（crossing over）排版。
> ```
>\usepackage{tikz-cd}
>\begin{document}
>\begin{tikzcd}
    T
    \arrow[drr, bend left, "x"]
    \arrow[ddr, bend right, "y"]
    \arrow[dr, dotted, "{(x,y)}" description] & & \\
    K & X \times_Z Y \arrow[r, "p"] \arrow[d, "q"]
    & X \arrow[d, "f"] \\
    & Y \arrow[r, "g"]
    & Z
\end{tikzcd}
\quad \quad
\begin{tikzcd}[row sep=2.5em]
A' \arrow[rr,"f'"] \arrow[dr,swap,"a"] \arrow[dd,swap,"g'"] &&
  B' \arrow[dd,swap,"h'" near start] \arrow[dr,"b"] \\
& A \arrow[rr,crossing over,"f" near start] &&
  B \arrow[dd,"h"] \\
C' \arrow[rr,"k'" near end] \arrow[dr,swap,"c"] && D' \arrow[dr,swap,"d"] \\
& C \arrow[rr,"k"] \arrow[uu,<-,crossing over,"g" near end]&& D
\end{tikzcd}
\end{document}
>```
```tikz
\usepackage{tikz-cd}

\begin{document}
\begin{tikzcd}

    T
    \arrow[drr, bend left, "x"]
    \arrow[ddr, bend right, "y"]
    \arrow[dr, dotted, "{(x,y)}" description] & & \\
    K & X \times_Z Y \arrow[r, "p"] \arrow[d, "q"]
    & X \arrow[d, "f"] \\
    & Y \arrow[r, "g"]
    & Z

\end{tikzcd}

\quad \quad

\begin{tikzcd}[row sep=2.5em]

A' \arrow[rr,"f'"] \arrow[dr,swap,"a"] \arrow[dd,swap,"g'"] &&
  B' \arrow[dd,swap,"h'" near start] \arrow[dr,"b"] \\
& A \arrow[rr,crossing over,"f" near start] &&
  B \arrow[dd,"h"] \\
C' \arrow[rr,"k'" near end] \arrow[dr,swap,"c"] && D' \arrow[dr,swap,"d"] \\
& C \arrow[rr,"k"] \arrow[uu,<-,crossing over,"g" near end]&& D

\end{tikzcd}

\end{document}
```

> [!example] 示例 5：单体化学分子结构式 (使用 `chemfig` 宏包)
> 绘制包含单键、双键、立体楔形键及环状结构的青霉素类/复杂有机分子。
> ```
\usepackage{chemfig}
\begin{document}
\chemfig{[:-90]HN(-[::-45](-[::-45]R)=[::+45]O)>[::+45]*4(-(=O)-N*5(-(<:(=[::-60]O)-[::+60]OH)-(<[::+0])(<:[::-108])-S>)--)}
\end{document}
>```
```tikz
\usepackage{chemfig}
\begin{document}

\chemfig{[:-90]HN(-[::-45](-[::-45]R)=[::+45]O)>[::+45]*4(-(=O)-N*5(-(<:(=[::-60]O)-[::+60]OH)-(<[::+0])(<:[::-108])-S>)--)}

\end{document}
```

> [!example] 示例 6：复杂聚合物/大环化学结构 (使用 `chemfig` 宏包与自定义子命令)
> 通过 `\definesubmol` 定义分子片段，并通过循环拼接组合成大型对称结构。
> ```
> \usepackage{chemfig}
> \begin{document}
> \definesubmol\fragment1{
> (-[:#1,0.85,,,draw=none]
> -[::126]-[::-54](=_#(2pt,2pt)[::180])
> -[::-70](-[::-56.2,1.07]=^#(2pt,2pt)[::180,1.07])
> -[::110,0.6](-[::-148,0.60](=^[::180,0.35])-[::-18,1.1])
> -[::50,1.1](-[::18,0.60]=_[::180,0.35])
> -[::50,0.6]
> -[::110])
> }
> \chemfig{
> !\fragment{18}
> !\fragment{90}
> !\fragment{162}
> !\fragment{234}
> !\fragment{306}
> }
> \end{document}
> ```
```tikz
\usepackage{chemfig}
\begin{document}
\definesubmol\fragment1{
(-[:#1,0.85,,,draw=none]
-[::126]-[::-54](=_#(2pt,2pt)[::180])
-[::-70](-[::-56.2,1.07]=^#(2pt,2pt)[::180,1.07])
-[::110,0.6](-[::-148,0.60](=^[::180,0.35])-[::-18,1.1])
-[::50,1.1](-[::18,0.60]=_[::180,0.35])
-[::50,0.6]
-[::110])
}
\chemfig{
!\fragment{18}
!\fragment{90}
!\fragment{162}
!\fragment{234}
!\fragment{306}
}
\end{document}
```
