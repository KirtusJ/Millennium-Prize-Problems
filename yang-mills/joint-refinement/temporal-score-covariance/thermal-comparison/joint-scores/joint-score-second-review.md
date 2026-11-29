# Second analytical review: the joint Wilson score threshold

**Reviewer:** B4 internal specialist `/root/g4_physical_continuation`, in the same inherited model family as the author. This is a separate analytical read, not an external G4 review, a native PCP execution certificate, or a different-model confirmation.

**Disposition:** the complete theorem passes this review with no required mathematical correction. The target was left unchanged. Its finite-regulator conclusions and the stated Wilson application are supported within their explicit hypotheses. No continuum construction or physical mass-gap bound follows from this review.

## 1. Exact object and review scope

The reviewed object is `/workspace/scratch/eb2486a1f4c4/research/b4-after69/joint-score-threshold.md`, titled *Combining Wilson score spaces while preserving their slow remainder*.

| Identity | Value |
| --- | --- |
| Exact byte count | 18,638 |
| SHA256 | `58cfe8e32c1d2c03801569ac455843a97496a862ae9ec7d8722b078645f0a0cf` |
| Read extent | All eight sections, all displayed equations (1)–(21), the source-application table, and every qualification |
| Mathematical method | Direct operator inequalities, spectral min–max, projection geometry, and exact finite-state algebra |
| Required corrections | None |

The review checks every additional claim in the target rather than accepting it from the first reviewer. Source-specific prerequisites have two layers: I read the full four G4 texts identified in Section 8 and checked their relevant form-estimate and common-coarse-space claims; the deeper geometry, reflection, pressure, and transport prerequisites are covered by the separately identified complete source audit. I do not relabel that companion work as a second complete audit by this reviewer.

The auxiliary two-sign example was checked symbolically from its four orthonormal basis functions. No scientific program, numerical array, simulation, control run, formal build, or external-model prompt was executed. Hashing and file preparation are mechanical provenance operations only.

## 2. Joint projection and common coarse complement

The order hypotheses in target Section 2 are sufficient without commutativity of the projections. For an orthogonal projection $P_i\preceq Q$, the range inclusion implies $QP_i=P_i=P_iQ$. Thus $F=\sum_iP_i$ satisfies $F=QFQ$, and every positive spectral subspace of $F$ lies in $Q$. For every $\theta>0$, functional calculus gives

$$
\theta P_\theta\preceq F\preceq\Gamma(I-U),
\qquad P_\theta\preceq Q.
$$

There is no illegal exchange of a spectral projection with an operator inequality: the first comparison is internal to the spectral calculus of $F$, and the second is the sum of the assumed form bounds. Transitivity then gives $P_\theta\preceq(\Gamma/\theta)(I-U)$.

The positive threshold is essential. It excludes the kernel of $F$ and avoids any need for the algebraic sum of the score ranges to be closed. Since $QJ=0$, the identities $R_\theta J=J$ and $R_\theta\Omega=\Omega$ follow exactly. On the retained range, the spectral support is in $[0,\theta)$, so

$$
\sum_i\|P_iv\|^2=\langle v,Fv\rangle\le\theta\|v\|^2.
$$

The non-strict inequality is correct even when the spectrum approaches the threshold from below. None of these conclusions claims mutual orthogonality of the score spaces, finite rank of their sum, or a bound on the dimension of the retained range.

## 3. Sharper Ritz geometry and multiplicity

Target Section 3 correctly gains a factor that would be lost by treating $Pu$ as an arbitrary error vector. Let $E$ be the first $j$ excited eigenspace selected with multiplicity, $u\in E\mathcal H$ a unit vector, and $q=\|Pu\|^2$. Since $P$ is a projection,

$$
\langle u,EPu\rangle=q,
\qquad \|EPu\|^2\ge q^2.
$$

Consequently the component outside $E$ of $Ru/\|Ru\|$ has squared norm

$$
\frac{q-\|EPu\|^2}{1-q}\le q.
$$

This is the exact reason the sharper bound uses $q$, not $q/(1-q)$. The two-dimensional example in the target attains this geometric bound and is presented only as a statement about geometry; it does not claim optimality of the Wilson constant.

I checked the points needed to pass from one vector to the entire low cluster:

