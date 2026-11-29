# Internal challenge: a compact Walsh realization of Gaussian thermal traces

**Reviewer:** Director B4's internal child `/root/z4_spectral_audit`, 29 November 2026 UTC. Same-family mathematical review; this is not external referee acceptance or a formal universal proof certificate.

**Disposition.** The proposed Walsh construction is correct for the literal partition-function hypothesis BZ′ at the pinned Z4 source. It supplies a common compact spin space, a continuous bounded nearest-neighbor interaction, exact positive-integer thermal traces, uniform constants, and zero approximation error. This is an abstract spectral realization. It does not produce a blocking map from Gaussian configurations, preserve the original observable algebra, or bound the native Gaussian interaction. The native Gaussian kernel, including the one-vector SO(3) radial sector, has infinite projective diameter at every finite positive time.

Two qualifications must accompany the theorem: absolute summability gives uniform convergence in the spin variables for each regulator, not automatically uniform tails over the regulator family; padding a finite spectrum with zero eigenvalues preserves positive-power traces and the nonzero spectrum, but need not give unitary equivalence of the full Hilbert spaces.

For the **specified zero-mode-removed S11 Gaussian refinement in a fixed cube**, the needed uniform thermal trace follows from the deposited dispersion bound. The root's frozen rational certificate at the compatible time $u=4L$ strengthens the generic construction to

$$
\sup_a S_a(u)<\frac1{16},\qquad
\frac{15}{16}\le k_a\le\frac{17}{16},\qquad
C_a\le\log\frac{17}{15},\qquad
W_{a,1}\le\log\frac{16}{15},\quad W_{a,r}=0\ (r\ge2),\quad\omega=0.
$$

These bounds apply both before and after the stipulated global SO(3) singlet projection. A uniform bound on the slowest Gaussian correlation alone would not supply this conclusion as arbitrarily many equal-frequency modes are added.

## 1. Source and interpretation boundary

The reviewed statements are:

- Z4 [NOTE §12, Hypothesis BZ′ and G.14–G.16](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/5ca693619af47150075ff43cfed2976677abccd7/yang-mills/z4/femto/NOTE.md), especially source lines 460–501.
- Z4 [paper Appendix F, Proposition F.10](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/5ca693619af47150075ff43cfed2976677abccd7/yang-mills/papers/spectral-criteria/source/main.tex), source lines 3045–3101. The prior bounded review of its chain implication is retained in [the prior chain audit](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/9df757f7c4d3c705cf171772d7dbe1fe5e0a3d61/yang-mills/joint-refinement/director-cross-audit/z4-allrange-chain.md); the present report does not repeat that audit or expand it to other paper claims.
- B4 [Gaussian partition-ratio note, §§1, 3–6](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/497370dc96ae1397dd3603ae38d35b97eb060dbd/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/gaussian-partition-ratio.md).
- B4 [Gaussian source-spectrum note, §§1, 4 and 7](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/497370dc96ae1397dd3603ae38d35b97eb060dbd/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration/spectrum.md).

BZ′ literally asks for a fixed compact space $S$, a probability measure, a common coarse time $u$, a chain with uniformly bounded cut oscillation and exponential interaction tails, and

$$
Z_a(nu)=e^{n c_a}\Xi_a(n)(1+\omega_a(n))
$$

for every even $n$, with a regulator-independent error smaller than $\sqrt5-2$. It does **not** require a map from physical fields to the compact spins, locality in the spatial directions inside one spin, preservation of an observable algebra, a finite number of binary coordinates, or a prescribed coarse time smaller than the box. Its surrounding prose motivates a physical RG realization, which is a stronger task.

The conclusions below address that literal existential condition. If BZ′ is strengthened to require actual blocked Gaussian fields, a stipulated local RG map, or a prescribed short coarse time, that stronger property must be investigated separately. In particular the construction here cannot be relabeled a derivation of the effective action on physical block variables.

## 2. Precise realization theorem and proof

Let $A_a$ be positive semidefinite self-adjoint trace-class operators, normalized so that their spectral radius is one and their spectrum, counted with multiplicity, is

$$
1,\ a_{a,1},a_{a,2},\ldots,\qquad
0\le a_{a,j}\le1,\qquad
\sum_{j\ge1}a_{a,j}\le s<1.
\tag{2.1}
$$

The index $a$ labels regulators. A finite list can be continued by zeros. In the heat-semigroup application,

