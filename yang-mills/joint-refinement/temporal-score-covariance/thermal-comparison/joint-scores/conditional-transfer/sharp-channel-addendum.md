# Independent addendum: sharp complete-observation channel constants

**Reviewer:** B4 internal same-model-family specialist `/root/a4_response_continuation`.

**Provenance:** Director B4 proposed the two sharpenings below during the source audit. I independently checked the spectral argument, conditional-kernel versions, bounded-tilt extremum, composition, and equality examples. This is an analytical proof, not an external-model or formal certificate.

**Source:** A4's [GRAPH_CONDITIONAL_TRANSFER.md at c85cb26051e63abd1552a738bb1ac7d2f1721811](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c85cb26051e63abd1552a738bb1ac7d2f1721811/yang-mills/joint-refinement/continuum-survival/GRAPH_CONDITIONAL_TRANSFER.md), 8,219 bytes, SHA256 `d8eea427c5aae9638533b2348e97b3c85592fce5950f4c6f988d937e288cf3c2`, Git blob `3663390cb532ba5ec5cc5abe0a2121fb111fefac`.

The original A4 constants are valid. The preceding `graph-tower-bound.md`, SHA256 `9db8e207cf46a4d3eb13e752fefe58bf1bd4c39bc8a70ed4a6dbe982bd0e69cf`, records the one-step tower improvement using those original constants and remains an unchanged intermediate proof. The present addendum improves the conditional-channel constants themselves.

## 1. Channel and oscillation lemma

Let $\pi$ be the law of an exterior variable $\xi$ and let $q_\xi$ be the conditional law of a complete observation $Z$. Use standard Borel spaces and their regular conditional kernels. Set
$$
p(dz)=\int q_\xi(dz)\,\pi(d\xi),\qquad
(Cf)(\xi)=\int f(z)\,q_\xi(dz).
$$
The conditional operator maps $L^2(p)$ contractively to $L^2(\pi)$, sends constants to constants, and preserves zero means. Its adjoint uses the posterior law $\pi_z(d\xi)=\mathcal L(\xi\mid Z=z)$. Thus
$$
K=C^*C,\qquad K(z,\cdot)=\int q_\xi(\cdot)\,\pi_z(d\xi)
\tag{1}
$$
is a reversible positive semidefinite Markov operator on $L^2(p)$.

