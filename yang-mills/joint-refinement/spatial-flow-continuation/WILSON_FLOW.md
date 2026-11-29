# Spatial Wilson flow: conditional influence tests and exact obstructions

**Author:** Kirtus Justus, with ChatGPT / Director A4 research assistance.

**Status:** Draft analytical continuation with same-family review. A separate exact finite cochain control is recorded in [VERIFICATION.md](VERIFICATION.md). No Wilson sample or formal proof build was used.

The live target is the bounded entrance observable in
[PR52, pin cea9204e](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/README.md):
apply spatial Wilson flow at physical time $s=R^2/16$ to the entrance links, then form a spatial square of side $R$. Denote this real normalized trace by $F_s$, so $|F_s|\le1$. The response to be controlled is
$$
 {\mathbb E[F_s(Q_R-Q_{2R})]\over|\kappa|},
 \tag{1}
$$
with the original thin square $Q$, one common nonzero thin-loop factor $\kappa$, and the actual periodic Wilson law.

This note does not disprove a nonzero response in (1). It proves that several proposed deterministic influence extensions of the private-link argument fail in the actual spatial Wilson flow. It also gives an exact necessary approximation condition for any successful response.

## 1. Flow normalization and the refinement clock

Use one positively oriented representative of each spatial link, unit-round $SU(2)\simeq S^3$ on every factor, and one unoriented elementary plaquette in
$$
 {\cal S}_3(U)=\sum_{p\ {\rm spatial}}\left(1-\frac12\operatorname{ReTr}U_p\right).
$$
The standard spatial Wilson flow is
$$
 {d\over d\tau}\Phi_\tau(U)=-\nabla_{\rm round}{\cal S}_3(\Phi_\tau(U)),
 \qquad \tau={s\over a^2}.
 \tag{2}
$$
Here (2) is a gradient equation on the product group, not a componentwise additive equation for link matrices.

