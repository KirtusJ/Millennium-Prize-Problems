# The source-normalized Poisson current cost

## 1. Preserve the current and its law

At a finite spatial cutoff and $\beta\ge0$, let $\nu=\Psi^2dx$ be the actual isotropic Wilson vacuum and $L_\nu=-\operatorname{div}_\nu\nabla$. For an admissible real invariant trial $v$, use G4's aligned joint endpoint density $p(x,y)$, its reversible physical transfer $S_1$ on invariants, and
$$
b_x=-p^{-1}\operatorname{div}_x(p\nabla v(x)),\qquad
b_y=\text{the time-reversed endpoint expression},\qquad J_v=b_x-b_y.
$$
The current construction at the locked G4 source gives
$$
\langle w,L_\nu v\rangle
=\tfrac12\mathbb E[(w(X)-w(Y))J_v].
\tag{1}
$$
Its exact cost is
$$
\tfrac12\mathbb E J_v^2
=A_v+I_v+\beta R_v,
\tag{2}
$$
where
$$
\begin{aligned}
A_v&=\|L_\nu v\|_\nu^2,&
B_v&=\mathbb E_\nu|\nabla v|^2,\\
I_v&=\mathbb E_\nu\operatorname{Var}(\beta\nabla v(X)\cdot\widetilde Y\mid X),&
R_v&=\sum_{e,i}\langle(\nabla v)_e^i,
S_{\mathrm{lift}}(\nabla v)_e^i\rangle_\nu.
\end{aligned}
$$
Here $\widetilde Y$ is transported into the common frame at $X$. The individual ambient gradient components use the **unprojected common-temporal-gauge Doob lift** $S_{\mathrm{lift}}$; they are not individually gauge-invariant functions. Positivity and contractivity of this lift imply $0\le R_v\le B_v$.

The source references are G4's [temporal-score.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cc9348b84fe28ff514a2465d8d50e5d6781836ba/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-score.md), [one-step-current.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cc9348b84fe28ff514a2465d8d50e5d6781836ba/yang-mills/joint-refinement/tree-coarse-decorrelation/one-step-current.md), and the [vacuum-moments note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cc9348b84fe28ff514a2465d8d50e5d6781836ba/yang-mills/joint-refinement/tree-coarse-decorrelation/vacuum-moments/README.md), together with B4's scoped review at the pin in [sources.json](sources.json). This section uses their current identity; it does not import a bound proved only for a particular shape into the whole source class.

By Cauchy–Schwarz in (1), using
$\tfrac12\mathbb E|w(X)-w(Y)|^2=\mathcal E_1(w)$,
$$
\|L_\nu v\|_{D_1,*}^2
\le A_v+I_v+\beta R_v
\le A_v+I_v+\beta B_v.
\tag{3}
$$
The factors of $1/2$ in the energy and current cost cancel in this dual bound. Initial smooth-trial identities extend only where the displayed divergence and current have the stated $L^2$ limits.

There is also a bound that avoids a separate gradient-energy estimate. The two endpoint divergences have the same second moment $A_v+I_v$. Cauchy–Schwarz therefore gives $\beta R_v=-\mathbb E[b_xb_y]\le A_v+I_v$, so
$$
A_v+I_v\le\tfrac12\mathbb E J_v^2\le2(A_v+I_v).
\tag{3a}
$$
This is G4's score-only route, explicitly stated in temporal-score.md. In particular, requiring control of $\beta B_v$ would be an additional sufficient condition, not a necessary part of that route.

## 2. Physical lag and exact Poisson solutions

For $0\le s<1$ and an integer $k\ge1$,
$$
\frac1{1-s^k}\le1-\frac1k+\frac1{k(1-s)}.
\tag{4}
$$
Indeed $\sum_{j=0}^{k-1}s^j\ge ks^{k-1}$, and hence
$$
\frac1{1-s^k}-1
=\frac{s^k}{(1-s)\sum_{j=0}^{k-1}s^j}
\le\frac{s}{k(1-s)}.
$$
The case $s=0$ follows directly. On the energy-dual domain, spectral calculus and (3) therefore give
$$
\boxed{\quad
\|L_\nu v\|_{D_k,*}^2
\le A_v+\frac{I_v+\beta R_v}{k}
\le A_v+\frac{\min\{I_v+\beta B_v,\ A_v+2I_v\}}{k}.
\quad}
\tag{5}
$$
The slightly weaker bound with an additional $A_v/k$ is unnecessary. Equation (4) is already used in G4's one-step-current note; the improvement is not claimed as a new scalar inequality.

