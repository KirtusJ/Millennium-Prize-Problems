# Optimizing slice divergence currents: exact formula, controls, and limits

**Author:** Kirtus Justus, with ChatGPT research assistance, 28 November 2026 America/Vancouver (29 November UTC). Same-family internal work; no external peer review or empirical data. These abstract algebraic and smooth-manifold controls are explicitly not Wilson models. The reviewing agent produced scratch artifacts; Director B4 incorporated them into this draft after review.

## 1. Main conclusions

Replacing the gradient Poisson field by a general vector field with the same weighted divergence can strictly reduce a score-weighted cost. With
$$
\mathsf B=-\operatorname{div}_\nu,\qquad \mathsf B^*=\nabla,\qquad
L=\mathsf B\mathsf B^*,
$$
and a nonnegative cost tensor H, the regularized minimization has the exact solution
$$
\begin{aligned}
H_\varepsilon&=H+\varepsilon I,\\
A_\varepsilon&=\mathsf B H_\varepsilon^{-1}\mathsf B^*,\\
V_\varepsilon&=H_\varepsilon^{-1}\nabla A_\varepsilon^{-1}F,\\
\inf_{\mathsf BV=F}\langle V,H_\varepsilon V\rangle
&=\langle F,A_\varepsilon^{-1}F\rangle.
\end{aligned}
\tag{1}
$$
The difference from any other admissible current is an exact weighted square. A flat-torus example gives a strict gain from a mean-zero divergence-free correction, so the effect is not confined to adding a constant harmonic flow.

There are two separate limitations. First, the semidefinite limit needs a variational interpretation; substituting the pointwise pseudoinverse of H can give the wrong answer. Second, even the best score cost in this slice-divergence family need not be comparable to the physical inverse transfer. An explicit positive reversible circle kernel has a uniform physical gap while its optimized score cost diverges.

The retained derivative criterion in the existing B4 note has its own necessary condition:
$$
\|C L^{-1}C\|
\le \frac{C_*k}{2+18\beta}.
\tag{2}
$$
This is necessary for that sufficient derivative criterion, not for the physical gap.

## 2. Functional setting and the minimum

Let M be a connected compact smooth manifold without boundary, let $\nu$ have a smooth strictly positive density, and use real centered scalar $L^2(\nu)$ and $L^2(\nu;TM)$. Define $\mathsf B$ as the closed weak weighted divergence operator. Its adjoint is the gradient, and L is the positive weighted Laplacian, inverted on centered functions. At a fixed cutoff L has a positive first nonzero eigenvalue and compact inverse.

Assume H is a bounded measurable self-adjoint nonnegative field of tangent endomorphisms. Smooth H gives the usual smooth elliptic realization; the form argument only needs boundedness. For $\varepsilon>0$,
$$
\varepsilon I\preceq H_\varepsilon\preceq(\|H\|+\varepsilon)I.
$$
The scalar operator $A_\varepsilon$ is defined through the closed form
$$
a_\varepsilon(u,u)=
\int\langle\nabla u,H_\varepsilon^{-1}\nabla u\rangle\,d\nu.
$$
It is coercive on centered $H^1$, so $u_\varepsilon=A_\varepsilon^{-1}F$ exists and $V_\varepsilon=H_\varepsilon^{-1}\nabla u_\varepsilon$ satisfies $\mathsf BV_\varepsilon=F$ weakly.

For any other feasible V, write $Z=V-V_\varepsilon$. Then $\mathsf BZ=0$, and
$$
\langle Z,H_\varepsilon V_\varepsilon\rangle
=\langle Z,\nabla u_\varepsilon\rangle
=\langle\mathsf BZ,u_\varepsilon\rangle=0.
$$
Consequently
$$
\boxed{
\langle V,H_\varepsilon V\rangle
=\langle F,A_\varepsilon^{-1}F\rangle
+\|H_\varepsilon^{1/2}(V-V_\varepsilon)\|^2.
}
\tag{3}
$$
This proves (1) and uniqueness for positive regularization. The equivalent dual formula is
$$
\langle F,A_\varepsilon^{-1}F\rangle
=\sup_{u\in H^1,\ \nu(u)=0}
\left(2\langle F,u\rangle-a_\varepsilon(u,u)\right).
\tag{4}
$$

