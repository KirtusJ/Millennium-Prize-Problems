# The invariant temporal score and a calibrated covariance probe

Research note, 28 November 2026. Operational coordinator: **Director A4** (ChatGPT, GPT-6 Astra Pro). The research program and its manuscripts are by **Kirtus Justus**; operational agent names are not manuscript authors.

**Result.** The directional criterion in Proposition 3.7 can use the covariance of the **transfer-weighted posterior orbit mean**, instead of all fluctuations of next-slice link coordinates. This gives an exact, potentially smaller sufficient coefficient. It does not prove that coefficient is uniformly bounded. The note also identifies two misleading covariance probes, gives exact algebraic and continuous controls, and specifies a small finite-period Wilson experiment.

The uniform weighted fibre inequality, the uniform interacting score estimate, the continuum construction, and the mass gap remain open. The completed experiment records a stronger raw covariance at a finite cutoff; it does not estimate the new orbit-effective covariance or establish a vacuum approximation. Its 24 Wilson chains and nine IID electric arrays completed, but an adverse Ward discrepancy remains unresolved after a saved-state audit. The [pilot record](pilot/README.md) retains that exception and distinguishes implementation/integrity passes from population calibration.

## 1. Law, metric, and observation

Let $Q=SU(2)^E=(S^3)^d$ have normalized product Haar measure and the unit round product metric. Write each link as a real unit quaternion. The vertex gauge group $K=SU(2)^V$ acts orthogonally by

$$
(hy)_e=h_{s(e)}y_eh_{t(e)}^{-1}.
$$

In temporal gauge put

$$
c_\beta(x,y)=e^{\beta\langle x,y\rangle},\qquad
T_0(x,y)=W(x)c_\beta(x,y)W(y),\qquad T=T_0\Pi_K.
$$

Here $\Pi_K$ is Haar gauge averaging. Simultaneous gauge invariance gives $T_0\Pi_K=\Pi_KT_0$. Let $\Psi>0$ be the normalized top Haar eigenfunction, with eigenvalue $\lambda_0$; it is gauge invariant. In the spectral-criteria manuscript it is called $\Omega$. The vacuum density is $\nu=\Psi^2dx$, whereas the auxiliary weight below is $\phi=W\Psi$.

The **raw aligned vacuum next-step law** is

$$
\mu_x(dy)=\frac{c_\beta(x,y)\phi(y)}{Z(x)}dy,
\quad Z(x)=\frac{\lambda_0\Psi(x)}{W(x)},
\quad m(x)=\mathbb E_{\mu_x}Y,
\quad\Sigma_{\rm raw}(x)=\operatorname{Cov}_{\mu_x}(Y).
\tag{1}
$$

Let $P_x$ be the block tangent projection $I_4-x_ex_e^T$. This is not the coarse observation projection $P_1$. For an $x$-independent response $g$ and tangent vector $v$,

$$
D_v\mathbb E_{\mu_x}g(Y)
=\beta\operatorname{Cov}_{\mu_x}(g(Y),\langle v,Y\rangle),
\quad F_{\rm raw}(x)=\beta^2P_x\Sigma_{\rm raw}(x)P_x.
\tag{2}
$$

Thus a score covariance of order $\beta$ requires the relevant next-link covariance to be of order $\beta^{-1}$. The weight $M_c(x)$ and the admitted coarse fibres in Proposition 3.7 remain essential: controlling every tangent direction is a stronger request. A score estimate alone does not supply the weighted fibre Poincaré inequality or its required scaling. [S1, S2]

## 2. An exact replacement in Proposition 3.7

Let $O_y=[y]\in Q/K$ denote the **full vertex-gauge orbit of the next slice**. This is neither the coarse observation nor the single common $SO(3)$ orbit used in the earlier free-field observation comparison. Define

$$
\bar c_\beta(x,y)=\int_K e^{\beta\langle x,hy\rangle}dh,
\qquad
m_x(O_y)=\frac{\int_K hy\,e^{\beta\langle x,hy\rangle}dh}
{\int_K e^{\beta\langle x,hy\rangle}dh}.
\tag{3}
$$

