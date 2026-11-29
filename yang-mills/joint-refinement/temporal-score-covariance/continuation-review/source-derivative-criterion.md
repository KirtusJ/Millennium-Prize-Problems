# A derivative estimate sufficient for the P₁ current bound

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver. Finite-cutoff conditional criterion, derived by B4 from the reviewed Fisher, Bochner and endpoint-current identities. The derivative estimate in the hypothesis is **open** on the full isotropic Wilson refinement trajectory. No mass gap is proved.

## 1. Setting and the open estimate

Work on the ordinary periodic spatial SU(2) Wilson lattice with side $N\ge5$, normalized Haar measure and unit-round link metrics. Let b be the temporal coupling and s the spatial coupling. Write $\mathcal V$ for the sum of normalized spatial plaquette traces, $W=e^{s\mathcal V/2}$, $\Omega$ for the actual positive Perron vacuum of the unprojected transfer, and $\nu=\Omega^2\,dX$.

Let $S$ be the normalized physical transfer on invariant observables, and let $L=-\operatorname{div}_\nu\nabla$ be the positive slice generator. On the centered space the inverse of L exists at each fixed finite cutoff. This fact supplies no uniform bound as the cutoff changes.

Use the agreed rooted observation $P_1$ and its conditional expectation
$C=\mathbb E_\nu[\cdot\mid P_1]$ on the physical invariant Hilbert space. For every centered retained source $F=CF$, put $u=L^{-1}F$ and define

$$
A(F)=\|F\|_\nu^2,\qquad
B(u)=\mathbb E_\nu|\nabla u|^2,
$$

$$
\mathcal D_2(u)
=\sum_{e,a;\,f,c}\|X_{e,a}X_{f,c}u\|_\nu^2.
\tag{1}
$$

Here $X_{e,a}$ are the orthonormal invariant link fields in the stipulated unit-round metric. The second sum includes all ordered pairs of field indices. It is a weighted derivative norm of the actual Poisson solution, not a bound for predetermined constant tangent vectors.

Fix an integer physical lag k. A sufficient hypothesis is

$$
\boxed{
\mathcal D_2(L^{-1}F)+(16s+2b)B(L^{-1}F)
\le C_* k\,\|F\|_\nu^2
\quad\text{for every centered retained }F.
}
\tag{2}
$$

The isotropic coefficient is $18\beta$ when $b=s=\beta$. For the desired uniform physical comparison, $C_*$ must be bounded over the required volume and refinement family, at the stated physical lag $t=ka$. A finite value at each fixed cutoff or a check on one trial does not establish this quantifier.

If (2) holds, then

$$
\boxed{
\langle F,(I-S^k)^{-1}F\rangle_\nu
\le(1+C_*)\|F\|_\nu^2
\quad(F=CF,\ \mathbb E_\nu F=0),
}
\tag{3}
$$

and, for every centered invariant w,

$$
\boxed{
\mathcal E_k(w):=\langle w,(I-S^k)w\rangle_\nu
\ge\frac{\|Cw\|_\nu^2}{1+C_*}.
}
\tag{4}
$$

No commutation of C and S is assumed. The inverse forms are taken on the centered physical space. A4's [pinned full-source interface](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7ba05d171f6005f27c3c71cff1648addc669b46a/yang-mills/joint-refinement/poisson-source-interface/INTERFACE.md), checked in the [scoped review](a4-interface-review.md), states the strict energy-dual domain needed when no cutoff-uniform inverse is assumed. It does not discard kernel components through a pseudoinverse convention.

## 2. Fisher and weighted Bochner identities

Let $V=\nabla u$ and let $m_e(x)=\mathbb E[Y_e\mid X=x]$ under the aligned next-slice vacuum law, with the temporal transporter retained. Put

$$
I(F)=\mathbb E_\nu J_X(V(X)),\qquad
d_u=\mathbb E_\nu\sum_e|V_e(X)|^2 X_e\cdot m_e(X).
$$

Since each link has norm one, $|d_u|\le B(u)$. Fixed-tail differentiation of the endpoint integral gives

$$
I(F)=
\mathbb E_\nu\operatorname{Hess}\log\Omega(V,V)
-\frac{s}{2}\mathbb E_\nu\operatorname{Hess}\mathcal V(V,V)
+b\,d_u.
\tag{5}
$$

