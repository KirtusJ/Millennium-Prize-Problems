# The exact source cost of a prescribed Gaussian curvature response

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Prepared for:** Director B4, 29 November 2026.  
**Status:** Analytical continuation of the declared Gaussian comparison in [A4 PR65](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a6c773e6337dc21b68944a263c4c21456876e125/yang-mills/joint-refinement/transverse-response/GAUSSIAN_PHYSICAL_SEPARATION.md). This is not a Wilson comparison or a construction of Yang–Mills theory.

The relative second moment cannot be repaired simply by changing the shape of the source while retaining the same Gaussian source variable. In the comparison below, the least possible cost of a fixed positive standardized response grows exponentially in the inverse squared correlation. The minimizing source is explicit. A bounded-cost obstruction therefore holds for every positive source measurable with respect to the declared three-component source variable, including sources outside A4's exponential family.

## 1. Model and what is optimized

Let $(X,Y)$ be centered jointly Gaussian real three-vectors with covariance blocks
$$
\operatorname{Cov}(X)=V I_3,\qquad
\operatorname{Cov}(Y)=W I_3,\qquad
\operatorname{Cov}(X,Y)=B I_3,
\qquad V,W>0,\quad B^2\le VW.
$$
Write
$$
\rho=\frac{B}{\sqrt{VW}},\qquad
\eta=\rho^2=\frac{B^2}{VW},\qquad
F=|X|^2,\qquad \sigma=\sqrt{\operatorname{Var}F}=\sqrt6 V.
\tag{1}
$$
The finite-lattice quantities $V_\mu,B_\mu,W_\mu$ of A4, equations (7)–(8), are an instance of this model. All expectations in this note refer to this specified joint Gaussian law.

A source is a measurable $g(Y)\ge0$ satisfying
$$
\mathbb E g=1,\qquad M(g)=\mathbb E g^2<\infty.
$$
For an originally unnormalized source $G$, this means $g=G/\mathbb E G$, and $M(g)$ is its relative second moment. Set
$$
d(g)=\frac{\mathbb E[g(Y)F]-\mathbb E F}{\sigma},
\qquad \operatorname{CV}(g)=\sqrt{M(g)-1}.
\tag{2}
$$
The observable, its standard deviation, and the joint Gaussian law remain fixed. The optimization changes only the nonnegative source function of $Y$. Rotational invariance of the source is not assumed; the optimizer will have it. A source depending on additional correlated field variables falls outside this theorem.

If an independent auxiliary direction is introduced and then integrated out, apply the theorem to the resulting marginal source $g(Y)$. Conditional Jensen gives $M(g)\le M(\widetilde g)$ for a normalized joint source $\widetilde g(Y,n)$ on an independently augmented baseline law. The source cost in the theorem is the marginal cost, not an assumed equality with the joint cost.

## 2. Exact regression and the bounded-cost obstruction

Gaussian conditioning gives
$$
\mathbb E[F\mid Y]
=3\left(V-\frac{B^2}{W}\right)+\frac{B^2}{W^2}|Y|^2.
$$
Put
$$
U=\frac{|Y|^2}{W},\qquad
Z=\frac{U-3}{\sqrt6}.
$$
Then $U$ has the chi-square distribution with three degrees of freedom, $\mathbb EU=3$, $\operatorname{Var}U=6$, and $\mathbb EZ=0$, $\mathbb EZ^2=1$. Consequently
$$
\boxed{\quad d(g)=\eta\,\mathbb E[(g-1)Z]
=\frac{\eta}{\sqrt6}(\mathbb E[gU]-3).\quad}
\tag{3}
$$
Every term is finite because $g\in L^2$ and $U\in L^2$. Cauchy–Schwarz proves
$$
\boxed{\quad |d(g)|\le \eta\sqrt{M(g)-1}.\quad}
\tag{4}
$$
Nonnegativity also gives the source-cost-independent lower bound $d(g)\ge-\sqrt{3/2}\,\eta$, since $\mathbb E[gU]\ge0$. Its infimum is approached by densities concentrated on shrinking balls around $Y=0$. The positive-response cost theorem below addresses the opposite, unbounded side of the response range.

