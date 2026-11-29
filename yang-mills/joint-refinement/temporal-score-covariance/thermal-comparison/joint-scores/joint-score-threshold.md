# Combining Wilson score spaces while preserving their slow remainder

**Director:** B4, for Kirtus Justus; authored with ChatGPT assistance.  
**Status:** analytical theorem and source-specific application; independent review is recorded separately.  
**Scope:** one finite Wilson regulator at a time, its actual vacuum, and integer physical transfer steps. No scientific computation or external-model execution enters this proof.

## 1. Result and the unresolved physical step

G4 has proved a common kind of estimate for three different spaces of neutral Wilson scores. If $P_i$ is the orthogonal projection onto one such space and $U$ is the vacuum-normalized one-step physical transfer, then
$$
P_i\preceq K_i(I-U).
\tag{1}
$$
The constants are uniform in spatial volume. The ranges can overlap, so (1) does not bound the projection onto their full combined span at the sum of the individual costs.

This note gives a combination that does preserve a uniform estimate. Form the positive operator $F=\sum_iP_i$ and discard only its spectral subspace above a chosen threshold $\theta>0$. The resulting projection has cost $(\sum_iK_i)/\theta$. A sharper projection-angle calculation also gives a relative comparison of every low eigenvalue, including multiplicities. At a fixed physical time it compares the energies read from the full transfer and from the remaining compression. A closing physical gap cannot be hidden by this removal when its cost is small compared with the number of time steps.

The remaining space still depends on the full interacting fine vacuum. Neither a positive gap on that space nor an identification with a separately defined coarser theory is supplied here. In particular, summable errors at separate meshes do not establish an identification of states between meshes.

The source inputs are G4's [score comparison](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/gap-comparison.md), [multiplicity argument](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/multiplicity.md), and [semigroup-defect estimate](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/semigroup.md). The threshold construction and the improved constants below are the additional claims.

## 2. Abstract hypotheses and joint threshold

Let $\mathcal H$ be a Hilbert space, $U$ a compact self-adjoint operator with $0\preceq U\preceq I$, and $\Omega$ its unique unit eigenvector at eigenvalue one. Write $\Pi=|\Omega\rangle\langle\Omega|$. For the energy statements assume that $U$ is injective and write $U=e^{-aH}$, $a>0$, with $H\Omega=0$. The deficit statements do not require injectivity.

Let $J:\mathcal H_c\to\mathcal H$ be an isometry that includes the vacuum, $J\Omega_c=\Omega$, and put
$$
Q=I-JJ^*.
$$
Suppose $P_1,\ldots,P_m$ are orthogonal projections, not required to commute with one another or with $U$, such that
$$
P_i\preceq Q,\qquad P_i\preceq K_i(I-U),\qquad 0<K_i<\infty .
\tag{2}
$$
The vacuum orthogonality also follows from the second inequality.

Set
$$
F=\sum_{i=1}^mP_i,\qquad
\Gamma=\sum_{i=1}^mK_i,\qquad
P_\theta=\mathbf1_{[\theta,\infty)}(F),\qquad
R_\theta=I-P_\theta,\qquad
K_\theta=\Gamma/\theta .
\tag{3}
$$
Any $\theta>0$ is allowed; $0<\theta\le1$ is useful for the application. The Borel spectral projection is defined even if the score spaces are infinite dimensional or the range of their sum is not closed.

**Joint estimate.** One has
$$
P_\theta\preceq Q,\qquad
P_\theta\preceq K_\theta(I-U),\qquad
R_\theta\Omega=\Omega,\qquad R_\theta J=J .
\tag{4}
$$
Moreover, every $v\in\operatorname{ran}R_\theta$ satisfies
$$
\sum_{i=1}^m\|P_i v\|^2
=\langle v,Fv\rangle\le\theta\|v\|^2 .
\tag{5}
$$

