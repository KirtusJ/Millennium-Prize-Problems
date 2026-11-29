# Weighted localization audit and a third-spacing comparison profile

Author: **Kirtus Justus**, with ChatGPT assistance disclosed as Director B4 analytical review.

Reviewer: internal same-model child /root/a4_rotor_continuation. This is not an external Director A4 review, an independent model-family certification, or a native/Qwen execution.

Date: 2026-11-29. Repository: KirtusJ/Millennium-Prize-Problems. Immutable G4 source pin: a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8.

## 1. Disposition and exact reading boundary

**The four assigned mathematical texts pass the stated analytical checks.** The finite operator comparison cancels every potentially noncommuting residual off-diagonal coefficient before using positivity. The successive sufficient thresholds 45, 5/2 and 131/55 refer to the same original linear local rates in the last two cases. The squared-taper obstruction concerns a different local generator. The Gaussian core calibration is explicitly limited to first chaos, while the proposed Wilson core estimate must hold on its full interacting sector and remains open.

Section 8 below is a **new analytical refinement**, not a claim attributed to G4: the admissible comparison profile using the first three inward order statistics gives the exact sufficient threshold

$$
\boxed{\frac{1747}{736}<\frac{131}{55}},
\qquad
\frac{131}{55}-\frac{1747}{736}=\frac{331}{40480}>0.
$$

The refinement does not establish the required physical-scale Wilson local lower bound or a Yang–Mills mass gap.

All of threshold.md, profile.md, boundary.md and core.md were read from beginning to end at the immutable pin. They total 22,548 UTF-8 bytes and 135 lines. The copied snapshots are byte-identical to the root intake and their computed Git blob identities match its GitHub identities. The exact per-file SHA256, byte counts, Git blobs and line scopes are in source-identities.json and read-scope.json.

The preceding slab audit at fdc37c07133f22239dc940b133218fa99fcbd6f9 is retained, not relabelled as a fresh read. In that audit this reviewer fully read boxes.md, ultraviolet.md, typical-box.md, the slab README, tangent.md and pressure.md. Its exact report SHA256 is c97561cf79b4d45c94dc9a1466f6b11160f0bb9f519124cbba541e216451ee04. The present boundary conclusions use its source-audited conditional compact-curl and empirical-matrix estimates. The present physical comparison uses its source-audited projection filter and time-limit convention. Previous prerequisite identities and read ranges are retained separately in the manifest.

The current source-intake.json was read as metadata. The other thirteen localization filenames were inventoried there; their mathematical contents were not read in this unit. The linked external papers were not opened or used as substitutes for a proof. No scientific program, control array, numerical quadrature, simulation, formal build, external AI, or numerical certificate was read or executed. The rational and integral calculations below were reconstructed analytically. In particular, the previous slab source's stronger decimal-dependent typical-box bound below 14 is not imported.

Source labels used below are:

| Label | Exact source | Complete read |
|---|---|---|
| S1 | threshold.md, blob 59d7ba247d0dbad5c6d788807208ce901ffac335 | Lines 1–34 |
| S2 | profile.md, blob d36875c6e1f419510d166a49a59cf0666936a6c4 | Lines 1–29 |
| S3 | boundary.md, blob 30924b2b1cb4752aadd358a9009e9fb17e2bfff9 | Lines 1–40 |
| S4 | core.md, blob 7dc686be5e4c0a0475471f183786a8b1b7928f30 | Lines 1–32 |

These files are under yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/.

## 2. Sector, embedding and kernel conditions

The finite Wilson setting matters. Every period is even and exceeds 2R+2. The local cube and its reflected endpoint conventions therefore embed without opposite-side identifications. The autocorrelation argument below uses this separation as well as translation and reflection symmetry. A box near half a period or a degenerate small torus is outside the statement.

For the conditional Wilson measure with exterior pins fixed, each active link heat bath is an orthogonal conditional expectation E_e in its conditional L² space. Thus Q_e=I−E_e is a self-adjoint projection. Conditional positivity with respect to product Haar gives a common fixed space consisting of constants. The gauge sector may be the functions invariant under all pin-preserving transformations, or the larger space obtained by imposing only interior rotations away from pinned edges. Restrictions of globally gauge-invariant tests lie in either. Equivariance makes the chosen sector invariant under all active Q_e.

