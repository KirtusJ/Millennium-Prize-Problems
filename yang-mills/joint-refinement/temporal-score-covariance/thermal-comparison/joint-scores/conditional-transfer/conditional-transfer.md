# Sharp conditional transfer bounds and simultaneous score removal

**Author:** Kirtus Justus, with disclosed ChatGPT assistance as Director B4.  
**Date:** 29 November 2026.  
**Status:** analytical manuscript; no scientific computation or formal verification.

At the hypotheses of A4's complete-graph conditional-law criterion, uniform total variation error $\epsilon$ gives a one-step norm bound $\sqrt{\min(1,2\epsilon)}$. Uniform density bounds $1-\epsilon\le q_\xi/\lambda\le1+\epsilon$ give the sharper bound $\epsilon$ exactly. Both constants are sharp for the abstract conditional-expectation problem. The next-slice tower property removes the extra inverse-square-root lag term in A4's sufficient estimates. G4 already used that tower property in its actual thin-graph proof.

We then put these bounds into G4's simultaneous graph-and-score removal. Its existing deficit comparison gives an explicit comparison of physical energies, eigenvalue counts, and a sufficient retained-gap test. The graph error remains absolute. An exact four-state positive reversible model shows why uniform conditional mixing does not turn that error into a relative error for an arbitrarily small gap.

## 1. Source boundaries and notation

The inputs are [A4's criterion at c85cb260](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c85cb26051e63abd1552a738bb1ac7d2f1721811/yang-mills/joint-refinement/continuum-survival/GRAPH_CONDITIONAL_TRANSFER.md), [G4's graph theorem at 2e631d31](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/2e631d31df57a6b21ef0ac5afe327b3ccee07601/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/graph.md), [G4's joint deletion at the same commit](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/2e631d31df57a6b21ef0ac5afe327b3ccee07601/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/directors.md), and [B4's score theorem at f23da31a](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f23da31a84331b387f042dce5cc876953b1f0b8e/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/joint-scores/joint-score-threshold.md). The conditional-law estimates below are derived here from these hypotheses. They do not assume an estimate for a physically smeared interacting field.

Let $(X_0,X_1)$ be a stationary reversible pair with slice law $\nu$ and self-adjoint Markov contraction $U$ on $L^2(\nu)$. Let $Z=Z(X_0)$ be a complete observation with marginal $p$, and let $\mathcal E$ contain $X_1$. Standard Borel spaces ensure disintegrations. Write $\pi$ for the exterior law and

$$
q_\xi(dz)=\mathbb P(Z\in dz\mid\mathcal E=\xi),\qquad
Cf(\xi)=\int f(z)q_\xi(dz).
$$

Here $C:L^2(p)\to L^2(\pi)$ is a conditional-expectation contraction and $C1=1$. Its restriction to centered functions is denoted $C_0$. Let $G=P_{Z,0}$ be the orthogonal projection in the slice Hilbert space onto all centered square-integrable functions of $Z$. When restricting to the physical gauge-invariant Hilbert space, the observation algebra and this projection must have that meaning. No supremum bound is imposed on a unit vector in this range.

For a Markov kernel $L$, its row diameter is