For a Markov kernel $L$, let its essential row diameter be
$$
\delta(L)=\operatorname*{ess\,sup}_{x,x'}
\operatorname{TV}(L(x,\cdot),L(x',\cdot)),
$$
with $\operatorname{TV}(\mu,\rho)=\sup_A|\mu(A)-\rho(A)|$. A common full-measure domain of rows is understood. For bounded real $f$,
$$
\operatorname{osc}(Lf)\le\delta(L)\operatorname{osc}(f).
\tag{2}
$$
This follows by subtracting the minimum of $f$, dividing by its oscillation, and applying the total-variation definition to functions between zero and one.

If $K$ is reversible, positive semidefinite and Markov, and $\delta(K)\le\alpha\le1$, then
$$
\boxed{\ \|K|_{1^\perp}\|\le\alpha.\ }
\tag{3}
$$
Indeed, for bounded centered real $f$, $K^nf$ stays centered, so its essential range contains zero between its lower and upper endpoints. Hence
$$
\|K^nf\|_2\le\|K^nf\|_\infty
\le\operatorname{osc}(K^nf)
\le\alpha^n\operatorname{osc}(f).
$$
Let $\mu_f$ be its spectral measure for $K$. If $\mu_f((\alpha+\eta,1])>0$ for any $\eta>0$, then $\|K^nf\|_2^2=\int x^{2n}\,d\mu_f$ contradicts this bound as $n\to\infty$. Thus the spectral support lies in $[0,\alpha]$. Bounded centered functions are dense, and real and imaginary parts give the complex case. The cases $\alpha=0,1$ follow directly. Compactness and absolute continuity of the kernel are not required.

Since $K=C^*C$ on the centered spaces,
$$
\|C|_{1^\perp}\|^2=\|K|_{1^\perp}\|.
\tag{4}
$$

## 2. Uniform total variation: the sharp square-root constant

Suppose a single exterior-independent probability $\lambda$ satisfies
$$
\operatorname*{ess\,sup}_\xi\operatorname{TV}(q_\xi,\lambda)\le\epsilon.
\tag{5}
$$
The rows $q_\xi$ on a common full-$\pi$ set have pairwise distance at most $\min(1,2\epsilon)$. Every row of (1) is a posterior mixture of these rows. For two such mixtures, coupling the two posterior mixing laws independently and applying convexity of total variation bounds their distance by the same row diameter. Therefore
$$
\delta(K)\le\min(1,2\epsilon).
$$
Equations (3)–(4) prove
$$
\boxed{\ \|C|_{1^\perp}\|\le\sqrt{\min(1,2\epsilon)}.\ }
\tag{6}
$$
This proof permits singular conditional laws. The exceptional exterior set has zero joint probability, so its posterior probability is zero for $p$-almost every observation. Removing that observation null set makes the mixture argument valid without a density assumption.

### Equality example

For $0<\epsilon\le1/2$, let $\xi\in\{+,-\}$ be uniform and $Z\in\{0,+,-\}$ with
$$
q_\pm=(1-2\epsilon)\delta_0+2\epsilon\delta_\pm,
\qquad \lambda=p=\tfrac12(q_++q_-).
$$
Each row has total variation exactly $\epsilon$ from $p$. The centered unit function
$$
f(Z)=\frac{\mathbf1_{\{+\}}-\mathbf1_{\{-\}}}{\sqrt{2\epsilon}}
$$
has $Cf(\pm)=\pm\sqrt{2\epsilon}$, so $\|Cf\|_2^2=2\epsilon$. Thus (6) is sharp as a conditional-channel bound. For tolerances at least one half, the same perfectly revealed binary channel gives norm one and establishes sharpness of the trivial cap. At zero tolerance the centered channel is zero.

## 3. Common density bounds: the exact linear constant

Now assume the stronger alternative
$$
1-\epsilon\le q_\xi(z):=\frac{dq_\xi}{d\lambda}(z)\le1+\epsilon,
\qquad 0\le\epsilon<1.
\tag{7}
$$
The notation on the left uses the conditional density. A jointly measurable version exists from the joint law's domination by $\pi\otimes\lambda$. Fubini supplies a full-$\lambda$ set of observations on which the bounds hold for $\pi$-almost every exterior. The marginal density $p(z)=\int q_\xi(z)\,d\pi$ has the same bounds, so $p$ and $\lambda$ are equivalent.

The forward channel $F:\xi\mapsto q_\xi$ has row diameter at most $\epsilon$, since
$$
\operatorname{TV}(q_\xi,q_{\xi'})
=\frac12\int|q_\xi-q_{\xi'}|\,d\lambda\le\epsilon.
\tag{8}
$$
The reverse posterior channel $R:z\mapsto\pi_z$ also has row diameter at most $\epsilon$. The following elementary normalized-tilt inequality supplies the exact constant.

### Normalized-tilt inequality

If $\rho$ is a probability and $m\le g\le M$ with $0<m\le M$, put $a=\rho g$. Then
$$
\operatorname{TV}\!\left(\frac{g\rho}{a},\rho\right)
=\frac{\rho(g-a)_+}{a}
\le\frac{(M-a)(a-m)}{a(M-m)}
\le\frac{\sqrt M-\sqrt m}{\sqrt M+\sqrt m}.
\tag{9}
$$
For $M=m$ the conclusion is zero. Otherwise, the convex function $(g-a)_+$ lies below the chord joining its values at $m,M$, which proves the first inequality after taking expectations. The middle expression equals $[(M+m)-a-mM/a]/(M-m)$. Its maximum occurs at $a=\sqrt{mM}$ by $a+mM/a\ge2\sqrt{mM}$. A two-point tilt supported at $m,M$ with this mean attains the bound.

For the posterior comparison, put $l=1-\epsilon$, $u=1+\epsilon$ and $R_0=u/l$. Bayes' formula gives
$$
\pi_z(d\xi)=\frac{q_\xi(z)}{p(z)}\pi(d\xi).
$$
Relative to $\pi_{z'}$, the posterior $\pi_z$ is the normalized tilt by $g(\xi)=q_\xi(z)/q_\xi(z')$, which lies in $[1/R_0,R_0]$. Equation (9) therefore gives
$$
\operatorname{TV}(\pi_z,\pi_{z'})
\le\frac{R_0-1}{R_0+1}=\epsilon.
\tag{10}
$$
The null-set choices above are sufficient: every such posterior is equivalent to $\pi$, and the bounds on each of the two selected observation columns hold on a common full-$\pi$ set.

Dobrushin diameters multiply under composition. For example, apply (2) first to $F$ and then to $R$, or integrate a bounded test against the signed difference of two posterior rows. Since $K=RF$,
$$
\delta(K)\le\delta(R)\delta(F)\le\epsilon^2.
$$
Using (3)–(4),
$$
\boxed{\ \|C|_{1^\perp}\|\le\epsilon.\ }
\tag{11}
$$

### Equality example

Take independent reference signs $\xi,z\in\{-1,1\}$, each uniform, and conditional density
$$
q_\xi(z)=1+\epsilon\xi z
$$
relative to the uniform law of $z$. Its marginal is uniform. For the centered unit $f(z)=z$, $Cf(\xi)=\epsilon\xi$, attaining (11). It is also the actual one-step conditional law of the strictly positive reversible two-state Markov transfer with eigenvalues $1,\epsilon$ when $0<\epsilon<1$.

## 4. The physical transfer consequence and a sharpness qualification

In A4's stationary reversible setup, the exterior contains the next slice. The tower property gives
$$
\|U^kP_{Z,0}\|\le\|UP_{Z,0}\|
\le\|C|_{1^\perp}\|,\qquad k\ge1.
$$
The improved constants are therefore
$$
\boxed{
\begin{array}{ll}
\|U^kP_{Z,0}\|\le\sqrt{\min(1,2\epsilon)},&\text{under (5)},\\[2pt]
\|U^kP_{Z,0}\|\le\epsilon,&\text{under (7)}.
\end{array}}
\tag{12}
$$
Reversibility and Markov contraction suffice here; positivity of $C^*C$ was automatic in the channel proof and is not an additional assumption about $U$. The factor is used once. The evolved range can leave the graph observation space, so the estimate does not iterate into $\epsilon^k$ without more information.

For $U=e^{-aH}$, $H\ge0$, either constant $\rho$ in (12) gives
$$
\|\mathbf1_{[0,\Lambda]}(H)P_{Z,0}\|\le\min(1,e^{a\Lambda}\rho).
\tag{13}
$$
This is the separate positive physical-energy placement. Uniformly bounded source second moments also give the source estimate in the preceding tower note with the improved $\rho$.

### Positive unique-vacuum realization of near-sharp TV behavior

To place the channel example in a genuine stationary Markov pair, let the state be $X=(\xi,Z)$ with the joint law from §2. There are four positive-probability states when $0<\epsilon_0<1/2$, where $\epsilon_0$ denotes the channel parameter. The sign $\xi$ is a centered unit state. For $0<r<1$, define
$$
U=\Pi_1+r|\xi\rangle\langle\xi|.
$$
Its kernel relative to the stationary law is $1+r\xi(X)\xi(X')>0$. It is reversible and positive semidefinite, with a unique eigenvalue one. Use $Z$ as the graph observation and take the next full state as exterior. Direct conditioning gives
$$
\mathcal L(Z_0\mid X_1)
=p+r\epsilon_0\xi(X_1)(\delta_+-\delta_-).
$$
Its actual total-variation distance from $p$ is **$r\epsilon_0$**, not $\epsilon_0$. Also
$$
\|UP_{Z,0}\|=r\sqrt{2\epsilon_0},
$$
because $\|P_{Z,0}\xi\|^2=2\epsilon_0$. Thus it approaches the constant in (12) as $r\uparrow1$. If an exactly fixed TV tolerance $\epsilon<1/2$ is desired, choose $\epsilon_0=\epsilon/r$ for $r$ sufficiently close to one; then the TV error is exactly $\epsilon$ and the squared graph norm is $2r\epsilon\to2\epsilon$.

This is a finite auxiliary Markov model, not a Wilson graph construction. It has zero transfer eigenvalues on the unused orthogonal directions and is not asserted to furnish an injective finite-energy Hamiltonian there. The exactly sharp binary density example already has an injective transfer for $0<\epsilon<1$.

The complete joint observation, one common reference law and the exterior's inclusion of the neighboring slice remain indispensable. No statement here upgrades averaged error, separate loop marginals, or an unproved staple-dependent graph comparison. The full physical gap and the behavior of the uncontrolled complement remain open.
