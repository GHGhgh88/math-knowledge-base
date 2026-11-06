# Abstract
The determination of function limit existence is one of the fundamental problems in mathematical analysis. This paper proposes a systematic framework that integrates four classical criteria—the Squeeze Theorem, the Monotone Convergence Criterion, the Cauchy Convergence Criterion, and Heine's Limit Principle—and rigorously establishes their logical hierarchy, identifying that the Squeeze Theorem is independent of the completeness of real numbers while the other three are equivalent to the completeness axiom. The framework is validated through three dimensions: (i) counterexample construction delineating failure boundaries under weakened conditions for each criterion; (ii) integration and verification of extended methods including the function-level generalization of Stolz's theorem, the sufficient-but-not-necessary nature of L'Hôpital's rule, rigorous determination conditions for equivalent infinitesimal substitution, and the reverse application of Heine's principle; (iii) construction and empirical testing of a multi-level decision strategy tree on three representative problem classes, with quantitative efficiency comparisons. The framework is structured with algorithmic implementability, enabling potential integration into computer algebra systems for automated limit existence verification.

# 1. Introduction
## 1.1 Background and Significance
The function limit is one of the fundamental concepts in mathematical analysis. The rigorization movement of calculus endowed the limit with a solid logical foundation through the $\varepsilon$-$\delta$ definition, and the methods for determining limit existence constitute the critical link between theory and practical computation.

Classical textbooks typically introduce four criteria: the Squeeze Theorem indirectly determines the limit value through inequality comparisons; the Monotone Convergence Criterion transforms the problem of finding limits into proving monotonicity and boundedness; the Cauchy Convergence Criterion provides an intrinsic determination method independent of the limit value; and Heine's Principle establishes the equivalence between function limits and sequence limits [1][2]. Together, these four form the basic methodological system for function limit determination.

However, in current teaching and problem-solving practice, these four criteria are often presented in isolation—each theorem is stated individually with typical examples, followed by progression to the next chapter. The logical connections among the criteria, their hierarchical positions in the theoretical framework, their failure modes under weakened conditions, and how to make optimal selections among multiple criteria based on problem characteristics—these deeper issues are rarely discussed in existing textbooks and supplementary materials [3][4]. The existing literature lacks a unified framework that systematically organizes these methods by logical depth, provides quantitative efficiency benchmarks, and validates them against representative problem classes. This paper proposes a systematic framework to fill this gap: we construct a logical dependency hierarchy among the criteria (Chapter 4), delineate failure boundaries through counterexample analysis (Chapter 5), integrate extended methods (Chapter 6), and validate a multi-level determination strategy through quantitative efficiency comparisons on benchmark problems (Chapter 7).

## 1.2 Current Research Status
Domestic classical textbooks (e.g., East China Normal University's *Mathematical Analysis* [1], Chen Jixiu's *Mathematical Analysis* [2]) provide complete statements of all four criteria but distribute them across different chapters without establishing a logical connection framework. International classical textbooks (e.g., Rudin's *Principles of Mathematical Analysis* [3], Zorich's *Mathematical Analysis* [4]) present proofs of the equivalence between each criterion and the completeness axiom within the chapter on completeness of real numbers, but focus on theoretical system construction rather than problem-solving strategy optimization. Pei Liwen's *Typical Problems and Methods in Mathematical Analysis* [5] and Zhang Zhusheng's *New Lectures on Mathematical Analysis* [6] offer rich materials on problem-solving techniques. Recent pedagogical research has investigated how students at different educational levels grasp the limit notion [9] and how multiple representations can enhance the learning of function limits [10]. At the methodological level, existing literature has individually explored the application of Stolz's theorem in alternative proofs and problem solving [12][13], the addition-subtraction conditions for equivalent infinitesimal substitution [11][15], the application mechanism of L'Hôpital's rule [14], and new generalizations of the Stolz–Cesàro theorem based on transform methods [17]. Building upon these foundations, this paper takes the logical connections among the criteria as its main thread, organizing classical criteria, extended methods, and efficiency comparisons into an integrated whole.

## 1.3 Structure and Main Contributions
This paper consists of eight chapters. Chapter 2 reviews the basic definition and properties of function limits. Chapter 3 presents the four classical determination criteria. Chapter 4 analyzes the logical relationships among the criteria, identifying the independence of the Squeeze Theorem and the pivotal logical role of the Cauchy criterion. Chapter 5 constructs counterexamples to delineate the failure boundaries under weakened conditions for each criterion. Chapter 6 discusses four extended methods: Stolz's theorem, L'Hôpital's rule, equivalent infinitesimal substitution, and the reverse application of Heine's principle. Chapter 7 presents a decision tree for determination strategies and compares problem-solving efficiency across different methods through typical examples.