- A selected subspace of a degenerate eigenspace still reduces $A=I-U^k$, since $A$ acts there as a scalar. It also reduces $U$, whose positive eigenvalue is the unique positive $k$th root of $1-d_j$.
- The form bound implies $q\le K(1-x_j)=\eta_j<1$ uniformly over the whole unit sphere of $E\mathcal H$.
- Therefore $R$ is injective on this $j$-dimensional space, and every unit vector in its image is a normalization of $Ru$ for some unit $u\in E\mathcal H$.
- The two reducing blocks of $A$ give the Rayleigh upper bound $d_j+(1-d_j)\eta_j$. This is strictly below one, so the compressed cluster whose existence is claimed really exists.
- Restriction of the variational domain gives the lower bound $d_j\le d_{j,R}$.

For the final estimate, with $x=x_j$,

$$
kx^k(1-x)\le 1-x^k
$$

follows directly by comparing each term of the geometric sum with $x^k$. It yields $d_{j,R}\le(1+K/k)d_j$. Under $d_j\le1/2$, each term of that sum is at least $1/2$, giving $1-x_j\le2d_j/k$ and hence $\eta_j\le1/2$ when $k\ge2K$.

The same estimate applies to every index satisfying the conditions, so the counting inequalities (11) preserve multiplicity. Compactness of $U$ makes the counts below a deficit ceiling less than one finite. There is no unproved assumption that $j$ stays fixed as the spatial volume changes.

The first-deficit consequence (12) is correct by dividing into $d_1\le1/2$ and $d_1>1/2$. An abstract empty retained excited space can be handled by the standard convention that its Rayleigh infimum is $+\infty$. This is a harmless definition at a boundary of the abstract statement, not a required correction to the proof. The actual Wilson application retains a nontrivial coarse observation space.

## 4. Physical-energy comparison at a single time

Injectivity of $U$ supplies positive transfer eigenvalues and allows $H=-a^{-1}\log U$. The improved deficit bound is strong enough to give a multiplicative lower bound on a compressed transfer eigenvalue:

$$
\lambda_{j,R}(t)\ge e^{-tE_j}(1-\eta_j),
\qquad \eta_j=K(1-e^{-aE_j}).
$$

Thus taking logarithms gives exactly (13). In a band $E_j\le\Lambda$, the hypothesis $Ka\Lambda\le1/2$ gives $\eta_j\le KaE_j\le1/2$, and

$$
-\log(1-\eta_j)\le2\eta_j
\quad\Longrightarrow\quad
E_{j,R}(t)\le(1+2K/k)E_j.
$$

No condition on the size of $t\Lambda$ is needed: the argument bounds the transfer error relative to $e^{-tE_j}$ before applying the logarithm. An absolute error bound would not have sufficed for the stated relative conclusion.

The energy counts (15) follow by restriction for their upper inequality and by applying (14) to each original energy below $\Lambda/(1+2K/k)$ for their lower inequality. Their uniformity in $j$ is real; no argument here selects eigenvectors or asserts their convergence.

For a sequence of positive gaps in a bounded energy band at a common positive physical time, $K/k\to0$ also implies $Ka\Lambda\to0$, because $a=t/k$. The relative comparison therefore applies eventually even when the gap tends to zero. The target correctly calls these spectral parameters of one compressed time. It does not identify the family $RU^kR$ with a semigroup or call its logarithm a common generator at all times.

## 5. Coarse semigroup defect and the uncontrolled remainder

The exact identity is

$$
D_{2k}-D_k^2=J^*U^k(I-JJ^*)U^kJ.
$$

Since $P_\theta\preceq Q$, $Q-P_\theta$ is itself an orthogonal projection. Inserting $Q=P_\theta+(Q-P_\theta)$ gives the positive decomposition (16) without cross terms or a commutation assumption on $P_\theta$ and $U$.

Sandwiching the form estimate by $U^kJ$ and applying scalar functional calculus gives

$$
J^*U^kP_\theta U^kJ
\preceq \frac{K_\theta}{2k}(I-D_{2k}),
$$

because $2kx^{2k}(1-x)\le1-x^{2k}$. Positivity of the original defect then gives $D_{2k}\succeq D_k^2$, with exactly the inequality direction used in (17). The norm identity and bound (18) are also valid: $\|P_\theta U^k\|^2=\|U^kP_\theta U^k\|$ and $\sup_{[0,1]}x^{2k}(1-x)\le1/(2k+1)$.

