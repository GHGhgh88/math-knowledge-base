---
tags:
  - 代数
  - thm
定义:
children:
parent:
---
# 定义
1. **左/右陪集**
	- 定义：
		设H是群G的一个子群，$a\in G$. 则称群G的子集$$aH=\{\,ax\,|\,x\in H\,\}$$为群G关于子群H的一个**左陪集**.$$Ha=\{\,xa\,|\,x\in H\,\}$$为群G关于子群H的一个**右陪集**.
	
	- 左陪集的性质：
		1) $aH与Ha$不一定相等，但当G是交换群时一定相等.
		2) $a\in aH.$
		3) $a\in H \iff aH=H.$
		4) $b\in aH \iff aH=bH$，即a与b同在一个左陪集中$\iff a^{-1}b\in H \;\vee\; b^{-1}a\in H.$
		5) $aH\cap bH\neq\varnothing \implies aH=bH.$
	
	- 左陪集的分解和代表系：
		若用$aH,bH,cH,\cdots$表示H在G中所有不同的左陪集，则称$$G=aH\cup bH\cup cH\cup\cdots$$为G关于**子群H的左陪集的分解**，$\{a,b,c,\cdots\}$为G关于H的一个**左陪集代表系**.

2. **指数**
	群G中关于子群H的互异的左/右陪集的个数，叫做H在G中的**指数**，记为(G:H).

# 定理
1. 左右陪集的关系：
	设H是G的一个子群，令$$L=\{\,aH\,|\,a\in G\,\},\quad R=\{\,Ha\,|\,a\in G\,\}.$$则L与R之间存在一个双射，从而左右陪集的个数或者无限，或者都有限且个数相等.$$\varphi: \quad aH\to Ha^{-1}.$$可知，若G的左陪集分解为$G=aH\cup bH\cup cH\cup\cdots$，可立刻得到相应的右陪集分解$$G=Ha^{-1}\cup Hb^{-1}\cup Hc^{-1}\cup\cdots,$$相应的右陪集代表系为$\{a^{-1},b^{-1},c^{-1},\cdots\}$.
	
2. **Lagrange定理**(子群的阶、指数、群的阶之间关系) ^d8bd8d
	- H是有限群G的一个子群，则$$|G|=|H|\,(G:H),\quad即(G:H)=\dfrac{|G|}{|H|}.$$从而任何子群的阶和指数的都是群G的阶的因数.
	- $\textbf{\textcolor{yellow}{证明:}}$
		令(G:H)=s，且$$G=a_1H\cup a_2H\cup\cdots\cup a_sH\tag{1}$$是G关于H的左陪集分解. 易知$$\varphi:\quad a_ih\to a_jh\quad(\forall h\in H)$$是左陪集$a_iH到a_jH$的一个双射，从而$|a_iH|=|a_jH|$. 于是有$$|a_1H|=\cdots=|a_sH|=|H|.$$因此由(1)式知，$|G|=|H|\cdot s$，即$|G|=|H|(G:H)$.  $\textcolor{yellow}{\blacksquare}$
	- 推论：有限群中每个元素的阶都整除群的阶. 故素数阶群必为循环群.

3. 设G是一个有限群，又$K\leq H\leq G$，则$(G:H)(H:K)=(G:K)$.
4. 设H,K是群G的两个有限子群，则$|HK|=\dfrac{|H|\cdot|K|}{|H\cap K|}$.
	- 推论：设p,q是两个素数且p<q，则pq阶群G最多有一个q阶子群.