The main contributions of this paper are as follows: (1) A unified logical dependency framework connecting the four classical criteria, clarifying the independence of the Squeeze Theorem and the dependence of the other three on completeness; (2) Construction of failure counterexamples for each criterion under weakened conditions, completing critical condition analysis; (3) Integration of extended methods into the determination workflow according to applicable scenarios; (4) Quantitative reference tables for method selection through efficiency comparisons.

# 2. Definition and Basic Properties of Function Limits
## 2.1 The $\varepsilon$-$\delta$ Definition of Function Limits
Let a function $f(x)$ be defined on some punctured neighborhood $\mathring{U}(x_0, \delta_0)$ of a point $x_0$. If there exists a constant $A$ such that for any given $\varepsilon > 0$, there exists $\delta > 0$ ($\delta < \delta_0$) such that whenever $x$ satisfies $0 < |x - x_0| < \delta$, the corresponding function values satisfy
$$
|f(x) - A| < \varepsilon,
$$
then $A$ is called the limit of $f(x)$ as $x \to x_0$, denoted $\displaystyle \lim_{x \to x_0} f(x) = A$. The $\varepsilon$-$\delta$ formulation and its pedagogical subtleties are discussed in detail in [7][8].

## 2.2 Basic Properties of Limits
### (1) Local Boundedness
If $\displaystyle \lim_{x \to x_0} f(x)$ exists, then there exist constants $M > 0$ and $\delta > 0$ such that $|f(x)| \le M$ for all $x \in \mathring{U}(x_0, \delta)$.

### (2) Local Sign Preservation
If $\displaystyle \lim_{x \to x_0} f(x) = A$ and $A > 0$ (or $A < 0$), then there exists $\delta > 0$ such that $f(x) > 0$ (or $f(x) < 0$) for all $x \in \mathring{U}(x_0, \delta)$. Corollary (inequality preservation): if $f(x) \ge 0$ on a punctured neighborhood of $x_0$ and $\displaystyle \lim_{x \to x_0} f(x) = A$ exists, then $A \ge 0$.

### (3) Algebraic Limit Laws
If $\displaystyle \lim_{x \to x_0} f(x) = A$ and $\displaystyle \lim_{x \to x_0} g(x) = B$, then:
1. $\displaystyle \lim_{x \to x_0} [f(x) \pm g(x)] = A \pm B$
2. $\displaystyle \lim_{x \to x_0} [f(x) \cdot g(x)] = A \cdot B$
3. If $B \neq 0$, then $\displaystyle \lim_{x \to x_0} \frac{f(x)}{g(x)} = \frac{A}{B}$

The algebraic limit laws apply only when each component limit exists individually and is finite. For indeterminate forms such as $\frac{0}{0}$ or $\infty - \infty$, the expression must first be transformed into an applicable form through equivalent infinitesimal substitution, Taylor expansion, or algebraic manipulation.

# 3. Review of Classical Function Limit Determination Criteria
## 3.1 The Squeeze Theorem
**Theorem.** Let functions $f(x)$, $g(x)$, $h(x)$ be defined on some punctured neighborhood $\mathring{U}(x_0, \delta)$ of $x_0$, satisfying
$$
g(x) \le f(x) \le h(x).
$$
If $\displaystyle \lim_{x \to x_0} g(x) = A$ and $\displaystyle \lim_{x \to x_0} h(x) = A$, then $\displaystyle \lim_{x \to x_0} f(x)$ exists and equals $A$ [1][2].

The fundamental idea of the Squeeze Theorem is to construct two "sandwich functions" with identical limit values, constraining the function under study between them, thereby forcing its limit to exist and equal that value. The key to applying this theorem lies in selecting an appropriate scaling: common strategies include retaining the dominant term of the expression for bounding, utilizing $|\sin x| \le 1$ to eliminate oscillatory factors, employing $x-1 < \lfloor x \rfloor \le x$ for functions containing integer parts, and using the integral mean value theorem to transform variable-limit integrals into products of function values and interval lengths to establish inequalities.

## 3.2 The Monotone Convergence Criterion
**Theorem.** If a function $f(x)$ is monotone increasing (or decreasing) on its domain interval and bounded above (or below), then the limit of this function at the endpoint of its monotone interval necessarily exists [1][2].

