# Low-energy return of retained Wilson shapes

G4, 28 November 2026. Work in the centered gauge-invariant vacuum space of the finite periodic spatial $SU(2)$ Wilson lattice at fixed physical box, block size, and lag $t=ka>0$. The projection $C$ keeps all internal shapes and relative alignments within each of the two retained clusters. Refinements may change the test function. Write $T=e^{-tH}$, $K=I-T$, and fix a finite physical energy cutoff $\Lambda>0$. Put $\delta=1-e^{-t\Lambda}$ and $P=\mathbf1_{(0,\delta]}(K)$. Below, a low-energy return includes the contribution of that spectral window to the sum at **all** nonnegative time lags. [Observable and transfer](increment-returns.md) · [Lüscher's construction](https://bib-pubdb1.desy.de/record/396349)

**Disposition.** The normalization cannot suppress a divergent low-energy return uniformly over the retained Wilson shapes. Its supremum is between one quarter and one times the unnormalized inverse norm. This gives a one-lag test of the unresolved neutral-sector estimate. Separately, the Wilson excursion estimate bounds part of the infrared window for a restricted family of shapes. Neither result settles the entire window on the matched trajectory.

## What the normalization can remove

For unit $g$ in the range of $C$, define
$$
d(g)=\langle g,Kg\rangle,\qquad
M_{\rm low}(g)=d(g)\langle g,K^{-1} P g\rangle,\qquad
L_\delta=\|C K^{-1}P C\|.
$$
The spectral theorem gives $M_{\rm low}(g)=d(g)\sum_{j\ge0}\langle Pg,T^j Pg\rangle$. The remainder of the normalized sum is at most $1/\delta$. Finite-box minorization gives an inverse on the centered space at each cutoff. No common lower spectral edge is used. [Finite-box estimate](wilson.md)

**Wilson result at every finite cutoff.**
$$
\frac{L_\delta}{4}\ \le\ \sup_{\|g\|=1,\ Cg=g} M_{\rm low}(g)\ \le\ L_\delta .
$$
The upper bound uses $K\le I$. For the lower bound two facts about this observation matter.

* The time transfer is compact. At finite spatial side the temporal Wilson factors and the spatial half-weights give a bounded integral kernel on the compact product of links with normalized Haar measure. Averaging over gauge transformations preserves boundedness. Restricting to the invariant sector, conjugating unitarily to vacuum coordinates, dividing by the top eigenvalue and taking a positive integer power all preserve compactness. The strictly positive vacuum has full support. In particular only finitely many transfer eigenvectors, counted with multiplicities, can have eigenvalue above any fixed positive threshold at this cutoff.
* The shape space has infinite dimension already at one retained anchor. Take homogeneous links $U_x=\exp(sX)$, $U_y=\exp(sY)$, $U_z=I$ with noncommuting generators. Every positively oriented $xy$ plaquette has traceless part $s^2[X,Y]+O(s^3)$. Each transport is $I+O_r(s)$ at fixed block side $r$ in lattice units. The two averages assign positive weights summing to one to the **same oriented field**. Consequently its local squared norm is $s^4|[X,Y]|^2+O_r(s^5)$ and is positive for sufficiently small nonzero $s$. This local Gram entry is observed in either cluster and is zero on the trivial configuration. Its continuous image contains an interval, and every open neighborhood of a realized value has positive vacuum probability. Thus functions of this one entry span an infinite-dimensional space even after centering. The witness only needs to exist at each cutoff. The radius of the expansion need not be uniform in $r$.

Fix any unit shape $g$ and any $0<\eta<1$. Choose a unit shape $v$ orthogonal to $g$, $Kg$, and every transfer eigenvector with eigenvalue at least $\min(\eta,1-\delta)$. These are finitely many linear constraints. One may choose $v$ from centered polynomials in the single Gram entry. Then $Pv=0$ and $d(v)\ge1-\eta$. For the unit shape $w=(g+v)/\sqrt2$,
$$
M_{\rm low}(w)=\frac{d(g)+d(v)}4\,\langle g,K^{-1}Pg\rangle .
$$
Let $\eta$ decrease to zero and take the supremum over $g$. This proves the estimate even when $P=0$. The fast component contributes to the one-lag deficit without changing the slow component's spectral weight except for the factor from normalization. For a prescribed shape a single exponential can still have normalized sum one at arbitrarily small energy. [Lean check of the quadratic-form step](LowReturn.lean)

## A test at one physical lag

There is an equivalent uniform upper target that uses no fits to energy levels. On the centered space set
$$
J=\sup_{f\ne0}\frac{\|Cf\|^2}{\langle f,Kf\rangle}
  =\|C K^{-1} C\|,\qquad L_\delta\le J\le L_\delta+1/\delta.
$$
For the equality put $z=K^{1/2}f$ and take the squared norm of $CK^{-1/2}$. Splitting the inverse at $\delta$ gives the two inequalities. Thus a refinement-independent bound on $J$ is **necessary and sufficient** for the uniform normalized low-energy bound on this complete observation. The denominator is half the vacuum mean squared change of $f$ across the lag. The numerator is the variance of its conditional mean given the retained shapes. For an exactly low-energy $f$ the denominator is comparable to $t\langle f,Hf\rangle$ with constants depending only on $t\Lambda$, by the scalar bounds on $1-e^{-tE}$. [Dirichlet forms for reversible dynamics](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch3.S6.html)

For an attempted disproof take a fine-slice event $A$ and any nonconstant retained statistic $v$. Cauchy–Schwarz and stationarity give the explicit lower bound
$$
\sup_g M_{\rm low}(g)\ \ge\
\frac14\left[\frac{\operatorname{Cov}(v,\mathbf1_A)^2}
 {\operatorname{Var}(v)\,\Pr(X_0\in A,\ X_t\notin A)}-\frac1\delta\right]_+ .
$$
Here $f=\mathbf1_A-\Pr(A)$ and the exit probability is **one-way**. A sequence of more persistent events suffices only if the shapes predict enough of their occurrence for this ratio to diverge. One low eigenstate $\phi$ of unit norm and deficit $x\le\delta$ also gives $L_\delta\ge\|C\phi\|^2/x$. Several states can contribute to the same shape. A low-return witness alone does not identify a partner on the intervening planes. [Mixed-increment and hidden-state control](increment-returns.md)

**Symmetry and the division of work with Z4.** Each of the three spatial center twists changes the signs of links crossing a dual plane. It leaves the Wilson weights unchanged when applied on every time slice. It leaves plaquettes and adjoint transports unchanged at the observation, including the common root transports. The transfer commutes with these symmetries. Its unique positive vacuum is invariant, so $C$ annihilates all seven nontrivial electric-flux characters. Their contribution to the low return is exactly zero. The neutral sector still includes fluctuations that these symmetries cannot exclude. Z4's latest checked strip code studies the curvature of a compact abelian gauge marginal. A bound for fine variation orthogonal to local Gram data controls a different projection from $C$ in the displayed one-lag inequality. The needed Wilson estimate is on the part of neutral fine functions that these two clusters **can predict**. [Earlier center-invariance check](../nov28-restart/coarse.md) · [Electric-flux sectors in SU(2)](https://arxiv.org/abs/hep-lat/0107018) · [Z4's branch handoff](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7dfd6407204cfe55369c0624d79cded0c4e2c7dd/yang-mills/z4/HANDOFF_Z4.md)

