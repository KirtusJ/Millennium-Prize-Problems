# A nonvanishing normalized leakage on an exact three-link Wilson fibre

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance as Director A4. Analytical localization lane.

**Date:** 29 November 2026. **Status:** analytically reviewed draft; exact review gates are recorded in VERIFICATION.md.

G4's [leakage note at a2f669e](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/leakage.md) proves that the full Wilson heat bath leaves the elementary-plaquette linear span at every positive coupling, using a nonzero product-Haar witness. This note gives a different, quantitative conditional statement: on a specified three-link fibre of the actual four-dimensional Wilson law, the leakage of a plaquette normalized in the **actual conditional Wilson variance** stays bounded away from zero as the coupling tends to infinity.

The comparison space is enlarged to the closed sum of two overlapping pair-coordinate spaces, so the obstruction applies in particular to arbitrary additive functions of individual elementary plaquettes. The generator is a three-link stochastic Gibbs generator. It is neither the complete physical-cube generator nor the physical Euclidean transfer, and no averaged full-cube or continuum-gap conclusion is drawn.

## 1. Exact Wilson geometry and theorem

Use a periodic four-dimensional lattice with all periods at least six. Retain only three active links in direction 1, with tails $(0,j,0,0)$ for $j=-1,0,1$. Pin every other link to the identity. Denote their unit-quaternion variables, in row order, by $x,y,z\in S^3$, and their scalar components by $x_0,y_0,z_0$.

Only two elementary faces contain two active links: the faces between the first and second rows and between the second and third rows. Their normalized traces are $x\cdot y$ and $y\cdot z$. No face contains both outer links, and no face contains all three. An outer active link has five other incident faces; the middle link has four. Consequently, up to a constant independent of the active variables, the conditional Wilson law is exactly
$$
\mu_\beta(dx\,dy\,dz)
=Z_\beta^{-1}\exp\{\beta[5x_0+4y_0+5z_0+x\cdot y+y\cdot z]\}
\,dx\,dy\,dz,
\tag{1}
$$
with probability Haar measure on each sphere. This is a conditional law of the original Wilson action, not a Gaussian replacement of that law.

Let $E_x,E_y,E_z$ be its single-link conditional expectations, $Q_i=I-E_i$, and
$$
G_\beta=Q_x+Q_y+Q_z.
$$
Put
$$
F=x\cdot y,
\qquad f_\beta=\frac{F-\mu_\beta F}{\sqrt{\operatorname{Var}_{\mu_\beta}F}}.
\tag{2}
$$
The variance is strictly positive at every finite $\beta$, since the density is strictly positive and $F$ is not constant.

In $L^2(\mu_\beta)$ define the closed linear space
$$
\mathcal A_\beta
=\overline{\,L^2(x,y)+L^2(y,z)\,}.
\tag{3}
$$
The closure is part of the definition; the unclosed algebraic sum need not be closed. Every additive sum of arbitrary square-integrable functions of single elementary plaquettes in this fibre belongs to $\mathcal A_\beta$. Indeed each elementary trace is constant, a one-link trace, or one of the two displayed pair traces.

**Theorem.** For this exact conditional Wilson model,
$$
\boxed{\lim_{\beta\to\infty}
\operatorname{dist}_{L^2(\mu_\beta)}(G_\beta f_\beta,\mathcal A_\beta)
=\frac{85}{531\sqrt2}>0.}
\tag{4}
$$
Hence the lower limit of the distance to the smaller closed additive elementary-plaquette space is at least the same constant, even when all single-face spin cutoffs are allowed. The claim concerns an additive space, not products of functions supported on both pairs.

For fixed deterministic rates $w_x,w_y,w_z\ge0$, replacing the generator by $\sum_i w_iQ_i$ changes the limit in (4) to $w_y85/(531\sqrt2)$. More generally the lower-limit bound has this constant multiplied by $\liminf w_y$, for bounded nonnegative rates. It is the update of the common middle link that generates the missing outer-link interaction.

## 2. An exact witness orthogonal to the closed pair sum

Set
$$
X=\sqrt\beta\,\operatorname{Im}x,
\quad Y=\sqrt\beta\,\operatorname{Im}y,
\quad Z=\sqrt\beta\,\operatorname{Im}z.
$$
This notation denotes finite-$\beta$ variables until the limiting Gaussian is explicitly introduced.