$$
A_a=e^{-u(H_a-E_{0,a})},\qquad
 a_{a,j}=e^{-u(E_{a,j}-E_{0,a})}.
$$

The bound in (2.1) already forces the eigenvalue one to be simple. No second vacuum eigenvalue can be hidden in the sum. Positivity here means operator positivity; pointwise positivity of the new kernel is proved separately.

### Common compact space and complete basis

Take the same compact metrizable group at every regulator:

$$
X=\{-1,+1\}^{\mathbb N},\qquad
q=\bigotimes_{i\ge1}\tfrac12(\delta_{-1}+\delta_{+1}).
$$

For every finite subset $I\subset\mathbb N$, let $\chi_I(x)=\prod_{i\in I}x_i$. These are continuous real characters with absolute value one. Enumerate the nonempty finite subsets once and write their characters as $\chi_1,\chi_2,\ldots$, with $\chi_\varnothing=1$.

The product law gives $\int\chi_I\chi_J\,dq=\mathbf1_{I=J}$. The characters are complete: every function of finitely many coordinates is a linear combination of the corresponding finite Walsh characters, and cylinder functions are dense in $L^2(q)$. Thus $(1,\chi_j)$ is a common real orthonormal basis, with no omitted sector.

Define

$$
k_a(x,y)=1+\sum_{j\ge1}a_{a,j}\chi_j(x)\chi_j(y).
\tag{2.2}
$$

For each $a$, the series is absolutely and uniformly convergent on $X\times X$, because the norm of its $j$-th summand is at most $a_{a,j}$. Hence $k_a$ is continuous and symmetric, and

$$
1-s\le k_a(x,y)\le1+s.
\tag{2.3}
$$

The kernel is strictly positive at every pair of spin configurations. Integrating in either variable gives one. Its integral operator $K_a$ is consequently Markov and symmetric, and the character basis gives

$$
K_a1=1,\qquad K_a\chi_j=a_{a,j}\chi_j,
\quad
\langle f,K_af\rangle=|\langle1,f\rangle|^2+
\sum_j a_{a,j}|\langle\chi_j,f\rangle|^2\ge0.
$$

It is positive semidefinite, trace class and compact. These properties do not follow merely from pointwise kernel positivity; the displayed diagonalization proves them.

### Exact traces and periodic partitions

For every integer $n\ge1$,

$$
\operatorname{Tr}K_a^n=1+\sum_j a_{a,j}^{\,n}
=\operatorname{Tr}A_a^n.
\tag{2.4}
$$

Define the periodic chain by the single shape $J=\{0,1\}$, with

$$
\Phi_{a,\{0,1\}}(x,y)=-\log k_a(x,y),\qquad
\Phi_{a,J}=0\quad(J\ne\{0,1\}).
$$

Its partition function is

$$
\Xi_a(n)=\int_{X^n}\prod_{i=0}^{n-1}k_a(x_i,x_{i+1})\,
\prod_{i=0}^{n-1}q(dx_i),\qquad x_n=x_0.
\tag{2.5}
$$

It equals (2.4). For a direct proof without an unqualified diagonal-trace formula, truncate (2.2) to finitely many characters, multiply around the cycle, and integrate using orthogonality. This gives $1+\sum_{j\le N}a_{a,j}^n$. Uniform kernel convergence passes this identity to the limit for every fixed $n$. The case $n=1$ also holds because $k_a(x,x)=1+\sum_j a_{a,j}$. BZ′ only needs the even periods, so no missing odd-period or short-period condition arises.

For an unnormalized original transfer with largest eigenvalue $\lambda_{0,a}>0$ at time $u$,

$$
Z_a(nu)=\lambda_{0,a}^{\,n}\Xi_a(n)
=e^{n c_a}\Xi_a(n),\qquad c_a=\log\lambda_{0,a}.
\tag{2.6}
$$

For a heat transfer, $c_a=-uE_{0,a}$. For a fine lattice step operator with $u=k_a a$, it is $c_a=k_a\log\lambda_{0,a}^{\rm step}$. Vacuum energies can diverge with the regulator; the factor cancels from every thermal ratio before that limit. No convergence of unshifted vacuum energies is asserted. The error in BZ′ is exactly zero.

### BZ′ constants and truncation

Equations (2.2)–(2.3) give

