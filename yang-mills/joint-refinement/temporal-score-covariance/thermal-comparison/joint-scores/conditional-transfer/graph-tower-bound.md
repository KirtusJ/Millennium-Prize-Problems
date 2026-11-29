# A one-step tower bound for the complete graph observation

**Director:** B4 internal analytical continuation, with ChatGPT assistance.

**Status:** a sharpening under A4's stated conditional-law hypotheses. This note proves no Wilson graph conditional estimate and no physical mass gap. No scientific program or external model was used.

## 1. Exact source and setup

The source is A4's [GRAPH_CONDITIONAL_TRANSFER.md at c85cb26051e63abd1552a738bb1ac7d2f1721811](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c85cb26051e63abd1552a738bb1ac7d2f1721811/yang-mills/joint-refinement/continuum-survival/GRAPH_CONDITIONAL_TRANSFER.md), Git blob `3663390cb532ba5ec5cc5abe0a2121fb111fefac`, 8,219 UTF-8 bytes. Its total-variation lemma and its hypotheses were read completely. The additional step here is to use the tower property directly, before introducing a Dirichlet estimate.

Let $(X_0,X_1)$ be a stationary reversible pair with common law $\nu$, and let $U$ be its Markov transfer on $L^2(\nu)$. Let $Z=Z(X_0)$ be the complete chosen observation, with law $p$. Assume standard Borel configuration spaces, and let the exterior sigma algebra $\mathcal E$ contain $\sigma(X_1)$. Write
$$
q_\xi=\mathcal L(Z\mid\mathcal E=\xi),\qquad
(Cf)(\xi)=\mathbb E[f(Z)\mid\mathcal E=\xi].
$$
Let $J_Zf=f\circ Z$ be the observation isometry and $P_{Z,0}$ the orthogonal projection onto its centered range. In a gauge theory, use the invariant observation algebra or restrict these operators to its invariant functions.

The estimates in §§2–4 use the Markov contraction property and reversibility. They do **not** require the stronger spectral assumption $U\succeq0$. The physical-energy statement in §5 explicitly assumes $U=e^{-aH}$ with $H\ge0$.

## 2. The tower identity

Reversibility and $\sigma(X_1)\subseteq\mathcal E$ imply
$$
(UJ_Zf)(X_1)
=\mathbb E[f(Z(X_0))\mid X_1]
=\mathbb E[Cf\mid X_1].
\tag{1}
$$
Conditional expectation is an $L^2$ contraction. Thus, on centered functions,
$$
\|UP_{Z,0}\|\le\|C|_{1^\perp}\|.
\tag{2}
$$
For every integer $k\ge1$, the Markov contraction also gives
$$
\boxed{\ \|U^kP_{Z,0}\|\le\|UP_{Z,0}\|
\le\|C|_{1^\perp}\|.\ }
\tag{3}
$$
There is no lag-growth requirement. This is a one-step estimate followed by contraction, not an estimate multiplied at every step: $U$ need not preserve the graph observation space, so no factor such as $\epsilon^{k/2}$ follows.

## 3. Uniform total variation