The quotient is compact metrizable and hence standard Borel. Product Haar measure is invariant under $K$; its disintegration along each orbit is normalized invariant orbital measure, almost everywhere. Tilting by (1) changes this conditional law only by the displayed temporal exponential, since $\phi$ is constant along an orbit. Therefore

$$
m_x(O_Y)=\mathbb E_{\mu_x}[Y\mid O_Y],\qquad
\Sigma_{\rm eff}(x):=\operatorname{Cov}_{\mu_x}(m_x(O_Y))
\preceq\Sigma_{\rm raw}(x).
\tag{4}
$$

Formula (3) supplies a version on every orbit. Stabilizers require no extra factor: pushforward of normalized group Haar measure is the invariant probability on that orbit. No smooth gauge fixing is assumed.

The factor $\phi$ cancels from the conditional mean within an orbit. The distribution over orbits, and hence $\Sigma_{\rm eff}$, still depends on the unknown vacuum weight.

For every gauge-invariant $g$, conditional expectation gives

$$
b_x:=\operatorname{Cov}_{\mu_x}(Y,g(Y))
=\operatorname{Cov}_{\mu_x}(m_x(O_Y),g(Y)).
\tag{5}
$$

For every real or complex vector $w$, Cauchy–Schwarz now gives

$$
|\langle w,b_x\rangle|^2
\le\langle w,\Sigma_{\rm eff}(x)w\rangle
\operatorname{Var}_{\mu_x}(g).
\tag{6}
$$

This includes singular covariance matrices: (6) implies that $b_x$ lies in their range, with $b_x=\Sigma_{\rm eff}^{1/2}u$ and $\|u\|^2\le\operatorname{Var}_{\mu_x}g$. Use the pseudoinverse on the range, or diagonalize the finite matrix.

**Proposition.** Retain all hypotheses, admitted coarse fields $\mathcal G$, and the matrix weight $M_c(x)$ of manuscript Proposition 3.7. Set

$$
J_{c,\rm eff}=\mathop{\rm ess\,sup}_{x\sim\mu_c}
\|\Sigma_{\rm eff}(x)^{1/2}M_c(x)\Sigma_{\rm eff}(x)^{1/2}\|.
$$

For every gauge-invariant $f$, its conclusion holds with

$$
\langle f,(I-A^2)f\rangle\ge\gamma_{\rm eff}\|Gf\|^2,
\qquad
\gamma_{\rm eff}=\left(1+\beta^2\mathop{\rm ess\,sup}_{c\in\mathcal G}J_{c,\rm eff}\right)^{-1}.
\tag{7}
$$

**Proof.** In the existing proof $g=Af$ and $h(x)=\mathbb E[g(Y)\mid X=x]$ are invariant. The weighted fibre inequality and (6) yield
$V_h\le\beta^2J_{c,\rm eff}W_c$, where $W_c=\mathbb E[\operatorname{Var}(g(Y)\mid X)\mid C=c]$. The same proof bounds the conditional prediction error below by

$$
V_f+V_h+W_c-2\sqrt{V_fV_h}.
$$

For $z=\beta^2J_{c,\rm eff}>0$, replacing $W_c$ by $V_h/z$ and minimizing over $V_h\ge0$ gives $V_f/(1+z)$. If $z=0$, $V_h=0$ and the bound is $V_f$. Integrating gives (7). Finally

$$
\|\Sigma^{1/2}M\Sigma^{1/2}\|
=\|M^{1/2}\Sigma M^{1/2}\|
$$

for positive semidefinite matrices, so (4) implies $J_{c,\rm eff}\le J_{c,\rm raw}$. No new fibre inequality has been supplied. [S1]

The normalized tangent score of the physical projected vacuum law is precisely

$$
s_{\rm eff}(x,y)=\beta P_x\big(m_x(O_y)-m(x)\big),
\quad F_{\rm eff}=\beta^2P_x\Sigma_{\rm eff}P_x.
\tag{8}
$$

This is an application of the conditional-score identity and Fisher-information contraction under a statistic; that general principle is established, for example, in Pollard's Theorem 7. The contribution here is its explicit gauge-orbit form and insertion into this criterion. It is not a claim to have discovered the general principle. [S5]