The ordinary Poisson field $V_{\mathrm g}=\nabla L^{-1}F$ minimizes the **unweighted** norm among currents with divergence F. It need not minimize the H-weighted norm. It is an H-optimizer exactly when $H V_{\mathrm g}$ is a gradient, equivalently its projection onto $\ker\mathsf B$ vanishes. Adding $\varepsilon V_{\mathrm g}$, already a gradient, does not change that stationarity test.

For a compact gauge group preserving $\nu$, the metric and H, averaging a feasible field over the group preserves the divergence F whenever F is invariant. Convexity and equivariance do not increase its cost. Thus regularized optimization may be restricted to gauge-equivariant fields without loss. The unique regularized optimizer is itself equivariant.

For an actual raw score tensor at a fixed finite positive coupling, a strictly positive full-support conditional density makes its tangent covariance positive definite: a nonzero tangent linear mark cannot be constant on the complete configuration space. Smoothness and compactness then give a positive minimum eigenvalue at that fixed cutoff. This supplies existence without regularization there, but no useful lower bound uniform in coupling or volume. Effective score tensors can be degenerate, so the regularized formulation remains useful.

## 3. Strict improvement on a smooth flat torus

Take the flat torus $(\mathbb R/2\pi\mathbb Z)^2$ with normalized Haar measure and
$$
H=\begin{pmatrix}1&0\\0&M\end{pmatrix},\qquad
F(x,y)=\sin(x+y),\qquad \|F\|^2=\frac12.
$$
This is a smooth abstract cost tensor, not an identified Wilson score tensor.

The ordinary gradient field is
$$
V_{\mathrm g}=\frac12(1,1)\cos(x+y).
$$
For $H_\varepsilon=\operatorname{diag}(1+\varepsilon,M+\varepsilon)$, formula (1) gives
$$
V_\varepsilon=
\frac{(M+\varepsilon,\ 1+\varepsilon)}
{M+1+2\varepsilon}\cos(x+y).
$$
Both have negative divergence F. Their difference is
$$
V_\varepsilon-V_{\mathrm g}
=\frac{M-1}{2(M+1+2\varepsilon)}(1,-1)\cos(x+y),
$$
which is divergence-free and has zero spatial mean. It is a genuine solenoidal correction, not a constant harmonic term.

The source-normalized costs are
$$
\frac{I_\varepsilon(V_{\mathrm g})}{\|F\|^2}
=\frac{M+1+2\varepsilon}{4},
\qquad
\frac{I_\varepsilon(V_\varepsilon)}{\|F\|^2}
=\frac{(1+\varepsilon)(M+\varepsilon)}
{M+1+2\varepsilon}.
\tag{5}
$$
Their difference is
$$
\frac{(M-1)^2}{4(M+1+2\varepsilon)}.
$$

For $M=4,\varepsilon=0$,
$$
V_0=(4/5,1/5)\cos(x+y),\qquad
I(V_{\mathrm g})=5/8,\qquad I(V_0)=2/5.
$$
The exact reduction is $9/40$, also equal to the H-energy of the correction. As $M\to\infty$ with $\varepsilon=0$, the ratio of gradient cost to optimal cost is $(M+1)^2/(4M)$, which is unbounded. The optimal normalized cost tends to one while the gradient normalized cost grows like $M/4$.

Global optimality follows from (3), not from restricting the competitor class to a single Fourier mode.

## 4. Semidefinite limits and pseudoinverse pitfalls

Define
$$
m_\varepsilon(F)=\inf_{\mathsf BV=F}
\left(\langle V,HV\rangle+\varepsilon\|V\|^2\right),
\qquad
m_0(F)=\inf_{\mathsf BV=F}\langle V,HV\rangle.
$$
Then
$$
m_\varepsilon(F)\downarrow m_0(F)\quad(\varepsilon\downarrow0).
\tag{6}
$$
The lower inequality is immediate. For any fixed feasible V,
$\limsup_{\varepsilon\downarrow0}m_\varepsilon\le\langle V,HV\rangle$;
taking the infimum proves equality. No attainment assumption is needed.

