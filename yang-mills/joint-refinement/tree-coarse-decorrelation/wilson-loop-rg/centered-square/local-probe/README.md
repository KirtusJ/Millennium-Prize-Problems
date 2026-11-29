# A local boundary response for one centered Wilson square

For the denominator in [PR #46](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/46), it suffices to bound the change in **one normalized loop mean** when the Wilson measure is reweighted by a bounded function on one spatial slice. We give an explicit function. Its density is at most $\sqrt e$ for every cutoff, coupling and volume. In the three-color quadratic comparison its change of mean is positive at order $g^2$ through the ordered limits. On an interacting four-link $SU(2)$ cycle the change is certified positive at both program couplings. The corresponding lower bound for the **four-dimensional interacting continuum** remains open. [Quadratic derivation](poisson.md) · [Nonabelian checks](cycle.md)

## The observation on the entrance slice

Use the square of [PR #47](../README.md), of fixed physical side $R$, with insertion time $\tau=R/2$ from the entrance reflection plane. Use isotropic spacing $a$, $m=R/a$, and even time period with both offsets on lattice slices. Take physical periods eventually greater than $12R$. On the entrance slice let $U_z$ be the holonomy of the same oriented square translated by spatial displacement $z$. In unit-quaternion coordinates put $\mathbf u_z=\operatorname{Im}U_z$. Transport these vectors by the adjoint action of link products $P_z$ from a common root to their basepoints, in a fixed coordinate order with signed shortest steps in the embedded patch. Define
$$
 w(z)=\frac{\tau\,\chi(|z|/R)}{\pi^2(\tau^2+|z|^2)^2},\qquad
 Y_a=\sum_z a^3 w(z)\operatorname{Ad}_{P_z}\mathbf u_z,\qquad B=|Y_a|^2.
$$
Here $0\le\chi\le1$ is smooth, equals one through radius $4R$, and vanishes from $5R$ outward. The directions and paths are fixed before sampling. Gauge transformations rotate the sum at the root, so $B$ is gauge invariant. Common multiplication of all weights by a positive scalar leaves the tests below invariant.

Write $b=\mathbb E B$ in the original Wilson measure on this torus. This is positive at finite cutoff. At the identity the derivative of the transported vector sum in a single color is the convolution of the loop current with the nonzero compact weights. At least one current component and the weight are nonzero Laurent polynomials on the embedded patch, so their product is nonzero. A small abelian perturbation thus has $B>0$ on an open set. The finite Wilson density has full support.

## A bounded change of the original measure

Let $Q_\tau=\operatorname{Tr}U_\tau/2$ be the interior square, with its usual single-loop counterterm $\kappa$. Use
$$
 L=\frac{e^{-B/(2b)}}{\mathbb E e^{-B/(2b)}},\qquad
 D=\frac{\mathbb E[LQ_\tau]-\mathbb E Q_\tau}{|\kappa|}.
$$
Keep $\kappa$ and $b$ from the original measure. Jensen gives $\mathbb E e^{-B/(2b)}\ge e^{-1/2}$. Thus $0<L\le\sqrt e$, $\mathbb E L=1$, and $\mathbb E(L-1)^2\le\sqrt e-1$. Let $m_\tau$ be the conditional mean of $Q_\tau$ given the spatial links on **both** reflection planes. The Wilson halves are conditionally independent given both planes. The original renormalized centered mirror norm is $H_{s,K}(R)=\operatorname{Var}(m_\tau)/|\kappa|^2$. Since $L$ depends on the entrance plane, $D=\operatorname{Cov}(m_\tau,L)/|\kappa|$. Cauchy–Schwarz gives
$$
                 H_{s,K}(R)\ \ge\ D^2/(\sqrt e-1).
$$
All return-plane variables are integrated with the original law in computing $D$. Independence given the entrance alone is unnecessary. The only modified expectation is a bounded reweighting of the single insertion. When the original loop limits exist, a positive $\liminf_s\liminf_K |D|$ proves a nonzero denominator even if the reweighted measures have several accumulation points. [Seam identity](../seam.md) · [Scalar Lean implications](LocalProbe.lean)

The quadratic comparison gives a concrete signed target. In its conventions the coefficient of $D/g^2$ is at least $c_*=29/(480\pi^2)$. For one admitted reference coupling $\bar g>0$, an interacting estimate $\liminf_s\liminf_K D\ge c_*\bar g^2/2$ would give $H(R)\ge c_*^2\bar g^4/[4(\sqrt e-1)]$. This is a sufficient hypothesis. The bounded density controls its normalization. It supplies no lower estimate on the change in a particular mean. The external RG theorem is stated for admissible loop ensembles. The exponential of this transported, squared, cutoff-dependent sum is an additional insertion, and the cited estimates do not supply its signed response. [External theorem](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L158-L176) · [Volume qualification](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L295-L296)

## Four local events and an electric symmetry check

The first bit records $A=\{B\ge b\}$. The second records whether the defining trace $Q_0$ of the rooted entrance square exceeds a deterministic level $z$. For each of the four cells $E$, put $p_E=\mathbb P(E)$ and $c_E=\operatorname{Cov}(Q_\tau,\mathbf1_E)$. Orthogonal projection onto this partition gives the directly testable lower bound
$$
 H_{s,K}(R)\ \ge\ V(z)=|\kappa|^{-2}\sum_{p_E>0}c_E^2/p_E.
$$
The full partition dominates the bound from either bit alone. In the three-color comparison the first bit by itself captures more than half the leading centered norm at positive separation. In the purely electric Haar vacuum the same bit can be exactly blind, while the trace-sign bit at $z=0$ captures $64/(9\pi^2)$ of the squared norm. On the magnetic four-link cycle the four cells at $z=0$ capture about 77.4% and 74.4% at the two matched couplings. Fractions measure the quality of the observation. A continuum conclusion requires an **absolute** lower bound. [Gaussian gate](poisson.md) · [Electric symmetry and cycle enclosures](cycle.md) · [Vanishing-denominator control](../README.md)

There is also an interacting finite-cutoff guarantee. Write $C_j=\operatorname{Cov}(Q_j,Q_0)$ at $j=\tau/a$ and $\mu=\mathbb E Q_0$. Layer cake gives $C_j=\int_{-1}^1\operatorname{Cov}(Q_j,\mathbf1_{\{Q_0>z\}})\,dz$. With $p_z=\mathbb P(Q_0>z)$, each integrand has magnitude at most $|\kappa|\sqrt{\sup_z V(z)}\sqrt{p_z(1-p_z)}$. Concavity of $\sqrt{u(1-u)}$ and $\int p_z\,dz=1+\mu$ give
$$
 \sup_z V(z)\ \ge\ C_j^2/[|\kappa|^2(1-\mu^2)].
$$
At fixed $a$, the positive lower bound on $C_j$ in #47 applies. The supremum permits the threshold to depend on the regulator and state. Under refinement this estimate can still vanish. No interacting four-dimensional continuum ratio or mass bound is inferred.

Z4’s concurrent G.5 review request led to a correction to the general self-adjoint statement and a positive implication for the Wilson transfer. A sufficiently small thermal partition ratio gives the coarse bulk and killed-return bounds at a bounded multiple of the physical lag. The converse fails by growing excitation multiplicity. The same ratio can receive its entire excess from rare pairs. [Review, proofs and controls](partition-review.md)

Seven bounded same-family PCP challenges covered the boundary observations and Z4’s criterion. Lean checked four new scalar theorems and rejected two false variants. A separate run checked Z4’s five declarations with a reduced tactic import and rejected a third mutation. A rational character calculation, an independent angular-quadrature replay and five free periodic grids tested the observations. The largest numerical grid was $72^3$ spatial modes with time summed analytically. No full four-dimensional Wilson sampling was used. The projection, gauge and limit arguments are manuscript derivations. [Verification record](checks.json)
