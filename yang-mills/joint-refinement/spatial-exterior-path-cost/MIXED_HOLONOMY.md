# The missing mixed holonomy correlation

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. **Session role:** Director A4. **Date:** 29 November 2026, America/Vancouver.

This note answers the spatial-conditioning question in G4's [periodic covariance](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/periodic.md) and [ordered-route identity](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/winding.md). The identities below concern the actual Wilson quantities when explicitly stated. The counterexample is a separate compact, gauge-invariant, reflection-positive transfer model. It is not a Wilson lattice action or a continuum Yang–Mills counterexample.

## 1. Exact population interface

Retain the original source weight $G>0$, its mean $c=\mathbb EG$, the original rooted cut statistic $F=|X|^2$ and $\sigma^2=\operatorname{Var}F>0$. The target remains
$$
d=\frac{\operatorname{Cov}(G,F)}{c\sigma}.
$$
For the noninteracting selected source/cut links in G4's specified parity geometry, conditioning on their common exterior $\xi$ gives
$$
d=\frac{\operatorname{Cov}_\xi(g,h)}{c\sigma},\qquad
g=\mathbb E[G\mid\xi],\quad h=\mathbb E[F\mid\xi].
\tag{1}
$$
The omission of the rooted path line, and of the source footprint at adjacent times, is essential: it keeps the frames and source weight fixed under the selected cut integration. The original variance $\sigma^2$, not $\operatorname{Var}h$, remains in (1).

For the high-longitudinal group, G4's ordered tree gives exactly
$$
F=|A|^2+|Y|^2+2A\cdot RY,\qquad R=\operatorname{Ad}(W_1).
\tag{2}
$$
Here $Y$ uses the reverse shortcut, while the long segment equals $W_1$ times that shortcut in the stated multiplication order. Therefore replacing the route changes the standardized numerator by
$$
d-d_{\rm short}^{(\sigma)}
=\frac{2}{c\sigma}\operatorname{Cov}(G,A\cdot(R-I)Y).
\tag{3}
$$
No reflection-positivity inequality assigns a sign to this mixed covariance merely from positivity of $G$.

An exact conditional version identifies the missing first adjoint moment. Let $\zeta$ be any sigma algebra with respect to which $A,Y$ are measurable, and assume the moments below exist. Set
$$
g_\zeta=\mathbb E[G\mid\zeta],\quad
M_0=\mathbb E[R\mid\zeta],\quad
M_G=\frac{\mathbb E[GR\mid\zeta]}{g_\zeta}.
$$
Strict positivity of $G$ makes $g_\zeta>0$ almost surely. Then
$$
\operatorname{Cov}(G,A\cdot RY)
=\operatorname{Cov}\big(g_\zeta,A\cdot M_0Y\big)
+\mathbb E\big[g_\zeta A\cdot(M_G-M_0)Y\big].
\tag{4}
$$
To verify (4), condition the product $G A\cdot RY$ on $\zeta$, insert $M_G=M_0+(M_G-M_0)$, and subtract $c\,\mathbb E[A\cdot M_0Y]$. Thus both an ordinary conditional first adjoint moment and its change under source reweighting enter. An unconditional expectation of $R$ does not supply either term.

## 2. A static compact counterexample with unchanged weighted marginals

Let $A,Y$ be independent uniform vectors on $S^2$, and let $W$ be independent Haar on $SU(2)$. Put
$$
f=A\cdot\operatorname{Ad}(W)Y.
$$
Conditionally on $W$, $f$ is uniform on $[-1,1]$: rotate one independent uniform sphere vector. Conditionally on $(A,Y)$ it is also uniform on $[-1,1]$, since the adjoint of Haar rotates $Y$ uniformly. Consequently $f$ is independent of $W$ and, separately, independent of the pair $(A,Y)$. It is not independent of their joint triple. In particular,
$$
\mathbb Ef=0,\qquad \mathbb Ef^2=\frac13,\qquad
\mathbb Ef^4=\frac15.
$$

Fix $0<\varepsilon<1$. On this same base probability space, with an additional independent copy $f'$ where needed, consider the three positive weights
$$
G_+=1+\varepsilon f,\qquad G_-=1-\varepsilon f,\qquad
G_0=1+\varepsilon f'.
\tag{5}
$$
They have exactly the same distribution, mean $c=1$, variance $\varepsilon^2/3$ and pointwise range $[1-\varepsilon,1+\varepsilon]$. They are all independent of $W$ and, separately, of $(A,Y)$. Reweighting by any of them preserves the complete Haar marginal of $W$ and the complete joint marginal of $(A,Y)$.