For centered invariant $h$, take the exact Poisson solution $v=L_\nu^{-1}h$ at the finite cutoff. The smooth positive density on the connected compact product has only constants in the generator's kernel; its inverse on the centered space exists at this fixed cutoff. For general $L^2$ $h$, this notation uses the selfadjoint inverse and an admissible extension of (1)–(3). It supplies no uniform estimate by itself.

Now $A_v=\|h\|^2$, so
$$
\|h\|_{D_k,*}^2
\le\|h\|^2+
\frac{\min\{I_v+\beta B_v,\ \|h\|^2+2I_v\}}k,
\qquad v=L_\nu^{-1}h.
\tag{6}
$$
For unit retained sources, a uniform bound on $I_v/k$ alone is sufficient for the interface with $\rho=d=0$, giving $1+1/k+2I_v/k$ on the right. The alternative $1+(I_v+\beta B_v)/k$ can be smaller. The normalization is by the **original source norm**, not by $B_v$, $A_v+2I_v$, the size of a selected tangent direction, or a finite-dimensional coefficient norm.

For approximate trials $v_h$, (5) supplies a possible value of $a$:
$$
a^2:= \sup_{\substack{h=Ch\\\|h\|=1}}
\left[A_{v_h}+
\frac{\min\{I_{v_h}+\beta B_{v_h},\ A_{v_h}+2I_{v_h}\}}k\right]
\tag{7}
$$
whenever this right side is finite. The supremum of the actual energy-dual norms squared is at most the displayed budget; any larger value of $a$ also suffices. The coarse residual $\rho$ and the fine residual cost $d$ still require their own estimates. A known $A_g+2I_g\le R B_g$ for one specified $g$ applies to that $g$, not to an arbitrary $v_h$.

## 3. A precise sufficient operator target

Use a fixed invariant orthonormal body frame on each link to record the tangent quadratic form of the raw score as a positive matrix $\mathsf H_{\mathrm{raw}}(x)$:
$$
V(x)^*\mathsf H_{\mathrm{raw}}(x)V(x)
=\operatorname{Var}(\beta V(x)\cdot\widetilde Y\mid X=x).
\tag{8}
$$
Thus $\mathsf H_{\mathrm{raw}}$ already includes the two powers of $\beta$ from the score. The body-frame coefficients and their ambient tangent representatives have equal pointwise norm. The frame in (8) only describes the local quadratic form; it does not change the ambient-component lift used in (2).

Let
$$
\mathcal A=\nabla L_\nu^{-1}C:
\mathcal H\longrightarrow L^2(\nu;TQ).
$$
At a fixed cutoff the relevant maps are bounded: the generator has a positive centered gap, and the finite-dimensional score covariance is bounded. The score-only all-source target is
$$
T_k=\frac1k
\left\|\mathsf H_{\mathrm{raw}}^{1/2}
\,\nabla L_\nu^{-1}C\right\|^2.
\tag{9a}
$$
From (6),
$$
\|D_k^{-1/2}C\|^2\le1+\frac1k+2T_k,\qquad
C\le(1+1/k+2T_k)D_k.
\tag{10a}
$$
An alternative potentially tighter sufficient budget is
$$
M_k=\frac1k
\left\|(\mathsf H_{\mathrm{raw}}+\beta I)^{1/2}
\,\nabla L_\nu^{-1}C\right\|^2<\infty,
\tag{9}
$$
where both operator norms are from the original vacuum source space to the $L^2$ tangent-field space. Then
$$
\|D_k^{-1/2}C\|^2\le1+M_k,\qquad
C\le(1+M_k)D_k.
\tag{10}
$$
For a refinement family, a uniform bound on $T_{k_\ell}$ in the actual regulator-dependent vacuum is sufficient; a uniform bound on $M_{k_\ell}$ is another sufficient route. Neither is proved here.

For unit sources, (3a) shows that a uniform bound on $I_v/k$ is also necessary for the **cost of this particular raw Poisson current divided by $k$** to stay bounded. These estimates do not make it a necessary condition for a physical gap: another current may realize the same divergence with a smaller cost, and the actual energy-dual norm can be smaller than this current's cost. A divergent current cost alone does not prove a vanishing physical gap.

The two pieces of (9) are
$$
\|\mathsf H_{\mathrm{raw}}^{1/2}\mathcal A\|^2
\quad\text{and}\quad
\beta\|\mathcal A\|^2,
$$
whose sum is an upper bound on the squared norm in (9), not necessarily an equality of operator norms. The gradient piece satisfies
$$
\mathcal A^*\mathcal A=CL_\nu^{-1}C
\tag{11}
$$
on the centered source space, by the generator's Dirichlet form. The score piece retains the correlation of the selected Poisson gradient with the score matrix. Equation (9) is a concrete missing estimate, not a proof that current methods can deliver it.