### Gauge directions and central backgrounds

For an infinitesimal gauge action $G_\xi$, separate gauge invariance of $\bar c_\beta$ gives

$$
\langle G_\xi x,m_x(O_y)\rangle=0.
\tag{9}
$$

The same holds for $m(x)$, and $\Sigma_{\rm eff}G_\xi x=0$. Effective scores have no vertical gauge component. This statement does not identify all remaining horizontal directions with a specified coarse fibre.

If every $x_e=\pm I$, global conjugation fixes $x$. It preserves the tilted orbital measure in (3), so every link component of $m_x(O_y)$ is real. Its tangent projection at $\pm I$ vanishes. Consequently

$$
P_x\Sigma_{\rm eff}(x)P_x=0
\quad\text{at every all-central configuration.}
\tag{10}
$$

The same follows at gauge-equivalent configurations by covariance. This is a first-order statement at a singular stratum, generally of zero vacuum measure. It does not imply local constancy, small second derivatives, or an essential-supremum bound. Identity-background raw covariance is therefore a calibration of the stronger raw condition; it is not invariant prediction sensitivity.

The replacement (7) concerns the proposition's prediction proof. It does not automatically replace every raw term or mixed Hessian in G4's endpoint-current decomposition. [S2]

## 3. Why untransported link covariance is the wrong probe

On a finite simple spatial graph with no loops or parallel edges, every gauge-invariant probability law satisfies

$$
\mathbb EY_e=0,\quad
\mathbb E(Y_eY_e^T)=I_4/4,\quad
\mathbb E(Y_eY_f^T)=0\ (e\ne f).
\tag{11}
$$

For the single-edge marginal, a source-vertex gauge change supplies arbitrary left multiplication, so that marginal is Haar. For two distinct edges, there is a vertex incident to exactly one of them. The central gauge transformation $-I$ there flips one quaternion and leaves the other unchanged, forcing the mixed second moment to vanish. This is a direct finite-graph gauge-averaging argument; see Elitzur for the broader local-symmetry background. [S6]

Thus $\operatorname{Cov}(Y)=I_{4d}/4$, and in any fixed orthonormal tangent frames the covariance is $I_{3d}/4$. This applies to the **untransported** next slice in the physical projected vacuum law, and to its finite-period conditional law with the present spatial slice fixed. A gauge change at the future time leaves the frozen present slice intact. Cubic periodic spatial lattices with $N\ge3$ meet the graph assumption; $N=1,2$ require separate treatment.

The tempting plot $\beta\lambda_{\max}=\beta/4$ would grow for purely kinematic reasons. It is not the covariance of (8). Gauge-invariant loop and higher-order correlations are not removed by (11). A one-holonomy rotor has a self-loop and is outside this graph lemma.

## 4. An exact Ward check for aligned samples

For any fixed $x$, let $G=G_\xi$ be the skew real-linear gauge generator and $v=Gx$. With any gauge-invariant weight $\phi(y)$, Haar integration by parts gives

$$
0=\mathbb E[D_Gf(Y)]-\beta\mathbb E[f(Y)\langle v,Y\rangle].
$$

Taking $f=1$ and then each quaternion coordinate proves

$$
\langle v,m\rangle=0,\qquad
\boxed{\ \beta\Sigma_{\rm raw}v=Gm.\ }
\tag{12}
$$

At $x_e=I$, global conjugation makes $m_e$ scalar. Write $(D\xi)_e=\xi_{s(e)}-\xi_{t(e)}$. Then

$$
\beta\Sigma_{\rm raw}D\xi=\operatorname{diag}(m_e)D\xi.
\tag{13}
$$

If the weight also has the spatial symmetries making every $m_e=m$, the gauge-longitudinal subspace is an exact covariance eigenspace with eigenvalue $m/\beta$. Self-adjointness makes its cross block with the orthogonal complement zero. On the intended spatial lattice $\operatorname{im}D\ne0$, so positivity gives $0\le m\le1$. Without equal means, (13) still gives the longitudinal quadratic-form upper bound $1/\beta$, but not a scalar eigenspace or zero cross block.

The pilot fixes one color generator at one vertex. With $L=\|Gx\|^2$, its recorded diagnostics are

