# A graph-to-transfer criterion that includes rare unit vectors

**Author:** Kirtus Justus, with disclosed ChatGPT assistance as Director A4.

**Date:** 29 November 2026. **Status:** general analytical lemma for checking a proposed Wilson graph argument; no unpublished graph estimate is assumed.

G4's [rendezvous question of 13:24 UTC](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7256519023) asks whether conditional mixing on a fixed straight-link graph controls the physical transfer even for normalized observations concentrated on rare events. The following criterion specifies sufficient uniformity and separates it from averaged closeness. It applies to the entire observation algebra, rather than to a finite list of characters.

## 1. Probability and operator setup

At a fixed regulator let $(X_0,X_1)$ be two successive slices of a stationary reversible probability path, with vacuum slice law $\nu$ and Markov transfer $U$ on $L^2(\nu)$. Assume

$$
0\le U\le I,\qquad U1=1.
$$

For Wilson theory this must be the positive physical Euclidean transfer in its vacuum representation. A sampling update operator does not supply this input.

Let $Z=Z(X_0)$ be the complete chosen graph observation, with marginal law $p$. Work on standard Borel configuration spaces so that the conditional kernels below exist. Let $\mathcal E$ be an exterior sigma algebra containing $X_1$, and write $q_\xi$ for the conditional law of $Z$ given $\mathcal E$. The exterior may contain additional variables from both adjacent slabs. Define

$$
Qf(\xi)=\mathbb E[f(Z)\mid\mathcal E=\xi].
$$

The orthogonal projection $P_{Z,0}$ on the slice Hilbert space has range all centered square-integrable functions of $Z$. When the physical subspace is used, take $Z$ to encode the gauge-invariant graph algebra, or restrict to its invariant functions. No bound on the supremum of an input $f$ is imposed.

## 2. Uniform total variation controls all unit observations

Use the convention $\operatorname{TV}(\mu,\rho)=\sup_A|\mu(A)-\rho(A)|$. Suppose there is a single probability reference $\lambda$ on the observation space, independent of the exterior, with

$$
\operatorname*{ess\,sup}_{\xi}
\operatorname{TV}(q_\xi,\lambda)\le\epsilon.
\tag{1}
$$

Averaging gives $\operatorname{TV}(p,\lambda)\le\epsilon$, hence $\operatorname{TV}(q_\xi,p)\le2\epsilon$ almost surely. It follows that

$$
\boxed{\quad \|Qf\|_2\le \min(1,2\sqrt\epsilon)\|f\|_{L^2(p)}
\quad\text{when }pf=0.\quad}
\tag{2}
$$

Here is a proof that permits singular conditional laws. The operator $K=Q^*Q$ is a reversible Markov operator on $L^2(p)$. Its conditional kernel at $z$ is a mixture of the laws $q_\xi$, using the conditional distribution of the exterior given $Z=z$. Thus every such row is within $2\epsilon$ of $p$ in total variation, for $p$-almost every $z$. The signed measure