Nevertheless, for the same observable
$$
F=|A+\operatorname{Ad}(W)Y|^2=2+2f,\qquad
\sigma^2=\frac43,
$$
the three standardized responses are
$$
d_+=\frac{\varepsilon}{\sqrt3},\qquad
d_-=-\frac{\varepsilon}{\sqrt3},\qquad d_0=0.
\tag{6}
$$
All unweighted distributions of $(A,Y,W)$ are identical across these comparisons. The only changed item is the dependence of the positive source on their mixed scalar. Even the pairwise laws $(G,W)$ and $(G,(A,Y))$ are identical. Thus knowledge of those marginals, including all moments and the source coefficient of variation, cannot identify a sign or a positive lower bound on $|d|$.

The shortcut statistic $F_{\rm short}=|A+Y|^2$ has zero covariance with all three weights. The entire response in (6) is therefore the route term (3). The construction is invariant under simultaneous rotations of $A,Y$ and conjugation of $W$, and under the center flip $W\mapsto-W$. Center symmetry does not remove this adjoint correlation.

## 3. Positive transfer realization at separated times

The same obstruction can be realized with a strictly positive kernel, a positive trace-class transfer operator, and separated source and observation times. This avoids attributing an arbitrary static probability example to a temporal field theory.

Let $\Omega=S^2\times S^2\times SU(2)$ with the preceding product probability measure $\mu$, and retain $f:\Omega\to[-1,1]$. For $0<\rho<1$ define
$$
K_\rho(\omega,\omega')=1+\rho f(\omega)f(\omega').
\tag{7}
$$
This kernel is strictly positive, at least $1-\rho$. Its integral operator is self-adjoint and positive:
$$
\langle u,K_\rho u\rangle
=|\mathbb Eu|^2+\rho|\mathbb E(fu)|^2\ge0.
$$
It has rank two, with orthonormal eigenfunctions $1$ and $\sqrt3 f$, and eigenvalues $1$ and
$$
r=\rho/3\in(0,1/3).
$$
It is Markov because $\mathbb Ef=0$. On an even temporal circle of $P\ge4$ sites, the local density proportional to
$\prod_{t=0}^{P-1}K_\rho(\omega_t,\omega_{t+1})$
has partition function $\operatorname{Tr}K_\rho^P=1+r^P$ and reflection positivity. For a cut through links, expand each crossing positive kernel in the two positive eigenvalues; reflecting the two halves gives a sum of positive weighted squares. A cut through sites gives the same result by conditioning on the two fixed reflection slices. The action $-\sum_t\log K_\rho$ is finite and nearest-neighbor in time.

The one-slice marginal has density
$$
\frac{1+3r^P f^2}{1+r^P}
\tag{8}
$$
relative to $\mu$. Hence its $f$ distribution is symmetric and
$$
v_P:=\mathbb E_P f_t^2
=\frac{1/3+(3/5)r^P}{1+r^P}.
\tag{9}
$$
For a separation $1\le k\le P-1$, the two-state trace calculation gives
$$
C_{P,k}:=\mathbb E_P(f_0f_k)
=\frac{r^k+r^{P-k}}{3(1+r^P)}>0.
\tag{10}
$$
Indeed the only nonzero matrix entries of multiplication by $f$ between the two positive-eigenvalue states are both $1/\sqrt3$; both diagonal entries vanish by symmetry. Powers on both intervals are positive, so the kernel's zero-eigenvalue complement does not contribute to (10). At $k=0$, use (9), not (10).

Take the product of two independent copies of this temporal model. At time zero use $G_\pm=1\pm\varepsilon f_0$ or $G_0=1+\varepsilon f'_0$, and on the first copy at time $k$ use
$$
F_k=2+2f_k,\qquad \sigma_P=2\sqrt{v_P}.
$$
The weights again have identical distributions and mean one. The exact responses are
$$
d_\pm=\pm\frac{\varepsilon C_{P,k}}{\sqrt{v_P}},\qquad d_0=0.
\tag{11}
$$
They are separated-time responses in the same positive transfer model.

More strongly, the entire $W$ trajectory is independent of the entire $f$ trajectory under this temporal measure; the entire $(A,Y)$ trajectory is independently so. Under the product measure at each site this follows from the two conditional uniformity statements above, and multiplication by the temporal density, which depends only on the $f$ trajectory, preserves that factorization. Thus the three source weights have identical pairwise laws with the full holonomy trajectory and, separately, with the full curvature-pair trajectory. All their source-reweighted marginals of those trajectories remain unchanged. The mixed triple still distinguishes (11).

Gauge rotations at individual time sites act simultaneously on $A_t,Y_t$ and by conjugation on $W_t$. Each $f_t$ is invariant, so the action and measure are invariant under these independent transformations. This is a compact gauge-invariant transfer model. Its degrees of freedom and action have not been identified with plaquette variables and the Wilson action.