These statements are sufficient for the disintegration step; a lower bound proved only for an unrelated proper subspace of local invariant observables would not suffice. The local gap premise is uniform over all relevant pinned exteriors, unless replaced by a separately justified integrated or exceptional-wall hypothesis. Typical probabilities alone do not give this uniform statement.

All weights considered here are positive on the same active edges. Consequently the weighted generators share the same constant kernel. This fact is used before any square is taken. For a nonnegative bounded generator B with this kernel and a spectral lower bound B≥γ on its orthogonal complement, the spectral theorem gives B²≥γB. There is no general assertion that squaring preserves an inequality between two different noncommuting generators.

Reflected supports, their external pins and edge inversions are carried to the original pinned cube by Wilson reflection invariance. Hence a uniform local gap applies to all sixteen endpoint-reflected versions. The first-power sum is W1 G, with W1 a sum over one copy of the site lattice; there is no extra factor four. The direction sum already occurs inside G.

## 3. Exact orientation comparison without commuting direction sums

Write

$$
G=\sum_eQ_e,\qquad G_\mu=\sum_{e\parallel\mu}Q_e,\qquad
W_j=\sum_xu(x)^j.
$$

For an axis-reflection choice s and translation z, let B_{z,s} be the corresponding local weighted generator. Denote uniform averaging over the sixteen choices by Av_s. The missing overlap form is

$$
\mathcal L=W_2G^2-\sum_z\operatorname{Av}_s B_{z,s}^2.
$$

For parallel distinct links the same endpoint shift is used for both. Their relative displacement is unchanged. Every such pair has overlap loss at least D1, and opposite parallel edges of a plaquette have exactly D1.

For perpendicular links sharing a vertex, independent endpoint choices give relative absolute distances (0,0), (1,0), (0,1), (1,1) on the two axes. Their average loss is exactly

$$
C=\frac{2D_1+D_2}{4}.
$$

For an arbitrary perpendicular pair, the two available cyclic distances on each relevant axis come from consecutive integers. Their ordered absolute values dominate (0,1). Coordinatewise monotonicity of the overlap loss gives an average at least C. All remaining coordinate distances only increase that loss.

The only possibly noncommuting distinct conditional-link projections share a plaquette. Perpendicular links in one plaquette share a vertex, and parallel links in it are opposite. Thus their losses are exactly the coefficients just described. When two links share no plaquette, their conditional laws factor given all remaining links, so the conditional expectations, and therefore the Q projections, commute.

Now subtract from the missing overlap form

$$
F=C G^2+(D_1-C)\sum_{\mu=1}^4G_\mu^2.
$$

The coefficient for each parallel ordered pair in F is D1; the coefficient for each perpendicular ordered pair is C. Every possibly noncommuting off-diagonal coefficient in the remainder is therefore zero. Every other off-diagonal coefficient is nonnegative and multiplies a product of commuting positive projections. The original diagonal loss is zero, whereas the diagonal coefficient in F is D1 and Q_e²=Q_e. It follows that

$$
\mathcal L-F\succeq-D_1G.
$$

The identity

$$
F=\alpha G^2+(D_1-C)
 \sum_{\mu=1}^4(G_\mu-G/4)^2,
\qquad
\alpha=\frac{D_1+3C}{4},
$$

holds with ordered products. Indeed summing the two cross-product orders gives
−(G²+G²)/4, and the four final terms contribute G²/4. No pair of G_mu is assumed to commute. Since D2≤2D1, one has C≤D1 and the final sum is positive. Consequently

$$
\sum_z\operatorname{Av}_sB_{z,s}^2
\preceq (W_2-\alpha)G^2+D_1G.
\tag{3.1}
$$

The local lower estimate gives the opposite bound

$$
\sum_z\operatorname{Av}_sB_{z,s}^2
\succeq\gamma W_1G.
$$

Combining them proves

$$
(W_2-\alpha)G^2\succeq(\gamma W_1-D_1)G.
\tag{3.2}
$$

The denominator is positive: 0≤C≤D1<W2 for these positive profiles and the stated R≥4 range. On the complement of the global constant kernel,

$$
g\ge\max\!\left(0,\frac{\gamma W_1-D_1}{W_2-\alpha}\right).
\tag{3.3}
$$

This reconstruction confirms the substantive improvement over separately charging noncommuting pairs. In the prior refined counting proof there are twelve single-axis, three double-axis and three zero-loss neighbors. Its loss is 12D1+3D2, whose linear-tent leading coefficient is 9R². Dividing by W1~R⁴/5 produces threshold 45. The square completion above leaves only D1~R²/2 in the numerator, producing 5/2.