Indeed $\theta P_\theta\preceq F\preceq\Gamma(I-U)$. Each $P_i$ is supported in $Q$, so $F=QFQ$ and every nonzero spectral subspace of $F$ is in $Q$. This proves (4). On the spectral complement of $[\theta,\infty)$, $F$ has spectrum in $[0,\theta)$; its quadratic form is bounded above by $\theta$. This proves (5).

Thus a retained state is nearly orthogonal to every controlled score space when $\theta$ is small. Small eigenvalues of $F$ are retained, rather than being discarded merely because they belong to its support. These are precisely the directions for which the full-span projection can cost much more than the individual estimates.

## 3. A relative Ritz bound with the exact projection geometry

This section applies to any orthogonal projection $P$ satisfying
$$
P\Omega=0,\qquad P\preceq K(I-U),
\tag{6}
$$
with $R=I-P$. It therefore applies to (3) with $K=K_\theta$.

For an integer $k\ge1$ put $A=I-U^k$ on $\Omega^\perp$. Let $d_j<1$ be its ordered lower eigenvalues, including multiplicity, and let $d_{j,R}$ be the corresponding min--max values for its quadratic form on $\operatorname{ran}R\cap\Omega^\perp$. Equivalently, below one these are one minus the ordered upper eigenvalues of $RU^kR$ on that space. Compactness makes the relevant clusters finite; the inequality below also ensures that the indicated compressed cluster exists.

Define
$$
x_j=(1-d_j)^{1/k},\qquad \eta_j=K(1-x_j).
$$
Whenever $\eta_j<1$,
$$
d_j\le d_{j,R}
\le d_j+(1-d_j)\eta_j
\le(1+K/k)d_j .
\tag{7}
$$
In particular, the simple sufficient conditions
$$
d_j\le\tfrac12,\qquad k\ge2K
\tag{8}
$$
give $\eta_j\le1/2$ and hence (7). The same constant works for every such $j$, irrespective of its growth with spatial volume.

### Proof of the geometric bound

Let $E$ denote both the span of the first $j$ eigenvectors and its orthogonal projection. It reduces $A$, including when $j$ splits a degenerate cluster. For a unit $u\in E\mathcal H$, put $q=\|Pu\|^2$. By (6),
$$
q\le K\langle u,(I-U)u\rangle\le K(1-x_j)=\eta_j<1 .
$$
Thus $R$ is injective on this $j$-dimensional space. Crucially,
$$
\langle u,EPu\rangle=\langle u,Pu\rangle=q,
\qquad
\|EPu\|^2\ge q^2 .
$$
It follows that for $w=Ru/\sqrt{1-q}$,
$$
\|(I-E)w\|^2
=\frac{\|(I-E)Pu\|^2}{1-q}
=\frac{q-\|EPu\|^2}{1-q}
\le q .
\tag{9}
$$
Since $E$ reduces $A$, $A|_E\preceq d_jI$ and $A|_{E^\perp}\preceq I$,
$$
\langle w,Aw\rangle
\le d_j+(1-d_j)\|(I-E)w\|^2
\le d_j+(1-d_j)\eta_j .
$$
Every unit vector in $RE\mathcal H$ is obtained by this normalization. Apply min--max to that $j$-dimensional trial space. Restricting the variational domain supplies the lower inequality in (7).

For the final upper bound, for $0\le x<1$,
$$
kx^k(1-x)\le1-x^k,
\tag{10}
$$
as the right side is $(1-x)\sum_{\ell=0}^{k-1}x^\ell$ and each summand is at least $x^k$. At $x=1$ both sides vanish. Substituting $x=x_j$ proves (7).

For (8), $1-x_j^k\le1/2$ implies
$$
1-x_j\le\frac{2d_j}{k},
$$
because each term of the same geometric sum is at least $x_j^k\ge1/2$. Hence $\eta_j\le2Kd_j/k\le1/2$.