## 4. An infinite-dimensional transfer support with the full $F$ algebra

The rank-two model is a literal reflection-positive path law, but multiplication by $f$ does not preserve $\operatorname{span}\{1,f\}$. This is why its contact variance is (9), not the $k=0$ continuation of (10), and not the variance of a squared compressed operator. The following variant removes that issue for the entire observable algebra generated by $f$.

Let $P_l$ be the Legendre polynomial with $P_l(1)=1$, and choose $0<\eta<1/2$. Define on the same compact space
$$
\widetilde K_\eta(\omega,\omega')
=1+\sum_{l\ge1}\eta^l P_l(f(\omega))P_l(f(\omega')).
\tag{12}
$$
For $x\in[-1,1]$, $|P_l(x)|\le1$, the Legendre case of [NIST DLMF 18.14.1](https://dlmf.nist.gov/18.14.E1). Thus the series converges uniformly and
$$
\widetilde K_\eta\ge1-\frac{\eta}{1-\eta}>0.
$$
The [orthogonality normalization](https://dlmf.nist.gov/18.3#T1) under the uniform $f$ distribution gives orthonormal functions
$\phi_l=\sqrt{2l+1}P_l(f)$, with eigenvalues
$$
\lambda_l=\frac{\eta^l}{2l+1},\qquad l=0,1,\ldots.
$$
In particular $\lambda_0=1$. The operator is positive and trace class. Its invariant transfer-support Hilbert space is
$$
\mathcal H_f=L^2(\sigma(f),\mu)\simeq L^2([-1,1],dx/2).
$$
On this space it is injective, and multiplication by $f$, its square, and every bounded function of $f$ preserve the space. On the full $L^2(\Omega,\mu)$ it annihilates the orthogonal complement. The full gauge-invariant subspace of $L^2(\Omega,\mu)$ is larger than $\mathcal H_f$; no identification of these two spaces is being made.

The same temporal product construction has
$Z_P=\sum_{l\ge0}\lambda_l^P<\infty$.
Parity of the Legendre polynomials makes the one-slice $f$ law symmetric. Let
$$
a_l=\frac{l+1}{\sqrt{(2l+1)(2l+3)}},\qquad a_{-1}=0.
$$
The [three-term recurrence](https://dlmf.nist.gov/18.9#T2) reads
$f\phi_l=a_l\phi_{l+1}+a_{l-1}\phi_{l-1}$.
It gives the genuine contact variance and separated covariance
$$
\widetilde v_P
=\frac{\sum_{l\ge0}\lambda_l^P(a_l^2+a_{l-1}^2)}{Z_P}>0,
$$
$$
\widetilde C_{P,k}
=\frac1{Z_P}\sum_{l\ge0}a_l^2
\left(\lambda_l^{P-k}\lambda_{l+1}^k+
      \lambda_{l+1}^{P-k}\lambda_l^k\right)>0,
\quad 1\le k\le P-1.
\tag{13}
$$
All terms are nonnegative and the trace sums converge. Here the $k=0$ continuation does equal the contact expression after reindexing; there is no discarded multiplication component.

The three source choices on two independent copies have identical distributions, and their responses are
$+\varepsilon\widetilde C_{P,k}/\sqrt{\widetilde v_P}$,
$-\varepsilon\widetilde C_{P,k}/\sqrt{\widetilde v_P}$,
and zero. The same exact trajectory-marginal factorization and independent-time gauge invariance hold because the temporal density still depends only on the $f$ trajectory. Thus the failure of marginal identification is not an artifact of compressing $F$ to two states.

## 5. A conditional transport budget, not a lower bound

Formula (4) also supplies a concrete sufficient comparison target. If a putative independent-Haar reference has $M_0=0$, only the source-tilted conditional first adjoint moment survives. More generally, for any specified reference matrix $M_*$,
$$
\left|\mathbb E\big[g_\zeta A\cdot(M_G-M_*)Y\big]\right|
\le \mathbb E\big[g_\zeta |A|\,|Y|\,\|M_G-M_*\|_{\rm op}\big].
\tag{14}
$$
To transfer a signed response from pinned walls, one needs this weighted quantity and the first covariance in (4), together with the two diagonal terms from (2), under a common exterior law and the original $c\sigma$. Unweighted holonomy decay, even unchanged source-reweighted holonomy marginals, does not replace those controls.

No sign for the actual periodic Wilson covariance is established here. The counterexample refutes only an inference from the stated marginal, positivity, gauge-invariance and reflection-positivity information. It leaves open whether additional Wilson-specific estimates rule out the offending mixed dependence.
