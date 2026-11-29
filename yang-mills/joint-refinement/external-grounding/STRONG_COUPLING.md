# A normalized strong-coupling benchmark

Director A4 · 28 November 2026 · analytical derivation for review

This is a small-\(\beta\) benchmark for the ordinary four-dimensional SU(2)
Wilson theory in the conventions of [PR41](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/41).
It reproduces a familiar strong-coupling conclusion with explicit constants.
Its purpose is to connect the conditional-score calculation to a regime in
which the missing probability inequalities can actually be proved.

For the unit-round metric on each quaternion sphere, put

\[
 \kappa_\beta=2-24\beta.
\]

On periodic spatial lattices of side at least three, for
\(0<\beta<1/12\), the argument below gives

\[
 \operatorname{Cov}_{\mu_x}(Y)\preceq \kappa_\beta^{-1}I,
 \qquad
 \|K\|_{L^2_0(\nu)\cap\mathrm{Inv}}
 \leq q_\beta:=\frac{\beta}{\sqrt{\kappa_\beta^2+\beta^2}}<1. \tag{1}
\]

Here \(\mu_x\) is the aligned **vacuum** next-slice law, \(\nu\) the
vacuum slice law, and \(K\) the normalized physical transfer operator in
its vacuum representation. The constants do not depend on the spatial
side. The proof first takes the time-circle limit at each fixed spatial
lattice. It supplies neither a useful bound at the pilot's couplings
\(\beta=1,3.5\) nor an estimate on a nonlinear coarse-field fibre.

## 1. Action, metric, and the external comparison

Write a link as a unit quaternion, or its equivalent SU(2) matrix. Use
normalized product Haar measure and the Wilson density

\[
 d\mathbb P_\beta(U)=Z^{-1}e^{S_\beta(U)}dU,
 \qquad S_\beta(U)=\beta\sum_{p\in\mathcal P^+}
 \tfrac12\operatorname{ReTr}(U_p), \tag{2}
\]

with one orientation of each elementary square. Every active link of the
four-dimensional periodic lattice belongs to six such squares. All
periodic side lengths used in the argument are at least three, so a
plaquette has four distinct link variables.

