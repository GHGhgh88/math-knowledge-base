---
tags:
  - "#def"
  - 代数
  - thm
children:
parent:
---
# 定义
## 模n剩余类环
- $\forall n\in \mathbb{Z}_+$，设$\overline{i}(i<n,i\in \mathbb{Z}_+)$这一类表示的是$\mathbb{Z}_+$中所有模n余数为i的数. 构造一个剩余类组成的集合$\mathbb{Z}_n=\{\overline{0},\overline{1},\overline{2},\cdots,\overline{n-1}\}$. 规定剩余类的加法与乘法：$$\forall \overline{i},\overline{j}\in \mathbb{Z}_n,\quad \overline{i}+\overline{j}=\overline{i+j},\quad \overline{i}\,\overline{j}=\overline{ij}.$$易证加法和乘法是$\mathbb{Z}_n$的代数运算，且乘法满足结合律和交换律，乘法对加法满足分配律，故$\textcolor{#FF82B2}{\mathbb{Z}_n}$作成一个环，且是一个n阶**有单位元的交换环**. 称为以n为模的剩余类环，简称**模n剩余类环**. 
- $\mathbb{Z}_n=\{\overline{0},\overline{1},\overline{2},\cdots,\overline{n-1}\}$关于加法作成一个群n阶循环群，从而是一个**n阶循环环**. 
- $\forall i,q\in \mathbb{Z},(i,n)=(i+nq,n)$，故类$\overline{i}$中若有一个整数同n互素，则类中所有数与n互素. 称为**类$\textcolor{#FF82B2}{\overline{i}}$与n互素**. 

## 同态与同构

# 定理
1. $\mathbb{Z}_n$中非零元$\overline{m}$如果与n互素，则为可逆元；如果不与n互素，则为零因子. 

2. 若p是素数，则环$\mathbb{Z}_p$是一个域；若n是合数，则环$\mathbb{Z}_n$有零因子，从而不是域. 
	$\textcolor{gray}{\implies \forall n \in \mathbb{Z}_+,因为\mathbb{Z}_n有单位元且}$$$\textcolor{gray}{n\cdot\overline{1}=\overline{n}=\overline{0},\quad k\cdot \overline{1}=\overline{k}\neq\overline{0}\quad(q\leq k < n),}$$$\textcolor{gray}{故环}\textcolor{#FF82B2}{\mathbb{Z}_n的特征是n}\textcolor{gray}{. 故\mathbb{Z}_n是一个有单位元且特征是n的n阶交换群. }$

3. $\forall m,n\in\mathbb{Z}_+ \implies\quad \mathbb{Z}_m\sim \mathbb{Z}_n \iff n|m.$
4. 除去零乘环外，在同构意义下，循环环有且只有整数环及其子环和剩余类环及其子环. 
	$\textcolor{gray}{有循环环R,则R的子加群\iff R的子环.}$ $\textcolor{gray}{特别地,整数环\mathbb{Z}与模n剩余类环\mathbb{Z}_n,它们的子加群都是子环.}$
	$\textcolor{gray}{由于n阶循环群有且只有}$[[循环群#^36c5af|T(n)]]$\textcolor{gray}{个子群,从而n阶循环环有且仅有T(n)个子环.}$$\textcolor{gray}{特别地,模n剩余类环\mathbb{Z}_n有且仅有T(n)个子环.}$