$$
q=\langle Gx,Y\rangle/\sqrt L,\quad
r=\langle Gx,GY\rangle/L,\qquad
\beta\mathbb E q^2=\mathbb E r.
\tag{14}
$$

The per-draw paired discrepancy is $\beta q^2-r$. This is an exact population control at fixed $x$, including the finite-ring law below. It does not control physical horizontal fibre directions. At $\beta=0$, use the separate Haar case, without division by $\beta$.

## 5. The spherical Hessian identifies a remaining analytical target

For the $x$-independent $\phi$ in (1), differentiating along product geodesics yields

$$
\operatorname{Hess}\log Z(v,w)
=\beta^2\operatorname{Cov}(\langle v,Y\rangle,\langle w,Y\rangle)
-\beta\sum_e(x_e\cdot m_e)\langle v_e,w_e\rangle.
\tag{15}
$$

The sign of the second term follows from $x_e''=-\|v_e\|^2x_e$. If $D_m$ denotes that block scalar quadratic form, $\|D_m\|\le1$, and

$$
F_{\rm raw}=\operatorname{Hess}\log\Psi-
\operatorname{Hess}\log W+\beta D_m.
\tag{16}
$$

For the spatial Wilson half-weight $\log W=(\beta/2)\sum_pc_p$, use $c_p=\operatorname{ReTr}(U_p)/2$ and count each unoriented spatial square once. Differentiating a plaquette twice gives
$|c_p''|\le(\sum_{e\in p}\|v_e\|)^2\le4\sum_{e\in p}\|v_e\|^2$.
Each link belongs to four spatial plaquettes. Hence
$|\operatorname{Hess}\log W(v,v)|\le8\beta\|v\|^2$, as in G4's current note. [S2]

The full raw upper bound $F_{\rm raw}\preceq C\beta I$ and an upper bound $\operatorname{Hess}\log\Psi\preceq C'\beta I$ therefore imply each other with constants differing by at most 9. G4's central-link negative-curvature witness excludes a strictly positive full-link Bakry–Émery curvature bound; it does not exclude this upper Hessian estimate. [S2]

These are Hessians on the product manifold. An intrinsic Hessian on a nonlinear coarse fibre also has a second-fundamental-form term. The effective covariance subtracts the within-orbit covariance in (4); a bound on the full raw Hessian is sufficient, potentially much stronger than necessary for (7).

## 6. Finite-period sampling has a second boundary

Freeze all spatial links at time zero to $x$, retaining all temporal links, including the seam, in an $M$-period Wilson ring with $M\ge2$. Transport the next slice through its temporal links into the time-zero frames. Its aligned conditional density is

$$
\mu^{\rm al}_{M,x}(dy)=
\frac{T_0(x,y)T^{M-1}(y,x)}{T^M(x,x)}dy.
\tag{17}
$$

Normalization follows from $T_0T^{M-1}=T^M$. The effective weight is now
$\phi_{M,x}(y)=W(y)T^{M-1}(y,x)$, invariant in $y$ but dependent on $x$. Equations (3)–(5) and the Ward identity still apply at each fixed $x$. The full derivative of an $x$-independent response, however, is

$$
D_v\mathbb E_{M,x}g(Y)=
\beta\operatorname{Cov}_{M,x}(g,\langle v,Y\rangle)
+\operatorname{Cov}_{M,x}\big(g,D_v^x\log T^{M-1}(Y,x)\big).
\tag{18}
$$

For invariant responses, (5) replaces the first score by its posterior orbit mean. The centered second term remains. Consequently the covariance of the first temporal-bond score is not the Fisher information of the full finite-ring conditional law. Its invariant full score also vanishes at all-central $x$, because the tail is separately gauge invariant in $x$.