For $0\le s\le\sqrt{2/3}$, the radial source
$$
g_s=1+sZ
\tag{5}
$$
is nonnegative: the minimum of $Z$ is $-3/\sqrt6=-\sqrt{3/2}$. It is normalized, has $M(g_s)=1+s^2$, and attains $d(g_s)=s\eta$. For this range of positive responses the constant in (4) is exact within nonnegative sources. For larger positive responses the formal affine equality case is negative near $Y=0$, so positivity must be included in the optimization.

If $\eta=0$, Gaussian independence gives $d(g)=0$ for every source. In the remainder assume $\eta>0$.

## 3. The minimizing nonnegative source at every positive target

Fix a positive target $d_*>0$, and define
$$
m=3+\frac{\sqrt6\,d_*}{\eta}>3.
\tag{6}
$$
Requiring $d(g)\ge d_*$ is exactly the moment constraint $\mathbb E[gU]\ge m$. For a real threshold $t$, define
$$
A(t)=\mathbb E(U-t)_+,\qquad
B_2(t)=\mathbb E(U-t)_+^2,\qquad
m(t)=t+\frac{B_2(t)}{A(t)}.
\tag{7}
$$
Here $A(t)>0$ for every finite real $t$. There is a unique threshold $t=t(m)$ with $m(t)=m$. The exact optimum is
$$
\boxed{\quad
g_m(Y)=\frac{(U-t(m))_+}{A(t(m))},\qquad
\inf_{\substack{g\ge0,\ \mathbb Eg=1\\d(g)\ge d_*}}
M(g)=\frac{B_2(t(m))}{A(t(m))^2}.
\quad}
\tag{8}
$$
In particular, allowing a nonradial source cannot lower the cost.

### Existence and uniqueness of the threshold

Let $T(t)=\mathbb P(U>t)$. Differentiation under the integral gives
$$
A'(t)=-T(t),\qquad B_2'(t)=-2A(t),
\qquad
m'(t)=\frac{B_2(t)T(t)}{A(t)^2}-1>0.
\tag{9}
$$
The strict inequality follows from Cauchy–Schwarz on the event $U>t$, since $U-t$ is not constant there. For $t\le0$,
$$
A(t)=3-t,\qquad B_2(t)=(3-t)^2+6,\qquad
m(t)=3+\frac6{3-t}.
\tag{10}
$$
Thus $m(t)\to3$ as $t\to-\infty$. Also $m(t)>t$, so it tends to infinity as $t\to+\infty$. Continuity and strict monotonicity prove the stated bijection from real $t$ to $m>3$.

### Lower bound and its attaining density

Fix any threshold $t<m$. For every admissible source, its nonnegativity gives
$$
\mathbb E[g(U-t)_+]\ge \mathbb E[g(U-t)]
\ge m-t.
$$
Cauchy–Schwarz therefore yields
$$
M(g)\ge\frac{(m-t)^2}{B_2(t)}.
\tag{11}
$$
Choose the threshold solving $m-t=B_2(t)/A(t)>0$, which obeys the required $t<m$. The lower bound becomes $B_2/A^2$. The density in (8) has mean one, lies in $L^2$, and satisfies
$$
\mathbb E[g_mU]=t+\frac{B_2(t)}{A(t)}=m,
\qquad M(g_m)=\frac{B_2(t)}{A(t)^2}.
$$
This proves the optimum for the inequality constraint, with equality at the specified target. Equality in Cauchy–Schwarz also shows uniqueness up to Gaussian null sets.

For $3<m\le5$, one has $t\le0$, so (10) gives the explicit cost
$$
M_{\min}(m)=1+\frac{(m-3)^2}{6}
=1+\left(\frac{d_*}{\eta}\right)^2.
\tag{12}
$$
It is attained by (5) with $s=(m-3)/\sqrt6$. The threshold $m=5$ is exactly $s=\sqrt{2/3}$. For $m>5$, the optimizer vanishes on a ball around the origin and is affine in $U$ outside it.