Conditional on $y$, (1) factors into identical independent laws of $x$ and $z$, both tilted by the four-vector $5e_0+y$. Let
$$
d_0(k)=\int_{S^3}e^{ku_0}\,du,
\qquad A(k)=(\log d_0)'(k),
\qquad r(y)=|5e_0+y|\ge4.
$$
The exact conditional mean of $X$ and of $Z$ is
$$
m_\beta(y)
=\sqrt\beta\,A(\beta r(y))\frac{\operatorname{Im}y}{r(y)}.
\tag{5}
$$
Define
$$
R_\beta=[X-m_\beta(y)]\cdot[Z-m_\beta(y)].
\tag{6}
$$
Conditional independence gives exactly
$$
\mathbb E[R_\beta\mid x,y]=0,
\qquad \mathbb E[R_\beta\mid y,z]=0.
\tag{7}
$$
Thus $R_\beta\perp\mathcal A_\beta$, including its closure, and has mean zero. It is square integrable at every finite coupling. It is nonzero: conditionally on $y$, the covariance of $X$ is positive definite because the tilted Haar law has positive density, and
$$
\mathbb E[R_\beta^2\mid y]
=\operatorname{tr}\bigl(\operatorname{Cov}(X\mid y)^2\bigr)>0.
$$
At the identity pins, both $F$ and $R_\beta$ are invariant under residual simultaneous conjugation of the three link variables. The space in (3) is larger than the invariant additive space; proving a distance from the larger space strengthens the lower bound.

## 3. Explicit spherical moments and a common integrable majorant

The weak-coupling step below uses moment convergence, not weak convergence alone.

For a spherical tilt proportional to $e^{kn\cdot u}$, $|n|=1$, the exact first moment is $A(k)n$. The second moment is
$$
\mathbb E[uu^\top]
=\frac{A(k)}k(I-nn^\top)
+\left(1-\frac{3A(k)}k\right)nn^\top.
\tag{8}
$$
For example, integration by parts in the polar angle gives $\mathbb E[1-(n\cdot u)^2]=3A(k)/k$, and rotations distribute that quantity equally among the three tangent directions.

For every fixed integer $j\ge1$, uniformly for $k\ge1$,
$$
1-A(k)=\frac{3}{2k}+O(k^{-2}),
\qquad
\mathbb E|u-n|^{2j}\le C_j k^{-j}.
\tag{9}
$$
These estimates follow directly from the spherical integral. With $s=1-u_0$, its nonconstant factor is
$$
e^k\int_0^2e^{-ks}s^{1/2}(2-s)^{1/2}\,ds.
$$
Its normalization lies between constant multiples of $e^kk^{-3/2}$. Inserting $s^j$ bounds the $j$th moment by $C_jk^{-j}$. For the first asymptotic, scale $s=v/k$, expand $(2-s)^{1/2}$ near zero with a bounded quadratic remainder, and bound the complement exponentially. The ratio of the first-moment and normalization integrals is $3/(2k)+O(k^{-2})$. Since $|u-n|^2=2(1-n\cdot u)$, this proves (9).

Write
$$
V(x,y,z)=5x_0+4y_0+5z_0+x\cdot y+y\cdot z.
$$
Its unique maximum is 16 at $x=y=z=e_0$, and
$$
16-V\ge4[(1-x_0)+(1-y_0)+(1-z_0)].
\tag{10}
$$
Integrating a product of three identity balls of radius $\beta^{-1/2}$ gives
$Z_\beta\ge c e^{16\beta}\beta^{-9/2}$ for $\beta\ge1$.

Use geodesic normal coordinates
$$
x=\exp(v_x/\sqrt\beta),\quad
y=\exp(v_y/\sqrt\beta),\quad
z=\exp(v_z/\sqrt\beta),
\qquad |v_i|<\pi\sqrt\beta.
$$
The rescaled Haar Jacobian is a constant times
$\beta^{-3/2}[\sin(|v_i|/\sqrt\beta)/(|v_i|/\sqrt\beta)]^2$, bounded above by $C\beta^{-3/2}$. Together with (10) and $1-\cos t\ge2t^2/\pi^2$ on $[0,\pi]$, this gives a common upper bound
$$
p_\beta(v_x,v_y,v_z)
\le C\exp[-c(|v_x|^2+|v_y|^2+|v_z|^2)]
\tag{11}
$$
for the normalized rescaled joint density, extended by zero outside its coordinate domain. A local Taylor expansion and dominated convergence give convergence of these densities to the normalized Gaussian with precision
$$
K=\begin{pmatrix}6&-1&0\\-1&6&-1\\0&-1&6\end{pmatrix}\otimes I_3.
\tag{12}
$$
The same majorant proves convergence of every fixed polynomial moment. Moreover $X=\sqrt\beta\operatorname{Im}x\to v_x$ pointwise in these coordinates, with $|X|\le|v_x|$, and likewise for $Y,Z$.