[Shen–Zhu–Zhu, arXiv:2204.12737v1](https://arxiv.org/pdf/2204.12737v1),
equations (1.1)–(1.3), (2.3), Lemma 4.1 and Corollary 4.4, use
\(S=n_c b\sum_p\operatorname{ReTr}(U_p)\) and the Hilbert–Schmidt metric.
For SU(2), \(\beta=4b\) and \(g_{\rm HS}=2g_{\rm round}\).
Their sufficient condition in four dimensions is therefore
\(|\beta|<1/12\). Their curvature constant is \(1-12|\beta|\) in
Hilbert–Schmidt units, giving the round-metric Poincaré constant
\([2-24|\beta|]^{-1}\). The source's \(n_c\) is the matrix size, not a
lattice side. This normalization agrees with the direct calculation next.

The extensions to a pinned slice and a single removed temporal layer are
proved here; they are not quoted as the statement of that paper.

## 2. Curvature with frozen coordinates

Let \(v_e\) be tangent velocities in the unit-round metric, and follow a
product geodesic. For a plaquette function
\(s_p=\operatorname{ReTr}(U_p)/2\), multiplication of unit quaternions
preserves norms. Differentiating twice gives four diagonal terms bounded
by \(|v_e|^2\), and the mixed terms are bounded by
\(2|v_e||v_f|\). Thus

\[
 |\operatorname{Hess}s_p(v,v)|
 \leq\left(\sum_{e\in p}|v_e|\right)^2
 \leq4\sum_{e\in p}|v_e|^2.
\]

Inverting a link preserves its geodesic speed, so the bound includes the
inversely oriented factors. Summing the plaquettes and using incidence
six gives

\[
 |\operatorname{Hess}S_\beta(v,v)|\leq24\beta\|v\|^2.
\]

Fixing any collection of link variables simply sets their velocities to
zero. The remaining space is still a product of round three-spheres.
Its Ricci tensor is twice its metric, and hence

\[
 \operatorname{Ric}-\operatorname{Hess}S_\beta
 \succeq\kappa_\beta g. \tag{3}
\]

For positive \(\kappa_\beta\), the Bakry–Émery criterion gives

\[
 \operatorname{Var}(f)\leq\kappa_\beta^{-1}
       \mathbb E|\nabla f|^2. \tag{4}
\]

This is a bound for a positive smooth density on the entire remaining
product manifold. It does not condition on holonomies, a nonlinear block
map, a topological sector, or a hard small-field cutoff.

## 3. Pinning a slice and aligning its first temporal layer

Use a time circle of length \(M\geq3\). Fix the spatial links at time
zero to \(X=x\); call the spatial links at time one \(Y\), and the
temporal links from zero to one \(\tau_0(v)\).

Use the link transformation convention
\(U_{vw}\mapsto h_vU_{vw}h_w^{-1}\). Make a change of integration
variables with \(h=1\) on every slice except slice one and
\(h_1(v)=\tau_0(v)\). The first temporal links become the identity and
the adjacent spatial links become

\[
 Y'_{vw}=\tau_0(v)Y_{vw}\tau_0(w)^{-1}.
\]

The outgoing temporal links from slice one are transformed as well.
Conditional on \(\tau_0\), left and right multiplication preserve the
product Haar measure of all other integration variables. Gauge invariance
of every plaquette leaves precisely the Wilson action evaluated with
\(X=x\) and the first temporal links fixed to the identity. Integration
over the now absent \(\tau_0\) variables is one.

All other temporal links are retained, including the return seam. This
change removes one temporal layer; it does not set all periodic temporal
links to the identity or discard their holonomy.

Apply (3)–(4) to this remaining product of link groups. A function of
\(Y'\) alone has gradient only in those coordinate directions. Its
marginal law therefore satisfies (4), uniformly in \(x,M\), and the
spatial side. In particular, for any ambient vector \(a\),

\[
 \operatorname{Var}(a\cdot Y')\leq
 \kappa_\beta^{-1}\mathbb E\sum_e
       |(I-Y'_eY_e'{}^\top)a_e|^2
 \leq\kappa_\beta^{-1}|a|^2. \tag{5}
\]

The ordinary unpinned circle likewise satisfies (4). Its one-slice
marginal inherits the same constant without any gauge change.

## 4. Passing to the vacuum laws

Let \(\Pi\) average the spatial vertex gauge group and write

\[
 T_0(x,y)=W(x)e^{\beta\langle x,y\rangle}W(y),
 \qquad T=T_0\Pi=\Pi T_0,
 \qquad W(x)=e^{(\beta/2)\sum_{p\ {\rm spatial}}s_p(x)}.
\]

Let \(T\Psi=\lambda_0\Psi\), with \(\Psi>0\), invariant, and
\(\int\Psi^2=1\). The exact aligned marginal on the pinned circle is

\[
 \mu_{M,x}(dy)=
 \frac{T_0(x,y)T^{M-1}(y,x)}{T^M(x,x)}dy. \tag{6}
\]

The unpinned slice density is
\(T^M(x,x)/\operatorname{Tr}(T^M)\). At fixed spatial lattice and
positive coupling the smooth compact positive kernel has a simple
positive top eigenfunction. Its normalized powers converge to
\(\Psi\otimes\Psi\); endpoint smoothing gives uniform kernel
convergence. Consequently the two marginal laws converge to

\[
 \nu(dx)=\Psi(x)^2dx,
 \qquad
 \mu_x(dy)=\frac{e^{\beta\langle x,y\rangle}W(y)\Psi(y)}
 {\int e^{\beta\langle x,z\rangle}W(z)\Psi(z)dz}\,dy. \tag{7}
\]

The finite-circle identity and fixed-cutoff power limit are written out
in [PR41 at its retained commit](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f04617fc041a9cdbccc7a30022acbd7e3ac789d4/yang-mills/joint-refinement/gauge-score-calibration/README.md).
Equation (6) retains the Gauss seam; a fully gauge-fixed periodic trace
is not substituted for it.

Pass (4) and (5) to the limit for each fixed smooth test function. Since
their constants were independent of \(M\) and the spatial side, this
proves the vacuum Poincaré inequality and the first assertion of (1).
No uniform rate in \(M\) is needed for this limiting argument. It does
not provide a finite-period approximation error for any Monte Carlo run.

## 5. The physical transfer bound

For a smooth invariant function \(g\),

\[
 Kg(x)=\int g(y)\mu_x(dy),\qquad
 D_vKg(x)=\beta\operatorname{Cov}_{\mu_x}(g(Y),v\cdot Y).
\]

The covariance inequality and (5) imply

\[
 |\nabla Kg(x)|^2\leq
 \frac{\beta^2}{\kappa_\beta}\operatorname{Var}_{\mu_x}(g).
\]

Use the vacuum Poincaré inequality once, followed by stationarity and
the conditional-variance identity:

\[
 \operatorname{Var}_\nu(Kg)
 \leq\frac{\beta^2}{\kappa_\beta^2}
 \bigl[\operatorname{Var}_\nu(g)-\operatorname{Var}_\nu(Kg)\bigr].
\]

Rearrangement gives (1). Smooth invariant functions are dense in the
invariant \(L^2(\nu)\) space, so the bound extends there. The physical
transfer is self-adjoint and positive. With temporal lattice spacing
\(a\), its Hamiltonian on the physical space thus obeys

\[
 H=-a^{-1}\log(T/\lambda_0),\qquad
 \inf\operatorname{spec}(H|_{\Omega^\perp})
 \geq -a^{-1}\log q_\beta. \tag{8}
\]

This is a lattice strong-coupling lower bound. At \(\beta=0\), the
variance statements remain valid and the normalized transfer collapses
to its vacuum projection; the logarithmic Hamiltonian statement above
was deliberately restricted to positive \(\beta\).
Here \(\Omega\) is \(\Psi\) in the Haar representation and the constant
function \(1\) in the vacuum representation.

Some exact parameter checks make the scale of the claim explicit:

| Wilson \(\beta\) | \(\kappa_\beta\) | Upper bound \(q_\beta^2\) |
|---|---:|---:|
| \(1/48\) | \(3/2\) | \(1/5185\) |
| \(1/24\) | \(1\) | \(1/577\) |
| \(1/16\) | \(1/2\) | \(1/65\) |
| \(1/12\) | \(0\) | Criterion unavailable |
| \(1\) or \(3.5\) | Negative | Criterion unavailable |

## 6. What this resolves and what it leaves open

This supplies an externally normalized control regime for the exact
score argument, including the aligned law rather than untransported
link coordinates. Orbit conditioning can only reduce its score
covariance, so the same upper bound also applies after that reduction.

It does not produce the matrix weight on a coarse-field fibre required
by the weak-coupling program. Those fibres need not be coordinate
products; the restriction argument in section 2 does not apply to them.
It also does not control the essential supremum of the effective score
as \(\beta\to\infty\).

A coupling path with \(\beta(a)/\log(1/a)\to c>0\) eventually leaves
this bounded interval. Thus (8) cannot be substituted into the claimed
continuum Wilson family merely by sending \(a\) to zero. Identification
of a nontrivial continuum theory, agreement of its vacuum and local
fields with the lattice family under study, and a positive finite
physical gap remain separate tasks.