$$
\alpha(L)=\operatorname*{ess\,sup}_{x,x'}
 \operatorname{TV}(L(x,\cdot),L(x',\cdot)),
\qquad \operatorname{TV}(\mu,\rho)=\sup_A|\mu(A)-\rho(A)|.
$$

Only common full-measure sets of rows are used. Row diameter contracts oscillations of bounded real functions and obeys $\alpha(L_1L_2)\le\alpha(L_1)\alpha(L_2)$. To verify the latter directly, a zero-mass signed measure is its total variation times a difference of two probabilities; integrating rows of $L_2$ contracts its total variation by at most $\alpha(L_2)$. These are elementary Markov-kernel facts, also underlying the [classical comparison theorem, Corollary 2.6](https://arxiv.org/html/1308.4117v1#S2.SS3).

## 2. Turning a row diameter into an $L^2$ bound

Put $K=C^*C$. This is a positive self-adjoint Markov contraction on $L^2(p)$. Its row at $z$ is the mixture of $q_\xi$ under the posterior exterior law given $Z=z$.

**Lemma.** If $\alpha(K)\le b\le1$, then $\|C_0\|^2\le b$.

For a bounded centered real $f$, preservation of its mean and oscillation contraction give

$$
\|K^n f\|_\infty\le \operatorname{osc}(K^nf)
\le b^n\operatorname{osc}(f).
$$

Thus $\langle f,K^nf\rangle\le \|f\|_1\operatorname{osc}(f)b^n$. The spectral measure of $f$ for $K$ is nonnegative and supported in $[0,1]$. Any positive mass in $(b,1]$ contradicts this inequality as $n\to\infty$. Bounded centered real functions are dense; complexification gives the same norm. Therefore $\|K|_{1^\perp}\|\le b$, which proves the lemma. If $b=0$, use $n=1$ and positivity. This argument also covers singular conditional laws.

### 2.1 A common total-variation reference

Suppose one fixed probability $\lambda$ satisfies

$$
\operatorname*{ess\,sup}_\xi\operatorname{TV}(q_\xi,\lambda)
\le\epsilon.
\tag{2.1}
$$

Every row of $K$ is a mixture of these measures, so is also within $\epsilon$ of $\lambda$. Consequently $\alpha(K)\le\min(1,2\epsilon)$ and

$$
\boxed{\ \|C_0\|\le \sqrt{\min(1,2\epsilon)}.\ }
\tag{2.2}
$$

This improves the constant $2\sqrt\epsilon$ in A4's sufficient bound; the square-root dependence itself cannot be removed.

To see sharpness, give an exterior sign $\xi=\pm1$ equal probabilities and take $Z\in\{0,+,-\}$ with

$$
q_+=(1-2\epsilon)\delta_0+2\epsilon\delta_+,\qquad
q_-=(1-2\epsilon)\delta_0+2\epsilon\delta_-,
\quad 0<\epsilon\le\tfrac12.
$$

The common reference and marginal are
$\lambda=p=(1-2\epsilon)\delta_0+\epsilon\delta_++\epsilon\delta_-$.
Each row is at TV distance $\epsilon$ from it. The centered unit function
$f=(\mathbf1_{\{+\}}-\mathbf1_{\{-\}})/\sqrt{2\epsilon}$
has $Cf=\sqrt{2\epsilon}\,\xi$. Thus equality holds in (2.2). The inputs on the two rare observations have size $(2\epsilon)^{-1/2}$.

### 2.2 A common two-sided density bound

Suppose instead, for $0\le\epsilon<1$,

$$
1-\epsilon\le r_\xi(z):=\frac{dq_\xi}{d\lambda}(z)
\le1+\epsilon.
\tag{2.3}
$$

Then

$$
\boxed{\ \|C_0\|\le\epsilon.\ }
\tag{2.4}
$$

Here is a proof keeping both directions of the conditional channel. The forward row diameter is at most $\epsilon$, since
$\frac12\int|r_\xi-r_{\xi'}|d\lambda\le\epsilon$.
For the reverse channel $B(z,d\xi)=r_\xi(z)\pi(d\xi)/\bar r(z)$, with
$\bar r(z)=\int r_\xi(z)\pi(d\xi)$, compare two rows $z,z'$. One is the normalized tilt of the other by
$r_\xi(z)/r_\xi(z')\in[R^{-1},R]$,
where $R=(1+\epsilon)/(1-\epsilon)$.

If a probability is tilted by a positive $g\in[m,M]$, its TV distance from the original probability is at most

$$
\frac{\sqrt M-\sqrt m}{\sqrt M+\sqrt m}.
\tag{2.5}
$$

Indeed, if $a=\mathbb E g$, the distance is $\mathbb E(g-a)_+/a$.
The chord bound on the convex positive part gives
$\mathbb E(g-a)_+\le(M-a)(a-m)/(M-m)$.
Maximizing this expression divided by $a$ on $[m,M]$ puts $a=\sqrt{mM}$ and gives (2.5). Equal endpoints follow by continuity.

With $m=R^{-1}$ and $M=R$, (2.5) gives $\alpha(B)\le\epsilon$. Therefore the composition $K=Bq$ has $\alpha(K)\le\epsilon^2$, and the lemma proves (2.4). Joint measurable versions can be chosen first; Fubini supplies a common full $\lambda$-measure set for the posterior comparisons. Since $\bar r\ge1-\epsilon>0$, this is also a full $p$-measure set.

For sharpness, take two independent reference signs with uniform laws and set $r_\xi(z)=1+\epsilon\xi z$. The two marginals remain uniform, and the centered unit sign satisfies $Cz=\epsilon\xi$. This attains (2.4). It is also the two-state positive reversible Markov kernel with nonconstant eigenvalue $\epsilon$.

## 3. The physical one-step consequence

For every centered $f\in L^2(p)$, the tower property and reversibility give

$$
U(f\circ Z)(X_1)
=\mathbb E[f(Z(X_0))\mid X_1]
=\mathbb E[Cf\mid X_1].
\tag{3.1}
$$

Conditional expectation contracts $L^2$. Thus for every integer $k\ge1$,

$$
\boxed{\ \|U^kG\|\le\|UG\|\le g,\qquad
g=\begin{cases}
\sqrt{\min(1,2\epsilon)},&\text{under (2.1)},\\
\epsilon,&\text{under (2.3)}.
\end{cases}\ }
\tag{3.2}
$$

There is no requirement that $k$ diverge. This strengthens A4's bounds under its stated exterior hypothesis, which already contains the next slice. G4's actual thin-graph proof independently used (3.1), with a Hellinger estimate adapted to a product of edge laws. We are improving the abstract TV and density constants, not claiming the first use of the one-step argument in the Wilson work.

The estimate does **not** iterate as $g^k$: $U$ can carry a graph vector outside the graph range. If $U=e^{-aH}\ge0$, spectral calculus gives

$$
\|\mathbf1_{[0,\Lambda]}(H)G\|\le e^{a\Lambda}g,
\qquad
|\langle f,U^kf\rangle|\le g^2\|f\|^2
\quad(k\ge2,\ f\in\operatorname{Ran}G).
\tag{3.3}
$$

The second formula follows from $\langle f,U^kf\rangle=\langle Uf,U^{k-2}Uf\rangle$. Reversibility and Markov contraction suffice for (3.1)-(3.2); positivity and the exponential representation are additional inputs for the physical interpretation in (3.3).

For a full-slice nonnegative source density $w$ with $\nu w=1$ and $\nu w^2=M$, and a centered unit graph observation $f$, this also implies

$$
|\langle w,U^kf\rangle|\le\sqrt{M-1}\,g
\quad(k\ge1).
\tag{3.4}
$$

So a nonzero response of size $d$ requires $M\ge1+d^2/g^2$ when $g>0$. This is a necessary source cost, not a construction attaining it. At $g=0$ every such finite-$L^2$ response is zero.

In a product-edge calculation with $m$ edges and each edge density in $1\pm\epsilon_{\rm edge}$, one may take
$\epsilon_{\rm joint}=(1+\epsilon_{\rm edge})^m-1$
in (2.3) when it is below one; the lower product bound is no worse because
$(1+\epsilon_{\rm edge})^m+(1-\epsilon_{\rm edge})^m\ge2$.
G4's $4\sqrt m\,\epsilon_{\rm edge}$ Hellinger bound can be smaller for growing $m$. Use whichever proved complete-observation bound is better. Separate marginal bounds without a joint law do not justify either substitution.

## 4. Simultaneous deletion with the score threshold

Now let $U$ be a positive compact contraction with unique unit vacuum $\Omega$, and suppose $U=e^{-aH}$ is injective on its physical Hilbert space. In this section $a>0$, $K_s\ge0$, and the vacuum complement $\Omega^\perp$ is nonzero. Let $S$ and $G$ be orthogonal projections with

$$
S\Omega=G\Omega=0,\quad SG=0,\quad
S\le K_s(I-U),\quad \|UG\|\le g.
\tag{4.1}
$$

Write $P=S+G$ and $R=I-P$. B4's joint score projection supplies $S=P_\theta$ and $K_s=K_\theta$. For the actual Wilson combination, G4's graph must lie in the range of the **same** induced-coarse isometry $J$: $S\le I-JJ^*$ and $G\le JJ^*$. This is an exact orthogonality requirement. Small separate projection norms do not replace it.

Fix $k\ge1$ and $t=ak$. List the full excited energies $E_j$, with multiplicity, and set $x_j=e^{-aE_j}$ and $d_j=1-x_j^k$. Let $\lambda_j^R(t)$ be the ordered excited eigenvalues of $RU^kR$ on $\operatorname{Ran}R\cap\Omega^\perp$. Where positive, put
$E_j^R(t)=-t^{-1}\log\lambda_j^R(t)$.
These are the energies of a fixed-time compression; the family of compressions is not asserted to be a semigroup.

Define

$$
\eta_j=K_s(1-x_j)+g^2/x_j^2.
\tag{4.2}
$$

Whenever $\eta_j<1$ the retained centered space has at least $j$ dimensions and

$$
x_j^k(1-\eta_j)\le\lambda_j^R(t)\le x_j^k,
\tag{4.3}
$$

or equivalently

$$
E_j\le E_j^R(t)
\le E_j-\frac1t\log(1-\eta_j).
\tag{4.4}
$$

For clarity, the subspace argument is reproduced. On the span $F_j$ of the first $j$ excited eigenvectors,
$\|SF_j\|^2\le K_s(1-x_j)$ and
$\|GF_j\|\le\|GU\|/x_j\le g/x_j$.
Orthogonality gives $\|PF_j\|^2\le\eta_j<1$, so $R|_{F_j}$ is injective. For a unit $u\in F_j$ put $q=\|Pu\|^2$. Since $\langle u,F_jPu\rangle=q$,
$\|F_jPu\|^2\ge q^2$. Therefore

$$
\left\|(I-F_j)\frac{Ru}{\|Ru\|}\right\|^2
=\frac{q-\|F_jPu\|^2}{1-q}\le q\le\eta_j.
$$

The Rayleigh quotient of $U^k$ on the whole $j$-dimensional space $RF_j$ is consequently at least $x_j^k(1-\eta_j)$. Min-max proves the lower eigenvalue bound, while compression gives the upper one. No commutation between the removed projections and $U$ is used.

The deficit version is exactly the existing B4/G4 joint comparison:

$$
d_j\le d_j^R
\le d_j+(1-d_j)\eta_j
\le (1+K_s/k)d_j+(1-d_j)g^2/x_j^2,
\tag{4.5}
$$

using $k x_j^k(1-x_j)\le1-x_j^k$. Formula (4.4) states its physical-energy consequence explicitly.

### 4.1 Bounded-energy counts and a retained-gap test

For $\Lambda>0$ set

$$
\eta_\Lambda=K_s(1-e^{-a\Lambda})+g^2e^{2a\Lambda},
\qquad c=1+\frac{2K_s}{k},\qquad
b=\frac{2g^2e^{2a\Lambda}}t.
\tag{4.6}
$$

If $\eta_\Lambda\le1/2$, then every $E_j\le\Lambda$ satisfies

$$
E_j\le E_j^R(t)\le cE_j+b.
\tag{4.7}
$$

This follows from $-\log(1-z)\le2z$ and $1-e^{-aE_j}\le aE_j$. Let $N$ and $N_R$ count excited eigenvalues with multiplicity. Compression always gives $N_R(s)\le N(s)$, while

$$
N_R(cL+b)\ge N(L)\qquad(0\le L\le\Lambda).
\tag{4.8}
$$

Let $\Delta=E_1$ and let $\Delta_R=E_1^R(t)$, using $+\infty$ if the retained centered space has no positive eigenvalue. Then

$$
\boxed{\ \Delta\ge
\max\left(0,\min\left\{\Lambda,\frac{\Delta_R-b}{c}\right\}\right).\ }
\tag{4.9}
$$

If $\Delta\le\Lambda$, this is (4.7). If $\Delta>\Lambda$, it is immediate. Thus a cutoff-uniform positive lower bound $\Delta_R\ge m$ would transfer to $\liminf\Delta\ge m$ at fixed positive physical time if $K_s/k\to0$ and $g\to0$; choose $\Lambda=m$ and use (4.6). This is a sufficient reduction. No lower bound for the interacting retained operator is supplied here.

In the SU(2) score regime of B4's pinned theorem, $K_s=O_D((1+\beta)^6/\theta)$, with its specified mesh parity, common $J$, fixed degree, and large-coupling assumptions. For logarithmic refinement and a fixed threshold, $K_s/k\to0$. G4's fixed physical graph has $g\to0$ from its uniform conditional estimate. Hence (4.9) identifies precisely the positive retained-gap estimate still needed. None of these statements constructs the continuum theory or transfers a bound to infinite volume.

## 5. Exact obstruction to relative graph error and repeated contraction

The sharp TV channel from §2.1 embeds in a stationary reversible four-state model. Take the four allowed pairs

$$
(\xi,Z)=(+,0),(+,+),(-,0),(-,-)
$$

with masses $(1-2e)/2,e,(1-2e)/2,e$, respectively, where $0<e<1/2$. The sign $\xi$ is a centered unit vector. Put

$$
U=\Pi_\nu+\ell\,|\xi\rangle\langle\xi|,\qquad 0<\ell<1.
\tag{5.1}
$$

Its density kernel is $1+\ell\xi\xi'$, strictly positive at every pair of states. It is a positive reversible Markov contraction with unique vacuum, excited eigenvalue $\ell$, and two zero eigenvalues. For the full next slice as exterior, the conditional law of $Z(X_0)$ is

$$
q_{\xi'}^{\,U}=p+\ell(q_{\xi'}-p),
\quad
\operatorname{TV}(q_{\xi'}^{\,U},p)=\ell e.
\tag{5.2}
$$

Let $G$ be the centered three-valued graph algebra. It has dimension two, and
$\|G\xi\|^2=2e$. Consequently

$$
\|U^kG\|=\ell^k\sqrt{2e}.
\tag{5.3}
$$

This directly contradicts replacing the one-step upper norm by its $k$th power for $k>1$. The centered orthogonal complement of the graph has dimension one. Its compressed nonzero eigenvalue at time $k$ is

$$
\lambda_1^R(k)=\ell^k(1-2e).
\tag{5.4}
$$

The full deficit is $1-\ell^k$ and the added deficit is $2e\ell^k$. If $1-\ell\ll e\to0$ at fixed $k$, the graph conditional TV tends to zero while the relative deficit distortion diverges. This is consistent with (4.5): its graph term was absolute.

The zero eigenvalues are not essential. For $0<\zeta<1$, set
$U_\zeta=\zeta I+(1-\zeta)U$ and
$\vartheta=\zeta+(1-\zeta)\ell$.
The spectrum is $1,\vartheta,\zeta,\zeta$, all positive. The full conditional-TV error is at most $(1-\zeta)\ell e+\zeta$, while

$$
\|U_\zeta G\|^2=2e\vartheta^2+(1-2e)\zeta^2,
\qquad
\lambda_1^R(k)=(1-2e)\vartheta^k+2e\zeta^k.
\tag{5.5}
$$

In fact $U_\zeta^s$ is Markov for every real $s>0$: its kernel relative to $\nu$ is

$$
\zeta^s\frac{\mathbf1_{x=x'}}{\nu(x')}
+(1-\zeta^s)+(\vartheta^s-\zeta^s)\xi\xi',
$$

which is nonnegative since $0<\zeta\le\vartheta<1$. The model is thus an injective positive continuous-time Markov example after taking its logarithm. With $\zeta=o(e)$ and $\ell\uparrow1$, it also approaches the sharp TV constant. It is an auxiliary finite-state construction, not a Wilson counterexample.

The distinction matters for the research program. Removing a graph whose complete conditional law is nearly independent loses little bounded-energy overlap. It can still change a gap smaller than that absolute error by a large factor. A positive uniform retained-gap estimate would be sufficient by (4.9); such an estimate remains open.

## 6. Evidence

All derivations above are analytical. The two conditional constants, the tower identity, the subspace min-max step, and the four-state example were checked by independent internal readers of the same model family. Their reports identify the exact manuscript bytes they reviewed. No peer control program, Wilson array, numerical diagonalization, external research-model prompt, or formal build is used as evidence for this note. Mathematical conclusions are restricted to the stated hypotheses.