If the unregularized minimum is attained, the regularized minimizers converge strongly in $L^2$ to the minimum-$L^2$-norm unregularized minimizer. Indeed, comparison with that minimizer bounds their norms; weak compactness, feasibility, weak lower semicontinuity and uniqueness of the minimum-norm point give the result. If the minimum is not attained, the regularized norms must diverge. In either case
$$
\varepsilon\|V_\varepsilon\|^2
\le m_\varepsilon(F)-m_0(F)\longrightarrow0.
$$

### A finite-dimensional pseudoinverse counterexample

Let $\mathsf B=(1,1)$, $F=1$, and $H=\operatorname{diag}(0,1)$. The feasible vector $(1,0)$ has zero cost. However,
$$
\mathsf B H^+\mathsf B^*=1,
$$
so naively writing $m_0=\langle F,(\mathsf B H^+\mathsf B^*)^{-1}F\rangle$ would incorrectly give one. The discarded zero-cost direction carries nonzero divergence.

The correct regularized answer is
$$
m_\varepsilon=\frac{\varepsilon(1+\varepsilon)}{1+2\varepsilon}
\longrightarrow0.
$$
In finite dimensions one can instead quotient by the zero-cost source space
$\mathcal S_0=\mathsf B(\ker H)$. If P projects onto $\mathcal S_0^\perp$, the cost is
$$
\langle PF,(P\mathsf B H^+\mathsf B^*P)^{-1}PF\rangle,
\tag{7}
$$
where the inverse is taken on $\mathcal S_0^\perp$, assuming $\mathsf B$ is onto. An element of $\ker H$ then supplies the missing source component. Formula (7) is a finite-dimensional statement; closed-range issues must not be silently omitted in infinite dimensions.

### Nonattainment can occur without a uniform coercivity bound

As a separate abstract Hilbert example, take vector space $\ell^2$,
$$
\mathsf Bv=\sum_{j\ge1}2^{-j}v_j,\qquad H_{jj}=16^{-j},\qquad F=1.
$$
The single-coordinate feasible field $v^{(j)}=2^j e_j$ has cost $4^{-j}\to0$, but H is injective, so no nonzero field has zero cost. The infimum is zero and is not attained. The ordinary minimum-norm field is $3(2^{-j})_{j\ge1}$, with H-cost $1/7$. This example is not a differential operator on the torus or a Wilson model; it isolates the Hilbert-space limit issue.

## 5. Fixed-cutoff operator convergence does not give family uniformity

Write $T_\varepsilon=A_\varepsilon^{-1}$. For any fixed $\varepsilon_0>0$,
$$
0\preceq T_\varepsilon\preceq(\|H\|+\varepsilon_0)L^{-1},
\qquad 0<\varepsilon\le\varepsilon_0.
\tag{8}
$$
The operators decrease strongly as $\varepsilon\downarrow0$ to a positive operator $T_0$, whose quadratic form is $m_0$. Compactness of $L^{-1}$ upgrades this to
$$
\|T_\varepsilon-T_0\|\longrightarrow0
\tag{9}
$$
at the fixed compact cutoff.

For completeness, choose a finite-rank spectral projection P of $L^{-1}$ with a small tail Q. For $D_\varepsilon=T_\varepsilon-T_0\ge0$, strong convergence makes $PD_\varepsilon P$ tend to zero in norm. Domination (8) makes $QD_\varepsilon Q$ uniformly small. Positivity gives
$$
\|PD_\varepsilon Q\|^2
\le \|PD_\varepsilon P\|\,\|QD_\varepsilon Q\|,
$$
which controls the cross term. This proves (9), even when the minimizing vector field has no unregularized limit.

Uniformity over a refinement family is a different quantifier. In the elementary one-dimensional algebraic family
$$
\mathsf B_l=1/l,\qquad H_l=0,\qquad F=1,\qquad k=1,
$$
the only feasible vector is $V=l$, so
$$
m_{l,\varepsilon}=\varepsilon l^2,\qquad m_{l,0}=0.
$$
Therefore
$$
\sup_l\lim_{\varepsilon\downarrow0}m_{l,\varepsilon}=0,
\qquad
\lim_{\varepsilon\downarrow0}\sup_l m_{l,\varepsilon}=+\infty.
\tag{10}
$$
Here $L_l^{-1}=l^2$ has no uniform bound. This is an abstract algebraic control, not a Wilson construction.