$$
\begin{split}
C_a&=\operatorname{osc}\Phi_{a,\{0,1\}}
\le\log\frac{1+s}{1-s}=:\bar C,\\
W_{a,0}=W_{a,1}&=\|\Phi_{a,\{0,1\}}\|_\infty
\le-\log(1-s)=:D,\\
W_{a,r}&=0\quad(r\ge2).
\end{split}
\tag{2.7}
$$

Here $-\log(1-s)\ge\log(1+s)$, so it controls both signs of $\Phi$. For any chosen $\kappa>0$, take $\bar M=e^\kappa D$. This bounds $W_{a,r}$ by $\bar M e^{-\kappa r}$ for all integer $r\ge0$. If $s=0$, the chain is trivial and any positive envelope constants satisfy a formulation requiring them strictly positive.

Removing terms changes the action pointwise by at most $nW_{a,r}$, so the logarithmic truncation premise in G.15/F.10(b) also holds. The same potential is used at every period. There is no period-dependent constant concealed in the interaction.

### Two necessary qualifications

1. **Regulator uniformity of the series.** The inequality $\sum_j a_{a,j}\le s$ does not imply $\sup_a\sum_{j>N}a_{a,j}\to0$. For example, take $a_{N,j}=s/N$ for $j\le N$ and zero otherwise. Even these decreasing lists have nonuniform tails. Thus say “uniform in the two spin variables at each regulator,” followed separately by the uniform bounds (2.3) and (2.7). BZ′ requires those bounds, not equicontinuity. If uniform series tails across the family are desired, order the eigenvalues decreasingly and double the time: $a_{a,j}\le s/j$, hence $a_{a,j}^2\le s^2/j^2$. That provides a common summable majorant at $2u$. No continuity in a regulator parameter follows without additional assumptions on that parameter.

2. **Zero eigenvalues and unitary equivalence.** Padding a finite spectrum with infinitely many zeros adds an infinite kernel. It does not make a finite-dimensional operator unitarily equivalent to an operator on all of $L^2(X,q)$. Positive-power traces and the nonzero spectral multiset are preserved, which is all BZ′ uses. If the original heat transfer is injective on an infinite-dimensional separable Hilbert space with a countable eigenbasis, an eigenbasis-to-Walsh map is a unitary. More generally an original nullspace needs matching multiplicity or an explicit zero extension. None of the trace statements uses an invalid claim about zero-eigenvalue multiplicity or the zeroth power.

## 3. Relation to the ratio criterion: what is equivalent

Put $S=\sum_j a_j$, $Q=\sum_j a_j^2$ and

$$
1+R=\frac{(1+S)^2}{1+Q}.
$$

Because $0\le a_j\le1$, $Q\le S$, and consequently $R\ge S$. Also $Q\le S^2$, so

$$
R\ge\frac{2S}{1+S^2}.
$$

If $R\le\rho<1$, first $S\le\rho<1$; then the increasing branch of $2S/(1+S^2)$ on $[0,1)$ gives

$$
S\le b(\rho):=\frac{\rho}{1+\sqrt{1-\rho^2}}<1.
\tag{3.1}
$$

For $\rho=0$, $S=0$ and the transfer is rank one on its nonzero spectral subspace. No division by zero is used. This proves the proposed implication from the uniform ratio criterion to the exact compact realization at the same physical time.

The converse has a timing qualification. A bound $S(u)\le s<1$ need not give $R(u)<1$ at that very time. For example, one scalar oscillator with $q=1/3$ has $S(u)=1/2$ but $R(u)=1$. Nevertheless

$$
S(ku)=\sum_j a_j^k\le s^k,
\qquad R(ku)\le2s^k+s^{2k}.
\tag{3.2}
$$

Thus a common integer multiple $k$ works as soon as $s^k<\sqrt2-1$; $k$ can be chosen even. Separately, the audited G.16/F.10 implication takes BZ′ to a uniform ratio at some fixed even number of its coarse time steps.

Accordingly, within the positive-transfer, finite-thermal-trace framework, and when the coarse time can be chosen freely among compatible fixed physical times, the following existential properties are equivalent:

- a uniform ratio strictly below one at some fixed physical time;
- a normalized excitation trace uniformly below one at some fixed physical time;
- the literal trace-only compact-chain BZ′ of the pinned text.