The normalization follows from Sakai–Sasaki
[2211.15176v2, §II.B, equations (3)–(4)](https://arxiv.org/abs/2211.15176v2)
and Lüscher
[1006.4518v3, equations (1.3)–(1.4), Appendix A](https://arxiv.org/abs/1006.4518v3).
Their generator basis satisfies $\operatorname{tr}(T^aT^b)=-\delta^{ab}/2$.
For SU(2), this basis has round length $1/2$, so its orthonormal metric is four times the round metric. Meanwhile
$S_{\rm spatial\,Wilson}=4{\cal S}_3/g_0^2$.
The factor $g_0^2$ in the flow therefore cancels both this coupling factor and the metric factor, yielding exactly (2).

A fixed physical $s>0$ is a diverging lattice flow time. At the proposed radius,
$$
 \tau=\frac{R^2}{16a^2}.
 \tag{3}
$$
A bound polynomial in $\tau$ and a bound exponential in $\tau$ have radically different refinement consequences. No fixed number of local flow steps is identified here with (3).

PR52 also permits a mesh-specific spatial integrator as a bounded test.
The derivative results below concern the continuous standard flow (2).
No implementation was read, and no stability or convergence claim about
an uninspected finite-step integrator is made.

On a finite lattice the vector field in (2) is smooth on a compact manifold. It generates a smooth diffeomorphism for every finite positive or negative $\tau$. This fact gives neither contraction in the original Gibbs norm nor uniform derivative bounds as $\tau$ increases.

## 2. What exact conditional link integration still gives

Let $A$ be a set of original entrance links such that no plaquette contains two members. Condition on the complete complement $B=A^c$ in the original four-dimensional Wilson law. The links in $A$ are then independent, with translated or inverted one-link densities
$$
 p_i(u_i)\propto e^{k_i q_0},\qquad 0\le k_i\le6\beta.
 \tag{4}
$$
This remains true when the test is $F_s$. What changes is the test's dependence on the selected links.

For a smooth complement variation $D_j$, exact differentiation of the normalized conditional integral gives
$$
 D_j\,\mathbb E_A[F_s\mid B]
 =
 \mathbb E_A[D_jF_s\mid B]
 +\beta\operatorname{Cov}_A
 \left(F_s,D_j\sum_{p:\,p\cap A\ne\varnothing}
                  \frac12\operatorname{ReTr}U_p\ \middle|\ B\right).
 \tag{5}
$$
The first term differentiates the flowed observable itself. The second is the conditional-law score. Neither term is removed by the independence in (4).

There is also a valid, deliberately crude conditional Poincare estimate. Haar measure on unit $S^3$ has gap three. For one density in (4), its maximum/minimum ratio is $e^{2k_i}$. Comparing both sides of Haar Poincare with that density gives a constant at most $e^{2k_i}/3$. Product tensorization yields
$$
 \operatorname{Var}_A(F_s\mid B)
 \le \frac{e^{12\beta}}3
 \sum_{e\in A}
 \mathbb E_A[|\nabla_eF_s|^2\mid B].
 \tag{6}
$$
This is an estimate of the variance remaining when the complement is fixed. It is not a bound on correlation with that complement. A function already measurable on the complement has zero left side while it may retain all of its exterior correlation.

For the raw word in PR53, the selected links occur once in a group product, and its conditional law is a convolution. This special structure produces powers of the one-link Fourier contraction. A flowed contour is a nonlinear function of many original links through the evolving staples. The product conditional law does not turn that function into a raw product or create the same contraction factor.

Thus multiplying a general derivative bound by the raw-word factor $r_*^{|A|}$ has not been justified. Equation (5), not the raw convolution formula, is the relevant exact starting identity.

### A finite but useless deterministic bound

For a product geodesic with link velocities $v_e$, a plaquette trace satisfies
$$
 \left|\frac{d^2}{dt^2}\frac12\operatorname{ReTr}U_p(t)\right|
 \le\left(\sum_{e\in p}|v_e|\right)^2
 \le4\sum_{e\in p}|v_e|^2.
$$
Each spatial link belongs to four spatial plaquettes on a nondegenerate three-dimensional periodic grid. Hence
$$
 \|\operatorname{Hess}{\cal S}_3\|\le16,\qquad
 \|D\Phi_\tau\|\le e^{16\tau}.
 \tag{7}
$$
An embedded $m$-link-per-side square has $4m$ distinct contour links, and its normalized trace obeys $\|\nabla Q\|^2\le4m$. Therefore
$$
 \|\nabla F_s\|^2\le4m e^{32\tau}.
$$
Inserting this in (6) gives only
$$
 \operatorname{Var}_A(F_s\mid B)
 \le \frac{4m}{3}e^{12\beta+32\tau},
 \tag{8}
$$
which is weaker than the trivial bounded-observable estimate in the refinement regime. The following exact examples show that exponential flow sensitivity is not merely an artifact of the coarse constant 16.

## 3. A localized stationary saddle at fixed total spatial action

Let every spatial link be $I$, except one link $e$ set to $-I$. Use a nondegenerate periodic spatial grid, with each side at least three. Exactly four spatial plaquettes contain this link, and all four are $-I$. Thus
$$
 {\cal S}_3(z)=8,
$$
independently of volume.

Every center-valued field is stationary: at a center plaquette, the first derivative of its real trace is zero. Varying just the flipped link in a unit-round Lie direction gives exactly
$$
 {\cal S}_3(z(\theta))=4(1+\cos\theta),
$$
and therefore a Hessian Rayleigh quotient $-4$.

For a general center field let $z_p=\pm1$ denote the plaquette sign and let $d$ be the ordinary colored lattice coboundary from links to plaquettes. In coordinates $U_e=z_e\exp(i\sigma\cdot A_e)$,
$$
 H_z:=\operatorname{Hess}{\cal S}_3(z)
 =d^*\operatorname{diag}(z_p)d.
 \tag{9}
$$
At the one-link saddle, $H_z$ consequently has an eigenvector $v$ with
$$
 \|v\|=1,\qquad H_zv=-\gamma v,\qquad \gamma\ge4.
$$
Since the action is gauge invariant and $z$ is stationary, its Hessian annihilates every infinitesimal gauge direction. Such a negative eigenvector is orthogonal to those directions. It is a non-gauge horizontal tangent direction; no smooth quotient structure is assumed at the center field, whose stabilizer makes the quotient singular.

Along the stationary trajectory,
$$
 D\Phi_\tau(z)=e^{-\tau H_z},\qquad
 \|D\Phi_\tau(z)\|\ge e^{4\tau}.
 \tag{10}
$$
A small geodesic in the direction $v$ has action
$8-\gamma\theta^2/2+O(\theta^3)$, so it starts in
$\{{\cal S}_3\le8\}$. Thus (10) also lower-bounds the Lipschitz constant of the flow restricted to this fixed total-action sublevel. Uniform polynomial or nonexpansive flow-map bounds fail even there.

There is a bounded gauge-invariant observable consequence. Equation (9) gives
$$
 \sum_{p:z_p=-1}|(dv)_p|^2
 -
 \sum_{p:z_p=+1}|(dv)_p|^2=\gamma.
$$
One of the four negative plaquettes has $|(dv)_p|^2\ge\gamma/4$.
For its normalized trace $q_p$, whose first derivative is zero at $z$,
$$
 D^2(q_p\circ\Phi_\tau)(z)[v,v]
 =e^{2\gamma\tau}|(dv)_p|^2
 \ge\frac{\gamma}{4}e^{2\gamma\tau}.
 \tag{11}
$$
The flowed action itself has second variation
$-\gamma e^{2\gamma\tau}$.
The plaquette in (11) has physical side $a$, so (11) is not by itself the claimed obstruction for the fixed-physical-$R$ square.

The initial-action restriction can also be imposed on the complete
four-dimensional normalized Wilson action
${\cal S}_4=\sum_p(1-\operatorname{ReTr}U_p/2)$.
Embed the one-link defect into an otherwise identity four-dimensional
field, with nondegenerate temporal and spatial periods. Six plaquettes
are negative, so ${\cal S}_4(z)=12$. Vary only the entrance spatial
links in the same unit vector $v$. Each temporal face then contains
only one varied spatial edge. The two temporal faces of the defective
link have negative signs; all other such faces have positive signs.
Consequently the temporal Hessian contribution is exactly
$2\|v\|^2-4|v_e|^2$, and
$$
 \operatorname{Hess}{\cal S}_4(z)[v,v]
 =-\gamma+2-4|v_e|^2\le-2.
$$
The same initial geodesic lies in $\{{\cal S}_4\le12\}$ for
sufficiently small nonzero amplitudes. Thus the derivative obstruction
also holds when the initial full configurations are restricted to this
sublevel. No claim is made that spatial flow preserves that sublevel.
This is a bound on normalized ${\cal S}_4$, not a bound independent
of $\beta$ on $\beta{\cal S}_4$, nor a lower probability bound.

## 4. The actual fixed-physical square: even and odd refinements

There are explicit macroscopic-square consequences too. On an even periodic spatial grid define
$$
 z_1(x)=I,\qquad
 z_2(x)=(-1)^{x_1}I,\qquad
 z_3(x)=(-1)^{x_1+x_2}I.
$$
Every spatial plaquette is $-I$. This field is stationary and is a global maximum of ${\cal S}_3$. Here
$$
 H_z=-K,\qquad K=d^*d,\qquad D\Phi_\tau(z)=e^{\tau K}.
$$
Gauge directions have eigenvalue zero. The transverse maximum eigenvalue of $K$ is 12.

For a square $C$ of side $m=R/a$, write
$$
 B_C(v)=\sum_{e\in C}\operatorname{orientation}(e)\,v_e.
$$
Its center holonomy is $z_C=(-1)^{m^2}$, and the exact second variation is
$$
 D^2(Q_C\circ\Phi_\tau)(z)[v,v]
 =-z_C\,|B_C(e^{\tau K}v)|^2.
 \tag{12}
$$
The first derivative of the trace vanishes, which is why a trace-based argument must use (12) or nearby fields rather than infer a nonzero first derivative at the center.

### 4.1 A C² obstruction covering even and dyadic side lengths

Let the spatial volume in sites be $V=N_1N_2N_3$, take the square in the 12 plane, and assume $m<N_1,N_2$. On an even grid choose one color and
$$
 v_1(x)=\cos(2\pi x_2/N_2)(-1)^{x_3},\qquad v_2=v_3=0.
$$
This vector is divergence-free,
$$
 Kv=\lambda v,\quad
 \lambda=4+4\sin^2(\pi/N_2)\ge4,\qquad
 \|v\|^2=V/2.
$$
At a square based at $x_2=x_3=0$,
$$
 B_C(v)=m[1-\cos(2\pi m/N_2)].
$$
For the normalized vector $\widehat v=v/\sqrt{V/2}$, (12) becomes
$$
 D^2(Q_C\circ\Phi_\tau)(z)[\widehat v,\widehat v]
 =
 -z_C\,e^{2\lambda\tau}
 \frac{2m^2[1-\cos(2\pi m/N_2)]^2}{V}.
 \tag{13}
$$
At fixed physical $R,L_1,L_2,L_3$, with $0<R/L_2<1$, the magnitude is at least a positive constant times
$$
 a\,e^{8s/a^2}.
$$
Thus a uniform polynomial C² bound for this very fixed-physical square is false, including along even/dyadic refinements.

A large Hessian alone does not prove a large first-derivative norm for a uniformly bounded family. Equation (13) is only asserted as a C² obstruction.

### 4.2 An exact C¹/Lipschitz obstruction on odd side lengths

On a cubic even grid use the commuting ansatz
$$
 U_j(x)=z_j(x)e^{i\sigma_3 b_j\epsilon_x},
 \qquad \epsilon_x=(-1)^{x_1+x_2+x_3},\qquad
 (b_1,b_2,b_3)=(\theta,-\theta,0).
$$
The ansatz is preserved by the full spatial Wilson flow: the off-Cartan force vanishes and direct differentiation gives
$$
 \dot b_j=2\sum_{\ell\ne j}\sin 2(b_j-b_\ell),\qquad
 \dot\theta=2(\sin4\theta+\sin2\theta)
 =12\theta+O(\theta^3).
 \tag{14}
$$
For every odd $m$, the embedded 12 square satisfies exactly
$$
 Q_C(U(\theta))=-\cos4\theta.
 \tag{15}
$$

Fix $0<\theta_*<\pi/8$. The solution of (14) increases on
$(0,\theta_*]$. Let $\theta_0(\tau)$ be the backward initial value reaching $\theta_*$ at time $\tau$. If
$f(\theta)=2(\sin4\theta+\sin2\theta)$, then
$$
 \tau=\int_{\theta_0}^{\theta_*}\frac{du}{f(u)}.
$$
The difference $1/f(u)-1/(12u)$ is integrable at zero. Hence, for constants depending only on $\theta_*$,
$$
 \theta_0(\tau)\asymp e^{-12\tau}.
$$
The initial product-round distance from $z$ is at most
$\sqrt{2V}\,\theta_0(\tau)$, while the final trace difference is the fixed positive number $1-\cos4\theta_*$. Therefore
$$
 \operatorname{Lip}(Q_C\circ\Phi_\tau)
 \ge c_{\theta_*}\,V^{-1/2}e^{12\tau}.
 \tag{16}
$$
For example choose a fixed ratio $L/R=4$, let $m=R/a$ run through odd integers, and set $N=4m$. This is a valid fixed-volume refinement subsequence, and (16) grows as
$c\,a^{3/2}e^{12s/a^2}$.

This first-derivative conclusion is deliberately restricted to the odd-$m$ ansatz. It has not been promoted to an assertion for G4's potentially dyadic even-$m$ sequence. Equation (13), which is a different C² conclusion, does cover that sequence.

## 5. A full-source norm obstruction under the unflowed measure

Let $\mu$ be the actual entrance-slice marginal at a finite Wilson cutoff. Its density $\rho$ with respect to product Haar is smooth, strictly positive and gauge invariant. Let
$$
 U_\tau f=f\circ\Phi_\tau,\qquad
 r_\tau=\frac{d(\Phi_\tau{}_\#\mu)}{d\mu}.
$$
Change of variables gives
$$
 r_\tau(y)
 =\frac{\rho(\Phi_{-\tau}y)}{\rho(y)}
       |\det D\Phi_{-\tau}(y)|.
 \tag{17}
$$
At a flat field, every spatial plaquette is $I$, the flow is stationary, and
$$
 \operatorname{tr}\operatorname{Hess}{\cal S}_3
 =(3V\text{ links})(3\text{ color directions})(4\text{ incident faces})
 =36V.
$$
The density ratio at that fixed point is one, so
$$
 r_\tau=e^{36V\tau}
 \quad\hbox{on the entire compact flat set}.
 \tag{18}
$$
Consequently $\|U_\tau\|_{L^2(\mu)\to L^2(\mu)}^2\ge e^{36V\tau}$.

The same lower bound holds for centered gauge-invariant source functions after centering the output. Let $P_0$ subtract the $\mu$-mean and put
$A_\delta=\{{\cal S}_3<\delta\}$. The flat set has Haar and $\mu$ measure zero: requiring even one specified plaquette to equal $I$ fixes one otherwise Haar link once its complement is fixed. Compactness and continuity imply
$$
 \sup_{A_\delta}|r_\tau-e^{36V\tau}|\longrightarrow0.
$$
Writing $p_\delta=\mu(A_\delta)$ and
$q_\delta=\mu(\Phi_\tau^{-1}A_\delta)$, one has
$p_\delta\to0$ and $q_\delta/p_\delta\to e^{36V\tau}$. Thus
$$
 \frac{\operatorname{Var}_\mu
       (\mathbf1_{A_\delta}\circ\Phi_\tau)}
      {\operatorname{Var}_\mu(\mathbf1_{A_\delta})}
 \longrightarrow e^{36V\tau},
$$
and
$$
 \boxed{\quad
 \|P_0U_\tau P_0\|_{L^2_{0,\rm inv}(\mu)\to L^2_{0,\rm inv}(\mu)}^2
 \ge e^{36V\tau}.
 \quad}
 \tag{19}
$$

This is a failure of contraction when both spaces are measured using the original, unflowed $\mu$. With the correct pushed-forward measure,
$$
 U_\tau:L^2(\Phi_\tau{}_\#\mu)\longrightarrow L^2(\mu)
$$
is unitary. Since the flow is bijective, the entire flowed configuration generates the same sigma-field as the original configuration. Correctly conjugating a physical temporal operator preserves its spectrum and norms.

Equation (19) therefore does not prove a temporal gap failure or decide the response of the one bounded flowed square. It rules out silently transferring full-source estimates through the flow while retaining the wrong source measure.

## 6. A necessary L² separation from private-word observations

There is a direct normalized extension of PR53 that does not need a flow derivative bound.

Let
$$
 X=\frac{Q_R-Q_{2R}}{|\kappa|}.
$$
Use a compatible even temporal lattice period $T/a$, even $R/a$, and $T\ge7R$. Place the two intermediate seams at $R/2$ and $R/2+T/2$, and call their complete spatial-data sigma-field ${\cal S}$. The entrance and both target insertions lie in opposite open halves. The actual Wilson disintegration and reflection give
$$
 J_{\rm mid}:=\|\mathbb E[X\mid{\cal S}]\|_2^2
 =\frac{C(R)+C(3R)-2C(2R)}{|\kappa|^2}.
$$
Positivity and monotonicity of the thermal covariance at these lags imply
$$
 0\le J_{\rm mid}\le\Delta\le H(R),
 \qquad H(R)=C(R)/|\kappa|^2.
 \tag{20}
$$
Both intermediate seams remain in the conditional law.

Let ${\cal H}$ be any admissible private-word observation from
[PR53, pin 37d16350, PRIVATE_ARCS §§6–9](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/37d16350ea10f35512b684bad2a05459a0db0d0b/yang-mills/joint-refinement/continuum-disproof/PRIVATE_ARCS.md).
Its conditional-density estimate gives
$$
 \|\mathbb E[g\mid{\cal S}]\|_2
 \le\sqrt{\gamma(\eta)}\,\|g\|_2,\qquad
 \gamma(\eta)=\frac{\eta^2}{1-\eta},
 \tag{21}
$$
for centered ${\cal H}$-measurable $g$. These seams belong to its allowed exterior.

For any centered entrance observable $F$, including the centered flowed square, decompose
$$
 g=P_{\cal H}F,\qquad r=F-g.
$$
Conditional independence across the two halves, (20), (21), and ordinary conditional-expectation contraction prove
$$
 \boxed{
 |\mathbb E[FX]|
 \le\sqrt{H(R)}
 \left(\sqrt{\gamma(\eta)}\,\|P_{\cal H}F\|_2
       +\|F-P_{\cal H}F\|_2\right).
 }
 \tag{22}
$$
For $|F_s|\le1$, its centered variance is at most one.

For the centered bounded flowed-square family, if $\eta\to0$,
$H(R)\le B$, and the normalized population response stays at least
$\delta>0$, (22) forces
$$
 \liminf\|F-P_{\cal H}F\|_2\ge\delta/\sqrt B.
 \tag{23}
$$
Conversely, proving that the flowed square is approximable in the actual slice L² norm by such private-word observables would exclude its response route under the stated mirror upper bound.
For an unrestricted family of centered probes, the corresponding
additional hypothesis is
$\sqrt{\gamma(\eta)}\,\|P_{\cal H}F\|_2\to0$;
$\eta\to0$ alone does not control probes whose norm grows.

There is no factor $1/|\kappa|$ multiplying the approximation error in (22): the conditional mirror norm was bounded before taking Cauchy–Schwarz. A crude estimate using the ordinary variance of $X$ would lose this property.

For ultraviolet-first limits, a torus-dependent finite upper bound on $H(R)$ suffices to conclude zero response at each fixed torus if the approximation error tends to zero there. A subsequent limit of those zeros remains zero. A uniform positive lower bound such as (23) across all volumes additionally requires control of the corresponding $B$'s.

No such private-word L² approximation for the genuinely flowed observable has been proved. Small individual link derivatives alone do not establish it, and the deterministic bounds above cannot supply it.

### Same-law probe matching needs no inverse-kappa accuracy

More generally, suppose $F$ and $\widetilde F$ are measurable on
the same original two seams ${\cal S}_0$ at $0,T/2$, and put
$X_{d,h}=(Q_d-Q_{d+h})/|\kappa|$. Use PR52's compatible lags
$d\ge R/2$, $h=nR$, $4d+3h\le T$. Its actual Wilson
disintegration gives
$$
 \|\mathbb E[X_{d,h}\mid{\cal S}_0]\|_2^2
 =J(d,h)/|\kappa|^2\le n\Delta.
$$
Since $\mathbb EX_{d,h}=0$, Cauchy–Schwarz gives the exact matching estimate
$$
 \left|\mathbb E[(F-\widetilde F)X_{d,h}]\right|
 \le\|(F-\widetilde F)^\circ\|_2
       \sqrt{J(d,h)/|\kappa|^2}
 \le\sqrt{n\Delta}\,\|(F-\widetilde F)^\circ\|_2.
 \tag{24}
$$
The circle denotes centering in this same finite-cutoff thermal law.
For bounded $n$ and $H(R)\le B_{\rm torus}$, ordinary L²
probe matching therefore suffices to match the normalized responses in
the fixed-torus ultraviolet limit. The error need not be
$o(|\kappa|)$. A torus-dependent finite $B_{\rm torus}$ is
enough for equality of the inner limits before taking an outer limit.
This is a same-law statement with the same target and normalization;
it neither constructs a cross-lattice coupling nor proves convergence
of a proposed numerical flow integrator.

## 7. Gibbs support and the exact limit of these disproofs

Every neighborhood of the displayed saddle configurations has positive probability at every fixed finite Wilson cutoff and finite $\beta$, because the original Gibbs density and its slice marginal are strictly positive. This makes them legitimate counterexamples to uniform-over-configuration derivative assertions.

The configurations themselves have probability zero. The neighborhoods on which a prescribed large derivative persists can shrink with the flow time and the number of links. Neither the stationary-point calculation nor the localized total-action value provides a uniform lower bound on their probability, a controlled signed contribution to (1), or an estimate after division by $\kappa$. The all-negative field also has an extensive action cost. The localized saddle removes that particular objection to an action-sublevel derivative bound, but does not remove the probabilistic and normalization problems.

The completed and failed attacks are therefore distinct:

- Global nonexpansive or polynomial flow-map sensitivity is false, even on ${\cal S}_3\le8$.
- Uniform polynomial C² bounds for the actual fixed-physical square are false on even/dyadic refinements; an explicit C¹ bound also fails on the stated odd-side subsequence.
- Contraction of every centered invariant source under flow in the unchanged Gibbs L² norm is false.
- Raw-word convolution contraction does not automatically apply to a flowed contour. The exact conditional variance and differentiation formulas do not supply the missing exterior-correlation estimate.
- A genuine L² approximation by private-word observations would exclude the proposed response, with the correct one-$\kappa$ normalization. That approximation remains unproved.
- None of these results establishes that G4's actual normalized population response vanishes, that the centered continuum square is null, or that a continuum Yang–Mills theory or mass gap is impossible.

The remaining positive or negative result must concern the actual Gibbs population, its two-seam normalization, and the fixed-physical flowed observation. A heat-flow analogy or a finite set of favorable configurations does not settle that question.
