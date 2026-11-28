# Gaussian orbit observations and physical transfer

Kirtus Justus directs this research within *From Prephysical Hypotheses to Physical Models*. ChatGPT contributed the derivations and checks. 28 November 2026.

The [single-lattice criterion](../../papers/spectral-criteria/source/main.tex) uses conditional expectation on a chosen coarse observation. The [locally based block observation](../nov28-restart/coarse.md) retains a separate SO(3) orbit at each anchor, described by Gram entries and a signed triple product. Transporting all vectors to one common root instead retains their relative color alignments. Linearizing either vector map alone does not identify the norm of its nonlinear observation algebra. The distinction between the two quotients is retained throughout this note.

The [agreed observation $P_1$](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7245851415) uses the complete joint orbit in one rooted tree frame. The earlier separate-anchor observation is $P_0$. The Gaussian theorem below concerns the common orbit; it does not identify either interacting Wilson observation with a Gaussian field.

This note gives an exact symmetry identity for the actual equivariant map and a sharp Gaussian benchmark for the complete orbit algebra. It also constructs reversible processes with Gaussian one-time marginals and the same linear correlations as an Ornstein–Uhlenbeck process at every lag, but arbitrarily slow radial observations. One example is a continuous diffusion with a smooth strictly positive transition density. Thus the Gaussian benchmark requires a jointly Gaussian endpoint law; one-time Gaussian behavior and matching two-point functions do not suffice.

The results do not establish a bound for the interacting Wilson transfer along refinement. They use standard conditional-expectation and Gaussian-correlation machinery, with no claim of priority for those general methods.

## 1. Conditioning on an equivariant observation

Let a compact group $G$ act jointly measurably and measure-preservingly on a standard probability space $(\mathcal X,\nu)$. Let $B:\mathcal X\to V$ be a measurable equivariant observation in a finite-dimensional orthogonal representation:

$$
B(gx)=\rho(g)B(x).
$$

Write $\pi:V\to V/\rho(G)$ for the orbit map. On $L^2(\nu)$, let $P_B$ and $P_{\rm orb}$ be conditional expectation given $B$ and $\pi(B)$, respectively, and let $P_G$ average the unitary group action with normalized Haar measure. Then

$$
\boxed{P_{\rm orb}=P_BP_G=P_GP_B.} \tag{1}
$$

In particular, for every $G$-invariant fine observable $f$,

$$
\mathbb E_\nu[f\mid B]=\mathbb E_\nu[f\mid\pi(B)]. \tag{2}
$$

**Proof.** The closed subspace of $B$-measurable square-integrable functions is preserved by the group action and its inverse. Its orthogonal projection $P_B$ therefore commutes with that action and with $P_G$. The product of the two commuting orthogonal projections projects onto their range intersection. This intersection consists of invariant $B$-measurable functions. Compact orthogonal orbits give a standard Borel quotient, and these functions factor measurably through $\pi(B)$. Thus the intersection is exactly $L^2(\sigma(\pi(B)))$, proving (1). Equation (2) follows from $P_Gf=f$. These are $L^2$ identities; they do not prescribe versions at every null observation value.

For a finite list of vectors in $\mathbb R^3$, the complete simultaneous SO(3) orbit is specified by all pairwise inner products and signed triple products. Indeed, equal Gram matrices give an isometry between the spans. If the span has rank three, the triple products determine its orientation. If the rank is smaller, an orthogonal extension can have its determinant corrected by a reflection on the complementary space without moving the vectors. Gram entries alone classify O(3) orbits. At rank three they can discard a nonzero oriented triple.

### Application to the finite Wilson law

In the finite-lattice vacuum representation, the marginal $\nu=\Omega^2\,d\mathrm{Haar}$ is invariant under the product of local gauge transformations. A fixed collection of block vectors transported along the chosen tree to one root transforms by the same adjoint SO(3) rotation at that root. Apply (1) with the full lattice gauge group and representation $\rho(g)=\mathrm{Ad}(g_{\rm root})$. Conditioning on the full transported vector array or on its complete orbit gives the same answer for every gauge-invariant fine input.