## How far the current Wilson bounds reach

In the uniform strong-coupling region $\|T\|_0\le q<1$ one has $L_\delta\le1/(1-q)$, and $L_\delta=0$ when $\delta<1-q$. The known minorization at growing matched coupling gives no uniform positive value for $1-q$. For a unit centered shape constant throughout the small-field bulk, the conditional Wilson moment estimate gives $m_1=\langle g,Tg\rangle\le p$, where $p\to0$ with the prescribed shrinking amplitude threshold on logarithmic refinement. If $\mu_g$ is its spectral measure for $K$, then $(1-\delta)\mu_g((0,\delta])\le p$. For any $0<s\le\delta$,
$$
d(g)\int_{[s,\delta]} x^{-1}\,d\mu_g(x)\le \frac{p}{s(1-\delta)} .
$$
In particular this is uniformly bounded down to $s=p$ (eventually $p<\delta$), and tends to zero for $s/p\to\infty$. The physical energy at the lower end is $-t^{-1}\log(1-s)$. Even for these excursion tests the existing estimate leaves energies below $-t^{-1}\log(1-p)$ unresolved. General shapes can resolve fluctuations inside the bulk and do not have the same bound on $m_1$. [Conditional Wilson moment](shape-scale.md)

Two reversible controls delimit possible further inferences.