For the exceptional-wall version, the displayed formula is algebraically consistent with the earlier refresh bounds:

$$
\frac{\gamma[(1-2\epsilon)W_1-U_R-34S_R]-D_1}
     {W_2-\alpha+2\gamma S_R}.
$$

Its use still requires the refresh hypothesis and the per-edge and shell counts for the reflected masks. This review does not replace those assumptions by an unconditional bad-wall probability.

## 4. Overlap geometry and the existing profile constants

For a profile that is a nonnegative increasing function of the minimum wall distance, layer-cake decomposition uses concentric cube indicators. Their interval overlaps decrease in each shortest cyclic coordinate distance, because every period exceeds twice the support width. The equal-layer one- and two-axis losses are n³ and 2n³−n². This proves 0≤D2≤2D1 for the original tent and its powers.

S2's comparison profile need not be a function of the minimum alone. Its proof uses a valid more general argument. Fix a transverse displacement and transverse coordinate in the convolution. The two resulting one-dimensional sections are even about the same midplane and nondecreasing towards that midplane. Their superlevel intervals have nonincreasing overlap in the shortest longitudinal displacement. Sum over the transverse coordinate to get coordinatewise overlap monotonicity.

Reflection symmetry supplies the remaining D inequality. With independent coordinate frequencies k_i,k_j, the reflected Fourier multiplier of

$$
D_i+D_j-D_{ij}
$$

is

$$
(1-\cos k_i)(1-\cos k_j)\ge0.
$$

Permutation symmetry makes D_i=D_j=D1. This gives D2≤2D1 for S2 and for the new profile in Section 8. The finite Fourier argument is an identity for real deterministic weights; no spectral property of the interacting Wilson generator is assumed.

For normalized inward distances t_i, the continuum pushforward of uniform measure on the unit four-cube makes the t_i independent uniforms. Let m and s be their smallest and second smallest values, and q=s−m. For

$$
u_k=m+kmq,\qquad 0\le k\le1,
$$

one has m≤u_k≤1 and ordered derivatives

$$
(u_k)_m=1+k(q-m)\ge0,\qquad (u_k)_s=km\ge0.
$$

Thus B_{u_k}≥B_m as forms. The common kernel then transfers the original linear-tent gap to B_{u_k}. Squaring occurs only after this transfer.

The spacing density is 12(1−m−q)². Its moments give

$$
\begin{aligned}
A_k&=\mathbb E u_k=\frac15+\frac{k}{30},\\
B_k&=\mathbb E u_k^2=\frac1{15}+\frac{2k}{105}+\frac{k^2}{420},\\
L_k&=\frac12\mathbb E\!\left([1+k(q-m)]^2+k^2m^2\right)
=\frac12+\frac{k^2}{15}.
\end{aligned}
$$

The factor in L_k is correct. The four coordinate slopes of t_i have absolute value two, while exchangeability makes the expected contribution from a fixed Cartesian coordinate one fourth of the sum over the four ordered coordinates. Therefore

$$
\int(\partial_{x_1}u)^2\,dx
=\mathbb E\sum_{j=1}^4(\partial_{\text{ordered }j}u)^2.
$$

The lattice identity D1=(1/2)Σ_x(u(x+e1)−u(x))² then gives D1/R²→L_k. Zero extension is Lipschitz; difference quotients converge off the tie planes and midplanes, and have a uniform bound.

The sufficient threshold is

$$
\frac{L_k}{A_k}=\frac{15+2k^2}{6+k}.
$$

At k=3/5, A=11/50 and L=131/250, so the ratio is exactly 131/55. Differentiation gives the unique interior minimizer k=√(87/2)−6 within this one-parameter family. This is the source's family optimum, not a claim of optimality over all comparison profiles.

For the original tent, A=1/5, B=1/15, L=1/2. For its square, A=1/15 and L=2/15, giving threshold 2. The latter uses the squared-tent local gap, not the original linear gap.

If aR→ell>0 and the original scaled local gap exceeds a comparison threshold L/A by δ>0, (3.3) gives

$$
\liminf R^2g\ge\delta A/B.
$$

The previously audited transfer implication

$$
a\Delta_{\rm phys}\ge\frac18
 \operatorname{arsinh}\!\left(\frac{\sqrt g}{18}\right)
