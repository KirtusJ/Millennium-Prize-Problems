# A smooth rare-tail countermodel to uniform-source transfer

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. **Session:** Director A4; ChatGPT GPT-6 Astra Pro.

**Status:** Internal analytical disproof of a stronger continuation principle.
It is not a counterexample to the exactly jointly Gaussian theorem at
[B4 pin 497370dc96ae1397dd3603ae38d35b97eb060dbd](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/497370dc96ae1397dd3603ae38d35b97eb060dbd/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration), and it is not a
Wilson model or a disproof of a continuum mass gap.

The [source audit](GAUSSIAN_CONTINUATION.md) explains the exact theorem
and stronger continuation being tested. The construction below preserves an exactly standard Gaussian invariant
law, a true reversible continuous-time Markov semigroup, smooth positive
transition densities and simultaneous global rotation symmetry. Its
stationary path laws converge in total variation on every fixed finite
time interval to those of ordinary Ornstein–Uhlenbeck diffusion. Every
fixed collection of polynomial time moments consequently converges too.
Nevertheless a complete retained radial source space has an unbounded
inverse-energy norm. The discrepancy can be invisible to every algebraic
order in a small parameter.

No simulation, numerical quadrature or control program was used.

## 1. An explicit mobility and a normalized retained source

Let $\nu=N(0,I_3)$. Fix a smooth nondecreasing function
$\chi:\mathbb R\to[0,1]$, zero on $(-\infty,0]$, one on
$[1,\infty)$, and nonconstant in between. For example, on $(0,1)$
use
$$
 \chi(s)=\frac{e^{-1/s}}{e^{-1/s}+e^{-1/(1-s)}}.
$$
For $R\ge2$, define
$$
 f_R(x)=\chi(|x|-R-2),\qquad
 v_R=\operatorname{Var}_\nu(f_R),\qquad
 b_R=\int|\nabla f_R|^2\,d\nu,\qquad
 \eta_R=R^{-2}.
$$
Both $v_R$ and $b_R$ are strictly positive and finite. Set
$$
 \epsilon_R=\eta_R\frac{v_R}{b_R+v_R},\qquad
 a_R(x)=1-(1-\epsilon_R)\chi(|x|-R).
 \tag{1}
$$
Thus $0<\epsilon_R\le a_R\le1$; $a_R=1$ on the radius-$R$
ball and $a_R=\epsilon_R$ beyond radius $R+1$. The formula is
smooth at the origin because it is constant there.

The centered unit source is
$$
 F_R=\frac{f_R-\nu(f_R)}{\sqrt{v_R}}.
 \tag{2}
$$
It is radial. In particular it is retained exactly by
$C=\mathbb E_\nu[\,\cdot\mid |x|\,]$:
$CF_R=F_R$. This is retention of the complete radial observation,
not a statement that a finite panel approximates every source.
All inverse operators and compressed norms below act on the centered
space $L^2_0(\nu)$, with $C$ restricted to that space.

## 2. Closed form, actual generator and inverse

On the fixed Gaussian Hilbert space use the closed form
$$
 \mathfrak e_R(u,v)=\int a_R\,\nabla u\cdot\nabla v\,d\nu,
 \qquad \operatorname{Dom}\mathfrak e_R=H^1(\nu).
 \tag{3}
$$
For each fixed $R$,
$$
 \epsilon_R\int|\nabla u|^2d\nu
 \le \mathfrak e_R(u,u)
 \le \int|\nabla u|^2d\nu.
 \tag{4}
$$
The form norm is therefore equivalent to the Gaussian $H^1$ norm.
Its associated nonnegative selfadjoint operator $L_R$ has the precise
weak domain
$$
 \operatorname{Dom}L_R
 =\left\{u\in H^1(\nu):
 \exists h\in L^2(\nu),\
 \mathfrak e_R(u,v)=\langle h,v\rangle_\nu
 \ \text{for every }v\in H^1(\nu)\right\},
 \qquad L_Ru=h.
 \tag{5}
$$
On smooth compactly supported functions,
$$
 L_R=-\operatorname{div}_\nu(a_R\nabla)
 =-a_R\Delta+(a_Rx-\nabla a_R)\cdot\nabla.
 \tag{6}