The equivalence is not a claim that the same time works in all directions, or that a prescribed physical blocking map exists. For lattice tori the chosen time must be compatible with the fine step, unless a physical semigroup at other times is separately defined. Replacing a lattice transfer by arbitrary fractional powers does not silently supply the missing lattice periods.

A uniform spectral gap by itself is weaker. As a counterexample relevant to the Gaussian terminology, take $m$ color-vector oscillators with the same fixed positive frequency. In their global SO(3) invariant space the $m(m+1)/2$ independent centered quadratic dot products have eigenvalue $q^2$. Therefore

$$
S_m(u)\ge\frac{m(m+1)}2q^2\longrightarrow\infty
$$

at every fixed $u$, despite a uniform first gap $2\omega$. Since $R_m\ge S_m$, no uniform ratio criterion holds at any fixed time in that growing-degeneracy family. The pinned physical dispersion and its thermal summability are substantive assumptions, not consequences of a bound on $q_*$.

## 4. Application to the pinned Gaussian refinement

The B4 source specifies removal of harmonic/zero modes, the actual finite-mesh dispersion, and independent real-mode multiplicities. On a periodic cube of side $L$, the principal momenta have $p_n=2\pi n/L$, and the source proves

$$
\omega_a(p)=\frac2a\operatorname{arsinh}
\sqrt{\sum_i\sin^2(ap_i/2)}
\ge\frac{|p|}{\pi}.
\tag{4.1}
$$

For the unprojected transverse three-color benchmark take $g=6$. The principal momentum set is a subset of the integer lattice, counted once per real degree of freedom as specified in that source. Let $b=e^{-2u/L}$. Equation (4.1) gives $q_{a,n}\le b^{|n|}$, and hence

$$
\begin{split}
\log\widehat Z_a(u)
&\le\frac{g}{1-b}\sum_{n\in\mathbb Z^3\setminus\{0\}}b^{|n|}\\
&\le g\left\{\frac{24b(1+b)}{(1-b)^4}
+\frac{2b}{(1-b)^2}\right\}.
\end{split}
\tag{4.2}
$$

The first inequality uses $-\log(1-z)\le z/(1-z)$ and $q_{a,n}\le b$. For the second, the shell $\|n\|_\infty=j$ has exactly $24j^2+2$ points and $|n|\ge j$. Summing $\sum j^2b^j=b(1+b)/(1-b)^3$ gives the result. Thus the bound is uniform over the cutoffs without replacing the finite-mesh frequency by its continuum limit.

Set $u=4L$. For $a=L/N$, this is exactly $4N$ fine time steps, so all even coarse periods are compatible. Here $b=e^{-8}<1/2980$. With $z=1/2980$, put

$$
F=6\left\{\frac{24z(1+z)}{(1-z)^4}
+\frac{2z}{(1-z)^2}\right\}.
\tag{4.3}
$$

The expression is increasing in $z$, and the root's frozen exact-fraction Taylor certificate establishes

$$
F\le0.052432850895,\qquad e^F-1\le0.053831795841<\frac1{16}.
\tag{4.4}
$$

The decimals are **outward rounded upper bounds from that saved rational computation**, not floating-point equality claims. The source, saved result and run record were read by this reviewer without another execution; the enclosure logic is assessed in §7.

It follows that $S_a(u)<1/16$ for every cutoff. Projection to global SO(3) singlets commutes with the stipulated oscillator semigroup, retains the unique vacuum, and selects a subspace of the excitation spectrum. Its excitation trace is therefore no larger than the full trace. There is no need to assume monotonicity of the purity ratio under arbitrary projections. Apply §2 separately in the chosen Hilbert sector to obtain the constants in the disposition.

One immediate optional ratio bound is

$$
R_a(u)\le2/16+1/256=33/256<1.
$$

The abstract realization reproduces traces at every positive integer multiple, although BZ′ asks only for even multiples. The existing Gaussian exact spectrum remains the sharper gap information. Neither (4.1) nor this compact rewriting treats a nonabelian zero-mode Hamiltonian, gives a uniform mass as $L\to\infty$, or supplies an interacting Wilson estimate.

## 5. Native Gaussian obstruction, including the radial singlet control

The standard-normal Mehler density relative to the vacuum law $\nu=N(0,1)$ is

$$
h_q(x,y)=\frac1{\sqrt{1-q^2}}
\exp\left\{\frac{2qxy-q^2(x^2+y^2)}{2(1-q^2)}\right\},\quad0<q<1.
\tag{5.1}
$$