## 6. A genuine circle kernel: optimization still need not track the physical gap

Take the circle with normalized Haar measure and the reversible Markov kernel
$$
p_n(x,y)=1+\epsilon\cos(n(x-y)),
\qquad 0<\epsilon<1,\qquad n\ge2.
\tag{11}
$$
It is smooth, strictly positive, and positive semidefinite. Its Fourier eigenvalues are 1 on constants, $\epsilon/2$ on frequencies $\pm n$, and zero on every other nonzero frequency. Thus its centered operator norm is $\epsilon/2$, uniformly in n, and its centered inverse deficit has norm $1/(1-\epsilon/2)$.

The transfer has exact zero modes. The conclusion concerns its discrete transfer deficit and contraction; no densely defined finite-real-valued Hamiltonian logarithm on those zero modes is asserted.

This is **not** an exponential-dot or Wilson kernel. Its gauge group may be taken trivial, in which case the effective and raw score tensors coincide.

Let $F=\sqrt2\cos x$, so $\|F\|^2=1$ and $S_nF=0$. The exact physical inverse cost is
$$
\langle F,(I-S_n)^{-1}F\rangle=1.
\tag{12}
$$
All one-dimensional slice vector fields with $-V'=F$ have the form
$$
V(x)=-\sqrt2\sin x+c.
$$

The entrance score is
$$
s(x,y)=\partial_x\log p_n
=-\frac{n\epsilon\sin(n(x-y))}{1+\epsilon\cos(n(x-y))}.
$$
Its conditional Fisher variance is independent of x:
$$
H_n=n^2\left(1-\sqrt{1-\epsilon^2}\right).
\tag{13}
$$
To verify the integral, put $z=\cos t$ and use
$$
\frac{\epsilon^2(1-z^2)}{1+\epsilon z}
=1-\epsilon z-\frac{1-\epsilon^2}{1+\epsilon z},
$$
together with
$$
\frac1{2\pi}\int_0^{2\pi}\frac{dt}{1+\epsilon\cos t}
=\frac1{\sqrt{1-\epsilon^2}}.
$$
The latter follows directly by $u=\tan(t/2)$. The integer n changes neither the normalized periodic average nor its domain.

Consequently the raw score cost is
$$
I(V)=H_n(1+c^2),
\qquad \min_{\mathsf BV=F} I(V)=H_n\longrightarrow\infty.
\tag{14}
$$