The key value of the Monotone Convergence Criterion lies in transforming the problem of "finding the limit value" into "proving monotonicity and boundedness," thereby allowing the determination of existence without prior knowledge of the specific limit value, which can then be solved by taking limits on both sides of an equation. This criterion is commonly applied to function limits derived from recursive sequences and limits involving complex forms such as variable-limit integrals. Monotonicity can be determined using derivative sign tests (the most general method) or difference/ratio comparisons; boundedness can be determined through structural analysis (directly providing bounds based on the function's approximate range) or mathematical induction combined with summation bounding.

## 3.3 The Cauchy Convergence Criterion
**Theorem.** The limit of a function $f(x)$ as $x \to x_0$ exists if and only if: for any given $\varepsilon > 0$, there exists $\delta > 0$ such that for any $x_1, x_2 \in \mathring{U}(x_0, \delta)$,

$$
|f(x_1) - f(x_2)| < \varepsilon.
$$

[3][4]

The essential characteristic of the Cauchy Convergence Criterion is that it provides an intrinsic convergence test "independent of the limit value"—there is no need to know the limit value $A$ in advance; one need only prove that the fluctuation in function values approaches zero as the arguments become sufficiently close. In theoretical derivations, this feature is particularly valuable: when the limit value is a transcendental number that cannot be expressed through elementary functions, only the Cauchy criterion can be used to determine convergence. The Cauchy criterion is especially convenient for disproving limit existence: it suffices to construct, within any punctured neighborhood of $x_0$, two sequences $x_1^{(n)}$, $x_2^{(n)}$ (both tending to $x_0$) such that $|f(x_1^{(n)}) - f(x_2^{(n)})|$ is bounded below by a fixed positive number. For example, for $f(x) = \sin(1/x)$ as $x \to 0$, taking $x_1 = \frac{1}{2n\pi + \pi/2}$ and $x_2 = \frac{1}{2n\pi - \pi/2}$ yields function values whose difference is identically $2$, hence the limit does not exist.

## 3.4 Heine's Limit Principle
**Theorem.** $\displaystyle \lim_{x \to x_0} f(x) = A$ if and only if: for every sequence $\{x_n\}$ satisfying $\displaystyle \lim_{n \to \infty} x_n = x_0$ and $x_n \neq x_0$, the corresponding sequence of function values $\{f(x_n)\}$ converges to $A$ [1][2].

Heine's Principle is highly efficient for disproving the existence of function limits—one only needs to construct two sequences both tending to $x_0$ but yielding different limits of function values. The reverse application technique is equally important: transforming a discrete sequence limit into a continuous function limit problem by means of continuity, solving it with tools such as L'Hôpital's rule or Taylor expansion, and then "returning" to the discrete state. Related discussion is given in Section 6.4.

# 4. A Unified Logical Framework for Classical Criteria
The four determination criteria reviewed in Chapter 3 are not isolated. We construct a unified logical framework in which they are connected through a clear chain of derivation with the Cauchy Convergence Criterion as the hub.

## 4.1 Derivation of the Monotone Convergence Criterion from the Cauchy Criterion
We demonstrate that the Monotone Convergence Criterion can be derived from the Cauchy Convergence Criterion. Let $f(x)$ be monotone increasing and bounded above by $M$. If $f(x)$ does not satisfy the Cauchy condition, then there exists $\varepsilon_0 > 0$ such that for any $\delta > 0$, we can find $x_1, x_2$ with $|x_1 - x_2| < \delta$ but $|f(x_1) - f(x_2)| \ge \varepsilon_0$. Choosing a sequence $\{\delta_n\}$ decreasing to zero, we can construct two sequences such that the absolute difference of function values is never less than $\varepsilon_0$. Combined with monotonicity, this implies that the total variation of function values grows without bound, contradicting boundedness. Therefore, a monotone bounded function must satisfy the Cauchy condition, and thus its limit exists. This derivation shows that **the Monotone Convergence Criterion is essentially a corollary of the Cauchy Criterion under the condition of monotonicity**.

## 4.2 Equivalence of the Monotone Convergence Criterion and the Nested Interval Theorem
The Nested Interval Theorem is a classical equivalent proposition of the completeness of real numbers: if $\{[a_n, b_n]\}$ is a sequence of nested closed intervals with $b_n - a_n \to 0$, then there exists a unique $\xi$ belonging to all intervals. A systematic exposition of the equivalence circle among the Cauchy Convergence Criterion, the Monotone Convergence Criterion, the Nested Interval Theorem and other completeness-related principles is given in [16].

**Monotone Convergence $\Rightarrow$ Nested Interval Theorem**: Given a nested sequence of closed intervals $\{[a_n, b_n]\}$, by the nested property, $\{a_n\}$ is monotone increasing and bounded above by $b_1$. By the Monotone Convergence Criterion, $a_n \to \xi$; similarly, $b_n \to \eta$. Since $b_n - a_n \to 0$, we have $\xi = \eta$.

**Nested Interval Theorem $\Rightarrow$ Monotone Convergence**: Let $\{x_n\}$ be monotone increasing and bounded above by $M$. Set $a_1 = x_1$, $b_1 = M$, and construct nested intervals via the bisection method: if the midpoint $c = \frac{a_k + b_k}{2}$ is still an upper bound, take $[a_{k+1}, b_{k+1}] = [a_k, c]$; otherwise, take $[c, b_k]$. The common point of the intervals is the limit of $\{x_n\}$. This demonstrates that the two are logically equivalent [3][5].

## 4.3 Independence of the Squeeze Theorem
Unlike the preceding criteria, we show that the validity of the Squeeze Theorem **does not depend on the completeness of real numbers**. Its proof requires only the $\varepsilon$-$\delta$ definition of limits and the transitivity of the order relation on real numbers: given $g(x) \le f(x) \le h(x)$ with $g(x) \to A$ and $h(x) \to A$, for any $\varepsilon > 0$, there exists $\delta > 0$ such that when $0 < |x - x_0| < \delta$, both $|g(x) - A| < \varepsilon$ and $|h(x) - A| < \varepsilon$ hold; hence $A - \varepsilon < g(x) \le f(x) \le h(x) < A + \varepsilon$, i.e., $|f(x) - A| < \varepsilon$. The entire proof involves no completeness arguments such as the supremum principle, nested intervals, or Cauchy sequences. This means that even in an ordered field lacking completeness, the Squeeze Theorem remains valid.

## 4.4 The Proposed Logical Hierarchy
The logical relationships among the four criteria, as established in the proposed framework, are summarized in Figure 1 and the following hierarchical structure:

- **Foundation layer**: The Squeeze Theorem—depends only on the $\varepsilon$-$\delta$ definition and order relations; independent of completeness.
- **Completeness layer**: The Cauchy Convergence Criterion, the Monotone Convergence Criterion, and the Nested Interval Theorem—equivalent within the framework of real number completeness.
- **Derivation chain**: Cauchy Criterion $\to$ (adding monotonicity) $\to$ Monotone Convergence Criterion $\leftrightarrow$ Nested Interval Theorem.
- **Bridge layer**: Heine's Limit Principle—connects function limits and sequence limits; its proof depends on the Cauchy Criterion.

A key finding of this framework is that **the Cauchy Convergence Criterion is the logical hub of limit existence determination**. The Squeeze Theorem is the most frequently used but has the shallowest theoretical depth; the Monotone Convergence Criterion and the Nested Interval Theorem carry comparable logical weight; Heine's Principle, as a bridge connecting discrete and continuous domains, plays a pivotal role in the overall framework.

![Figure 1: The logical hierarchy of the four classical determination criteria.](figures/fig1_logical_hierarchy.png)

# 5. Condition Weakening and Failure Boundaries of Determination Criteria
The preceding chapters discussed the positive applications and logical connections of each criterion. In this chapter, we turn to the negative side: we identify where the determination capability fails when the prerequisite conditions of each criterion are weakened or unsatisfied. Concrete counterexamples are constructed for each criterion to delineate their "critical condition" boundaries.

## 5.1 Decomposition of Conditions and Counterexamples for the Monotone Convergence Criterion
The Monotone Convergence Criterion simultaneously depends on monotonicity and boundedness; neither condition alone suffices.

**(1) Bounded but not monotone**: $f(x) = \sin\frac{1}{x}$ as $x \to 0$. Here $|f(x)| \le 1$ satisfies boundedness, but the function oscillates infinitely between $-1$ and $1$ in any punctured neighborhood of $0$ and is not monotone. Taking $x_n^{(1)} = \frac{1}{2n\pi}$ and $x_n^{(2)} = \frac{1}{2n\pi + \pi/2}$, Heine's Principle shows that the limit does not exist.

**(2) Monotone but unbounded**: $f(x) = \ln x$ as $x \to +\infty$ is monotone increasing, but for any $M > 0$, taking $x = e^{M+1}$ gives $\ln x > M$, so it is unbounded above, and the limit is $+\infty$.

**(3) Direction mismatch**: A monotone increasing function naturally has a lower bound; it requires an upper bound. A monotone decreasing function naturally has an upper bound; it requires a lower bound. When the direction is mismatched, the criterion cannot be applied, as shown in (2).

In summary, the "critical failure mode" of the Monotone Convergence Criterion is: failure of either monotonicity or boundedness renders the criterion inapplicable.

## 5.2 Failure of the Cauchy Condition and Divergence Determination
The if-and-only-if nature of the Cauchy Convergence Criterion means that if a function does not satisfy the Cauchy condition, the limit necessarily does not exist. This provides a determination path for "proving divergence" that is independent of the limit value.

Consider $f(x) = \sin\frac{1}{x}$ as $x \to 0$. Take $\varepsilon_0 = 1$. For any $\delta > 0$, choose sufficiently large $n$ such that $x_1 = \frac{1}{2n\pi + \pi/2}$ and $x_2 = \frac{1}{2n\pi - \pi/2}$ both lie in $\mathring{U}(0, \delta)$. Then $|f(x_1) - f(x_2)| = 2 \ge \varepsilon_0$, and the Cauchy condition is directly negated. Compared with Heine's Principle, the Cauchy test requires only finding one pair of points sufficiently far apart, making it procedurally more direct.

## 5.3 Comprehensive Analysis of Critical Conditions for Each Criterion
Based on the counterexamples above, the following table summarizes the critical condition boundaries for the four criteria.

**Table 1. Critical conditions and failure boundaries of the four criteria.**

| Criterion | Prerequisite Conditions | Critical Failure Mode | Typical Counterexample |
|---|---|---|---|
| Squeeze Theorem | $g(x) \le f(x) \le h(x)$ with $g, h$ having same limit | Different limits of $g, h$ lead to a gray zone where no conclusion can be drawn | $g \to 0, h \to 1$, $f$ can oscillate arbitrarily in $[0,1]$ |
| Monotone Convergence | Monotone + bounded (direction matched) | Loss of monotonicity → oscillation; loss of boundedness → divergence to infinity | $\sin(1/x)$; $\ln x$ |
| Cauchy Convergence | Function values approach each other | Unresolvable oscillation within any neighborhood | $\sin(1/x)$; $(-1)^{\lfloor 1/x \rfloor}$ |
| Heine's Principle | All sequences yield consistent limits | Existence of two sequences giving different limits | $x_n^{(1)} = 1/(2n\pi)$, $x_n^{(2)} = 1/(2n\pi+\pi/2)$ |

It should be noted that when the upper and lower bounding functions have inconsistent limits, the Squeeze Theorem does not conclude that "the limit does not exist"—rather, it **simply yields no conclusion**—the function may still have a limit (if $f(x)$ happens to converge to some value within the squeezing interval) or may not, requiring further determination by other criteria.

From the perspective of critical conditions, the four criteria can be ranked by "failure detection capability": the Cauchy criterion requires the weakest failure condition (only one pair of deviating points); Heine's Principle follows (requiring construction of complete sequences); the failure condition of the Monotone Convergence Criterion is the most obvious (failure of either monotonicity or boundedness); and the "failure" of the Squeeze Theorem consists of the criterion's inability to produce a conclusion, requiring other methods.

# 6. Extended Determination Methods
The classical criteria may prove insufficient in specific scenarios. We propose four extended methods that serve as effective complements.

## 6.1 Generalization of Stolz's Theorem to Function Limits
We generalize the Stolz theorem to function limits, handling non-differentiable fractions that L'Hôpital's rule cannot address. Stolz's theorem is typically regarded as the sequence-level analogue of L'Hôpital's rule [12][13]; recently, further extensions based on Z-transforms have also been proposed [17]. For a continuous variable $x \to \infty$, consider a fraction $\frac{f(x)}{g(x)}$ where $g(x)$ is strictly monotone increasing to $+\infty$. If there exists a fixed step size $\Delta x > 0$ such that the limit of the difference ratio exists:

$$
\displaystyle \lim_{x \to \infty} \frac{f(x + \Delta x) - f(x)}{g(x + \Delta x) - g(x)} = L,
$$

then the original limit $\displaystyle \lim_{x \to \infty} \frac{f(x)}{g(x)} = L$. When $f(x)$ or $g(x)$ contains non-differentiable points such as integer parts, this method bypasses the differentiability requirement by using "differences" instead of "differentials."

## 6.2 Deepening and Limitations of L'Hôpital's Rule
We analyze the deeper logical structure of L'Hôpital's rule and its limitations. L'Hôpital's rule is a common tool for handling $\frac{0}{0}$ and $\frac{\infty}{\infty}$ indeterminate forms [1][2]; a systematic analysis of its application mechanism has been given in [14]. Its application requires checking three prerequisites: the indeterminate form is established, the numerator and denominator are differentiable on a punctured neighborhood and the derivative of the denominator is non-zero, and the limit of the ratio of derivatives exists (or is $\infty$). The last condition is critical—L'Hôpital's rule provides a **sufficient but not necessary** condition for limit existence.

A typical failure scenario is oscillation of the derivative ratio: for $\displaystyle \lim_{x \to \infty} \frac{x + \sin x}{x}$, applying L'Hôpital's rule yields $\displaystyle \lim_{x \to \infty} (1 + \cos x)$, which does not exist due to the periodic oscillation of $\cos x$; however, the original limit can be evaluated as $1$ through algebraic manipulation.

## 6.3 Rigorous Determination for Equivalent Infinitesimal Substitution
We establish rigorous determination conditions for equivalent infinitesimal substitution. Equivalent infinitesimal substitution is essentially a first-order truncation of Taylor expansion [11][15], convenient in multiplication and division but prone to errors in addition and subtraction due to insufficient precision. It should be noted that erroneous applications of substitution in addition-subtraction situations have been pointed out and corrected in the literature [11], which further motivates the rigorous determination conditions given below.

In $\displaystyle \lim_{x \to 0} \frac{\tan x - \sin x}{x^3}$, blindly substituting $x$ for both $\tan x$ and $\sin x$ makes the numerator $0$, yielding an incorrect result. The safe approach is to expand to the lowest non-vanishing order using Peano remainder:

$$
\tan x = x + \frac{1}{3}x^3 + o(x^3), \quad \sin x = x - \frac{1}{6}x^3 + o(x^3).
$$

Substituting, the numerator becomes $\frac{1}{2}x^3 + o(x^3)$, and the limit is correctly found to be $\frac{1}{2}$.

## 6.4 Reverse Application of Heine's Principle
When a sequence limit has an explicit analytic structure ($a_n = f(n)$), a continuous-variable function $f(x)$ can be constructed, and the sequence limit can be obtained indirectly by evaluating $\lim_{x \to \infty} f(x)$ [5]. This "continuization → limit calculation → return to discrete" reverse thinking allows continuous-function tools such as L'Hôpital's rule and Taylor expansion to be applied to discrete problems, significantly simplifying traditional bounding calculations.

# 7. Framework Validation and Efficiency Comparison
## 7.1 Construction and Validation of the Decision Strategy Tree
Based on the logical hierarchy established in Chapter 4 and the failure boundaries identified in Chapter 5, we construct the following hierarchical decision strategy tree (Figure 2) to guide method selection. When facing a limit problem, the following hierarchical judgment can be applied:

**Level 1: Direct substitution** — If a definite value is obtained, the limit is found directly; otherwise, proceed to the next step.
**Level 2: Algebraic simplification** — Factorization, rationalization, extraction of common factors to obtain a determinate form; otherwise, proceed to criterion matching.
**Level 3: Criterion matching**, selected according to structural characteristics:
- Natural inequality chains exist (trigonometric functions, integer parts, integral estimates) → Squeeze Theorem
- Recursive definition, variable-limit integrals, need to prove existence before finding value → Monotone Convergence Criterion
- Only need to prove existence without finding the specific value → Cauchy Convergence Criterion
- Need to disprove limit existence → Heine's Principle or Cauchy Criterion
**Level 4: Extended methods** — $\frac{0}{0}$ or $\frac{\infty}{\infty}$ form with differentiability → L'Hôpital's rule; substitution possible in multiplication/division → equivalent infinitesimal; non-differentiable points present → Stolz's theorem; sequence limit with continuous prototype → reverse application of Heine's Principle.

![Figure 2: The four-level decision strategy tree for limit determination.](figures/fig2_decision_tree.png)

The proposed strategy is consistent with recent findings that students benefit from structured, representation-rich approaches to learning limits [9][10].

## 7.2 Collaborative Multi-Criteria Solution of Typical Limit Problems

**Example 1**: $\displaystyle \lim_{x \to 0} \frac{\tan x - \sin x}{x^3}$.

*L'Hôpital's rule*: Three successive differentiations are required to obtain $\frac{1}{2}$, which is computationally intensive.
*Equivalent infinitesimal (Peano remainder method)*: Expand as in Section 6.3, obtaining $\frac{1}{2}$ in one step, with markedly better efficiency.

**Example 2**: $\displaystyle \lim_{n \to \infty} \frac{1^k + 2^k + \cdots + n^k}{n^{k+1}}$ ($k > 0$). This is a sequence limit. By the reverse application of Heine's Principle, it can be treated as a function limit problem, illustrating the bidirectional transformation between discrete and continuous domains.

*Squeeze Theorem*: Using $\int_0^n x^k\,dx \le \sum_{i=1}^n i^k \le \int_1^{n+1} x^k\,dx$, the limits on both sides equal $\frac{1}{k+1}$.
*Stolz's theorem*: Setting $a_n = \sum_{i=1}^n i^k$, $b_n = n^{k+1}$ and applying Stolz's theorem yields $\lim \frac{n^k}{n^{k+1} - (n-1)^{k+1}} = \frac{1}{k+1}$, transforming the summation limit into a single-term difference [12][13].

**Example 3**: Prove $\displaystyle \lim_{x \to 0} x\sin\frac{1}{x} = 0$.

*Squeeze Theorem*: $-|x| \le x\sin\frac{1}{x} \le |x|$, both sides tend to $0$, proved in one line.
*Cauchy Criterion*: Taking $\delta = \varepsilon/2$, from $|x_1\sin\frac{1}{x_1} - x_2\sin\frac{1}{x_2}| \le |x_1| + |x_2| < 2\delta = \varepsilon$, the existence of the limit is established. Although it does not directly yield the specific value $0$, it demonstrates the theoretical value of determining convergence without relying on boundedness-based bounding. The contrast between the oscillatory failure of $\sin(1/x)$ and the squeezing of $x\sin(1/x)$ is illustrated in Figure 3.

![Figure 3: Oscillatory failure of $\sin(1/x)$ (left) versus squeezing of $x\sin(1/x)$ between $\pm|x|$ (right).](figures/fig3_oscillation_squeeze.png)

## 7.3 Experimental Validation: Multi-Method Efficiency Comparison
To validate the effectiveness of the proposed strategy framework, we compare the performance of each method on three representative problem classes. The results are summarized in Table 2 and visualized in Figure 4.

**Table 2. Efficiency comparison of determination methods on three representative problems.**

| Method | $\frac{\tan x - \sin x}{x^3}$ | Summation $\sum i^k / n^{k+1}$ | $x\sin(1/x)$ | Applicable Scope |
|---|---|---|---|---|
| Squeeze Theorem | — | 4 steps (integral bounds + squeeze) | 1 step (inequality + squeeze) | Highly efficient when natural inequality chains exist |
| Monotone Convergence | — | — | — | Recursive type, need existence proof before evaluation |
| Cauchy Criterion | — | — | 3 steps ($\delta$ selection + triangle inequality) | Only need to prove existence, not specific value |
| L'Hôpital's rule | 3 derivatives, ~8 steps | — | — | Differentiable $\frac{0}{0}$ or $\frac{\infty}{\infty}$ forms |
| Equivalent infinitesimal | 1 expansion, ~3 steps | — | — | Multiplication/division and expandable addition/subtraction |
| Stolz's theorem | — | 3 steps (difference + expansion) | — | Discrete sums and non-differentiable fractions |

![Figure 4: Number of steps required by each method on the three representative problems (lower is better).](figures/fig4_efficiency.png)

The comparison shows that no single method is optimal for all problems. The Squeeze Theorem and Cauchy Criterion have the broadest applicability but may not be the most efficient in the evaluation phase; L'Hôpital's rule and equivalent infinitesimal substitution are extremely efficient when conditions are satisfied but have strict prerequisites; Stolz's theorem and the reverse application of Heine's Principle are irreplaceable within their respective domains of expertise.

# 8. Conclusion

This paper has reviewed four classical criteria for determining function limit existence, analyzed their logical interconnections and failure boundaries under weakened conditions, discussed extended methods, and presented a comprehensive application strategy. The main conclusions are as follows.

**First, the logical hierarchy of classical criteria.** The Squeeze Theorem depends only on the $\varepsilon$-$\delta$ definition and the order relation of real numbers, not on the completeness of real numbers, making it the most logically fundamental among the four criteria. The Cauchy Convergence Criterion serves as the logical hub of the remaining criteria: the Monotone Convergence Criterion can be derived from the Cauchy Criterion under the condition of monotonicity and is equivalent to the Nested Interval Theorem; the proof of Heine's Principle is also built upon the Cauchy Criterion.

**Second, the failure boundaries of the criteria.** Each criterion has clearly defined applicability prerequisites; once these conditions are weakened, the criterion may fail. This paper has constructed failure counterexamples for each criterion and provided criteria for transitioning from "applicable" to "failed" through a critical condition analysis table. A precise understanding of these failure modes helps in quickly eliminating inapplicable criteria and selecting the correct method during problem-solving.

**Third, the complementary relationship between extended methods and classical criteria.** Stolz's theorem handles non-differentiable fractions that L'Hôpital's rule cannot address; the Peano remainder method for equivalent infinitesimal substitution remedies the precision deficiency of substitution in addition and subtraction; the reverse application of Heine's Principle transforms discrete problems into continuous ones, broadening the range of available methods. These methods do not replace the classical criteria but serve as effective supplements when the classical criteria prove insufficient.

**Fourth, systematization of determination strategies.** The four-level decision tree and efficiency comparison table presented in this paper provide learners with an operational strategic framework. The fundamental principle is: first examine the structural characteristics of the problem, then match the most appropriate method, avoiding the mechanical application of fixed routines.

**Fifth, algorithmic implementability.** The proposed framework—including the logical hierarchy (Chapter 4), the failure condition criteria (Chapter 5), and the decision strategy tree (Chapter 7)—is structured with algorithmic implementability in mind. Each component can be directly encoded as program logic: the logical hierarchy provides the rule base, the failure conditions define early-exit branches, and the strategy tree supplies the main decision flow. This structure lays the groundwork for embedding automated limit existence verification into computer algebra systems such as Mathematica and SymPy.

The discussion in this paper is confined to the framework of limits of single-variable functions. In the multivariate setting, the forms of generalization and failure modes of the above criteria may differ—for instance, the Squeeze Theorem is more sensitive to the shape of the neighborhood, the if-and-only-if nature of the Cauchy criterion needs to be reconsidered in normed spaces, and Heine's Principle requires verification that "all paths tend to the same value." These directions may serve as topics for future research.

# References

[1] East China Normal University, School of Mathematical Sciences. *Mathematical Analysis* (5th ed.) [M]. Beijing: Higher Education Press, 2019. (in Chinese)

[2] Chen Jixiu, Yu Chonghua, Jin Lu. *Mathematical Analysis* (2nd ed.) [M]. Beijing: Higher Education Press, 2004. (in Chinese)

[3] Rudin W. *Principles of Mathematical Analysis* (3rd ed.)[M]. New York: McGraw-Hill, 1976.

[4] Zorich V A. *Mathematical Analysis* (Vol. I & Vol. II)[M]. Berlin: Springer, 2004.

[5] Pei Liwen. *Typical Problems and Methods in Mathematical Analysis* (2nd ed.)[M]. Beijing: Higher Education Press, 2006. (in Chinese)

[6] Zhang Zhusheng. *New Lectures on Mathematical Analysis* (Books 1-3)[M]. Beijing: Peking University Press, 1990-1991. (in Chinese)

[7] Krantz S G. *Real Analysis and Foundations* (4th ed.)[M]. Boca Raton: CRC Press, 2014.

[8] Abbott S. *Understanding Analysis* (2nd ed.)[M]. New York: Springer, 2015.

[9] Viirman O, Vivier L, Monaghan J. The limit notion at three educational levels in three countries[J]. International Journal of Research in Undergraduate Mathematics Education, 2022, 8(2): 222-244.

[10] Wakhata R, Balimuttajjo S, Mutarutinya V. Enhancing the learning of limits of functions using multiple representations[J]. Mathematics Teaching Research Journal, 2023, 15(2): 182-202.

[11] Qiu Q, Chen X. An equivalent infinitesimal substitution problem of indeterminate limit from a literature and its correction[J]. Region - Educational Research and Reviews, 2024, 6(3). DOI: 10.32629/rerr.v6i3.1829.

[12] Sharma E, Sharma T P. Research paper article on the application of Stolz–Cesàro theorem in alternative proof and problem solving[J]. International Journal of Scientific Research in Mathematical and Statistical Sciences, 2023, 10(6): 18-25.

[13] Wang Jie. Application of the Stolz formula in the limit of sequences[J]. Pure Mathematics, 2022, 12(1). DOI: 10.12677/pm.2022.121003. (in Chinese)

[14] Li Yamin, Cui Guozhong. Analysis of the application mechanism of L'Hôpital's rule based on structural analysis[J]. Pure Mathematics, 2024, 14(12): 120-127. DOI: 10.12677/pm.2024.1412413. (in Chinese)

[15] Zhang L. Application of equivalent infinitesimal in the limit of power functions with indeterminate forms[J]. Research in Higher Mathematics, 2022, 25(5): 57-58. (in Chinese)

[16] Cantuba R R. Five circles: Real analysis theorems equivalent to completeness[EB/OL]. arXiv:2601.11681, 2026. DOI: 10.48550/arXiv.2601.11681.

[17] Chtatbi A. The Ali-Cesaro Stolz theorem: Extending classical limit analysis with Z-transforms[EB/OL]. Preprints.org, 2024. DOI: 10.20944/preprints202408.0934.v1.