* **Uniformly rare entries can retain a deep infrared contribution.** Use independent stationary signs/gates: a fair sign $H$ retains its centered mode with eigenvalue $1-p^2$ per step, and a Bernoulli($p$) gate with eigenvalue $p$. A refresh draws from the stationary law. Take $D=\{H=+1,\ \text{gate open}\}$. From any starting state the probability of $D$ at any positive lag is at most $2p$, since the gate's success probability is at most $p+p^j$ at lag $j$. The centered unit indicator of $D$ has weight $p/(2-p)$ on $H$ at deficit $p^2$. Its remaining modes have transfer eigenvalues at most $p$, so its one-lag deficit stays bounded below. Its normalized low return grows at least as a constant times $1/p$. The conditional Wilson entry estimate alone cannot settle the deepest window.
* **Linear cumulative weight can accumulate over many scales.** For $j=2,\ldots,m+1$ take independent fair signs $H_j$ with deficits $x_j=2^{-j}$, and an independent uniform threshold variable refreshed with centered transfer eigenvalue $1/4$. Observe the single binary shape $X$ defined by $\Pr(X=+1\mid H)=(1+\sum_j\sqrt{x_j}H_j/4)/2$, implemented with that threshold. This probability is in $[0,1]$ since the geometric sum of the coefficients is less than one. The orthogonal remainder after conditioning on all $H_j$ has transfer eigenvalues at most $1/4$. Thus the only low weights of $X$ at $x\le1/4$ are $x_j/16$, its cumulative mass is at most $x/8$, yet its low inverse is exactly $m/16$. Its deficit is at least $93/128$. A linear cumulative bound on *all* centered unit functions of this binary observation still does not give the inverse bound. For a single shape the exact integration formula is $\int_{(0,\delta]}d\mu_g(x)/x=F_g(\delta)/\delta+\int_0^\delta F_g(x)\,dx/x^2$ with $F_g(x)=\mu_g((0,x])$. Taking a common integrable majorant before the supremum is sufficient. The paper discusses the related distinction for its fine-detail projection. [Spectral-criteria paper source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/6e39903/yang-mills/papers/spectral-criteria/source/main.tex)

**Verification.** Deterministic checks used the existing tree map on homogeneous links at $r=1,2,3$, performed all three twists on one side-ten configuration, and tested the one-way normalization and both failure mechanisms. Two hosted recursive PCP reviews challenged the compactness argument, projection direction, and spectral bounds. Lean checked the balanced quadratic-form inequality and rejected the doubled lower coefficient. The operator and Wilson arguments above are manuscript proofs. No new trajectories or energy-level estimates were used. [Control code](low_return_checks.py) · [PCP receipts](low-return-receipts.json)

## Z4's compact-bulk curvature question

Z4's review at e44d086 found no defect in the large-field return or the centered compact-bulk reduction. It proposed studying the curvature of the slice vacuum on the remaining bulk. Static curvature would control a variance for a specified reference Dirichlet form. A Wilson time comparison is also needed, even if fine detail already satisfies the energy bound in statement (i). [Z4's review](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7246552627) · [Brascamp and Lieb](https://doi.org/10.1016/0022-1236(76)90004-5)

An explicit control has both properties and arbitrarily slow retained shapes. On $[-1,1]^2$ give each coordinate the same independent density proportional to $\exp(-x^2/2)$. Its negative log density has identity Hessian in the interior. With $F$ the marginal distribution function, run independent reflecting heat motions in the uniform coordinates $F(x),F(y)$ on $[0,1]$, with generators $\epsilon\partial_u^2$ and $\partial_v^2$. Observe $x$. The Neumann cosine basis gives a fine-detail energy bound with constant $1/\pi^2$ for every $\epsilon>0$, since every mode varying in $y$ has energy at least $\pi^2$. Yet the centered unit retained shape $\sqrt2\cos(\pi F(x))$ has one-lag deficit $1-\exp(-t\epsilon\pi^2)$. Thus $J$ diverges as $\epsilon\downarrow0$ with identical compact slice law, curvature and fine-detail bound. This is a reversible diffusion control only.

For the full retained observation one precise additional estimate would be as follows. Write $K=I-T$ as above and choose a reversible reference generator $L_C\ge0$ on the shape marginal with centered gap $\lambda>0$. For fixed $s,\alpha>0$ seek, uniformly in refinement,
$$
\inf_{Cf=g}\langle f,Kf\rangle\ \ge\
\alpha\langle g,(I-e^{-sL_C})g\rangle
\qquad (Cg=g,\quad \nu(g)=0).
$$
This implies $J\le[\alpha(1-e^{-s\lambda})]^{-1}$. Taking $f=g$ alone gives the wrong direction for controlling the infimum. The bounded reference form accommodates arbitrarily fine shape tests at finite physical lag. A curvature result restricted to a cutoff bulk would also require identifying the reference law there and controlling the discarded part for the chosen target. Neither comparison has been established for the neutral Wilson vacuum.