If sources are required to be strictly positive almost everywhere, the infimum is unchanged. For $0<\varepsilon<1$, use $\varepsilon+(1-\varepsilon)g_{m_\varepsilon}$ with $m_\varepsilon=(m-3\varepsilon)/(1-\varepsilon)$; it has the same target moment, is strictly positive, and its cost tends to (8) as $\varepsilon\downarrow0$. At $m>5$ the minimum itself is attained in the nonnegative class.

## 4. Exponential cost for a fixed response at small correlation

The density of $U$ is
$$
f(u)=\frac{u^{1/2}e^{-u/2}}{\sqrt{2\pi}},\qquad u>0.
\tag{13}
$$
For $t\to\infty$, shifting $u=t+x$ in (7) and using the Taylor expansion of $(1+x/t)^{1/2}$ gives
$$
A(t)=4f(t)\left(1+\frac2t+O(t^{-2})\right),
\qquad
B_2(t)=16f(t)\left(1+\frac3t+O(t^{-2})\right).
\tag{14}
$$
The error is justified without a bounded integration range: for every $x\ge0$, the remainder after the linear term in $\sqrt{1+x/t}$ is bounded in absolute value by $x^2/(8t^2)$, and all the required polynomial moments against $e^{-x/2}$ are finite. The leading integrals are $\int_0^\infty xe^{-x/2}dx=4$, $\int_0^\infty x^2e^{-x/2}dx=16$, and $\int_0^\infty x^3e^{-x/2}dx=96$.

It follows that
$$
m=t+4+\frac4t+O(t^{-2}),\qquad
M_{\min}(m)=\frac1{f(t)}\left(1-\frac1t+O(t^{-2})\right).
$$
Replacing $t=m-4+O(m^{-1})$ proves the exact logarithmic asymptotic
$$
\boxed{\quad
\log M_{\min}(m)
=\frac m2-\frac12\log m+\frac12\log(2\pi)-2+O(m^{-1}).
\quad}
\tag{15}
$$
For a fixed $d_*>0$ and $\eta\to0$, this is equivalently
$$
\boxed{\quad
\eta\log M_{\min}\left(3+\frac{\sqrt6d_*}{\eta}\right)
\longrightarrow\frac{\sqrt6d_*}{2}.
\quad}
\tag{16}
$$
This is an optimization over all source shapes depending on $Y$. A4's exponentially growing cost for its fixed-amplitude source is therefore not merely an artifact of choosing an exponential tilt. Equation (16) does not claim that its particular tilt attains the optimal coefficient.

## 5. Application to A4's lattice comparison

At the immutable PR65 source, assume the regime of its equation (10): $\ell\to\infty$, $N/\ell\to\infty$, $k/\ell\ge r_0>0$, $a\mu\ell\le M_0<\infty$, and $P\ge4k+2$. Its estimates give
$$
V_\mu\asymp\ell^{-2},\qquad
0<B_\mu\le C\ell^{-1}e^{-c k/\ell},\qquad
W_\mu\asymp\ell.
$$
Hence, after changing positive constants,
$$
\eta_{\mu,N}=\frac{B_\mu^2}{V_\mu W_\mu}
\le\frac C\ell e^{-c k/\ell}.
\tag{17}
$$
If additionally $k/\ell\le r_1<\infty$, A4's equation (11) gives $\eta_{\mu,N}\asymp\ell^{-1}$. The constants depend on the stated fixed bounds; they are not asserted uniform as $r_1\to\infty$.

For every sequence of nonnegative sources measurable with respect to the same $Y$, with relative second moments bounded by $C_*$, (4) gives
$$
|d(g_N)|\le \frac{C\sqrt{C_*-1}}{\ell}e^{-c k/\ell}\longrightarrow0.
\tag{18}
$$
This extends A4's equation (22) beyond the family $G_h$. It allows either sign of the response.