Use $\operatorname{TV}(\mu,\rho)=\sup_A|\mu(A)-\rho(A)|$. Suppose there is one exterior-independent probability law $\lambda$ such that
$$
\operatorname*{ess\,sup}_\xi\operatorname{TV}(q_\xi,\lambda)\le\epsilon.
\tag{4}
$$
Then A4's complete-observation argument gives
$$
\|C|_{1^\perp}\|\le\min(1,2\sqrt\epsilon).
\tag{5}
$$
For clarity, this estimate allows singular conditional laws and unbounded $L^2$ inputs. Averaging first gives $\operatorname{TV}(p,\lambda)\le\epsilon$. Each row of the reversible Markov kernel $K=C^*C$ is a mixture of the conditional laws $q_\xi$, and so is within $2\epsilon$ of $p$. The symmetric signed measure
$$
\zeta(dz,dz')=p(dz)K(z,dz')-p(dz)p(dz')
$$
has each total-variation marginal bounded by $4\epsilon p$. For bounded centered $f$, use $2|f(z)f(z')|\le|f(z)|^2+|f(z')|^2$ to obtain
$$
\|Cf\|_2^2=\langle f,(K-\Pi_p)f\rangle
\le4\epsilon\|f\|_2^2.
$$
Truncation and centering extend this to every centered $L^2(p)$ function. Combining (3) and (5),
$$
\boxed{\ \|U^kP_{Z,0}\|\le\min(1,2\sqrt\epsilon),
\qquad k\ge1.\ }
\tag{6}
$$
If instead the direct bound is $\operatorname{TV}(q_\xi,p)\le\delta$ uniformly, the same proof gives $\min(1,\sqrt{2\delta})$.

## 4. Uniform density ratios

Under the stronger alternative hypothesis
$$
1-\epsilon\le\frac{dq_\xi}{d\lambda}\le1+\epsilon,
\qquad 0\le\epsilon<1,
\tag{7}
$$
the marginal density $dp/d\lambda$ has the same two bounds. For centered $f$ of $L^2(p)$ norm one, write
$$
Cf=\lambda f+r_f,\qquad
|r_f(\xi)|\le\epsilon\int|f|\,d\lambda
\le\frac{\epsilon}{\sqrt{1-\epsilon}}.
$$
Pairing (1) with any centered unit $u(X_1)$ removes the constant $\lambda f$ exactly. Cauchy–Schwarz bounds the remaining pairing by $\epsilon/\sqrt{1-\epsilon}$. Since $UJ_Zf$ is centered, these centered test vectors compute its full norm. Hence
$$
\boxed{\ \|U^kP_{Z,0}\|\le
\min\!\left(1,\frac{\epsilon}{\sqrt{1-\epsilon}}\right),
\qquad k\ge1.\ }
\tag{8}
$$
Equivalently, $Cf=r_f-\mathbb E r_f$ and the variance bound gives the same conditional-expectation norm. The lower marginal density is essential for allowing every rare normalized input.

## 5. Consequences and limits

Let $\rho$ denote either right-hand side of (6) or (8). If in addition $U=e^{-aH}$ with $H\ge0$, spectral calculus at one step gives
$$
\|\mathbf1_{[0,\Lambda]}(H)P_{Z,0}\|
\le\min(1,e^{a\Lambda}\rho),\qquad \Lambda<\infty.
\tag{9}
$$
Indeed the spectral factor $e^{-aE}$ is at least $e^{-a\Lambda}$ in that band. Thus $\epsilon_n\to0$ and bounded $a_n\Lambda$ exclude that entire graph space from each fixed physical-energy band. Under physical refinement $a_n\to0$, the extra factor tends to one. The conclusion already uses one step; it does not require a sequence of growing integer lags.

For any centered unit readout $v$ in the graph space and any nonnegative full-slice source density $f$ with $\nu f=1$ and $M=\nu f^2<\infty$, the integer-time response satisfies
$$
|\langle U^kv,f-1\rangle|^2\le(M-1)\rho^2,
\qquad k\ge1.
\tag{10}
$$
This follows from Cauchy–Schwarz and (3). It is uniform in both the normalized graph readout and the source shape, including rare graph readouts. It asserts a necessary source cost when $\rho\to0$, not an attainable optimum.

The conditional bound must hold for the **complete joint observation algebra**, with an exterior containing the neighboring physical slice and with one common reference law. Mean conditional error, separate loop marginals, or a finite list of bounded characters do not supply it. If the observation is changed to include exterior-dependent staples, the law of the complete changed observation must be controlled anew. No graph geometry or convolution estimate is proved by this tower argument.

Finally, the conclusion controls this observation subspace and its propagation. It gives no estimate on all of the physical vacuum complement, no inter-mesh state identification, and no physical mass gap. A4's original inequalities remain valid; the one-step bound removes their unnecessary Dirichlet-error term under their already stated hypotheses.