Equation (9) is stronger than bounding the outside mass by $q/(1-q)$. It uses the component of $Pu$ that must remain in $E$. Its constant is exact at the level of projection geometry: take $A=\operatorname{diag}(d,1)$, $E=\operatorname{span}(u)$ and $P$ the projection onto $\sqrt q\,u+\sqrt{1-q}\,v$, where $u,v$ are orthonormal. Then $Ru/\|Ru\|=\sqrt{1-q}\,u-\sqrt q\,v$, and its Rayleigh quotient is exactly $d+(1-d)q$. This example does not assert an optimal Wilson cost $K$.

### Counts and the first deficit

Let $N(s)$ and $N_R(s)$ count excited deficits at most $s<1/2$, with multiplicity. Under $k\ge2K$,
$$
N\!\left(\frac{s}{1+K/k}\right)
\le N_R(s)\le N(s).
\tag{11}
$$
Each count is finite at the fixed regulator. For the first excited deficit,
$$
d_1\ge
\frac{\min(1/2,d_{1,R})}{1+K/k}.
\tag{12}
$$
If $d_1\le1/2$ this is (7); if $d_1>1/2$ it follows directly. A lower bound on the remaining deficit would therefore give one on the original transfer. Such a lower bound is not established by (12).

## 4. Physical energies from one compressed time

Assume $U=e^{-aH}$ is injective, and let $E_j>0$ be the ordered excited energies of $H$. Fix $t=ak$ and let $\lambda_{j,R}(t)>0$ be the corresponding upper eigenvalues of $RU^kR$ on $\operatorname{ran}R\cap\Omega^\perp$. Define the energies read at this time by
$$
E_{j,R}(t)=-t^{-1}\log\lambda_{j,R}(t).
$$
These are spectral parameters of a single compression. There is no assertion that the compressions at different times form a semigroup.

If $\eta_j=K(1-e^{-aE_j})<1$, (7) gives
$$
e^{-tE_j}(1-\eta_j)
\le\lambda_{j,R}(t)\le e^{-tE_j},
$$
and therefore
$$
E_j\le E_{j,R}(t)
\le E_j-\frac1t\log\!\left[1-K(1-e^{-aE_j})\right].
\tag{13}
$$
For a fixed band $E_j\le\Lambda$, the sufficient condition $Ka\Lambda\le1/2$ yields
$$
E_j\le E_{j,R}(t)\le(1+2K/k)E_j .
\tag{14}
$$
Indeed $\eta_j\le KaE_j\le1/2$ and $-\log(1-\eta_j)\le2\eta_j$. No restriction such as $t\Lambda\le\log2$ is required. Uniformity in $j$ again preserves multiplicities, including when there are increasingly many low states.

For the corresponding energy counts, at $Ka\Lambda\le1/2$,
$$
N_H\!\left(\frac{\Lambda}{1+2K/k}\right)
\le N_{R,t}(\Lambda)\le N_H(\Lambda).
\tag{15}
$$
The upper bound follows from restriction; for the lower bound apply (14) to every original energy at most $\Lambda/(1+2K/k)$.

For any sequence of positive physical gaps in a bounded energy interval, if $K/k\to0$ at a common positive physical time then (14) shows that removal preserves their ratio asymptotically. The statement includes gaps tending to zero; it is relative to their actual value. It does not select limiting eigenvectors.

## 5. Contribution to the coarse semigroup defect

Return to the common coarse isometry $J$, and take $P=P_\theta$. Set
$$
D_k=J^*U^kJ,\qquad X_k=D_{2k}-D_k^2 .
$$
The [vacuum block identity](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/88018800ea96a8f71798b54e2a13da58d96382c1/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/vacuum-blocks/vacuum-blocks.md) and $P\preceq Q$ give the exact positive decomposition
$$
X_k=
\underbrace{J^*U^kP U^kJ}_{Y_{\theta,k}}
+\underbrace{J^*U^k(Q-P)U^kJ}_{Z_{\theta,k}} .
\tag{16}
$$
The score contribution obeys
$$
0\preceq Y_{\theta,k}
\preceq\frac{K_\theta}{2k}(I-D_{2k})
\preceq\frac{K_\theta}{2k}(I-D_k^2).
\tag{17}
$$
To prove it, sandwich (4) by $U^kJ$ and use
$$
2kx^{2k}(1-x)\le1-x^{2k},\qquad 0\le x\le1 .
$$
The last comparison uses $D_{2k}-D_k^2\succeq0$. This is G4's one-space argument with the now justified joint projection.