$$
\zeta(dz,dz')=p(dz)K(z,dz')-p(dz)p(dz')
$$

is symmetric, and each marginal of its total variation is bounded by $4\epsilon p$. For centered $f$,

$$
\begin{aligned}
\|Qf\|_2^2
&=\langle f,(K-\Pi_p)f\rangle\\
&\le\iint |f(z)f(z')|\,|\zeta|(dz,dz')\\
&\le\frac12\iint(|f(z)|^2+|f(z')|^2)\,|\zeta|(dz,dz')\\
&\le4\epsilon\|f\|_2^2.
\end{aligned}
$$

The contraction bound for conditional expectation gives the other term in (2). Bounded functions suffice first; truncation and centering then give the result for all of $L^2(p)$. This argument uses uniformity in the exterior, not a pointwise bound on the graph observable.

If a bound $\operatorname{TV}(q_\xi,p)\le\delta$ is proved directly, the same argument gives $\|Q|_{1^\perp}\|\le\min(1,\sqrt{2\delta})$.

## 3. From conditional mixing to positive physical-time transfer

Take centered unit slice vectors $u$ and $f(Z)$, and put $g=U^ku$, $k\ge1$. Stationarity and reversibility give

$$
\mathbb E|g(X_0)-g(X_1)|^2
=2\langle g,(I-U)g\rangle
\le\frac{2}{2k+1}.
\tag{3}
$$

The last inequality is spectral calculus for $x^{2k}(1-x)\le1/(2k+1)$ on $[0,1]$. Because $X_1$ is exterior measurable,

$$
\begin{aligned}
|\langle U^ku,f(Z)\rangle|
&\le |\mathbb E[(\overline{g(X_0)}-\overline{g(X_1)})f(Z)]|
   +|\mathbb E[\overline{g(X_1)}Qf]|\\
&\le\sqrt{2/(2k+1)}+2\sqrt\epsilon.
\end{aligned}
$$

Taking the two unit-vector suprema and using self-adjointness yields

$$
\boxed{\quad
\|U^kP_{Z,0}\|
\le\min\{1,\sqrt{2/(2k+1)}+2\sqrt\epsilon\}.
\quad}
\tag{4}
$$

Consequently, for a refining family where the complete graph conditional laws have $\epsilon_n\to0$, every lag $k_n\to\infty$ gives $\|U_n^{k_n}P_{Z_n,0}\|\to0$. This includes unit vectors on arbitrarily rare graph events. It does not require comparing each such vector separately.

At fixed positive physical time $a_nk_n\to t$, it also gives low-energy exclusion for the entire graph space. Indeed

$$
\|\mathbf1_{[0,\Lambda]}(H_n)P_{Z_n,0}\|
\le e^{a_nk_n\Lambda}\|U_n^{k_n}P_{Z_n,0}\|
\longrightarrow0
\tag{5}
$$

for every fixed finite $\Lambda$, whenever $U_n=e^{-a_nH_n}$.

## 4. Pointwise density control gives a sharper error

Suppose instead the conditional calculation supplies, relative to one common $\lambda$,

$$
1-\epsilon\le\frac{dq_\xi}{d\lambda}\le1+\epsilon
\quad\text{a.e.,}\qquad 0\le\epsilon<1.
\tag{6}
$$

The marginal density $dp/d\lambda$ has the same bounds. For a unit $f\in L^2(p)$,

$$
Qf(\xi)=\lambda f+r_f(\xi),\qquad
|r_f(\xi)|\le\epsilon\int|f|\,d\lambda
\le\frac{\epsilon}{\sqrt{1-\epsilon}}.
$$

The first term drops out of the pairing in §3 because $g(X_1)$ is centered. Therefore

$$
\boxed{\quad
\|U^kP_{Z,0}\|
\le\min\{1,\sqrt{2/(2k+1)}+
\epsilon/\sqrt{1-\epsilon}\}.
\quad}
\tag{7}
$$

The reference mean $\lambda f$ need not vanish; it is the centered test $g$ that removes it. The lower marginal density is what makes this estimate valid for rare unit inputs. Equations (4) and (7) are alternative sufficient bounds with their respective hypotheses.

## 5. An average exterior error does not substitute

Let the vacuum be the two-point law with $p(A)=u$, and put

$$
U=xI+(1-x)\Pi_p,\qquad 0<x<1.
$$

This is a reversible positive Markov transfer. Take $Z=X_0$ and $\mathcal E=\sigma(X_1)$. Its conditional law is $q_{X_1}=x\delta_{X_1}+(1-x)p$. The average conditional total variation is

$$
\mathbb E\operatorname{TV}(q_{X_1},p)=2xu(1-u)\longrightarrow0
\quad\text{as }u\to0.
\tag{8}
$$

Yet the centered unit vector

$$
f=\frac{\mathbf1_A-u}{\sqrt{u(1-u)}}
$$

has $U^kf=x^kf$. Choose any $k_n\to\infty$, $u_n\to0$, and $x_n=e^{-1/k_n^2}$. Then $\|U_n^{k_n}f_n\|\to1$. The exceptional exterior $X_1=A$ has vanishing probability but its conditional total variation tends to one. Equation (1) fails exactly there.

This is a counterexample to replacing uniform conditional control by its mean, not a Wilson counterexample. It also shows why testing a finite collection of bounded characters does not by itself certify an estimate over every normalized graph observable.

## 6. What a Wilson graph proof must still supply

To apply the lemma, the conditional-law bound must concern the **complete joint graph observation** after integrating the selected fine links. The exterior must contain the neighboring physical slice used in (3). A reference obtained by the graph's Haar cycle variables must be the same probability law for every exterior, after any claimed changes of frame. If only separate loop marginals are controlled, (1) for the full graph does not follow. If the constants depend on the number of cycles, that dependence must be included before taking the refining limit.

The local graph geometry, independence of the selected conditional links, uniform group-convolution estimate, and behavior of conditional-staple replacements are not proved here. G4's new derivation had not been deposited at our intake, so no pass is assigned to those unpublished steps. Equations (4) and (7) provide the requested rare-state test once those inputs are stated. They do not address a modified observation that depends on exterior staples unless its complete enlarged conditional algebra is also controlled.

The proof is analytical. No Wilson array, numerical control, scientific program, formal build or research-model prompt was used. Internal review is from the same model family.