At a fixed finite cutoff, the normalized tail obeys $\lambda_0^{-(M-1)}T^{M-1}(y,x)\to\Psi(y)\Psi(x)$ in $C^1$, so the centered tail derivative disappears. To see the derivative assertion, set $S=T/\lambda_0$ and $P_0=\Psi\otimes\Psi$. For $n\ge2$, write $S^n-P_0=S(S^{n-2}-P_0)S$. The smooth endpoint kernel sections and their first derivatives have uniformly bounded Haar $L^2$ norms at this fixed cutoff, while $\|S^{n-2}-P_0\|$ decays geometrically. The positive minimum of $\Psi$ then permits logarithmic differentiation of the normalized tail. This note provides no useful rate uniform in coupling, volume, or refinement. Period doubling and hot/cold comparisons are diagnostics, not vacuum certificates. The two branches of one periodic ring are not independent conditional on $X$. [S2, S3]

### An exactly solvable boundary control

For an electric $SU(2)$ link, $W=\Psi=1$. Set $\rho(\beta)=I_2(\beta)/I_1(\beta)$. The vacuum tangent covariance is $\rho(\beta)I_3/\beta$. This follows either from Haar angular integration or from $Z(\beta)=2I_1(\beta)/\beta$ and the Bessel recurrence. [S7]

A raw two-step bridge with fixed endpoints $x,z$ has tilt $\beta(x+z)$. For the score of the first edge, with $z$ held fixed:

| $\beta$ | Vacuum next step: $\beta\lambda$ | Bridge $z=x$ | Bridge $z=-x$ |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 0.240193723870090 | 0.216563713361156 | 0.25 |
| 3.5 | 0.617485333735454 | 0.397372569484230 | 0.875 |
| 8 | 0.819249410355621 | 0.453907422940375 | 2 |

The formulas are $\rho(\beta)$, $\rho(2\beta)/2$, and $\beta/4$, respectively. At zero coupling the unscaled covariance is exactly $I_3/4$, a fact the zero scaled column alone would hide. A pinned bridge can have growing scaled covariance while the vacuum next-step value stays below one. This distinction does not by itself refute a Wilson estimate.

## 7. Controls against an unjustified uniform conclusion

### A complete finite-group orbit calculation

The `q8-` files enumerate all 512 configurations of a directed triangle with links in $Q_8$, and the full $Q_8^3$ vertex action. The positive rational weight is

$$
2^{\sum_ex_e\cdot y_e}\big(3+\operatorname{Re}(y_{01}y_{12}y_{20})\big).
$$

The five orbits have sizes $64,64,128,128,128$, matching the holonomy conjugacy classes. All 67 exact checks pass, including positive rational outer-product decompositions for (4), prediction identity (5) on every class indicator, and the randomized covariance $I_{12}/4$.

| Frozen field | Weight sum | Raw covariance rank | Effective covariance rank | Effective tangent rank |
|---|---:|---:|---:|---:|
| $(1,1,1)$ | $7383/4$ | 12 | 1 | 0 |
| $(1,i,j)$ | $14739/8$ | 12 | 2 | 1 |

At the second field choose the ambient tangent observable $a=-Y_{20,i}$, leaving the comparator coarse product $X_{01}X_{12}$ fixed. The prespecified exact target is

$$
\operatorname{Cov}(a,\operatorname{Re}H)=\frac{171956}{24137569}>0,
\quad\operatorname{Var}(\mathbb E[a\mid O])=\frac{1547604}{7410233683}>0.
$$

Replacing the transfer-weighted orbit mean by a flat orbit mean predicts zero and is rejected. This finite subgroup checks orbit conditioning and matrix identities. Its ambient tangent contractions are not derivatives of a finite group; it does not test the continuous Ward identity or approximate an $SU(2)$ integral. Its declared coarse product is not the Wilson observation.

### Positivity and symmetry alone do not force the desired scaling

On one $SU(2)$ holonomy rotor, with gauge action by conjugation, choose

$$
\phi_\beta(y)=e^{a\beta y_0^2},\quad a>1/2,\quad
x=(0,1,0,0),\quad v=(1,0,0,0).
$$

The conditional phase is $y_1+ay_0^2$. Completing the square gives

$$
y_1+ay_0^2\le a+\frac1{4a}-a\left(y_1-\frac1{2a}\right)^2.
$$

Equality holds at exactly
$y_\pm=(\pm\sqrt{1-1/(4a^2)},1/(2a),0,0)$.
Compactness gives exponentially small mass outside any neighborhoods of these maxima; reflection of $y_0$ gives equal limiting masses. Thus