$$
Normal contractions decrease (3), so it is a Dirichlet form and
$S_R(t)=e^{-tL_R}$ is a genuine Markov semigroup. Constants have zero
energy, so the semigroup is conservative and preserves $\nu$.
It is selfadjoint and positive as an operator. Since $a_R$ is radial,
it commutes with rotations and preserves the complete radial subspace.

The Gaussian number operator $N=-\Delta+x\cdot\nabla$ has compact
resolvent in this finite dimension. Equivalence of the form norms makes
the embedding of (3)'s form domain into $L^2(\nu)$ compact as well.
Thus $L_R$ has compact resolvent. Gaussian Poincare and (4) give
$$
 \langle u,L_Ru\rangle\ge\epsilon_R\|u\|^2
 \quad\text{for centered }u,
 \tag{7}
$$
in the form sense. There is a bounded centered inverse at every fixed
$R$. Constants are the only zero-energy states.

The eigenvalue min-max comparison with $\epsilon_R N$ also gives
$$
 \operatorname{Tr}S_R(t)
 \le \operatorname{Tr}e^{-\epsilon_RtN}
 =(1-e^{-\epsilon_Rt})^{-3}<\infty,\qquad t>0.
 \tag{8}
$$
No uniform lower bound on $\epsilon_R$, no uniform trace bound and no
uniform inverse bound is claimed.

The associated SDE is
$$
 dX_t=[\nabla a_R(X_t)-a_R(X_t)X_t]\,dt
       +\sqrt{2a_R(X_t)}\,dB_t.
 \tag{9}
$$
For fixed $R$ its coefficients are smooth and globally Lipschitz:
all nonconstant derivatives of $a_R$ are supported in a compact
annulus, and outside it the drift is linear. The diffusion is uniformly
elliptic for that fixed $R$. The usual uniformly elliptic diffusion
construction gives smooth strictly positive transition densities.
There is no ellipticity constant uniform in $R$.

For a further domain check, multiplication by the Gaussian square-root
density conjugates $L_R$ to
$$
 -\nabla\cdot(a_R\nabla)
 +\frac{a_R|x|^2}{4}
 -\frac{3a_R+x\cdot\nabla a_R}{2}
$$
on ordinary $L^2(dx)$. Its potential is smooth and bounded below,
and is $\epsilon_R(|x|^2/4-3/2)$ outside a compact set. This is
consistent with both the compact-resolvent conclusion and the positive
heat-kernel construction.

## 3. The retained physical inverse diverges

The gradient of $f_R$ is supported where $a_R=\epsilon_R$.
Consequently (1) gives the exact estimate
$$
 \mathfrak e_R(F_R,F_R)
 =\epsilon_R\frac{b_R}{v_R}
 =\eta_R\frac{b_R}{b_R+v_R}
 \le\eta_R.
 \tag{10}
$$
For every fixed $t>0$, spectral calculus with
$1-e^{-t\lambda}\le t\lambda$ implies
$$
 \langle F_R,(I-S_R(t))F_R\rangle\le t\eta_R.
$$
The positive centered inverse exists by (7). Cauchy–Schwarz in its
spectral measure now yields
$$
 \boxed{
 \|C(I-S_R(t))^{-1}C\|
 \ge \langle F_R,(I-S_R(t))^{-1}F_R\rangle
 \ge \frac1{t\eta_R}
 =\frac{R^2}{t}.
 }
 \tag{11}
$$
The same test gives a radial Hamiltonian gap at most $\eta_R$.

For any endpoint-current family for which the source/duality identities
hold, the unrestricted-flow lower bound remains (the same orthogonal-flow
argument as [B4 spectrum equations (10)–(11)](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/497370dc96ae1397dd3603ae38d35b97eb060dbd/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration/spectrum.md)):
$$
 \mathcal Q_{\rm cur,R}(a)\succeq
 S_R(a)(I-S_R(a))^{-1}.
$$
If a finite source operator is unavailable, that already cannot supply
a finite uniform budget. When it is available, for any integer $k\ge1$
with $ka=t$,
$$
 \boxed{
 \frac1k\|C\mathcal Q_{\rm cur,R}(a)C\|
 \ge\frac1{t\eta_R}-\frac1k.
 }
 \tag{12}
$$
Thus a full-source fine-step clock bound would fail as well. This is an
intrinsic physical-return obstruction. It is not a proof that the
additional field-generated-current excess diverges.