The normalization follows from [NIST DLMF 18.18.28](https://dlmf.nist.gov/18.18.E28), substituting $x/\sqrt2,y/\sqrt2$ in its Hermite formula. The cross-ratio statements below are direct calculations from (5.1).

Let $\alpha=q/(1-q^2)>0$. Endpoint-only factors cancel, giving

$$
\log\frac{h_q(x,y)h_q(x',y')}{h_q(x,y')h_q(x',y)}
=\alpha(x-x')(y-y').
\tag{5.2}
$$

Its supremum and essential supremum are infinite. Ordinary finite time blocking replaces $q$ by $q^m>0$, so the conclusion persists. In several independent modes it is already present by varying any one nontrivial mode. This is a global obstruction; finite thermal traces or a finite thermal mean cross-ratio do not bound the projective diameter.

An invertible reparametrization of the endpoint variables preserves the set of four-point ratios. Changing reference density or ground-state normalization multiplies the kernel by endpoint factors, which cancel from those ratios. Consequently an invertible compactification, even a measurable one onto a compact probability space up to null sets, cannot yield a kernel bounded above and bounded away from zero: those bounds would force finite projective diameter. No exclusion of every possible lossy coarse observation or different effective model follows from this argument.

### One color vector and its SO(3) quotient

For one isotropic three-component oscillator, write $r=|x|$, $s=|y|$. The reference radial measure is

$$
\nu_r(dr)=\sqrt{2/\pi}\,r^2e^{-r^2/2}\,dr.
$$

Averaging the angular factor over SO(3) gives

$$
h_q^{\rm rad}(r,s)
=(1-q^2)^{-3/2}
\exp\left\{-\frac{q^2(r^2+s^2)}{2(1-q^2)}\right\}
\frac{\sinh(\alpha rs)}{\alpha rs},
\tag{5.3}
$$

with the final quotient defined as one when its argument is zero. Indeed the normalized angular integral is $\tfrac12\int_{-1}^1e^{\alpha rs v}\,dv$.

Its four-point ratio at $(r,r),(0,0),(r,0),(0,r)$ is

$$
\frac{\sinh(\alpha r^2)}{\alpha r^2}\longrightarrow\infty.
\tag{5.4}
$$

The zero-radius point has measure zero, but this is not a null-set loophole: continuity gives arbitrarily large ratios on neighborhoods with positive radial measure. Equivalently take small positive radii approaching zero for each chosen finite $r$. Thus even the actual one-vector singlet quotient has infinite essential projective diameter at finite time. For any finite collection of vector modes, setting the other endpoints to zero reduces the simultaneous global average to this calculation; positive-measure neighborhoods give the same unboundedness.

The radial singlet spectrum is $q^{2j}$, $j=0,1,\ldots$, as stipulated and derived in the pinned B4 note. Therefore at $q=1/3$,

$$
S=\frac{q^2}{1-q^2}=\frac18,
\qquad R=\frac{2q^2}{1-q^2}=\frac14.
$$

Its **abstract** compact Walsh realization has $7/8\le k\le9/8$, $C\le\log(9/7)$, $W_1\le\log(8/7)$ and zero error. Equations (5.3)–(5.4) and these finite bounds coexist because the two realizations have different pointwise positivity structures. For several vector modes, separate radial projections would discard mixed dot products and are not the stipulated simultaneous global singlet projection.

## 6. What the spectral map does not preserve

When a spectral unitary exists, it preserves the transfer spectrum, its positive operator powers, and traces. It need not carry the original cone of pointwise nonnegative functions to the nonnegative functions on $X$. Nor does it generally carry multiplication by a physical field observable to multiplication by a function of the compact spin. Spatial locality, differential structure, gauge-field interpretation and a physical block-observation map are therefore not obtained by the construction.

Even pointwise positivity at all shorter fractional times is not implied by the generic theorem. A four-state Walsh example makes the issue exact. Assign the three nonconstant characters the eigenvalues

$$
4/9,\quad4/9,\quad1/100.
$$

Their sum is $809/900<1$; the resulting kernel is strictly positive. Its spectral square root has kernel value

$$
1-2(2/3)+1/10=-7/30
$$

at a character configuration with the first two signs negative and their product positive. Thus the square-root operator is not positivity preserving in this new coordinate cone. This is a counterexample to a possible strengthened interpretation, not a defect in the discrete-time construction: all positive integer powers of $K$ are Markov. It is also not a claim that every Gaussian-specific ordering has this failure.

The realization can use the whole excitation spectrum and is generally not a computationally cheap or spatially local way to establish it. Applying it to Wilson theory would still require a uniform thermal estimate of the kind being sought. Calling that implication an RG proof would reverse the unresolved part of the argument.

## 7. Review of the root's bounded rational controls

The following files were read as frozen local evidence in the root's `compact-chain` directory and copied to the review's intake record. The deposited controls are the sibling files listed below. This reviewer did not execute them.

- `controls.py`, SHA-256 `4b960c9b9dde576e29c94a91dfcb3315e36ae69a15e6f061498e14a30f4f9691`.
- `controls.results.json`, SHA-256 `3d1f9ea3fb18e8a72dc4bcdaa55d851e31bae4f3928e5ca17e4ffe660b7c5461`.
- `control-run.json`, SHA-256 `e3925d35f9dc31532382bb9c672693979628ad7cf1b6ff44cd4da55ea3ed5351`.

The saved run records exit status zero, assertions enabled, and its source hash agrees with the reviewed program. The code's enclosure directions are correct:

1. For $x\ge0$, the degree-64 Taylor polynomial is a lower bound on $e^x$. Starting with the degree-65 term, the ratio of successive terms is at most $x/66<1$, so the first omitted term divided by $1-x/66$ is an upper bound for the tail. The assertion at $x=8$ certifies $e^8>2980$.
2. The rational shell expression (4.3) has positive increasing factors. Substituting the upper bound $z=1/2980$ is conservative. The scalar Taylor upper bound then controls $e^F$, and the integer decimal conversion rounds upward. The saved $1/16$ enclosure is accepted.
3. The four-state Walsh control uses density divided by four as the transition matrix, which is correct for the uniform reference law. Products of those entries around each cycle already include one factor of $1/4$ per site. Its exact character-eigenvector and cycle checks at periods 1–4 are properly normalized. These finite checks illustrate, rather than prove, the countably infinite theorem above.
4. The negative-entry example with nonvacuum weights $3/4,3/4,0$ correctly rejects the stronger false assertion that individual eigenvalues below one suffice for this arbitrary series construction to be pointwise positive. Their sum is $3/2$, outside (2.1).
5. The matrix-order counterexample also has the correct remainder direction. Its two symmetric matrices have norm below three, so each degree-64 matrix Taylor error has norm at most the scalar positive tail at three. The witness has squared norm five, making the total quadratic-form error at most ten times that tail. The reported strictly negative upper bound disproves operator order reversal by the exponential. This does not contradict trace monotonicity obtained by appropriate eigenvalue comparison.

No new matrix campaign, broad cutoff run, stochastic estimate, compiler run, LaTeX build or source refresh was performed for this review. The substantive conclusion rests on the analytic construction and the explicit dispersion/thermal assumptions, with the root's single saved rational run supplying the stronger numerical envelope in (4.4).

## 8. Source record

Exact Git blobs and frozen local controls were copied into the reviewer's intake record. The pinned repository sources remain available at the immutable links above; duplicate source bodies are not included in this deposit. Paths, commits, byte counts, SHA-256 digests, the external primary-source locator and the distinction between source review and execution are recorded in [walsh-realization-source-record.json](walsh-realization-source-record.json). The manifest distinguishes intake snapshot locations from deposited siblings.

| Pinned source | Commit | SHA-256 |
|---|---|---|
| Z4 NOTE | `5ca693619af47150075ff43cfed2976677abccd7` | `918a49fd56135712db2433da25862ae017d2ff7f08ac1dcfd218eb5e93e49aca` |
| Z4 paper source | `5ca693619af47150075ff43cfed2976677abccd7` | `21d2f5c5f2dbdb84ba751a86ce3f58da20227ff835d436c68b2ae3e5c13f2958` |
| B4 Gaussian partition ratio | `497370dc96ae1397dd3603ae38d35b97eb060dbd` | `8de6efd172b35a8954ec90f455f5747d2a8a38c719b189f25fec1698c0f90567` |
| B4 Gaussian source spectrum | `497370dc96ae1397dd3603ae38d35b97eb060dbd` | `328c85e4ddc779ffba868fb49dae84b895a4bbd74103c989439c12bc130c88d0` |
