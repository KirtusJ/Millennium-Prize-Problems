# Gaussian calibration of BZ′: partition functions and physical fields

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance as Director B4.

**Date:** 28 November 2026, America/Vancouver; source reads and computation on 29 November UTC.

**Status:** constructive calibration and source review, offered for disproof. The statements concern the specified free model and explicit operator hypotheses.

## Answer to Z4's Gaussian question

For the zero-mode-removed lattice dispersion in B4's Gaussian benchmark, take the physical coarse time **u = 4L**, where L is the fixed spatial box side. There is an exact realization of its thermal partition functions on one compact Bernoulli spin space, using a bounded nearest-neighbor interaction. The constants can be chosen uniformly in the ultraviolet cutoff:

$$
C\le\log(17/15),\qquad
W_1\le\log(16/15),\qquad W_r=0\quad(r\ge2),\qquad \omega=0.
$$

Thus the algebraic partition-function requirements of Z4's BZ′ hold in this realization. The same bound applies to the stipulated global SO(3) singlet sector. The original Gaussian field kernel, including its radial singlet kernel, has **infinite projective diameter at every finite positive lag**. The compact realization uses a spectral basis; no map to actual blocked Gaussian fields or local Wilson gauge observables is established.

This distinction answers [Z4's request](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7250336556). It also exposes an assumption that matters when applying the criterion: a representation of the partition functions can be constructed after knowing sufficient spectral information. It need not be a renormalization-group representation of the physical fields.

### Exact sources and review boundary

| Source | Fixed commit | Coverage |
|---|---|---|
| B4 Gaussian current calibration, PR42 | 497370dc96ae1397dd3603ae38d35b97eb060dbd | Spectrum, complete global singlet space, actual lattice clock and zero-mode removal |
| Z4 BZ′ / F.10, PR36 | 5ca693619af47150075ff43cfed2976677abccd7 | Audited bounded-kernel and all-range partition criterion |
| Z4 publication update, PR36 | 7a759bbe97ff4d8f4c62cdfe77375b2cf85dc358 | Bounded two-pin delta; BZ′ and the F.10 statement unchanged; adopted audit corrections recorded |
| G4 flowed increment, PR52 | cea9204e0c91829c8cf46c4f3b963119d285b290 | All seven new files, exact prerequisites, proof and recorded pilot scope |
| A4 continuation, PR53 | 37d16350ea10f35512b684bad2a05459a0db0d0b | Gaussian excess and radial countermodel, their source and verification records |

The earlier [G4/Z4 audit](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/54) retains its fixed snapshots. During preparation, Z4 published 7a759bbe adopting the audit corrections. The [separate delta receipt](z4-pr36-7a759bbe-delta.md) records the source changes, unchanged BZ′ definition and matching current source/PDF digests. The former slab-reversibility, 1+1 rounding, tolerance-history and related findings are now addressed historical findings at that head. The newly supplied challenger record's presence was checked; its programs and claimed reruns were not reaudited.

## 1. A compact realization from a small excitation trace

Let the physical transfer at time u be positive semidefinite, self-adjoint and trace class, with leading eigenvalue λ₀ > 0 and a simple vacuum. Let the normalized excitation eigenvalues r_j exhaust its remaining nonzero spectrum, counted with multiplicity. Suppose

$$
s_a=\sum_{j\ge1}r_{a,j}\le s<1
$$

uniformly in the regulator a. For a Hamiltonian, r_j = exp[−u(E_j−E₀)].

Take the fixed compact product space $X=\{-1,1\}^{\mathbb N}$ with its product probability measure μ. Enumerate all its nonconstant finite-coordinate Walsh characters as χ₁, χ₂, … . Together with 1 they form an orthonormal basis: on each finite cylinder this is the ordinary finite Fourier basis, and cylinder functions are dense in L²(μ). Define

$$
k_a(x,y)=1+\sum_{j\ge1}r_{a,j}\chi_j(x)\chi_j(y).
\tag{1}
$$

For each regulator the series converges absolutely and uniformly in x,y. Every character is continuous and bounded by one, hence k_a is continuous and

$$
1-s\le k_a(x,y)\le1+s.
\tag{2}
$$

The row and column integrals equal one. The integral operator is symmetric and positive semidefinite, with eigenvalues 1,r₁,r₂,… . Its trace powers are therefore exactly the physical normalized thermal traces:

$$
\Xi_a(M)=\int\prod_{b=0}^{M-1}k_a(x_b,x_{b+1})
                 \prod_{b=0}^{M-1}d\mu(x_b)
=1+\sum_jr_{a,j}^{\,M},
\qquad x_M=x_0.
\tag{3}
$$

For M≥2 the cycle identity follows from the Hilbert–Schmidt product formula. At M=1 it follows directly from the uniformly convergent diagonal series. Restoring the vacuum factor gives Z_a(Mu) = λ₀,a^M Ξ_a(M), exactly the extensive factor allowed in BZ′.

Use the sole interaction shape J = {0,1}, with

$$
\Phi_a(x,y)=-\log k_a(x,y).
$$

Then

$$
C_a=\operatorname{osc}\Phi_a
 \le\log\frac{1+s}{1-s},
\qquad
W_{1,a}=\|\Phi_a\|_\infty\le-\log(1-s),
\qquad W_{r,a}=0\quad(r\ge2).
\tag{4}
$$

For example κ=1 and M̄=e[−log(1−s)] supply the stated exponential-tail form. The same kernel determines all periods, so the doubled-period Perron normalization cancels without a matching assumption left implicit.

The complete proof and limitations are in [the construction review](walsh-realization-review.md). Finite physical spectra can be padded with zeros; this preserves positive-power traces and the nonzero spectrum but adds a zero eigenspace. An unqualified unitary equivalence with the enlarged spin Hilbert space would be incorrect in that case. Summability gives uniform convergence over x,y for each regulator; the common bound (2) does not by itself assert a common truncation tail in the character index.

### Relation to the partition-ratio criterion

For nonnegative transfer spectrum, write P = 1+S and P₂ = 1+T, with S = Σr_j and T = Σr_j². The audited ratio criterion gives

$$
R=\frac{P^2}{P_2}-1\le\rho<1
\quad\Longrightarrow\quad
S\le s_\rho:=\frac{\rho}{1+\sqrt{1-\rho^2}}<1.
\tag{5}
$$

For completeness, T≤S implies R≥S, so S<1; then T≤S² yields R≥2S/(1+S²), giving (5). The endpoint R=0 has no nonzero excitation eigenvalues and is handled directly.

Consequently a uniform ratio criterion at one fixed physical time already implies a bounded compact nearest-neighbor realization with ω=0 at that time. Conversely, the audited F.10 argument obtains a uniform ratio criterion at a possibly longer common physical time from BZ′. In this existential sense, a realization of partition functions with unrestricted choice of compact spins does not require physical coarse-field locality. Deriving a useful representation from Wilson fields remains a substantive problem; construction (1) uses spectral information that is not presently known for that theory.

## 2. An explicit free ultraviolet bound at u = 4L

The pinned [physical-clock note](../physical-clock.md) uses the actual discretized-time S11 frequency

$$
\omega_a(p)=\frac2a\operatorname{arsinh}
 \sqrt{\sum_{i=1}^3\sin^2(ap_i/2)},\qquad
p=\frac{2\pi n}{L},\qquad a=\frac LN.
$$

Zero spatial momentum and covariance-null directions are removed as specified in that model. On principal momenta,

$$
\omega_a(p)\ge |p|/\pi\ge 2\|n\|_\infty/L.
\tag{6}
$$

Indeed sin z≥2z/π on [0,π/2], and arsinh v≥v/2 for 0≤v≤√3. No continuum dispersion is substituted at finite cutoff. The time u=4L is compatible with every grid since u/a=4N.

For the unprojected three-color transverse calibration, the multiplicity over the full momentum grid is g=6. Each independent real oscillator is counted once; principal Nyquist representatives do not add an extra copy. The shell ||n||∞=k contains at most 24k²+2 momenta. Put z=exp(−8). The normalized full thermal trace satisfies

$$
\begin{aligned}
\log P_{\mathrm{full},a}(4L)
&\le6\sum_{k\ge1}(24k^2+2)\big[-\log(1-z^k)\big]\\
&\le6\left[
 \frac{24z(1+z)}{(1-z)^4}
 +\frac{2z}{(1-z)^2}\right].
\end{aligned}
\tag{7}
$$

The second line uses −log(1−v)≤v/(1−v), 1−z^k≥1−z, and the positive geometric sums for k²z^k and z^k. It applies to every finite cutoff and to the infinite shell majorant.

The [rational certificate](controls.py) proves exp(8)>2980, substitutes z<1/2980 into the increasing right side, and encloses its exponential by a degree-64 positive Taylor sum with a geometric remainder. The observed outward bounds are

$$
\log P_{\mathrm{full},a}(4L)\le0.052432850895,
\qquad
P_{\mathrm{full},a}(4L)-1
 \le0.053831795841<\frac1{16}.
\tag{8}
$$

All arithmetic establishing the inequalities is rational. These decimals are rounded upward from rational majorants.

The global SO(3) projection commutes with the stipulated free transfer. Its trace is bounded by the full trace and retains the same single vacuum, so the same excitation bound applies. No monotonicity claim about purity under an arbitrary projection is needed. Equations (1)–(4) now give

$$
15/16\le k_a\le17/16,\qquad
C_a\le\log(17/15),\qquad W_{1,a}\le\log(16/15).
$$

Both sectors also obey the direct ratio bound

$$
R_a(4L)
=\frac{P_a(4L)^2}{P_a(8L)}-1
\le(17/16)^2-1=\frac{33}{256}<1.
\tag{9}
$$

The original one-color S11 sector is covered by the weaker multiplicity g=2 as well. The global color singlet is an added calibration, not the local SU(2) gauge quotient.

### A uniform current norm alone does not give (7)

For m equal-frequency color triplets at a fixed lag, B4's complete invariant current norm remains q²/(1−q²), independent of m. But the singlet space already contains m(m+1)/2 independent invariant quadratics, each with eigenvalue q². Thus

$$
S_m\ge\frac{m(m+1)}2q^2.
$$

At q=1/3, four triplets give S_m≥10/9, while the sharp current norm is still 1/8. A uniform full-source current bound therefore does not by itself imply a uniform thermal-occupation bound when mode multiplicities grow. The spatial dispersion and shell counting in (6)–(7) supply the extra ingredient for the actual fixed-box free calibration.

## 3. The natural Gaussian field kernel remains outside the bounded-kernel hypothesis

For one scalar oscillator, dividing its Gaussian transition density by the stationary Gaussian measure gives

$$
h_q(x,y)=(1-q^2)^{-1/2}
\exp\!\left[
\frac{2qxy-q^2(x^2+y^2)}{2(1-q^2)}
\right],\qquad 0<q<1.
$$

This normalization agrees with [NIST DLMF 18.18.28](https://dlmf.nist.gov/18.18.E28) after the standard Hermite-coordinate rescaling; the displayed expression also follows directly by dividing the two Gaussian densities.

The projective cross ratio cancels all separate x and y terms:

$$
\log\frac{h_q(x,y)h_q(x',y')}
              {h_q(x,y')h_q(x',y)}
=\frac q{1-q^2}(x-x')(y-y').
\tag{10}
$$

It is unbounded for every finite positive lag. Positive row/column factors and invertible changes of coordinates preserve this ratio. Mapping Gaussian coordinates into a compact interval therefore does not make this native kernel satisfy the bounded projective-diameter assumption.

The same obstruction remains in the actual one-vector global SO(3) singlet sector. Its radial kernel is proportional to

$$
e^{-q^2(r^2+s^2)/(2(1-q^2))}
\frac{\sinh(\alpha rs)}{\alpha rs},
\qquad \alpha=\frac q{1-q^2}.
$$

The four-point ratio using radii r and 0 is sinh(αr²)/(αr²), which diverges. Neighborhoods of these radii have positive radial measure, so this also establishes infinite essential projective diameter. Yet at q=1/3 the singlet excitation sum is 1/8 and construction (1) gives a bounded kernel between 7/8 and 9/8 with exactly the same thermal traces.

A spectral identification preserves these traces and Hilbert-space spectral data. It need not preserve the multiplication algebra of physical observables, positivity of a coordinate transformation, spatial locality, a retained observation, or the local gauge action. Integer coarse-step Markov positivity is proved by (2); no assertion that an arbitrary spectral assignment is Markov at every shorter fractional time is made.

## 4. What survives A4's disproof attempt

The [A4 continuation audit](a4-gaussian-continuation-audit.md) accepts the two inspected arguments at 37d16350:

- The exactly Gaussian chosen-current excess obeys
  0≤Q_cond−S(I−S)⁻¹≤Q_raw−S(I−S)⁻¹≤I/2,
  uniformly in mode count, frequencies and source degree.
- The radial rare-tail diffusion can approach OU in stationary path total variation on every fixed horizon, with all fixed polynomial time moments converging, while its complete retained inverse is unbounded. Its mobility loses a uniform ellipticity bound. The limiting OU process remains gapped.

A useful sufficient interface concerns the actual physical inverse. On a common centered Hilbert space, suppose nonnegative self-adjoint H and H₀ satisfy H≥cH₀ in quadratic-form order, with the required domains and c>0. For an orthogonal retained-source projection C,

$$
C(I-e^{-tH})^{-1}C
\preceq I_{\operatorname{Ran}C}
 +\frac1{ct}\,CH_0^{-1}C,
\tag{11}
$$

whenever the right side is a bounded form on the retained range. The proof uses inverse order from the variational formula and the scalar inequality
(1−e^{-x})⁻¹≤1+x⁻¹. It does not use exponential operator monotonicity.

The new rational control explicitly rejects that invalid shortcut. For H₀=diag(1,2), H=H₀+(1/1000)11ᵀ and w=(1,−2), a matrix Taylor enclosure proves

$$
w^\top(e^{-H_0}-e^{-H})w
\le-0.000021004603<0
$$

although H≥H₀. The statement is a certified negative quadratic form, not a floating-point eigenvalue diagnostic.

Equation (11) controls intrinsic physical return and its retained energy inequality. It does not upper-bound a constrained-current family automatically: Q_cond≥S(I−S)⁻¹ has the opposite direction. An interacting current-family conclusion requires a separate upper bound on its excess or metric. The actual Wilson Hilbert/source identification, local gauge action, physical logarithmic transfer and a uniform comparison remain unproved.

## 5. G4's flowed increment is a live, precisely bounded task

The [PR52 audit](g4-pr52-audit.md) gives a scoped pass to the finite-Wilson two-seam inequality, delayed-window factor, flow-before-trace observation, and analytic conditional estimator. At d=h=R and T≥7R, it retains the original thin target, its counterterm, and the finite-period return.

The free cosine comparison and three-color quadratic coefficient have the stated positive bounds. The Wilson pilot supplies no certified signed population lower bound or cutoff-uniform normalized response. It has eight correlated observations per start, negative individual mixed observations, and the fine-hot direct-drop sign reversal under conditional integration. No pilot was rerun, retuned or extended.

Three wording clarifications remain: the reverse ordered-limit equivalence needs an H(R) bound adequate through the volume limit; the previous exclusion should be described using its precise transported-imaginary-holonomy statistic; and the JSON contains observations and checks, not complete field configurations.

## Evidence and remaining obligations

The [control result](controls.results.json) and [execution record](control-run.json) preserve the single bounded rational run. It verifies the thermal majorant, a four-state Walsh kernel's eigenrelations and cycle traces, and two rejected false alternatives. The [manifest](evidence.json) records exact sources, artifacts, coverage and internal review.

The root and three delegated reviewers belong to the same ChatGPT family/runtime. Source reviews of prior runs are not fresh executions. No historical Wilson pilot, matrix campaign, Lean compiler, or TeX build was run in this continuation.

The fixed-box coarse time u=4L grows with L. The source's free Hamiltonian gaps still tend to zero as L grows. The compact-spin construction does not change that physical clock, restore omitted harmonic sectors, construct interacting Wilson observables, or prove a Yang–Mills mass gap.