Keeping the exact $R_v$ instead of bounding it by $B_v$ can reduce the budget. Any such improvement must preserve the common-frame lift and its domain; separately projecting the gradient components changes the current calculation.

## 4. Predetermined directions and selected directions

Suppose an estimate in the fixed body frame has been established of the form
$$
\mathbb E_\nu\mathsf H_{\mathrm{raw}}(X)
\le c\beta I.
\tag{12}
$$
It controls each deterministic direction $u$ through
$\mathbb E[u^*\mathsf H_{\mathrm{raw}}u]\le c\beta|u|^2$.
For a configuration-dependent field $V(X)=\nabla L_\nu^{-1}h(X)$, however,
$$
\begin{aligned}
I_v
&=\mathbb E[V^*\overline{\mathsf H}V]
 +\mathbb E[V^*(\mathsf H_{\mathrm{raw}}-\overline{\mathsf H})V],\\
\overline{\mathsf H}&=\mathbb E\mathsf H_{\mathrm{raw}}.
\end{aligned}
\tag{13}
$$
The first term is at most $c\beta B_v$; (12) gives no bound on the second term. Positivity of the original matrix does not force that correlation term to be nonpositive.

A minimal logical example is $X$ uniform on $\{1,\ldots,p\}$,
$$
\mathsf H(X)=p\,e_Xe_X^*,\qquad V(X)=e_X.
$$
Then $\mathbb E\mathsf H=I$ and $\mathbb E|V|^2=1$, but
$\mathbb E[V^*\mathsf H V]=p$. For a dimension-independent version, take a scalar matrix equal to $1/q$ on an event of probability $q$ and zero elsewhere, and $V=q^{-1/2}$ on that event and zero elsewhere. Again $\mathbb E\mathsf H=\mathbb E|V|^2=1$, while the selected cost is $1/q$.

These examples refute the generic implication from an averaged matrix to a selected-field bound. They are **not** Wilson measures, admissible Poisson-gradient counterexamples, or obstructions to a more specific argument using gradient regularity and source normalization. Precisely those extra structures could control the second term of (13).

G4's subsequent [PR44 note at c4c8478e5489b827c7e6214de20068e5ef56fd18](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/README.md) deposits the $7\beta/2$ predetermined-direction statement and a useful conditional amplitude inequality. That note was read for this selection question; the cycle, anisotropic and plaquette-family proofs were not audited here.

In its notation, fix a block of links and choose a body-frame direction $a$ supported in that block using only the exterior. For a smooth real amplitude $A(X)$, its conditional estimate is
$$
\mathbb E[A^2J_X(a)\mid\mathrm{ext}]
\le(b+8s)|a|^2\mathbb E[A^2\mid\mathrm{ext}]
+\tfrac12\mathbb E[(D_aA)^2\mid\mathrm{ext}],
\tag{14}
$$
where $b,s$ are the temporal and spatial couplings. At the isotropic value $b=s=\beta$, the first coefficient is $9\beta$. Here $J_X(a)$ denotes the raw variance in that new note, not the differently named conditional-mean covariance in G4's older temporal-score.md.

The square-completion step can be checked directly. With $p=\Psi^2$ the density relative to product Haar and the exterior fixed, $D_a$ has zero Haar divergence. Therefore
$$
\tfrac12\mathbb E[A^2D_a^2\log p\mid\mathrm{ext}]
=\tfrac12\mathbb E[(D_aA)^2
 -(A D_a\log p+D_aA)^2\mid\mathrm{ext}].
$$
Using $|D_a^2V|\le16|a|^2$ for the spatial plaquette action and the unit temporal dot-product bound gives (14). This controls amplitude selection along an exterior-selected direction and explicitly charges its derivative. It does not remove the cost of a general Poisson field whose direction also depends on its active links. A uniform conversion of that additional structure into (9a), on the full source class, remains the task.

## 5. Boundaries for the next handoff

The actionable target is either the full approximate-trial package of [INTERFACE.md](INTERFACE.md), including its fine residual, or a uniform source-normalized estimate such as (9a) for the actual full-$P_1$ isotropic vacuum at the prescribed physical lag. Equation (9) is an alternative budget. Pointwise control of every tangent direction is sufficient for some parts of this route but stronger than necessary.

B4's antipodal cycle covariance and G4's cycle Poisson result concern their stated cycle model; a result there is not automatically a theorem for the cubic isotropic vacuum. G4's anisotropic lane must retain its spatial-coupling range. The raw current variance in (2) also cannot be replaced by the orbit-effective variance solely from an invariant-observable prediction inequality. Such a replacement would need a current with the required divergence and a separately proved cost identity.

All of these boundaries leave genuine work open. This handoff specifies its exact mathematical target and prevents several invalid shortcuts; it does not establish a new weak-coupling estimate or a continuum mass gap.