The norm loss also satisfies
$$
\|P_\theta U^k\|^2
=\|U^kP_\theta U^k\|
\le \frac{K_\theta}{2k+1},
\tag{18}
$$
using $\sup_{0\le x\le1}x^{2k}(1-x)\le1/(2k+1)$. Formula (17) retains more information near a persistent coarse state than this absolute norm estimate.

The uncontrolled term is $Z_{\theta,k}$, together with the remaining fine block if a full block criterion is used. Small score contributions do not bound those terms.

## 6. Application to the three actual Wilson score spaces

Work in exactly isotropic four-dimensional $SU(2)$ Wilson theory, with the actual vacuum measure, a periodic spatial side $N$ divisible by four and sufficiently large, and sufficiently large $\beta$. Fix the polynomial degree $D$. Include all gauge-invariant functions of the full straight coarse skeleton $B$ using their induced fine-vacuum marginal. This defines $J$, and $Q$ is its orthogonal complement.

At the pinned G4 revision the following constructions all have conditional mean zero given this same $B$:

| Projection | Controlled score space | A permissible cost in (2) |
| --- | --- | --- |
| $P_{\mathrm s,D}$ | Unfiltered polynomial plaquette divergence scores of degree at most $D$, deterministic coefficients | $C_D$ |
| $P_{\mathrm c}$ | The selected pivot scores multiplied by arbitrary square-integrable functions of the whole coarse skeleton | $C(1+\beta)^6$ |
| $P_{\mathrm t}$ | All Lie directions of the transported new-cycle scores, deterministic coefficients | $C'(1+\beta)^3$ |

The sources are the [scalar construction](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/scalar.md), [coarse-function construction](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/coarse-functions.md), and [all-direction construction](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/all-groups.md). Their complete source audit is accompanying this proof.

For each family, pairing a score $S_c$ with a test $f$ subtracts the same test on the next time slice. Cauchy--Schwarz bounds the squared pairing by $2\|L_c\|^2\langle f,(I-U)f\rangle$. The separate proved lower bound on $\|S_c\|^2$ turns this coefficient-norm estimate into (2). Merely having a bound for time-smoothed coefficients would not justify substituting a normalized span; the lower Gram bounds are part of the input.

The transported construction is first orthogonal conditional on the coarse links and subdivision frames; conditioning down to $B$ gives the needed common orthogonality. The other two constructions differentiate pivots that leave $B$ fixed. Their ranges need not be mutually orthogonal.

With
$$
F_D=P_{\mathrm s,D}+P_{\mathrm c}+P_{\mathrm t},\qquad
\Gamma_D=C_D+C(1+\beta)^6+C'(1+\beta)^3,
$$
equations (3)--(18) therefore hold for the genuine finite-regulator Wilson transfer, with $K_\theta=\Gamma_D/\theta$. All constants are independent of $N$. The retained space contains the complete coarse observation space exactly.

The weighted approximation space in G4's separate local-cycle result is not added to this sum. Its projector need not preserve the vacuum or be the projection onto a score space satisfying (2). The all-group transported construction does extend to other fixed compact connected simple groups, but this particular three-family combination uses the $SU(2)$ scalar and coarse-function proofs. No unproved extension of those two inputs is made.

### A threshold that can tend to zero through refinement