The same identity applies to the actual locally based vector map, with independent gauge rotations at the anchor sites and the corresponding separate orbits. These are different maps and representations. Equation (1) does not equate their conditional laws or projections. It says that, for either chosen map under the actual invariant law, discarding its gauge frame loses no additional predictive information about gauge-invariant inputs.

No gauge fixing, regularity of the orbit quotient, or nonsingularity of a Gram matrix is needed for this identity. No Gaussian hypothesis is used. The identity does not replace the actual nonlinear vector map by its linearization or bound its conditional expectation operator. Retaining only Gram entries in place of a complete SO(3) orbit is also a separate reduction: a gauge-invariant oriented triple need not survive it.

## 2. A sharp Gaussian orbit norm

Let $X=(X_1,\ldots,X_m)$ and $Y=(Y_1,\ldots,Y_m)$, with $X_i,Y_i\in\mathbb R^3$, be a centered **jointly Gaussian** pair satisfying

$$
\mathbb E[X_{i,a}X_{j,b}]=\mathbb E[Y_{i,a}Y_{j,b}]
=\Sigma_{ij}\delta_{ab},\qquad
\mathbb E[X_{i,a}Y_{j,b}]=C_{ij}\delta_{ab}.
$$

Assume $\Sigma$ is positive definite, $C$ is symmetric, and

$$
R=\Sigma^{-1/2}C\Sigma^{-1/2},\qquad
0\preceq R\preceq I,\qquad \rho_* = \|R\|.
$$

If $\Sigma$ is singular, first remove the deterministic row combinations and work on its positive-definite support. If that support is zero, the centered observation space is zero. Whitening acts on row indices and commutes with color rotations, so it preserves the full orbit information. Put $Z=\Sigma^{-1/2}X$, $W=\Sigma^{-1/2}Y$, and

$$
Tf(Z)=\mathbb E[f(W)\mid Z].
$$

This is a positive self-adjoint Markov contraction in the standard Gaussian marginal. Let $P_{\mathrm{SO}}$ condition on the complete simultaneous SO(3) orbit of $Z$, and $P_{\mathrm O}$ condition on its Gram matrix. On the centered spaces,

$$
\boxed{
\|P_{\mathrm{SO}}TP_{\mathrm{SO}}\|_0
=\|P_{\mathrm O}TP_{\mathrm O}\|_0
=\rho_*^2.
} \tag{3}
$$

The norm ranges over every square-integrable orbit function, including functions resolving arbitrarily fine subsets of the observed values.

### Proof of the upper bound

For the Wick exponential

$$
\mathcal E_h(Z)=\exp(\langle h,Z\rangle-|h|^2/2),
$$

Gaussian conditioning gives $T\mathcal E_h=\mathcal E_{(R\otimes I_3)h}$. Expanding in powers of $h$ and polarizing shows that the operator on the $n$-th Hermite chaos is the symmetric tensor power of $R\otimes I_3$, of norm at most $\rho_*^n$.

Color rotations preserve each Hermite degree. A centered invariant function has zero degree-zero component. Its degree-one component would be a fixed vector in a direct sum of standard SO(3) representations, and therefore is zero. All remaining components have degree at least two. The complete orthogonal Hermite decomposition then gives

$$
\|Tf\|^2\le\sum_{n\ge2}\rho_*^{2n}\|f_n\|^2
\le\rho_*^4\|f\|^2.
$$

The transfer commutes with simultaneous color rotations, so it preserves each orbit algebra. This proves the upper bound for both quotients. The argument does not assert that every SO(3) invariant has even degree: signed triples are degree-three invariants.

### A witness attaining the bound

Choose a unit vector $u$ with $Ru=\rho_*u$. The function

$$
F_u(Z)=\frac{|\sum_i u_iZ_i|^2-3}{\sqrt6}
$$

