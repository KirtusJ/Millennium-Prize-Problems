# B4 background-gauge note: independent analytical review

Research author: Kirtus Justus. Analytical assistance: ChatGPT, Director B4 delegated audit lane /root/a4_three_dimensional.

## Exact reviewed artifact and disposition

- Path: /workspace/scratch/eb2486a1f4c4/millennium-b4/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/renormalized-paths/background-gauge.md
- Final SHA-256: **c04d21d5e9dbb1e320f96271337b5d68ac45a5c857373753b1d25ca7566932c8**
- Bytes: **9,338**
- Read scope: complete file.
- Review date: 29 November 2026.
- Method: direct derivation and bounded primary-source operator checks. No scientific program, data array, formal build, or public write.

**The specified quadratic ultraviolet calculation passes analytical review.** No mathematical defect was found in the Lorentz block, real-coordinate and ghost multiplicities, relative determinant expansion, Green-kernel remainder, scalar/spin logarithm, or classical normalization. Its limitations concerning gauge, regulator, perturbative order, and physical interpretation are explicit and necessary.

The only editorial clarification identified in the initial version is resolved: after defining the time-dependent v, the final version explicitly says “The diagonalizing unitary is constant in time.” The unitary is constant; v(t) generally is not. The complete initial version was read at SHA-256 4599a8c6bf77e2cd23cb41e054a9124be12efc4a33a05fed862d3e19bf2007d5 (9,315 bytes). Reversing this one exact textual replacement in the final version reproduces that original hash, verifying that the mathematical content is unchanged. The final paragraph containing the replacement was read, and the final hash above was independently recomputed. No unresolved finding remains.

## 1. Background operator conventions

The note uses anti-Hermitian H with charged adjoint eigenvalues ±i. On a charged label σ, the spatial derivative has eigenvalue ie(n₁+σα), with e=2π/L. Thus the diagonal scalar operator is exactly

$$
A_\sigma=-\partial_t^2+e^2|n+\sigma\alpha e_1|^2.
$$

The nonzero background curvature is F₀₁=eα′H. In the convention Δ_{\mu\nu}=−D²δ_{\mu\nu}−2ad(F_{\mu\nu}), its two off-diagonal charged entries are

$$
(\Delta_{01},\Delta_{10})
=(-2i\sigma e\alpha',\,2i\sigma e\alpha').
$$

Hence the note's Lorentz block A I₂+2σeα′σ_y has the correct entries and is Hermitian. Reversing a curvature or charge convention merely exchanges its two eigenvalues. The Pauli matrix has a constant unitary diagonalization, so diagonalizing this particular block introduces no time derivative of the eigenvectors.

These operator inputs were checked against Vassilevich, hep-th/0306138v3, §3.4, especially Eqs. (3.43), (3.46), (3.49), and (3.51). The charged-transversality interpretation was also checked against van Baal–Koller, Annals of Physics 174 (1987), Eq. (2.19). The specialized coefficient is independently recomputed here rather than inferred from a cited beta function.

Sources:
- https://arxiv.org/pdf/hep-th/0306138
- https://www.ilorentz.org/research/vanbaal/DECEASED/HOME/JOUR/APNY174_299.pdf

## 2. Vector, ghost, and reality factors

The real vector Gaussian contributes +½ Tr log Δ₁ to the effective action; the complex adjoint ghost contributes −Tr log Δ₀. The two uncoupled Lorentz components each have operator A. Together their vector weight is +Tr log A, cancelling the ghost's −Tr log A. What remains is

$$
\frac12\operatorname{Tr}\log(A+v)
+\frac12\operatorname{Tr}\log(A-v).
$$

The trace of the complexification of a real operator has the same trace as the real operator. Accordingly the displayed labels n,σ may be summed with the vector factor ½ already present. A conjugate pair is not then assigned another factor ½. At v=0 the remaining expression is Tr log A per displayed charged label. That is precisely two real scalar-copy contributions, each of weight ½.

Neutral adjoint modes have no background α dependence in this channel and create no kinetic logarithm. A finite deletion of spatial hard-mode labels changes finite terms, not the ultraviolet coefficient.

## 3. Relative log determinant and positivity at the expansion point

For a fixed smooth profile, the hard frozen frequency is uniformly positive. Sufficiently small amplitude preserves positivity of A±v. The relative determinant derivatives are trace class on the one-dimensional temporal circle.

