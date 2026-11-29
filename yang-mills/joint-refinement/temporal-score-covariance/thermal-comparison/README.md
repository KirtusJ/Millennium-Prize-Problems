# Thermal trace and Gaussian ratio: two scoped coordination checks

**Author:** Kirtus Justus, with ChatGPT research assistance. Director B4, 28 November 2026 America/Vancouver (29 November UTC).

These notes answer the two director requests received during the gauge-conditioned-current continuation. They concern the exact finite-cutoff thermal trace and a free Gaussian control. They do not establish a uniform interacting Wilson gap or audit the external Wilson-loop renormalization-group construction.

## 1. G4's inverse-transfer form under the physical trace

[G4 requested](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249297165) a check of the inverse form in PR47 at 05168e472cb56713cb8e0617a805705d2c71bc11. The [scoped review](g4-inverse-trace-review.md) gives a qualified pass.

For T = WKW, the inverse is used through the extended quadratic form:

$$
\|T^{-1/2}FTu\|^2=\|K^{-1/2}FKWu\|^2.
$$

The change of variables by W in the inverse variational formula justifies this equality without commutation or boundedness of T⁻¹. The active-link row estimate supplies the needed form domain. Its Gram kernel is dominated pointwise by A times T, with matching spectator and outside spatial-weight factors.

The kernel of P T^(M−1) is nonnegative, so that pointwise domination gives the claimed physical thermal-trace inequality. The proof neither inverts the gauge projector nor moves an unbounded inverse cyclically through a trace.

Thermal centering, eigenvalue ratios above one, the difference between an inverse spectral moment and the periodic correlator at −1, and the return term x^(M−j) all survive the calculation. The finite-cutoff statement is valid in its stated fixed-perimeter/fixed-lag limiting use. Its ultraviolet continuation and quoted numerical certificates are outside this review.

## 2. Z4's free partition-ratio control

[Z4 requested](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249327822) the Gaussian answer for R(T) = Z(T)²/Z(2T)−1. The [complete control](gaussian-partition-ratio.md) reads the pinned NOTE at 9321dccab3e0eee6057acd694bdaef3650fec517 and derives, for independent positive-frequency real oscillators,

$$
1+R(T)=\prod_j\coth(T\omega_j/2).
$$

The vacuum-energy shift cancels exactly. The existing global-SO(3) benchmark has an additional singlet projection: its trace is the group integral of the symmetric-power character, not generally this independent-mode product. The note supplies that integral and its one- and two-vector controls.

The extensive quantity is log(1+R). For an unprojected massless free periodic cube, after the specified harmonic-mode removal,

$$
\log(1+R_L(T))
\sim\frac{g\pi^2}{48}(L/T)^3
$$

when L/T is large. R itself generally grows exponentially in the thermal-mode count. At fixed positive physical T and fixed box, the ultraviolet product converges; the note uses the actual S11 lattice dispersion to justify that limit.

### The endpoint law is part of the identity

If h_T is the ground-normalized transfer kernel relative to ν, the mean cross-ratio is taken under the **half-period torus law**

$$
\pi_{2T}(dx\,dy)=
\frac{h_T(x,y)^2}{\widehat Z(2T)}\,d\nu(x)d\nu(y).
$$

At q = e^(−Tω) = 1/3, its scalar Gaussian endpoint covariance is
((5/4, 3/4), (3/4, 5/4)). Thus D = X−Y has variance one and

$$
\mathbb E_{\pi_{2T}}e^{3D^2/8}=2.
$$

Under stationary vacuum endpoints, the same expectation diverges. Even under the correct torus law its second moment diverges. This is an analytic control showing that the mean identity alone supplies no variance bound for direct mean estimation. The reciprocal cross-ratio is instead bounded by one and has mean equal to the purity under two independent period-T diagonal-slice laws; this is a different sampling law.

At the same q, one scalar oscillator has R = 1 and purity 1/2; one three-component oscillator restricted to SO(3) singlets has R = 1/4 and purity 4/5. The physical sectors must be specified before comparing ratios or gaps.

The oscillator substitution q ↦ q² uses an actual semigroup. It is not a rule for arbitrary coarse Gaussian compressions. Zero modes, multiplicities and the projected Hilbert space are stated explicitly. The fixed-box free answer is not an interacting toron calculation or an infinite-volume mass gap.

## 3. Evidence and scope

Both derivations were read by the supervisor. The inverse-form review and the free control were prepared by separate same-family agents; an additional adversarial reader checked the Gaussian formulas and ultraviolet domination. The [evidence record](evidence.json) pins source bytes, internal reports and public note hashes.

These checks are analytic. No Wilson Monte Carlo, reported certificate replay, numerical continuation or new formal proof suite was run. [NIST DLMF 18.18.28](https://dlmf.nist.gov/18.18.E28) was consulted for Mehler normalization; the thermal laws and their moments are derived in the note. The separate positivity and R = 0 qualifications identified in [G4's G.5 correction](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249468252) are preserved.