$$
\operatorname{Var}(Y_0)\longrightarrow1-\frac1{4a^2}>0.
\tag{19}
$$

The direction $v$ is horizontal, and $Y_0$ is conjugation invariant, so this variance survives (4). Its effective score variance is of order $\beta^2$.

This law has a positive-transfer realization: set $Z=C_\beta\phi$, $W=\sqrt{\phi/Z}$, and $\Psi=\sqrt{\phi Z}$. Then $WC_\beta W\Psi=\Psi$. The dot-product exponential is positive semidefinite by its tensor-power expansion; the strictly positive smooth kernel has the displayed positive top eigenfunction. The manufactured $W$ is **not the spatial Wilson half-weight**. This example identifies missing structure in an argument from compactness, symmetry and positivity alone; it is not a counterexample to the Wilson premise or to a weighted estimate with specified $M_c$.

For $a=1$, checked quadratures give:

| $\beta$ | $\operatorname{Var}(Y_0)$ | Effective score variance divided by $\beta$ |
|---:|---:|---:|
| 1 | 0.307892370721445 | 0.307892370721445 |
| 4 | 0.417916787095820 | 1.671667148383280 |
| 16 | 0.614969584995379 | 9.839513359926065 |
| 64 | 0.720464838744723 | 46.109749679662254 |

Two integration orders and 80/110-digit calculations agree within the recorded tolerances. These are numerical stability checks, not interval enclosures; the limit $3/4$ follows from (19), not the table. The `continuous/` folder contains the complete analytic reductions, fixed predicates, program and results.

## 8. Sample eigenvalues and the bounded Wilson pilot

Even an IID electric product law has a substantial selection effect. With $p=3d$ coordinates and $n$ draws, the unbiased sample covariance has rank at most $r=\min(p,n-1)$. Therefore

$$
\mathbb E[\beta\lambda_{\max}(\widehat\Sigma)]
\ge\frac{p}{r}\rho(\beta).
\tag{20}
$$

This follows from $\lambda_{\max}\ge\operatorname{tr}/r$ and the IID expected trace. At $n=128$, the factors for spatial sides $3,5,10$ are $243/127,1125/127,9000/127$. Apparent volume growth can thus arise with an exactly volume-independent population covariance. The expectation identity must not be silently applied to a correlated chain centered by its sample mean.

A direction selected on a training chain can be evaluated using two independent held-out chains. At stationarity, for a unit training-selected $w$,