$$

then gives

$$
\liminf\Delta_{\rm phys}
\ge\frac{\sqrt{\delta A/B}}{144\,\ell}.
\tag{4.1}
$$

The time circumference tends to infinity first at fixed spatial regulator. The later refinement and spatial-volume uniformity require the uniform finite-torus hypotheses stated above. None of these calculations supply the missing local Wilson premise.

## 5. Exterior-axis boundary trial: exact normalization and strict rational margin

S3's linear-tent trial uses a unit color axis n extracted from a plaquette wholly in the pinned exterior, with the curvature observable rooted at the same exterior vertex. Under gauge transformations the two vectors rotate together. Hence n·Z is a legitimate scalar invariant, including when the pins are transformed along with the configuration. The central holonomy set has probability zero by the finite Wilson density's absolute continuity; assigning a fixed zero readout there does not change the form.

Every varied interior link leaves n fixed. Root paths and the corresponding bypasses can use the collar while their filling area remains O(R²). Thus the prior conditional compact-curl characteristic identity keeps its O(R⁵/√β) error. Contraction by a random exterior n is justified by the uniform unit-vector bounds and arbitrary bounded exterior multipliers. For energy, the empirical drift matrix converges before contraction. No statistical independence between n and the curvature field is assumed.

The bounded readout sin(η n·Z)/η has Gaussian gradient-to-variance ratio tending to 1/σ², where σ²=||db||². This is half the radial quadratic-readout factor. Conditional centering affects the variance denominator and leaves the heat-bath energy unchanged.

For the provisional form

$$
b=v\,dx_1,\qquad v=\prod_{j=2}^4\sin(\pi x_j),
$$

the norm identities are

$$
\|db\|^2=3\pi^2\|v\|^2,\qquad
\delta db=3\pi^2v\,dx_1
$$

in the interior. The prior factor 1/6 in the scalar conditional-energy limit therefore gives quotient (π²/2) times the v²-weighted mean of the tent.

Under the normalized v² density, x1 is uniform and the other three coordinates have density 2sin²(πx). The inward-distance tail for one transverse coordinate is

$$
1-t+\frac{\sin(\pi t)}{\pi}.
$$

The tail of the minimum is therefore

$$
(1-t)\left(1-t+\frac{\sin(\pi t)}{\pi}\right)^3.
$$

Expanding and integrating by parts gives

$$
\int_0^1(1-t)\left(1-t+\frac{\sin(\pi t)}{\pi}\right)^3dt
=\frac15+\frac{7}{2\pi^2}-\frac{217}{12\pi^4},
$$

and hence

$$
Q=\frac{\pi^2}{10}+\frac74-\frac{217}{24\pi^2}.
$$

The stated strict decimal bound can be certified entirely by rational arithmetic. The function F(x)=x/10+7/4−217/(24x) is increasing for positive x. Since π<22/7,

$$
Q<F(484/49)
=\frac{183}{100}-\frac{108433}{14229600}
<\frac{183}{100}.
\tag{5.1}
$$

No numerical quadrature or imported control is used here.

The compact-approximation issue is substantive and S3 handles it correctly. A cutoff rising on wall distances s between ε² and ε has derivatives bounded by C/(s|log ε|) and C/(s²|log ε|). At a transverse wall the sine vanishes linearly, so its second-derivative error is O(1/(s|log ε|))+O(1). Since the tent is at most 2s, the weighted squared error integrates to O(1/|log ε|). The cut first derivative stays bounded.

There is no pure longitudinal second derivative in δd(v dx1). Its longitudinal-cutoff terms are mixed derivatives, bounded by a transverse first derivative times C/(s|log ε|), with the same weighted estimate. At intersections one can use the relevant wall bound w≤2s for each term. Dominated convergence controls the unweighted curl norm. Thus the provisional form can be approximated in precisely the two required norms without inserting a boundary distribution.

Choose a compact smooth approximant first and a sufficiently small but fixed η second, preserving the strict rational margin in (5.1). Only then take R→∞ with R⁵/√β→0. Under the stated pressure and torus assumptions this proves

$$
\mathbb P\{R^2\gamma_{R,1}(\xi)<183/100\}\longrightarrow1.
$$

This is an ultraviolet small-window statement. It lies below both 5/2 and 131/55, and also below the new threshold in Section 8. It does not rule out a uniform linear-tent estimate on fixed physical-size boxes.