These are bounds on the score contribution alone. The target retains the second positive term $Z_{\theta,k}$ and separately mentions the remaining fine block. I found no step that implicitly sets either term to zero, treats a small positive summand as a bound on their sum, or identifies the induced coarse propagation with an independently constructed coarse Wilson transfer.

## 6. Actual Wilson inputs and refinement scope

The three stated inputs share the same exactly isotropic $SU(2)$ fine vacuum and the full straight coarse skeleton $B$. Using its induced fine-vacuum marginal to define $J$ matters: replacing it by an independently specified coarse vacuum would change the Hilbert-space identification and is not justified by these inputs.

The source checks support the common complement and all three costs:

| Family | Relevant source mechanism | Result used here |
| --- | --- | --- |
| Fixed-degree scalar scores | Pivot differentiation leaves $B$ fixed; coefficient Gram lower bound and full conditional score upper bound are uniform at fixed degree | $P_{\mathrm s,D}\preceq Q$ and $P_{\mathrm s,D}\preceq C_D(I-U)$ |
| Coarse-function scores | Pivot and tree conditioning both leave arbitrary gauge-invariant coarse coefficients fixed; two-sided score bounds extend from bounded coefficients to their $L^2$ closure | $P_{\mathrm c}\preceq Q$ and $P_{\mathrm c}\preceq C(1+\beta)^6(I-U)$ |
| Transported scores in all Lie directions | Conditional mean zero first holds with the coarse links and frames retained; the tower property conditions down to $B$ | $P_{\mathrm t}\preceq Q$ and $P_{\mathrm t}\preceq C'(1+\beta)^3(I-U)$ |

For each family the form estimate is justified by a full divergence pairing against $f(X_0)-f(X_1)$, not merely by a bound on coefficients or on selected smooth test vectors. Cauchy–Schwarz gives a factor $2\|L_c\|^2\langle f,(I-U)f\rangle$, and the lower Gram bound converts this to the variational bound for the orthogonal projection.

In particular, the coarse-function lower norm is $c(1+\beta)^{-5}\|c\|^2$, while the full divergence upper norm is $C(1+\beta)\|c\|^2$. Their ratio explains the sixth power. It is not permissible to omit the lower bound or to infer the full projection estimate from a bound for a single normalization. The source includes the bounded-coefficient approximation and closed-range argument needed for arbitrary $L^2$ coefficient functions.

For the transported family the dual Gram bound is of order $(1+\beta)^3/\beta$, the pairing lower bound is uniform for sufficiently large $\beta$, and the full divergence ceiling is of order $\beta$. Together these give the third power. The fixed-degree scalar input gives a constant depending on $D$. Thus the largest cost at fixed $D$ grows as $(1+\beta)^6$.

The target appropriately excludes the separate weighted local-cycle projector, which need not annihilate the vacuum and is not licensed by these score hypotheses. It also confines the three-family combination to $SU(2)$, notwithstanding the wider group scope of the transported family in isolation. It keeps $D$ fixed; no uniform control as $D\to\infty$ is asserted.

Along $a_n\asymp2^{-n}$, $\beta_n=O(n)$, and $a_nk_n\to t>0$, the stated cost is

$$
\frac{K_{\theta_n}}{k_n}
=O_D\!\left(\frac{(1+n)^6\,2^{-n}}{\theta_n}\right).
$$

Both a fixed positive threshold and $\theta_n=2^{-n/2}$ make this summable. In the second choice, the same estimate also forces $K_{\theta_n}a_n\Lambda\to0$, while the retained unit vectors satisfy $\sum_i\|P_iv\|^2\le\theta_n\to0$. The root proof correctly separates these finite-regulator spectral comparisons from the absent identification of states across meshes. Summability alone does not supply such an identification, bound the retained dimension, or produce a physical mass gap.

## 7. Independent check of the two-sign obstruction

The auxiliary probability space has orthonormal basis $1,x,y,xy$. For $0<\delta<b=1-s$, the one-step excited eigenvalues are $r=1-\delta$, $s$, and $rs$, with $r>s>0$. The product two-state Markov kernel is strictly positive and is the unit-time kernel of independent reversible flips with rates $-\tfrac12\log r$ and $-\tfrac12\log s$. Its vacuum is simple.