## 4. Finite-horizon path laws are nevertheless close to OU

Couple (9), started from $\nu$, to the ordinary stationary OU process
$$
 dX_t^0=-X_t^0\,dt+\sqrt2\,dB_t
$$
using the same initial value and Brownian motion. Their coefficients
coincide on $\{|x|\le R\}$, so pathwise uniqueness makes the paths
identical until the first exit from that ball.

For the laws $\mathbb P_R^T,\mathbb P_0^T$ on
$C([0,T];\mathbb R^3)$, with total variation distance defined as the
supremum of event-probability differences, the coupling inequality gives
$$
 d_{\rm TV}(\mathbb P_R^T,\mathbb P_0^T)
 \le \mathbb P\!\left(\sup_{0\le s\le T}|X_s^0|\ge R\right)
 \longrightarrow0.
 \tag{13}
$$
This is convergence on every fixed finite horizon, not a bound uniform
over arbitrarily long horizons.

An explicit elementary upper bound follows from
$$
 X_t^0=e^{-t}X_0+\sqrt2\,e^{-t}W_{(e^{2t}-1)/2}.
$$
If its maximum norm exceeds $R$, either $|X_0|\ge R/2$ or
the three-dimensional Brownian maximum exceeds $R/(2\sqrt2)$.
A component union bound, the one-dimensional reflection principle and
Gaussian tails give, for $T>0$,
$$
 \mathbb P\!\left(\sup_{s\le T}|X_s^0|\ge R\right)
 \le
 6e^{-R^2/24}
 +12e^{-R^2/[24(e^{2T}-1)]}
 \le18e^{-c_TR^2},
 \quad
 c_T=\frac1{24\max\{1,e^{2T}-1\}}.
 \tag{14}
$$
The right side can of course be replaced by its minimum with one.

Every one-time marginal is exactly $\nu$. For any fixed polynomial
in finitely many time values, Holder bounds its higher absolute moments
uniformly using these fixed Gaussian marginals. Applying Cauchy–Schwarz
on the coupling failure event in (13) proves convergence of every such
joint polynomial moment, with an exponential bound from (14).

Putting $R=1/g$, $g\downarrow0$, gives path-law error at most
$18e^{-c_T/g^2}$, smaller than every algebraic power of $g$, while
(11) is at least $1/(tg^2)$. This is an all-orders-flat
finite-horizon approximation with a collapsing family gap.

## 5. The limiting process is still gapped

The limiting ordinary OU process has centered radial gap two.
The construction does **not** disprove that limiting gap.
For each fixed $L^2$ test, the semigroups converge strongly: first use
the coupling for bounded tests and then their density in $L^2(\nu)$.

Operator-norm convergence on the retained radial space fails. The
same source $F_R$ gives
$$
 \|C(S_R(t)-S_0(t))C\|
 \ge 1-t\eta_R-e^{-2t}.
 \tag{15}
$$
Indeed the first Rayleigh quotient is at least $1-t\eta_R$, while
the ordinary OU contraction on centered radial functions is $e^{-2t}$.

The normalized source moves into rarer Gaussian tails and has no uniform
supremum-norm bound. This is why even path-space total variation and all
fixed moments fail to control the complete normalized $L^2$ source
sphere. A fixed finite polynomial panel cannot substitute for it.

## 6. Precise falsified continuation and Wilson boundary

The counterexample falsifies this stronger implication:

> Exact Gaussian one-time marginals, rotation symmetry, smooth positive
> reversible kernels, a true semigroup, and arbitrarily accurate
> finite-horizon path laws or all fixed moments near a Gaussian model
> imply a uniform retained physical inverse or full-source current
> budget.

B4's stated theorem assumes an exactly jointly Gaussian endpoint law.
That theorem is untouched. This family modifies the kinetic mobility,
and its uniform ellipticity degenerates. It has not been identified with
the Wilson action, the local SU(2) gauge quotient, or the Wilson
Hamiltonian's prescribed kinetic term.

A uniform Dirichlet-form comparison such as $L_R\succeq cN$, with
one $c>0$ independent of $R$, would exclude this construction.
That is a quantitative operator estimate; it does not follow from the
finite-horizon approximation properties above. A continuum limit can
also remain gapped while this stronger uniform finite-regulator
criterion fails, as it does here.