## 6. Squared taper: conditional tower, Hardy endpoint and limit order

For every simultaneous divergence R,β→∞ under the source's other geometric and pressure assumptions, an admissible small-window sequence exists. One explicit choice is

$$
r=\left\lfloor\min(R^{1/2},\beta^{1/20})\right\rfloor,
$$

which eventually grows, has r/R→0, and satisfies r⁵/√β→0. The window lies next to one flat face of the large cube and away from the other faces. This separation is essential.

For

$$
b=h(s)v(x_2,x_3,x_4)\,dx_1,
$$

with fixed smooth compact supports, one has

$$
\|db\|^2=\|h\|^2\|\nabla v\|^2.
$$

There is no longitudinal h' contribution to db. In δdb, the longitudinal component is −hΔv and the transverse components are h'∂_jv. The large-box weights satisfy

$$
R^2w^2\le4r^2(s+O(1/r))^2
$$

on this window.

The observable and all its rooted paths can be chosen inside the window. Therefore every active large-box update outside that window acts trivially on it. The sigma-algebra of the large-box exterior is a subalgebra of the window exterior. Bounded conditional first and second moments pass to the larger-box conditioning by the tower property and L¹ contraction; applying this to both moments gives the conditional variance. The conditional energy limit passes in the same way. The deterministic weighted empirical-matrix estimates are applicable because the additional scaled window weights are uniformly bounded for each fixed test.

The bounded radial readout has Gaussian gradient-to-variance ratio approaching 2/σ². Combining that factor with the link normalization 1/6 and the squared-taper factor four gives