On $\operatorname{span}(x,y)$ the deficit operator is $\operatorname{diag}(\delta,b)$. The rank-one criterion gives

$$
\langle p_\pm,(I-U)^{-1}p_\pm\rangle
=\frac{1}{\delta+b}+\frac{1}{\delta+b}
=\frac{2}{\delta+b}\le\frac2b.
$$

This checks both the exact optimal individual cost and its uniform upper bound. Yet the two ranges span $x$ and $y$. Removing their full union leaves only the excited state $xy$, whose transfer eigenvalue tends to $s$, whereas the original first deficit is $\delta\to0$. Testing a putative full-span form bound on $x$ requires $K\ge1/\delta$.

The cross terms cancel exactly in their sum:

$$
P_++P_-=
\operatorname{diag}\!\left(\frac{2\delta}{\delta+b},\frac{2b}{\delta+b}\right)
$$

on $x,y$. For any fixed $0<\theta<1$, sufficiently small $\delta$ puts the first eigenvalue below $\theta$ and the second above it. The threshold then removes $y$ alone. The retained excited eigenvalues are $r$ and $rs$, and the first retained deficit is exactly $\delta$. This proves the stated logical obstruction with an actual positive local Markov model. It is correctly not presented as a Wilson counterexample.

## 8. Source identities, dependency limits, and final disposition

The four directly read G4 source texts are at commit `0ad387de163dd0c443f066c5852789da86a329e9` in `KirtusJ/Millennium-Prize-Problems`, beneath `yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/`. Exact snapshots are retained in the adjacent companion audit directory `g4-scores/sources/`. The present review checks the form estimates and common-$B$ application described above; it does not claim to re-audit every prerequisite of those files.

| Source | Bytes | Git blob | SHA256 |
| --- | ---: | --- | --- |
| `gap-comparison.md` | 3,638 | `285594c40f2a3b86a8cf77cf48f158ddddb9c290` | `9b8893af66fcc5d7265f900aa94e38536aeb6530ad013be5a0e6e4ae1402f1cc` |
| `coarse-functions.md` | 6,367 | `6a924c5d61c23ca4194fb5785dd4bdb21ed8acbe` | `395fd2997a247937f7ee7293320ff98f1bb6d39f4e812eceb12eee7d38a320c2` |
| `all-groups.md` | 4,404 | `0da78e6a9f4ccf0d70cd9cd329d2106aab294aaf` | `93d90ca5d8361980d495de8dc342cd40cb01590d08e989988f596e8752171bbc` |
| `scalar.md` | 7,074 | `6b50323c6368b5419263466586ca405e72aff2d0` | `58072cfa044cfaa4b829a0c0e9627bafec6236c02143950f5ab5560c64672674` |

The complete companion score-source audit is `/workspace/scratch/eb2486a1f4c4/research/b4-after69/g4-scores/g4-score-space-audit.md`, 25,313 bytes, SHA256 `3c959800bc271ba591b3b342d5c3fa60dbcf1fb0017884b6f7ad6fab98b0edde`. Its source identities and read-scope receipt record the deeper prerequisite review. The source-specific disposition used here is therefore a combination of direct bounded checks and that explicit same-family dependency, not an independent different-model certification.

The new theorem does not depend on the separate local Gaussian-limit or patch-transfer conclusions. For avoidance of scope drift, those conclusions were reviewed in other reports with the temporal and all-input qualifications retained: periodic Gaussian laws require all four periods to grow; the rare-patch argument needs the single-slice all-input tail; fixed lattice-energy bands cannot be replaced without an additional rate by shrinking physical bands. None is used here to infer a gap on the remaining space.

The target's final Section 8 correctly identifies the remaining mathematical obligation. One must control the retained collective directions, compare their propagation to an independently controlled physical theory, or prove an appropriate whole-state thermal criterion. The threshold construction and the sharper min–max argument preserve the possible slow states; they do not eliminate that obligation.

**Final disposition:** all eight sections pass within their stated hypotheses. There are no required corrections, no changed target bytes, and no new scientific execution. The only abstract edge recorded is the conventional value $+\infty$ for a first Rayleigh infimum over an empty retained excited space. The corresponding Wilson application has nontrivial retained coarse observables. This review accepts the finite-regulator reduction and its relative spectral comparison, with the unresolved physical step stated explicitly.