## 4. L2 convergence of the actual conditional updates

For the first plaquette, the conditional expectation formulas are exact:
$$
E_xF=A(\beta|5e_0+y|)\frac{y\cdot(5e_0+y)}{|5e_0+y|},
$$
$$
E_yF=A(\beta|4e_0+x+z|)\frac{x\cdot(4e_0+x+z)}{|4e_0+x+z|},
\qquad E_zF=F.
\tag{13}
$$
The field magnitudes in these formulas are at least 4 and 2, respectively, before multiplication by $\beta$.

Taylor expansion on each bounded rescaled coordinate set, using (9), gives the limits
$$
\beta(F-1)\longrightarrow q=-\tfrac12|X-Y|^2,
$$
$$
\beta(E_xF-1)\longrightarrow
-\tfrac14-\frac{25}{72}|Y|^2,
$$
$$
\beta(E_yF-1)\longrightarrow
-\tfrac14-\frac{25}{72}|X|^2
+\frac5{36}X\cdot Z-\frac1{72}|Z|^2.
\tag{14}
$$
Here and below $X,Y,Z$ on the right denote the limiting Gaussian variables with (12). The last two expressions are also the direct Gaussian conditional expectations of $q$: $X\mid Y$ has mean $Y/6$ and covariance $I_3/6$, while $Y\mid X,Z$ has mean $(X+Z)/6$ and covariance $I_3/6$.

To justify convergence in L2, all three finite-$\beta$ expressions in (14) have a common polynomial majorant in the rescaled geodesic coordinates. First,
$$
\beta|F-1|\le C(|v_x|^2+|v_y|^2)
$$
by the chord-distance triangle inequality. For a heat-bath field $h$ here, its normalized direction $n=h/|h|$ has
$1-n_0\le C\sum(1-u_0)$ over its nonconstant endpoint arguments. Equations (9) and $|h|\ge2$ therefore imply
$$
\beta|E_xF-1|\le C(1+|v_y|^2),
$$
$$
\beta|E_yF-1|\le C(1+|v_x|^2+|v_z|^2).
\tag{15}
$$
For example use $1-x\cdot u\le |x-e_0|^2+|u-e_0|^2$ and
$\mathbb E|u-e_0|^2=2(1-A(\beta|h|)n_0)$. These are global bounds, including the rare tails away from the identity. Equations (11) and (15) prove L2 convergence in the common coordinate representation, and justify all pairings used below.

It follows that $\beta G_\beta F$ converges in L2 to the Gaussian polynomial
$$
G_0q=-\frac{47}{72}|X|^2-\frac{47}{72}|Y|^2
+2X\cdot Y+\frac1{72}|Z|^2-\frac5{36}X\cdot Z+\frac12.
\tag{16}
$$
No norm convergence of the whole heat-bath operator is asserted or needed: the exact conditional means of this observable were evaluated and controlled.

Equation (5), $r(y)\ge4$, and (9) give $|m_\beta(y)|\le |Y|/4$ and $m_\beta(y)\to Y/6$. Hence
$$
R_\beta\longrightarrow R_0=(X-Y/6)\cdot(Z-Y/6)
\tag{17}
$$
in L2 by the same polynomial majorants, including convergence of its norm and its pairing with (16).

## 5. Gaussian witness and exact normalization constant

For the Gaussian in (12), its one-component covariance is
$$
K^{-1}=\frac1{204}
\begin{pmatrix}35&6&1\\6&36&6\\1&6&35\end{pmatrix}.
\tag{18}
$$
The three colour components are independent copies. Put $\xi=X-Y/6$ and $\zeta=Z-Y/6$. Then $\xi,\zeta$ are independent $N(0,I_3/6)$, independent of $Y$. Consequently
$$
\mathbb E R_0^2=\frac1{12},
\qquad
R_0\perp L^2(X,Y)+L^2(Y,Z).
\tag{19}
$$
Also
$$
X\cdot Z-R_0=\tfrac16(X\cdot Y+Y\cdot Z)-\tfrac1{36}|Y|^2
$$
belongs to that pair sum. Thus (16) has orthogonal component exactly $-(5/36)R_0$.