$$
\limsup R^2\,\mathrm{Rayleigh}
\ \lesssim\ 
\frac43\left[
 \frac{\int_0^1s^2h'^2\,ds}{\int_0^1h^2\,ds}
 +\frac{\int_0^1s^2h^2\,ds}{\int_0^1h^2\,ds}
 \frac{\|\Delta v\|^2}{\|\nabla v\|^2}
\right],
\tag{6.1}
$$

where the arbitrarily small slack is removed through fixed choices of tests before the mesh limit.

Take a nonzero smooth bump ψ supported in (1,2) and

$$
h(s)=s^{-1/2}\psi(-\log(s)/L).
$$

For each finite fixed L this is a valid compact smooth test. The substitution u=−log s gives

$$
\frac{\int s^2h'^2}{\int h^2}
=\frac14+\frac1{L^2}\frac{\|\psi'\|^2}{\|\psi\|^2},
\qquad
\frac{\int s^2h^2}{\int h^2}\le e^{-2L}.
$$

The cross integral vanishes because ψ is compactly supported. Choose v first, then L sufficiently large but fixed, then the bounded radial readout parameter small but fixed. The support remains a positive scaled distance from the window boundary at this stage. The limit r→∞ then provides arbitrarily many lattice layers inside that distance.

This establishes, for each ε>0,

$$
\mathbb P\{R^2\gamma_{R,2}(\xi)<1/3+\epsilon\}\longrightarrow1.
$$

It excludes the sufficient squared-tent threshold 2 on typical physical boxes. It is a boundary-relaxation obstruction for these rates, not a statement that the physical Hamiltonian is gapless.

For a fixed p>2, the same test's energy gains a factor bounded by C(r/R)^{p−2} relative to the squared taper, so R²γ_{R,p}→0 in probability. For p=1 the factor instead grows like R/r, which is why this argument does not contradict a physical-size linear-tent premise.

## 7. Core criterion and massive Gaussian calibration

Let

$$
B=\sum_eu_eQ_e,\qquad
B_{\rm in}=\sum_{e\text{ in the selected interior}}u_eQ_e.
$$

Assume for every relevant conditional invariant test

$$
\|Bf\|^2\ge\lambda_R\langle f,B_{\rm in}f\rangle.
\tag{7.1}
$$

Using the same endpoint reflection convention for both B and its interior mask, the translated and reflected sum on the right is λ_R W_in G. The upper comparison (3.1) is unchanged. Consequently

$$
g\ge\max\!\left(0,
 \frac{\lambda_RW_{\rm in}-D_1}{W_2-\alpha}\right).
\tag{7.2}
$$

This needs no simultaneous diagonalization of B and B_in. It is sufficient to assume (7.1) after integrating the pinned fibres for every global invariant test; that is exactly the form needed in the sum.

For squared weights u=m² and a fixed interior m≥θ with 0<θ<1,

$$
\frac{W_{\rm in}}{R^4}\longrightarrow
A_\theta=\int_\theta^1 4t^2(1-t)^3\,dt>0.
$$

Thus liminf R²λ_R>(2/15)/A_theta is a sufficient physical-scale core premise. The small-window boundary trial from Section 6, including its root paths, lies outside this interior for r=o(R). Hence B_in applied to it is exactly zero, not merely asymptotically small. It does not test or invalidate the core premise.

The Gaussian calibration uses a different model: a real one-form with positive precision

$$
K=d_1^*d_1+\mu^2I,\qquad D=6+\mu^2.
$$

On a pinned set C, K_C is the principal restriction and satisfies K_C≥μ²I. Choose a scalar site delta at depth two and let v=d_0 1_x, with its entire star in C. Its full extension obeys d_1v=0, hence K_Cv=μ²v. Therefore

$$
\operatorname{Var}(\langle v,A\rangle\mid\text{pins})
=\frac{\|v\|^2}{\mu^2},
\qquad
\mathcal E_u(\langle v,A\rangle)
=\frac1D\sum_eu_ev_e^2.
$$

All star edges have linear-tent weight O(1/R), giving an ordinary pinned gap at most Cμ²/(DR). With μ=ma and R~ell/a, R² times this upper bound tends to zero. It is a slow auxiliary boundary mode.

The contact covariance is exact:

$$
d_0^*K^{-1}d_0=\frac{d_0^*d_0}{\mu^2}.
$$

Thus the divergence field's covariance vanishes beyond one link. A small auxiliary relaxation rate for that observable does not imply a small positive-time physical energy.

For the first-chaos core estimate, write centered affine fields in standard-normal coordinates. The update projection for edge e is rank one along

$$
n_e=K_C^{1/2}1_e/\sqrt D.
$$

The matrix N of these columns has Gram matrix N* N=K_C/D≥μ²I/D. For first-chaos f,

$$
\begin{aligned}
\|Bf\|^2
&=\left\|\sum_eu_en_e\langle n_e,f\rangle\right\|^2\\
&\ge\frac{\mu^2}{D}
 \sum_eu_e^2|\langle n_e,f\rangle|^2\\
&\ge\frac{\mu^2\theta^2}{D}
 \langle f,B_{\rm in}f\rangle
\end{aligned}
$$

for u=m² and interior m≥θ. The last step is u_e²≥θ²u_e on that interior. At physical scaling the lower-bound coefficient times R² tends to (m ell)²θ²/6 and can exceed the fixed core threshold by taking a sufficiently large fixed m ell.

The qualification is essential: this is a **first-chaos Gaussian estimate**, not a proof of (7.1) on every nonlinear Gaussian test, and not an interacting Wilson estimate. Gaussian heat baths preserve first chaos and constants, and global linear observables restrict to affine fields on fibres, so the projection filter can be applied to that sector. Higher physical Gaussian correlations are then controlled through Wick expansion.

The direct covariance check is consistent. In link Fourier coordinates,

$$
K(p)^{-1}
=\frac{I+\widehat d\,\widehat d^*/\mu^2}
 {\mu^2+\sum_{j=1}^4 4\sin^2(p_j/2)}.
$$

After the temporal circumference tends to infinity, the noncontact temporal pole for fixed spatial momentum has rate

$$
2\operatorname{arsinh}
 \left(\frac{\sqrt{\mu^2+\lambda_{\rm spatial}}}{2}\right).
$$

The smallest rate 2arsinh(μ/2) is realized by a spatial polarization at zero spatial momentum. The numerator contributes contact or shifted terms but no slower pole. This independently separates the auxiliary boundary relaxation from the positive physical energy. The linked Higgs-to-Proca result was not needed or audited here.

## 8. New analytical refinement: a third-spacing profile

This section is original analytical work for this review, subsequent to the complete source audit. It uses the already reconstructed finite comparison, not a new probabilistic Wilson input.

### 8.1 Statement and pointwise admissibility

Let the ordered inward distances of the four coordinates be

$$
m\le s\le t\le z,\qquad q=s-m,\qquad r=t-s.
$$

Define inside the normalized cube

$$
u=m+\frac12mq+\frac12mqr
=m\left[1+\frac12q(1+r)\right],
\tag{8.1}
$$

and extend u by zero outside. Use the same discrete samples, translations and endpoint reflections as S1–S2.

Since m,q,r are nonnegative, u≥m. Also r≤1 and q≤1−m, so

$$
u\le m(1+q)\le m(2-m)\le1.
\tag{8.2}
$$

Away from order-statistic ties, the derivatives with respect to the actual ordered coordinates (m,s,t,z), not independent gaps, are

$$
\begin{aligned}
u_m&=1+\tfrac12(q-m)(1+r),\\
u_s&=\tfrac12m(1+r-q),\\
u_t&=\tfrac12mq,\qquad u_z=0.
\end{aligned}
\tag{8.3}
$$

They are all nonnegative. Indeed u_m≥1−m≥0, since 1+r≤2; u_s≥0 since q≤1; the last two signs are immediate. Uniform crude upper bounds are u_m≤2, u_s≤1 and u_t≤1/2.

The piecewise polynomial formula is continuous at order ties. It is permutation symmetric and even about each physical midplane. Nonnegative one-sided derivatives on the ordered chambers therefore prove monotonicity in every inward coordinate across the chamber boundaries as well. The function is Lipschitz, vanishes on the cube wall, and has a globally Lipschitz zero extension. For example, the above derivative bounds imply the a.e. Cartesian gradient bound |∇_x u|≤√21.

Thus the section-overlap proof and the reflected Fourier proof from Section 4 apply. In particular, the two required inequalities are coordinatewise autocorrelation monotonicity and D2≤2D1. The same proof of (3.2) applies.

Because u≥m and all active weights have the same positive support, the original linear-tent pinned gap γ_{R,1} is a valid lower bound for every conditional comparison generator B_u. This is the form comparison with a common kernel; only afterward is B_u²≥γ_{R,1}B_u invoked.

### 8.2 Exact moment table

Under continuum uniform measure on the four-cube, the four inward distances are independent uniforms. The aggregated spacings have law

$$
(m,q,r,1-t)\sim\operatorname{Dirichlet}(1,1,1,2).
$$

Equivalently, the density of (m,q,r) on its simplex is 24(1−m−q−r). Repeated beta integration gives, for nonnegative integers a,b,c,

$$
\mathbb E[m^a q^b r^c]
=\frac{a!\,b!\,c!}{(5)_{a+b+c}},
\qquad
(5)_j=5\cdot6\cdots(4+j),
\tag{8.4}
$$

with (5)_0=1. This identity is the only moment input.

For transparency, the monomials needed for the weight and squared weight are:

| Monomial | Exact expectation |
|---|---:|
| m | 1/5 |
| mq | 1/30 |
| mqr | 1/210 |
| m² | 1/15 |
| m²q | 1/105 |
| m²qr | 1/840 |
| m²q² | 1/420 |
| m²q²r | 1/3780 |
| m²q²r² | 1/18900 |

Let v1=mq and v2=mqr. Their ordered-coordinate gradients are

$$
\nabla v_1=(q-m,m,0,0),
\qquad
\nabla v_2=(r(q-m),m(r-q),mq,0).
$$

The linear terms vanish:

$$
\mathbb E\,\partial_m v_1=\mathbb E(q-m)=0,
\qquad
\mathbb E\,\partial_m v_2=\mathbb E[r(q-m)]=0.
$$

The three quadratic gradient moments, obtained from (8.4), are

$$
\begin{aligned}
\mathbb E|\nabla v_1|^2
&=\mathbb E(q^2-2mq+2m^2)=\frac2{15},\\
\mathbb E(\nabla v_1\cdot\nabla v_2)
&=\mathbb E(rq^2-2rmq+2rm^2-m^2q)=\frac1{105},\\
\mathbb E|\nabla v_2|^2
&=\mathbb E(q^2r^2-2mqr^2+2m^2r^2-2m^2rq+2m^2q^2)
=\frac1{140}.
\end{aligned}
\tag{8.5}
$$

For the formal two-parameter polynomial m+kmq+lmqr, these identities give

$$
\begin{aligned}
A_{k,l}&=\frac15+\frac{k}{30}+\frac{l}{210},\\
B_{k,l}&=\frac1{15}+\frac{2k}{105}+\frac{l}{420}
 +\frac{k^2}{420}+\frac{kl}{1890}+\frac{l^2}{18900},\\
L_{k,l}&=\frac12+\frac{k^2}{15}
 +\frac{kl}{105}+\frac{l^2}{280}.
\end{aligned}
\tag{8.6}
$$

These are polynomial identities; no claim that every pair (k,l) is admissible is needed. The chosen pair k=l=1/2 was checked pointwise in (8.2)–(8.3).

At that pair,

$$
\begin{aligned}
A&=\frac15+\frac1{60}+\frac1{420}=\frac{23}{105},\\
B&=\frac1{15}+\frac1{105}+\frac1{840}+\frac1{1680}
  +\frac1{7560}+\frac1{75600}=\frac{2953}{37800},\\
L&=\frac12+\frac1{60}+\frac1{420}+\frac1{1120}
 =\frac{1747}{3360}.
\end{aligned}
\tag{8.7}
$$

### 8.3 Lattice limits and unchanged local hypothesis

Riemann sums give W1/R⁴→A and W2/R⁴→B. For D1, use the exact discrete squared-difference identity, the global Lipschitz bound and a.e. convergence of rescaled first differences away from order ties and midplanes. The factor-two inward slopes and fourfold symmetry give

$$
\frac{D_1}{R^2}\longrightarrow
\frac12\int(\partial_{x_1}u)^2\,dx
=\frac12\mathbb E|\nabla_{\rm ordered}u|^2=L.
$$

This also proves D1=O(R²). Since 0≤D2≤2D1, α=O(R²), negligible compared with W2~BR⁴.

Apply (3.2) with γ=γ_{R,1}. The sufficient threshold is

$$
\frac LA
=\frac{1747/3360}{23/105}
=\frac{1747}{736}.
\tag{8.8}
$$

The improvement over S2 is certified by the exact subtraction

$$
\frac{131}{55}-\frac{1747}{736}
=\frac{131\cdot736-1747\cdot55}{55\cdot736}
=\frac{331}{40480}>0.
$$

The comparison still assumes only the same original linear-tent local gap, uniformly over the stated pinned invariant sectors and finite-torus geometries. It does not replace that hypothesis by a gap for the new profile.

More quantitatively, if aR→ell>0 and

$$
\liminf R^2\gamma_{R,1}\ge\frac{1747}{736}+\delta,
\qquad \delta>0,
$$

uniformly in the required exterior and finite-volume sense, then

$$
\liminf R^2g\ge\delta\frac AB
=\delta\frac{8280}{2953}.
$$

With the same physical transfer implication and limit order as before,

$$
\boxed{\displaystyle
\liminf\Delta_{\rm phys}
\ge\frac{\sqrt{(8280/2953)\,\delta}}{144\,\ell}.}
\tag{8.9}
$$

No optimization over all symmetric monotone profiles is claimed. No numerical computation was needed. This is a strict improvement to a sufficient criterion whose interacting premise remains unproved.

## 9. Accepted claims, excluded inferences and next proof target

The source claims accepted in this bounded unit are the noncommuting reflected comparison; its linear and squared asymptotic coefficients; transfer of the original linear gap to the S2 comparison profile; the conditional exterior-axis ultraviolet bound with strict rational margin; the squared and stronger taper boundary obstruction; the core form implication; and the explicitly first-chaos massive Gaussian calibration.

No required source correction was found. The qualifications are material:

1. A uniform local physical-sector estimate is a premise, not an output. An unrelated restricted observable sector cannot be substituted.
2. All finite-volume embeddings and reflected masks require the stated period bounds. The long-time circumference limit precedes the physical refinement.
3. The scalar boundary trial uses an exterior color reference and the matrix form of the conditional energy limit; replacing that step by an independence assumption would be invalid.
4. The squared-taper small-window argument does not contradict the linear physical-box criterion or the core criterion, and it does not prove a gapless physical Hamiltonian.
5. The Gaussian first-chaos proof gives no all-sector nonlinear Wilson core estimate.
6. The new threshold 1747/736 is a sufficient-criterion refinement, not a solution of the local lower-bound problem or an optimal-profile theorem.

The most useful next analytical target is a Wilson estimate of the core form (7.1), or a well-defined mixed boundary/interior score coercivity that implies it on the full invariant sector. Such an estimate must control the cross terms in ||Σu_eQ_ef||² after boundary updates are included; separate link variances alone cannot supply it. The boundary examples make this a sharper target than trying to restore a uniform squared-tent pinned gap.

The report and exact receipt package were created only in the assigned scratch review directory. Source snapshots and peer/tracked manuscripts were not altered. Any later publication or independent review must bind the final bytes it actually reads.