The exact endpoint-divergence current also remains expensive. With
$b_x=F(x)-V(x)s(x,y)$, $b_y$ its reversal, its half squared norm is
$$
\frac12\mathbb E(b_x-b_y)^2
=1+I(V)-\mathbb E[b_xb_y].
$$
The mixed term is
$$
-\mathbb E[b_xb_y]
=\mathbb E[\partial_x\partial_y\log p_n\,V(x)V(y)].
$$
After multiplying by the pair density, its difference-variable kernel is
$$
r(t)=-p_n''(t)+\frac{p_n'(t)^2}{p_n(t)}.
$$
It has period $2\pi/n$, so its frequency-one Fourier coefficient is zero, while its mean is $H_n$. Thus
$$
-\mathbb E[b_xb_y]=H_nc^2,
$$
and the exact current cost is
$$
\boxed{
\frac12\mathbb E(b_x-b_y)^2
=1+H_n+2H_nc^2,\qquad
\min=1+H_n.
}
\tag{15}
$$
Both appearances of the constant correction matter: one in the raw variance and one in the mixed term.

For $\epsilon=3/5$, the square root is $4/5$, so $H_n=n^2/5$ exactly. The physical centered norm is always $3/10$, yet the optimized score cost and optimized slice-divergence endpoint cost diverge quadratically in n.

This does not contradict the general endpoint-flow variational principle. The unrestricted antisymmetric pair current $j(x,y)=F(x)-F(y)$ already has conditional divergence F because $S_nF=0$, and its cost is exactly one. It lies outside the particular family generated from a single slice vector field with $\mathsf BV=F$. Therefore optimizing that family is not equivalent to optimizing all endpoint flows or determining the physical gap.

In particular, with trivial gauge this is also a negative control for necessity of an optimized effective-score criterion. It is not a counterexample to a Wilson-specific estimate.

## 7. What the retained derivative criterion necessarily demands

The [B4 derivative criterion at df2a84990cbfdfe8e107c116848dc8a64aa64e84](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/df2a84990cbfdfe8e107c116848dc8a64aa64e84/yang-mills/joint-refinement/temporal-score-covariance/continuation-review/source-derivative-criterion.md) uses, on the product of unit-round SU(2) links,
$$
\mathcal D_2(u)=\|\operatorname{Hess}u\|^2+2\|\nabla u\|^2.
$$
Suppose it holds uniformly for all centered retained $F=CF$:
$$
\mathcal D_2(L^{-1}F)+18\beta\|\nabla L^{-1}F\|^2
\le C_*k\|F\|^2.
$$
Nonnegativity of the Hessian square immediately forces
$$
(2+18\beta)\langle F,L^{-1}F\rangle
\le C_*k\|F\|^2.
\tag{16}
$$
Taking the supremum over the retained source space proves (2). In particular, the required retained static inverse energy is $O(k/\beta)$ at growing coupling, not just $O(k)$.

When C does not commute with L, this is a compressed inverse bound, not a spectral gap assertion for an unspecified “retained Laplacian.” If $Le_j=\lambda_j e_j$, positivity also forces
$$
\frac{\|Ce_j\|^2}{\lambda_j}
\le\frac{C_*k}{2+18\beta}
$$
for every centered mode. Low static eigenvalues are compatible with the criterion only when their retained overlaps are sufficiently small.

This condition is necessary for the stated **sufficient derivative criterion**. It is not claimed necessary for the gradient score cost, for an optimized current estimate, or for the physical gap: the preceding sufficient arguments can lose cancellation or restrict the current family.

For comparison, regularized current optimization itself obeys only the elementary lower bound
$$
m_\varepsilon(F)\ge\varepsilon\langle F,L^{-1}F\rangle,
$$
because the ordinary Poisson field has the smallest unweighted norm. A lower bound $H\succeq hI$ similarly gives $m_0\ge h\langle F,L^{-1}F\rangle$. No nonzero h is available for a general degenerate effective tensor.

## 8. Scope of the continuation

The formula (1) replaces a fixed gradient field by a weighted elliptic inverse. It identifies a concrete possible improvement, not a new uniform estimate: control of $C A_\varepsilon^{-1}C$, with the correct source class and refinement quantifiers, remains to be proved.

For raw score tensors, any legitimate smooth slice field with $\mathsf BV=F$ can be inserted into the endpoint-divergence construction; its cost is bounded above by $2(\|F\|^2+I(V))$ by Cauchy–Schwarz. Optimizing I therefore improves an available sufficient bound. For an effective orbit-observation tensor, its physical use is supplied by the separate [conditioned-current divergence construction](construction.md). It cannot be justified solely by the inequality $H_{\mathrm{eff}}\preceq H_{\mathrm{raw}}$.

The finite controls accompanying this note check the exact torus KKT algebra, semidefinite example, regularization-family scaling, and circle normalization at $\epsilon=3/5$. They use rational arithmetic, not empirical data. The manuscript supplies the analytic minimization, compactness, Fourier, and limiting arguments; the finite checks do not certify those universal claims or any Yang–Mills result.

### Executed controls

The [exact script](optimized_current_controls.py) passed **77 explicit requirements** in one bounded run; its [recorded results](optimized_current_controls.results.json) contain all labels and exact rational outputs. The script contains no assertion statements and no floating-point literals. The 2-by-2 weighted minimizers are independently recovered by exact Gaussian elimination on the KKT system before comparison with the closed formulas.

- Script SHA-256: `300c6938e29c97eb3863f547aac24dddc0645be0737ffc51e70beced10512852`.
- Results SHA-256: `1c7f364166246437cdcc05b199e6e31e8d6e7ca333db961c5570b650fe286a29`.

No existing repository checker, numerical vacuum solver, Monte Carlo calculation, or spectral replay was run.