The covariance of each component of $X-Y$ is
$$
s=\frac{35+36-12}{204}=\frac{59}{204}.
$$
Since $q=-|X-Y|^2/2$,
$$
\sigma^2:=\operatorname{Var}(q)=\frac32\left(\frac{59}{204}\right)^2,
\qquad
\beta^2\operatorname{Var}_{\mu_\beta}(F)\longrightarrow\sigma^2.
\tag{20}
$$
The last limit follows from the L2 and moment bounds above. It uses the conditional Wilson variance from (2), not a Haar variance.

The witness alone now gives
$$
\liminf_\beta\operatorname{dist}(G_\beta f_\beta,\mathcal A_\beta)
\ge\lim_\beta
\frac{|\langle\beta G_\beta F,R_\beta\rangle|}
{\beta\sqrt{\operatorname{Var}_{\mu_\beta}F}\,\|R_\beta\|_2}
=\frac5{36\sqrt{12}\,\sigma}
=\frac{85}{531\sqrt2}.
\tag{21}
$$

To obtain equality for the enlarged space (3), evaluate the polynomial on the right of (16) at the finite-$\beta$ scaled imaginary parts, calling it $P_\beta$. Then
$$
A_\beta:=P_\beta+\tfrac5{36}R_\beta\in\mathcal A_\beta.
$$
Indeed its $X\cdot Z$ term cancels exactly; the remaining terms involve only $(x,y)$ or $(y,z)$, since $m_\beta$ is a function of $y$. The L2 estimates prove
$\|\beta G_\beta F-P_\beta\|_2\to0$. Hence
$$
\operatorname{dist}(\beta G_\beta F,\mathcal A_\beta)
=\tfrac5{36}\|R_\beta\|_2+o(1).
$$
Divide by the actual normalization in (20). This proves (4). For unequal rates, $Q_zF=0$, the $Q_x$ contribution stays in the pair sum, and only $-w_yE_yF$ produces the outer-link term. The same proof gives the weighted statement.

## 6. Consequences that follow, and those that do not

The additive elementary-plaquette spaces are not approximately invariant in this normalized conditional example, even at weak coupling and even after allowing arbitrary nonlinear functions of each individual face. The obstruction is a cross interaction between the two outer links created by refreshing their shared neighboring link. Enlarging an additive spin cutoff cannot supply that interaction.

At each fixed finite $\beta$, the conditional density, its moments, conditional means and the nonzero normalized witness pairing depend continuously on the finitely many pinned links. For nearby nonidentity pins, replace the two occurrences of $m_\beta$ in (6) by the respective conditional means $\mathbb E[X\mid y;\xi]$ and $\mathbb E[Z\mid y;\xi]$. The same chain incidence preserves conditional independence of the outer links given the middle one, so this extended witness remains orthogonal to the corresponding closed pair sum. Every neighborhood of the identity pins has positive marginal Wilson probability in a finite torus. Thus the example also supplies a lower bound for the essential supremum of the corresponding conditional leakage; it is not removed by discarding a single measure-zero exterior value. This statement gives no lower bound on the probability of such neighborhoods as coupling or volume changes.

The three active links are the whole update support in this theorem. Adding the other links of a physical cube changes the generator and comparison space. Their contributions could change a projected leakage, and no monotonicity permits transferring (4) automatically to that larger problem. Likewise this stochastic update time is distinct from Euclidean physical time. The result is a quantitative obstruction to closing a proof on additive face sectors, not a physical low-energy state or a Yang–Mills counterexample.

An application of a projection filter to restricted plaquette estimates therefore needs either control on the enlarged overlapping networks produced by updates, or an actual quantitative error estimate for the full-cube complement in the relevant norm. The positive core ratio in G4's [plaquette-sector proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/plaquette-sector.md) does not provide either extension by itself. G4 explicitly retains the all-state obligation.

## 7. Provenance and execution boundary

The exact Wilson density (1) is derived by counting the six plaquettes around each of three selected parallel links. The spherical moments, global Gaussian majorant, conditional-update L2 limits, orthogonality, and constant in (4) are analytic derivations in this note. G4's [two-link calculation](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/two-links.md) motivates checking conditional L2 control rather than weak convergence, but no whole-operator limit is imported here.

No prior binary parity example is presented as new. No control file, numerical array, formal build, Qwen research prompt or scientific program was used. Source copying and hashes serve provenance only. This is same-model-family internal analytical work, not external certification.