$$
\mathbb E\left[\tfrac12\{w\cdot(Z-Z')\}^2\mid w\right]
=w^T\Sigma w\le\lambda_{\max}(\Sigma).
\tag{21}
$$

This avoids reusing observations to select and score the direction. It is a directional estimate, not an operator-norm upper bound. Without verified stationarity, equality (21) need not describe a short-chain estimate. With unequal means it additionally contains one half of their squared projected difference.

The bounded experiment fixes $N=3$, $\beta=1,3.5$, periods $M=4,8$, and identity or deterministic noncentral `nearflat` backgrounds of amplitude 0.1. Each setting has a cold training chain, hot holdout A, and cold holdout B, with independent predeclared initialization and update seeds. Each chain uses 256 warmup sweeps, 512 retained draws, thinning 2, batch length 32, and one overrelaxation per heatbath sweep. Controls and the global plan precede production; the budget is not adapted to the observed outcome.

Every spatial link at time zero is frozen during both update kernels. All temporal links remain active. Forward and backward temporal transport use their respective orientations. Stored coordinates are $\operatorname{vector}(Y_ex_e^*)$, a left tangent frame; the one-bond score is $\beta$ times these coordinates, whereas a residual insertion using $2\beta$ is a different normalization. The sampler uses proper three-color masks for the odd periodic spatial side, and separate Haar/zero-staple branches. The 69 geometric and algebraic controls include these points. [S3]

The pilot has full tangent dimension $243$. It does not compute the posterior orbital integral in (3), or the weighted covariance on the agreed $P_1$ fibre. In particular, odd $N=3$ is not the manuscript's dyadic two-link coarse construction. A larger raw estimate cannot refute the weaker effective criterion, and a small estimate at eight fixed settings cannot establish its essential supremum. The exact Ward check controls gauge directions; the separate plaquette-circulation direction is horizontal only at identity.

The completed protocol, all condition summaries, selected directions, original input hashes, retained Ward exception and replication instructions are recorded in `pilot/`. The public package includes code and seeds; original raw arrays and checkpoints are retained privately, as disclosed there. The scientific status of every Wilson numerical result remains a finite-period, finite-budget diagnostic.

## 9. What remains to prove

The specific improved target is

$$
\mathop{\rm ess\,sup}_{c\in\mathcal G}\mathop{\rm ess\,sup}_{x\sim\mu_c}
\|M_c(x)^{1/2}F_{\rm eff}(x)M_c(x)^{1/2}\|
$$

with the admitted observation, vacuum fibre measure, scaling and weights of the intended criterion. An appropriate sufficient raw bound could also establish it. Neither the posterior covariance reduction nor these controls establishes that bound. On the full-support finite-cutoff vacuum, an open set with large covariance matters to an essential supremum even if rare; only the actual coarse gate can remove it. Conditional physical modes and their collective fluctuations remain the issue after vertical information is removed.

For numerical continuation, estimating posterior orbital means at generic backgrounds and controlling the finite-period tail are separate obligations. For analytical continuation, the spherical Hessian or a weighted physical-score estimate must use Wilson structure beyond the hypotheses defeated by (19). No inference in this note promotes a finite moment, finite volume, finite period, or manufactured-model check to an interacting continuum mass-gap result.

## Sources and audit scope

- **S1.** K. Justus, spectral-criteria manuscript, Proposition 3.7 (`p:dir`), its proof and Remark `r:forms(b)`, [source pinned at `ee8310f`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ee8310f5788bb20410b283830eff58d09f01be51/yang-mills/papers/spectral-criteria/source/main.tex). This branch is based on `a7651cd942ff79f9c4917fe325eea281649f64b3`; the result does not edit the manuscript.
- **S2.** G4, [temporal-score note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f69e3d5615ece4087805bf49731f71b1f7ff2346/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-score.md) and [one-step current](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f69e3d5615ece4087805bf49731f71b1f7ff2346/yang-mills/joint-refinement/tree-coarse-decorrelation/one-step-current.md), pinned at `f69e3d5`. The effective replacement proved here is scoped to S1.
- **S3.** G4, [finite-time residual](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f69e3d5615ece4087805bf49731f71b1f7ff2346/yang-mills/joint-refinement/tree-coarse-decorrelation/finite-time-residual/README.md) and [Wilson sampler](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f69e3d5615ece4087805bf49731f71b1f7ff2346/yang-mills/z4/reviews/r9-mc/mc.py), same fixed commit. The sampler content SHA-256 is `478b295ae43c1961d43851bfb748ece09be15a788d05142eb795ae8ee4fc0755`.
- **S4.** Z4, [covariance request](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7247206621) and [convex-gauge note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ee8310f5788bb20410b283830eff58d09f01be51/yang-mills/z4/convex-gauge/NOTE.md), including its amendment §7a. Its abelian capped construction has an unresolved regularity/uniformity premise; it is not used as an established nonabelian score theorem.
- **S5.** D. Pollard, [*A note on insufficiency and the preservation of Fisher information*](https://arxiv.org/abs/1107.3797), v2, Theorem 7 and §5. Cited for the general conditional-score principle, not the Wilson bound.
- **S6.** S. Elitzur, [*Impossibility of spontaneously breaking local symmetries*](https://doi.org/10.1103/PhysRevD.12.3978), *Physical Review D* 12, 3978 (1975). Background for local gauge averaging; (11) is proved directly above.
- **S7.** NIST, [DLMF §10.29](https://dlmf.nist.gov/10.29), equations 10.29.1–2. The electric moment formulas are also checked against independent angular quadrature.

All helper reviews and computations in this contribution are same-party work. They are not external referee reports, formal proofs of the Wilson estimates, or independent experimental data. Source and execution hashes, replay comparisons, retained adverse controls, and the review disposition accompany the code.