For dyadic spacings $a_n\asymp2^{-n}$, couplings $\beta_n=O(n)$ and common physical lag $t>0$, take integers $k_n$ with $a_nk_n\to t$. At fixed $D$,
$$
\frac{K_{\theta_n}}{k_n}
=O_D\!\left(\frac{(1+n)^6\,2^{-n}}{\theta_n}\right).
\tag{19}
$$
A fixed positive threshold makes this summable. One may also choose, for example, $\theta_n=2^{-n/2}$; the errors remain summable and (5) makes the total squared overlap of every retained unit state with the three score spaces tend to zero.

At any fixed physical energy ceiling $\Lambda$, $K_{\theta_n}a_n\Lambda\to0$, so (14)--(15) apply eventually. This controls the low spectral data of these remaining compressions. Taking the full support projection $\mathbf1_{(0,\infty)}(F_D)$ at every mesh is not authorized by this argument: its effective threshold may vanish arbitrarily fast.

There is no dimension assertion that the retained space is small. It can include complicated nonlinear and collective states. The calculation preserves such states precisely where the individual score bounds do not control their removal.

## 7. A positive local Markov example showing why the threshold matters

This is a finite auxiliary model demonstrating the logical obstruction to replacing (3) by the full-span projection. It is not a Wilson counterexample.

Use the uniform law on two independent signs $x,y\in\{-1,1\}$. The functions $1,x,y,xy$ are an orthonormal basis. Fix $0<s<1$, put $b=1-s$, and choose $0<\delta<b$. Let $U$ be the product of the two positive two-state Markov operators whose nonconstant eigenvalues are $r=1-\delta$ and $s$. Thus
$$
U1=1,\qquad Ux=rx,\qquad Uy=sy,\qquad U(xy)=rs\,xy .
$$
Its transition entries are strictly positive. It also embeds in the continuous reversible process of independent flips of the two signs, with positive flip rates $-\tfrac12\log r$ and $-\tfrac12\log s$ at unit time. Choose the coarse space to contain just the vacuum, so $Q=I-\Pi$.

Set
$$
p_\pm=\frac{\sqrt\delta\,x\ \pm\sqrt b\,y}{\sqrt{\delta+b}},
\qquad P_\pm=|p_\pm\rangle\langle p_\pm|.
$$
On the span of $x,y$, $I-U=\operatorname{diag}(\delta,b)$. The rank-one form criterion gives exactly
$$
P_\pm\preceq\frac{2}{\delta+b}(I-U)
\preceq\frac{2}{b}(I-U),
\tag{20}
$$
because $\langle p_\pm,(I-U)^{-1}p_\pm\rangle=2/(\delta+b)$. Thus both score-like projections have a cost bounded independently of $\delta$.

Their full combined span is $\operatorname{span}(x,y)$. Removing it leaves only $xy$ as an excited state, with transfer eigenvalue $rs\to s<1$, while the original first deficit is $\delta\to0$. The full-span projection cannot satisfy a uniform estimate of the form (6): testing on $x$ would require $K\ge1/\delta$.

The threshold construction detects the problem. On $x,y$,
$$
P_++P_-=
\operatorname{diag}\!\left(
\frac{2\delta}{\delta+b},\,
\frac{2b}{\delta+b}
\right).
\tag{21}
$$
For any fixed $0<\theta<1$ and sufficiently small $\delta$, $P_\theta$ removes only $y$. The slow state $x$ remains, and the first deficit of the remaining compression is exactly $\delta$. The vanishing eigenvalue of (21) measures the unstable part of the combined span. No gap inference can discard it using only the separate bounds (20).

## 8. What the reduction contributes

The joint construction converts three genuine Wilson estimates into one projection with a proved cost, and the sharper geometric calculation compares its complete low spectrum in relative terms. It is compatible with B4's coarse/fine block identity and G4's individual score estimates. It does not turn density of trial observables, local patch decay, or bounded lattice-scale spectral weights into a physical mass gap.

The next mathematical input must control the remaining fine directions, identify their propagation with a separately controlled physical theory, or establish a suitable whole-state thermal criterion. The fixed-time compressions here are a rigorously comparable remaining problem, with their potentially slow collective states retained.