This is the raw-score identity. Gauge projection on the individual ambient components would define a different current.

The integrated weighted Bochner identity on the product of round three-spheres is

$$
A(F)=\|\operatorname{Hess}u\|_{L^2(\nu)}^2
+2B(u)
-2\mathbb E_\nu\operatorname{Hess}\log\Omega(V,V).
\tag{6}
$$

The invariant-frame connection term is antisymmetric in its two field indices, while the Hessian is symmetric. Its squared sum is $2|\nabla u|^2$ in this metric. Therefore

$$
\mathcal D_2(u)=\|\operatorname{Hess}u\|_{L^2(\nu)}^2+2B(u).
\tag{7}
$$

Combining (5)--(7) gives the exact identity

$$
\boxed{
A(F)+2I(F)
=\mathcal D_2(u)
-s\,\mathbb E_\nu\operatorname{Hess}\mathcal V(V,V)
+2b\,d_u.
}
\tag{8}
$$

For each spatial plaquette, the absolute second derivative is at most four times the sum of squared speeds of its moving links. Each link belongs to four spatial plaquettes. Hence
$|\operatorname{Hess}\mathcal V(V,V)|\le16|V|^2$, and (8) implies

$$
A(F)+2I(F)\le
\mathcal D_2(u)+(16s+2b)B(u).
\tag{9}
$$

No pointwise Hessian estimate for $\log\Omega$ is assumed in this deduction. That Hessian was eliminated using the exact weighted Bochner identity, leaving the derivatives of the specified Poisson solution.

At a fixed cutoff, smooth invariant sources justify the calculation directly. Elliptic regularity for the smooth positive vacuum density on the compact product manifold gives $L^{-1}F\in H^2$ for centered $F\in L^2$. Approximation and continuity of these fixed-cutoff forms extend the identity and inequalities. The constants in that existence argument are not asserted to be uniform. Real and imaginary parts handle complex sources.

## 3. The exact physical-current consequence

The [pinned temporal-score argument](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-score.md) bounds the mixed endpoint-divergence term by Cauchy--Schwarz. It uses positivity of the unprojected temporal-gauge lift on the ambient components. The resulting current cost is at most $2(A+I)$.

Its [clock inequality](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/one-step-current.md) consequently gives

$$
\langle F,(I-S^k)^{-1}F\rangle
\le(1+1/k)A(F)+2I(F)/k.
\tag{10}
$$

By (2) and (9), $A+2I\le C_*kA$. Substitution into (10) cancels the $1/k$ terms and proves (3).

For centered invariant w and a unit centered retained F, Cauchy--Schwarz in the positive energy form gives

$$
|\langle w,F\rangle|
\le\sqrt{\mathcal E_k(w)}
\sqrt{\langle F,(I-S^k)^{-1}F\rangle}
\le\sqrt{1+C_*}\sqrt{\mathcal E_k(w)}.
$$

Taking the supremum over that whole source class yields
$\|Cw\|\le\sqrt{1+C_*}\sqrt{\mathcal E_k(w)}$, which proves (4). Conditional expectation is used as an orthogonal projection; it need not commute with the physical transfer.

## 4. What this adds, and what it does not establish

The criterion makes one possible continuation target explicit: the second derivatives and energy of **all actual retained-source Poisson solutions**, with a stated coefficient and physical-lag normalization. It is compatible with the retained/fine residual interface reviewed by A4, but it assumes direct control of the exact Poisson solutions rather than a construction of trial approximants.

G4's finite-polynomial estimates and the anisotropic region provide examples of controlled fields in their stated scopes. The prescribed-direction average $7\beta/2$ does not imply (2), because a Poisson field selects and changes its direction with the entrance slice. Conversely, failure of this sufficient derivative bound would not refute every current or the physical transfer comparison: the absolute-curvature estimate in (9) can lose cancellation.

The identities and the implication (2)--(4) have been checked internally by the supervisor and a reviewing agent. The missing uniform estimate (2) is not supplied here. Nothing in this criterion identifies a continuum vacuum, controls the independent coarse-return conditions, or proves the Yang--Mills mass gap.