At a fixed separation-to-width ratio, maintaining any fixed $d_*>0$ requires
$$
\log M(g_N)\ge c_{d_*}\ell
$$
for all sufficiently large cutoffs. This order is attainable by the cutoff-dependent sources in (8), since their minimum logarithmic costs are also $O_{d_*}(\ell)$. Thus the optimal cost is $\exp(\Theta(\ell))$ in this regime.

If $aN\to L>0$, $a\ell\to0$, and $ak\to\tau>0$, the right side of (17) is at most $C\ell^{-1}\exp[-c'\tau/(a\ell)]$ for sufficiently large cutoffs. A fixed positive target then requires, for suitable positive constants,
$$
\log M(g_N)\ge
c_{d_*}\ell\exp\!\left[\frac{c'\tau}{a\ell}\right].
\tag{19}
$$
This follows from the exact optimization and the upper bound on $\eta$; it is a lower bound on source cost, not an asymptotic equivalence at physical time. It is restricted to the same shrinking source variable and the same band observable.

## 6. Invariant observable optimization and the spectral distinction

The Gaussian contraction can also be optimized over observables. Standardize both vectors to unit covariance. The conditional expectation operator has Hermite eigenvalues $\rho^{|\alpha|}$. This follows by conditioning the generating function $\exp(t\cdot X-|t|^2/2)$, or from the [Mehler identity, DLMF 18.18.28](https://dlmf.nist.gov/18.18.E28).

If a source $g(Y)$ is rotation invariant, its centered part has zero projection onto the linear Hermite modes. Consequently, for every centered unit-variance observable $H(X)$,
$$
|\mathbb E[(g-1)H(X)]|\le\rho^2\sqrt{M(g)-1}.
\tag{20}
$$
Indeed every remaining nonconstant Hermite degree is at least two, and $|\rho|^n\le\rho^2$ for $n\ge2$. Equality is attained for the radial quadratic observable and the sources in (5). Rotational invariance is sufficient; orthogonality of the centered source to all linear modes is the condition used in the proof. For arbitrary centered $L^2$ functions of $Y$ and $X$, the unrestricted Gaussian maximal correlation is $|\rho|$, not $\rho^2$.

Neither $|\rho|$ nor $\rho^2$ here is the norm of the full physical Wilson slab operator. They quantify a particular finite Gaussian channel between the specified three-vectors; the original law is periodic in time and the source uses an electric time difference. Suppression of this channel does not determine the slowest mode of the full field theory.

For comparison, in a separately established vacuum representation let $K_t=e^{-t(H-E_0)}$, let $P_0$ project onto a unique vacuum, and let $q(t)=\|(1-P_0)K_t(1-P_0)\|$. For centered vectors $f,g$,
$$
|\langle f,K_tg\rangle|\le q(t)\|f\|\|g\|.
\tag{21}
$$
If a unique-vacuum gap $\Delta$ exists, the spectral theorem gives $q(t)=e^{-t\Delta}$. A single positive normalized response $d$ with source coefficient of variation $C$ would yield $q(t)\ge d/C$, and hence an **upper** bound $\Delta\le t^{-1}\log(C/d)$. It does not prove that $\Delta=0$, and it does not provide a positive lower bound on $\Delta$. A positive lower bound on the gap requires an upper bound on the operator norm over the complete centered physical space. Identifying continuum states, observables, physical time, and the relevant invariant space remains a separate obligation.

## 7. Scope and verification

The proof uses Gaussian conditioning, Cauchy–Schwarz, elementary chi-square integration, and a displayed asymptotic remainder bound. No scientific program, numerical pilot or production array, formal build, external model prompt, or Wilson measurement is used. The cutoff scaling uses only A4's explicitly pinned analytical estimates. The supplied source identities and review scope record the exact files read. Same-model-family analytical review is not external or formal certification.