is centered, has variance one, and is measurable from the Gram matrix. Conditional Gaussian moments give $TF_u=\rho_*^2F_u$, proving equality in (3). The result includes $\rho_*=0$, when the centered operator vanishes, and $\rho_*=1$, when a deterministic Gaussian direction prevents strict decorrelation.

An individual color component of $\sum_i u_iZ_i$ is instead a degree-one eigenfunction with eigenvalue $\rho_*$. It is not SO(3) invariant. Allowing it changes the observation algebra and invalidates the squared bound.

For three orthonormal row eigenvectors with eigenvalues $r_1,r_2,r_3$, the normalized determinant of the corresponding color vectors has eigenvalue $r_1r_2r_3$. It is retained by the SO(3) orbit and removed by the O(3) quotient. Thus the two algebras differ even though their norms in (3) agree.

### Other compact color groups

The same argument gives an exact classification for any nonzero finite-dimensional real orthogonal representation $V$ of a compact group $K$, provided the Gaussian covariance is isotropic on $V$ and the complete $K$-orbit is retained. Write $d=\dim V$, and let $V^K$ be its fixed-vector space. On a nonzero observation space,

$$
\|M_K\|_0=
\begin{cases}
\rho_*^2,&V^K=\{0\},\\
\rho_*,&V^K\ne\{0\}.
\end{cases}
$$

If there are no fixed vectors, the first-chaos argument still applies and $(|\sum_i u_iZ_i|^2-d)/\sqrt{2d}$ attains the squared norm. If a unit fixed color vector $v$ exists, the invariant linear function $\langle v,\sum_i u_iZ_i\rangle$ attains $\rho_*$, already the upper bound on the entire centered Gaussian space. A zero-dimensional observation space has norm zero.

For the adjoint representation of a connected compact Lie group, the fixed space is its Lie-algebra center. Thus a nonabelian simple, or semisimple, Lie algebra gives the squared norm even if the group has a nontrivial discrete center. A trivial color action retains the unsquared norm. This statement uses the complete orbit; it supplies no Gram/triple classification for a general group and no interacting gauge-theory estimate.

### Relation to the literature