At quadratic order in α=a+εu, the two signs cancel all terms odd in v. Comparing against the scalar Tr log A at the same α gives

$$
-\frac{\varepsilon^2}{2}
\operatorname{Tr}\bigl[G(2\sigma e u')G(2\sigma e u')\bigr],
\qquad G=A_0^{-1}.
$$

The α dependence of A first changes this already quadratic v term at cubic order, so replacing its inverse by A₀⁻¹ at this order is justified. The trace formula is valid without assuming that multiplication by u′ commutes with G. Its sign is nonpositive for real u′, because the trace is the square Hilbert–Schmidt norm of G^{1/2}(2σe u′)G^{1/2}.

The expansion is first taken at fixed smooth profile and fixed spatial cutoff. Its coefficient is then studied as the spatial cutoff grows. The note does not require a uniform cubic remainder in that cutoff.

## 4. Green-kernel coefficient and summable error

The periodic scalar Green kernel in the note is correct. Its squared-kernel total mass can be evaluated explicitly:

$$
\int_0^T G_\omega(s)^2\,ds
=
\frac{\coth(\omega T/2)}{4\omega^3}
+
\frac{T\,\operatorname{csch}^2(\omega T/2)}{8\omega^2}.
$$

At fixed T its leading term is 1/(4ω³), with an exponentially small correction. The first circular-distance moment of G² is O(ω⁻⁴). For a fixed periodic C¹ function f,

$$
\left|
\int f(t)G_\omega(t-s)^2[f(s)-f(t)]\,ds\,dt
\right|
\le T\|f\|_\infty\operatorname{Lip}(f)
\int d_{\mathrm{circ}}(s,0)G_\omega(s)^2\,ds.
$$

This proves the stated O_f(ω⁻⁴) remainder. There are O(m²) spatial labels per shell and ω is comparable to m, so the error sums like Σm⁻² and has no logarithmic contribution.

Substitution of f=2σe u′ into the determinant term gives the extra kinetic coefficient −e²/(2ω³) per displayed charged label. The numerical factor is correct.

## 5. Ultraviolet coefficient and derivative-free subtraction

For one displayed charged label the two-real-scalar coefficient is

$$
\frac{e^2p_1^2}{8\omega^5}
=\frac{L}{16\pi}
\frac{(n_1+\sigma a)^2}{|n+\sigma ae_1|^5}.
$$

The spin coefficient is

$$
-\frac{e^2}{2\omega^3}
=-\frac{L}{4\pi}|n+\sigma ae_1|^{-3}.
$$

The angular integrals are respectively 4π/3 and 4π. Summing σ=± therefore gives +L/6 and −2L as the logarithmic coefficients. Their total is −11L/6. Bounded shifts by a and the cubic cutoff affect finite parts only; the relevant first-derivative lattice errors are summable.

This scalar coefficient is the kinetic term after derivative-free pieces are separated. Instantaneous scalar normal ordering subtracts a local function of α without time derivatives, so it cannot alter the coefficient of ∫|α′|². The thermal contribution is ultraviolet summable. The note does not equate the unnormalized physical Gaussian determinant to A4's complete normal-ordered determinant or to its regulator-dependent finite part.

For Hermitian generators with tr(T_aT_b)=δ_ab/2 and S=(2g²)⁻¹∫tr F_{\mu\nu}F_{\mu\nu}, both antisymmetric entries F₀₁,F₁₀ contribute. The background kinetic coefficient is

$$
\frac{L^3e^2}{2g^2}=\frac{2\pi^2L}{g^2},
$$

as stated. The compensating positive +(11L/6)logM contribution corresponds to increment +11/(12π²)logM in g⁻². This normalization is consistent with the independently derived loop coefficient.

## 6. Scope of the result

The result is a background-Feynman-gauge quadratic ultraviolet coefficient about a constant Cartan background, with a continuum spatial cube cutoff and fixed hard exclusions. The proof does not identify a complete finite sine-lattice determinant, its finite part, a gauge-independent off-shell action, or a nonperturbative physical trace.

It demonstrates that the scalar action instability cannot be transferred to Yang–Mills merely by matching two frozen polarizations. It does not establish positivity or existence of the full renormalized gauge theory. The note explicitly retains the outstanding local constraints, interactions, regulator matching, continuum construction, and infinite-volume spectral questions.

This disposition applies only to the exact reviewed bytes above. A later version requires an explicit hash update.