The upper bound is a Hermite-rank-two specialization of Nourdin, Peccati and Yang, *Berry–Esseen bounds in the Breuer–Major CLT and Gebelein’s inequality*, Electronic Communications in Probability 24(34) (2019), Theorem 2.3: [DOI 10.1214/19-ECP241](https://doi.org/10.1214/19-ECP241), [arXiv:1812.08838](https://arxiv.org/abs/1812.08838). Their result bounds covariance by a power of the maximal linear correlation, with the power determined by Hermite rank. The argument above spells out that specialization and its sharp invariant witness.

A primary derivation of the Mehler representation and its Hermite action is Beśka and Wałachowska, *Note on the Multidimensional Gebelein Inequality*, Applicationes Mathematicae 40(1), 91–97 (2013), Proposition 1.2, [DOI 10.4064/am40-1-5](https://doi.org/10.4064/am40-1-5). Its displayed row-norm estimate is not being identified with the spectral norm used here. Publication metadata and the cited mathematical statements were checked; a dedicated correction or retraction search was not performed.

## 3. The free fine-detail estimate survives the complete quotient

Let a color-isotropic fine Gaussian field have first-chaos space $\mathcal H\otimes\mathbb R^3$. For a linear color-equivariant observation $B$, let $p$ be the orthogonal projection onto its first-chaos span. Conditional expectation $P_B$ acts on the $n$-th chaos as $p^{\otimes n}$: conditioning the Wick exponential removes the independent orthogonal component, and comparison of coefficients gives the tensor identity. This derivation is also used in the existing [Gaussian fine-residual calculation](../physical-residual-hypotheses/gaussian.md).

Because $p$ commutes with simultaneous color rotations, (2) identifies $P_B$ with the complete orbit projection on globally invariant fine functions. Consequently an all-function quadratic-form inequality

$$
I-P_B\preceq\kappa H_{\rm free}
$$

restricts to the same inequality with the complete orbit projection on the global singlet space, with unchanged $\kappa$. The inequality is interpreted on the quadratic-form domain of $H_{\rm free}$. In this Gaussian setting, an additional loss need not be assigned merely because the complete quotient is represented by nonlinear Gram and triple coordinates.

The complementary [common-orbit fine-detail note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/fd69cced38d84b1be4c6f27090f9be2de9b8732d/yang-mills/joint-refinement/orbit-fine-detail/README.md), deposited in parallel, gives the same conditional-projection identity, the full second-quantization energy argument, and its application to the existing double-average constant. It also supplies exact separate-anchor and orientation countercontrols with genuine unobserved fine variables. Those shared identities are reproduced here to make the coarse norm proof's observation contract explicit, without a priority claim.

There is no automatic factor-of-two improvement in $\kappa$. Let independent standard Gaussian color vectors $U,V$ have oscillator energies $\omega_h,\omega_l>0$, observe $V$, and set $f=U\cdot V/\sqrt3$. Then $f$ is invariant, has variance one, has zero conditional mean given $V$, and has energy $\omega_h+\omega_l$. Thus the inequality requires $\kappa\ge1/(\omega_h+\omega_l)$, approaching $1/\omega_h$ as $\omega_l$ decreases.

At a specified physical lag $t$, calculate the observed covariance at that lag before applying (3). If the full free one-particle propagator is $e^{-t\omega}$ with $\omega\ge\omega_{\min}>0$, the observed canonical correlation is at most $e^{-t\omega_{\min}}$. The orbit norm is at most $e^{-2t\omega_{\min}}$, with equality for the complete observation. In the three-color massless free benchmark on a periodic continuum cube, after removing harmonic modes, $\omega_{\min}=2\pi/L$. Its global singlet gap is therefore $4\pi/L$, which vanishes as the box side grows. This fixed-box benchmark supplies no infinite-volume mass gap.

## 4. Separate anchor orbits can lose more information

At a slice, take two independent standard Gaussian color vectors. Let their one-lag canonical correlation matrix be

$$
R=\begin{pmatrix}3/8&1/8\\1/8&3/8\end{pmatrix}.
$$

Its eigenvalues are $1/2$ and $1/4$; hence it is realized by a stationary reversible Ornstein–Uhlenbeck process with positive drift. The simultaneous orbit has norm $1/4$ by (3).

Now retain the two separate SO(3) orbits, namely the radii. On the orthonormal degree-two basis $(|Z_i|^2-3)/\sqrt6$, the compressed transfer matrix is the entrywise square $R\circ R$. Its top eigenvalue is $(9+1)/64=5/32$. A function of the two radii is even in each vector, so every remaining nonconstant chaos has degree at least four. The radial projection commutes with total Hermite degree, and those compressed blocks have norms at most $(1/2)^4=1/16$. Therefore the full centered norm is exactly

$$
\boxed{\|P_{\rm local}TP_{\rm local}\|_0=5/32<1/4.} \tag{4}
$$

The globally invariant function $Z_1\cdot Z_2$ is determined by the simultaneous orbit but has zero conditional mean given the two radii. This does not contradict (1): that function is not invariant under separate rotations. The one-slice Gaussian marginal is separately rotation invariant, and the conditioning identity still holds on separately invariant inputs. The joint two-time law and transfer in this example have only the simultaneous rotation symmetry.

When separate anchor invariants are treated as a subalgebra of simultaneous orbit functions in a common Gaussian frame, the upper bound $\rho_*^2$ remains valid; equality need not. Equation (4) gives a strict example. It does not compare the distinct nonlinear Wilson maps by replacing their laws with this Gaussian pair.

## 5. A coarse compression need not be a physical semigroup

Take two independent fine Gaussian modes, each with three colors, with one-lag propagator $\operatorname{diag}(9/10,3/10)$. Observe their sum. Its normalized linear correlations satisfy

$$
\rho_*(t)=3/5,\qquad
\rho_*(2t)=\tfrac12[(9/10)^2+(3/10)^2]=9/20.
$$

The radial-orbit compression norms are $9/25$ at $t$ and $81/400$ at $2t$. Squaring the one-lag compressed operator instead gives norm $81/625$, because that operator is positive with norm $9/25$. The original fine process is Markov, but its observation need not be. The physical two-lag operator is $PT(2t)P$, not $(PT(t)P)^2$. This distinction persists even in an exactly Gaussian fine process.

## 6. Matching every linear time correlation still permits slow orbits

The following is a stipulated reversible jump process, not a Wilson model. Let $\mu$ be the standard Gaussian law on $\mathbb R^3$, $P$ conditional expectation given radius, and $P_0$ projection onto constants. For $0<\epsilon\le1$, define

$$
S_t=P_0+e^{-\epsilon t}(P-P_0)+e^{-t}(I-P),\qquad t\ge0. \tag{5}
$$

The three summands act on mutually orthogonal subspaces. Thus $(S_t)$ is a strongly continuous self-adjoint semigroup with a unique invariant vector up to scale. In the convention $S_t=e^{-tL}$, its nonnegative generator is

$$
L=(1-\epsilon)(I-P)+\epsilon(I-P_0).
$$

The probabilistic generator is $-L$. Both terms of $L$ are nonnegative refresh generators: the first refreshes the angular direction while keeping radius, and the second refreshes the whole vector from $\mu$. They commute. More directly,

$$
S_t=e^{-t}I+(e^{-\epsilon t}-e^{-t})P+(1-e^{-\epsilon t})P_0
$$

is a convex combination of three Markov operators. It preserves $\mu$, commutes with rotations, is positive as a self-adjoint operator, and has centered radial norm $e^{-\epsilon t}$. Its radial gap is $\epsilon$.

For a Cartesian coordinate $x_i$, both $Px_i$ and $P_0x_i$ vanish. Hence

$$
S_t x_i=e^{-t}x_i,\qquad
\mathbb E[X_i(0)X_j(t)]=e^{-t}\delta_{ij}
$$

at **every** lag. These are exactly the linear covariance functions of the stationary standard Ornstein–Uhlenbeck process whose nonnegative generator is $-\Delta+x\cdot\nabla$. That process has radial gap two, whereas (5) has an arbitrarily small positive radial gap. Both have standard Gaussian one-time marginals. The endpoints of (5) are not jointly Gaussian.

Fourth moments distinguish them explicitly. With $F(x)=(|x|^2-3)/\sqrt6$, equation (5) gives $S_tF=e^{-\epsilon t}F$, and therefore

$$
\mathbb E[|X(0)|^2|X(t)|^2]=9+6e^{-\epsilon t}.
$$

The jointly Gaussian Ornstein–Uhlenbeck pair instead gives $9+6e^{-2t}$ by Wick's rule. At a lag with $e^{-t}=1/2$ and $e^{-\epsilon t}=3/4$,

$$
S_t=\tfrac12I+\tfrac14P+\tfrac14P_0.
$$

Its complete orbit norm is $3/4$, while a Gaussian pair with the same linear covariance has orbit norm $1/4$. The respective fourth moments are $27/2$ and $21/2$. The stipulated choice $\epsilon=\log(4/3)/\log2$ lies in $(0,1)$.

This countermodel strengthens the distinction between a one-slice curvature bound and the physical time law: even the entire linear covariance function can agree while invariant temporal relaxation differs. It does not give a Wilson slow state or disprove the Wilson estimates sought in the [endpoint-current analysis](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/729eed0dd9ac00939b2f89bfdad8607b196c07e7/yang-mills/joint-refinement/tree-coarse-decorrelation/one-step-current.md).

### 6.1 The same obstruction with a smooth diffusion

Jump paths and singular endpoint components are unnecessary for this obstruction. On the same Gaussian space define the nonnegative Ornstein–Uhlenbeck and angular generators

$$
L_0=-\Delta+x\cdot\nabla,\qquad
C=-\frac12\sum_{i<j}(x_i\partial_j-x_j\partial_i)^2.
$$

The angular heat semigroup preserves Gaussian measure and commutes with the Ornstein–Uhlenbeck semigroup: rotations commute with the latter, and angular diffusion averages rotations. This gives strong commutation of their self-adjoint generators. Equivalently, on each finite Hermite chaos $L_0=nI$ and $C$ is a nonnegative self-adjoint matrix. Their orthogonal direct sums define the self-adjoint realizations, with finite chaos sums as a common core. For $0<\alpha\le1$, take the generator of the product semigroup,

$$
L_\alpha=\alpha L_0+(1-\alpha)C. \tag{6}
$$

On smooth polynomials this is the displayed differential expression. Its probabilistic generator is $-L_\alpha$. Explicitly it is the generator of the Itô diffusion

$$
dX_t=-X_t\,dt+\sqrt{2\alpha}\,dB_t
 +\sqrt{1-\alpha}\sum_{i<j} A_{ij}X_t\,dW_t^{ij},
$$

where the independent noises are standard Brownian motions and $A_{ij}x$ has components $-x_j$ in position $i$, $x_i$ in position $j$, and zero elsewhere. The coefficients are globally Lipschitz. The second-derivative coefficient matrix is

$$
a_\alpha(x)=\alpha I+\frac{1-\alpha}{2}(|x|^2I-xx^{\mathsf T})\succeq\alpha I.
$$

Thus the process has continuous paths and an ellipticity lower bound $\alpha I$ for each fixed positive $\alpha$. The matrix is unbounded above in $x$ when $\alpha<1$; no globally bounded coefficient claim is made. No positive ellipticity constant uniform as $\alpha\downarrow0$ is claimed.

For a direct kernel representation, let $Q_t$ be independent rotational Brownian motion whose angular generator on vectors is $(1-\alpha)C$. Given $X_0=x$, the transition law is

$$
X_t\ \overset{d}=\ e^{-\alpha t}Q_tx+
\sqrt{1-e^{-2\alpha t}}\,\xi,
\qquad \xi\sim N(0,I_3),
$$

with $\xi$ independent of $Q_t$. For every $t>0$ this is a mixture of nondegenerate Gaussian densities over a compact rotation group, hence has a smooth strictly positive Lebesgue density. It preserves the standard Gaussian law. The two commuting semigroups are self-adjoint, so their product is reversible. As $t\to\infty$ the means vanish and the noise covariance tends to $I_3$; the transition from every fixed starting point tends to the Gaussian law. This also proves uniqueness of the stationary probability law.

The normalization of $C$ matters: $Cx_i=x_i$, while $C$ vanishes on radial functions. Hence

$$
L_\alpha x_i=x_i,\qquad
L_\alpha(|x|^2-3)=2\alpha(|x|^2-3).
$$

Every stationary linear time covariance is again $e^{-|t-s|}\delta_{ij}$. On the entire radial $L^2$ space, however, the angular semigroup is the identity and the process is the radial Ornstein–Uhlenbeck semigroup run at time $\alpha t$. Its first nonconstant invariant chaos has degree two. The Hermite argument and squared-radius witness therefore give the exact centered orbit norm

$$
\boxed{\ \|P\,e^{-tL_\alpha}P\|_0=e^{-2\alpha t}.\ } \tag{7}
$$

Its fourth radius moment is $9+6e^{-2\alpha t}$. At $t=\log2$ and $\alpha=\log(4/3)/(2\log2)$, the linear correlation is $1/2$ and the orbit norm is $3/4$, with the same fourth-moment separation as the jump example. At $\alpha=1$ this is the ordinary Ornstein–Uhlenbeck process. The excluded endpoint $\alpha=0$ conserves radius and is not ergodic. For every positive $\alpha$ the smooth diffusion is ergodic, yet its radial relaxation can be arbitrarily slow at fixed linear decay. Its endpoints are not jointly Gaussian when $\alpha\ne1$.

This remains a stipulated three-dimensional diffusion. It has not been identified with a Wilson action, a gauge-field transfer, or a continuum quantum field theory. It shows that smooth positive kernels, continuous paths and reversibility alone do not repair covariance-only inference of the orbit norm.

For normalization background, see Mijatović, Mramor and Uribe Bravo, [*A note on the exact simulation of spherical Brownian motion*](https://arxiv.org/html/1811.12107v2), §2, equation (2.1), and Lunardi, Metafune and Pallara, [*The Ornstein–Uhlenbeck semigroup in finite dimension*](https://pmc.ncbi.nlm.nih.gov/articles/PMC7658741/), §§2–3. The mixed generator, its explicit kernel and the radial comparison are derived above. No priority claim or dedicated correction-status audit is made for this construction.

## 7. What the benchmark leaves open

Equation (1) applies at the true invariant Wilson law and clarifies which loss is caused by the selected vector map rather than its gauge frame. Equation (3) resolves the entire nonlinear orbit algebra in the stated Gaussian model. Equations (4)–(5) and the physical-lag example delimit transfers of that result.

The actual Wilson block map contains products and parallel transports. No refinement-uniform approximation of its complete conditional expectation or endpoint transfer by the Gaussian operators has been established here. Fixed-cutoff expansions, one-time marginals, finitely many moments, and even all linear two-point time correlations do not alone provide such an operator estimate. Harmonic and toron modes omitted in the free benchmark, the interacting conditional law, a common physical clock, increasing-volume uniformity, and identification with a continuum theory retain their own obligations.

The complementary fine-detail note also identifies a sector requirement: the plaquette and adjoint-transport observation is unchanged by spatial center twists, so it annihilates nontrivial center-character sectors. If those sectors belong to the target Hilbert space, a full-space $I-P_1\preceq\kappa H$ already requires their energies to be at least $1/\kappa$. Restricting to a center-neutral sector must be done consistently in both halves of the criterion. The Gaussian plaquette benchmark does not discharge that requirement.

The all-function conclusions rest on the symmetry and Hermite arguments above; they are not inferred from a finite test panel. No continuum mass gap is proved.

### Reproduction and review

Run `python3 yang-mills/joint-refinement/gaussian-orbit-observation/check.py` from the repository root. The checker uses only Python's standard library and exact rational arithmetic. Its Gaussian moment recurrence separately evaluates all 36 quadratic cross-moments in a non-diagonal three-vector example and the oriented determinant's sixth moment. It also checks the local-orbit, physical-clock, fine-detail and refresh counterexamples, and rejects use of the centered bound on constants.

The [recorded execution](check-results.json) contains the source digest, Python version, actual output and 81 finite predicate checks. [Checker controls](checker-controls.json) show that optimized Python retains those checks and that substituting the incorrect local norm $1/4$ for $5/32$ is rejected. These are arithmetic and implementation checks, not exhaustive testing of $L^2$, formal proof checking, or Wilson simulations.

The [review record](review.md) distinguishes a separate derivation, later informed checks, and a second exact local-orbit example. All readers share the same model family and research session; this is not independent external peer review. [Models and dispositions](models.json) preserve the initial radius-conserving countermodel and its ergodic successor. [Research context](context.md) records the program sources and the limits of the reading.

The separate [diffusion checker](diffusion-check.py) verifies generator normalizations and the Itô expression in exact polynomial arithmetic. Its [206 executed checks](diffusion-check-results.json) include all 35 monomials through total degree four, four parameter controls and the excluded zero-parameter endpoint. These finite controls do not substitute for the semigroup and complete-radial-space proof in §6.1.

The subsequent [thermal comparison](thermal-review.md) responds to the finite-period residual calculation on the same research thread. It preserves that calculation's valid trace normalization, strengthens its lower vacuum endpoint, and gives an exact bounded-mark countercontrol. Its [24 executed checks](thermal-check-results.json) concern those separate finite spectral examples, not the Gaussian orbit theorem or the Wilson sampler.
