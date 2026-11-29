# Exact-artifact audit of Wilson variance and physical spectral weight

**Research author:** Kirtus Justus, with disclosed ChatGPT / Director B4 assistance.

**Reviewer:** B4 internal child `/root/g4_physical_continuation`, using the same inherited model family. This is an analytical challenge of the completed artifact, not external or formal certification.

**Reviewed source:** `research/b4-after68/wilson-spectral-weight.md`.

**Complete read:** **16,664 bytes**, SHA-256 **`d1a20f45b2e1f794b9b65988d76ccd91e0a242accd2a2a50a1f6b0a83c013301`**.

**Disposition:** all seven sections pass the stated analytical checks. No unresolved mathematical correction was found. The results remain about the specified spatial plaquette sum and coupling-averaged or selected-coupling spectral weight. They do not give the isotropic endpoint estimate or a full vacuum-complement gap.

## Source and dependency scope

I completely read the four electric-cutoff mathematical sources at G4 commit `137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e` listed in the adjacent source audit, including `response-spectrum.md`. That file already derives the exact susceptibility multiplier; the root artifact correctly cites and rederives it without claiming new priority for that identity.

The sharp mean estimate $m_\beta\le C_0V/\beta$ is an external mathematical input to this proof. The companion pressure reviewer confirmed its stated uniform scope: even spatial $N\ge4$, sufficiently large positive coupling, fixed SU(2) action representation, and even temporal circumference tending to infinity first at fixed spatial regulator. No uniform gap assumption enters that mean estimate. I did not duplicate the complete pressure proof. The new variance and spectral arguments below were checked conditional on that explicit input. In fact the variance floor itself only needs $m_\beta/V\to0$ uniformly as $\beta\to\infty$, so the weaker logarithmic mean bound mentioned in the artifact also suffices for that floor.

No scientific program, numerical control, ensemble, formal build or Qwen prompt was run. File hashing is a mechanical identity check, not mathematical proof certification.

## 1. Finite Wilson transfer and spectral domain

The added injectivity argument is sound. The temporal one-link weight is the exponential of a positive multiple of the fundamental character. Its power series has nonnegative character multiplicities, and each irreducible representation occurs in a suitable tensor power of the fundamental. Thus every Fourier convolution eigenvalue is strictly positive. Products preserve strict positivity of the quadratic form. The positive spatial half-weight is bounded and invertible at a fixed finite lattice, and the physical gauge-invariant subspace is preserved. Restricting there therefore gives an injective positive compact transfer.

Injectivity does not assert a uniform lower bound on the transfer spectrum: its positive eigenvalues may accumulate at zero. It does ensure that the logarithmic Hamiltonian is selfadjoint on the full physical spectral space and that the normalized vector's spectral measure has no omitted zero-transfer component. Compactness and simplicity of the top eigenvalue give a positive gap at each individual regulator, sufficient for the differentiations and resolvents. None of this supplies a gap uniform in refinement.

The restriction of probabilistic slab interpretations to integer $t/a$ is correct. The later functional-calculus inequalities are valid at continuous positive times without assuming that fractional transfer powers have a nonnegative kernel.

## 2. Conditional-link covariance floor

For a uniform quaternion on $S^3$, the covariance is $I_4/4$. When the tilt length $r\le4$, the tilted density is bounded below by $e^{-8}$ times Haar. Applying that bound to the variational characterization of variance gives a uniform lower bound for every tested linear functional, including one with nonzero mean under the tilt.

For $r\ge4$, the longitudinal variable $z=1-u_0$ has the stated density proportional to $e^{-rz}\sqrt{z(2-z)}$. Its normalizer is at most a fixed constant times $r^{-3/2}$ by comparison with the gamma integral. On each of the two indicated intervals, rescaling $z=y/r$ bounds the unnormalized mass below by another fixed constant times $r^{-3/2}$. Their probabilities consequently stay bounded below. Their separation is $3/(2r)$ or larger, so the independent-copy variance identity gives the longitudinal lower bound of order $r^{-2}$.

Axial symmetry gives each transverse variance as $\mathbb E(1-u_0^2)/3$. On the first interval, this is bounded below by a constant times $r^{-1}$. Together the two cases prove the uniform matrix inequality (9), with the longitudinal direction supplying the worst scale. The argument does not presume a favourable alignment of the tested staple with the conditional action field.

## 3. Spatial parity selection and the actual variance

The even-$N$ assumption is necessary for the proposed periodic parity selection and is explicitly present. At time zero, an $i,j$ or $i,k$ plaquette has its two parallel $i$ links at opposite transverse parities. A temporal plaquette has only one of them at time zero. Hence no action plaquette contains two selected links. This proves actual conditional independence under the finite periodic Euclidean Wilson measure when all other links are fixed.

Every selected link appears in two target-orientation plaquettes with coupling $s$ and four other plaquettes with coupling $\beta$. Their conditional field therefore has norm at most $2s+4\beta\le8\beta$. The two target plaquettes contribute exactly $2-u_e\cdot w_e$. Their other links are all unselected, so the staples are measurable under the conditioning. Every affected target plaquette has just one selected link; the conditional variance of the full sum is consequently the sum of the corresponding individual conditional variances. The law of total variance gives the asserted unconditional lower bound, with no unjustified independence claim about the unconditioned vacuum.

Translation invariance gives the same target-plaquette mean at both incidences. The inequality

$$
\mathbb E|w_e|^2\ge\bigl(\mathbb E(u_e\cdot w_e)\bigr)^2
$$

is valid by Cauchy–Schwarz for the joint random variables and $|u_e|=1$. It does not require $u_e$ and $w_e$ to be independent or their conditional alignment to have a sign.

### Temporal limit and coupling monotonicity

The coupling varies on the selected orientation at every time slice. Its derivative is therefore the complete periodic covariance sum in (15). Centering by the same finite-period mean and inserting the same real observable at both times gives nonnegative eigenbasis terms because the transfer has nonnegative eigenvalues. This justifies each covariance's nonnegativity; it is not an assertion about covariances of arbitrary different observables.

At fixed spatial regulator and coupling, the bounded first and second moments of the slice sum converge to the vacuum moments as even temporal length tends to infinity. Monotonicity passes to the vacuum pointwise. The finite-period lower variance bound can first be expressed solely in terms of $m_{K,s}$ using (14), so there is no need to exchange a conditional expectation with the zero-temperature limit. The uniform small mean then bounds the squared staple contribution below by one for sufficiently large $\beta$. With $V/4$ selected links, equation (3) follows.

The order of limits is preserved throughout. The proof does not turn the one-slice vacuum law into a nearest-neighbour Gibbs measure or assume independent spatial links there.

## 4. Derivative, normalization and integrated susceptibility

Spatial half-weights give $T_s'=-(ST_s+T_sS)/2$ on the fixed physical Hilbert space. Boundedness of $S$ at fixed volume provides operator-norm analyticity. Choosing the differentiable normalized vacuum with real phase makes its derivative orthogonal to the vacuum.

Differentiating the eigenvector equation gives precisely (17): the vacuum-component term cancels because $\lambda_s'/\lambda_s=-m_s$. The resulting inverse of $I-U_s$ is taken only on the vacuum complement, where it is bounded at this fixed regulator. A second differentiation of the vacuum mean then gives

$$
-m_s'=\langle (S-m_s)\Omega_s,(I+U_s)(I-U_s)^{-1}(S-m_s)\Omega_s\rangle.
$$

The factor of two from the bra and ket cancels the one-half in the eigenvector derivative. The multiplier equals $\coth(aH_s/2)$ and the full two-sided integer-time covariance sum, including the zero-time variance. The denominator $\sigma_s^2$ is therefore the correct normalization.

Using the pointwise variance floor in this identity and integrating over the interval gives (19). The total mean drop is at most the initial mean because $S\ge0$. This proves the claimed $C/\epsilon$ average of the normalized susceptibility. The proof does not assert that its integrand is pointwise bounded by that average.

## 5. Physical spectral bounds and a common selected coupling

For positive energy, $\coth(aE/2)\ge2/(aE)$. The inverse-energy and bounded-energy-mass inequalities follow by spectral integration. The physical-time inequality follows from

$$
e^{-tE}\tanh(aE/2)\le\frac a2Ee^{-tE}\le\frac a{2et}.
$$

The optional exact maximizer also checks: differentiating the logarithm gives $-t+a/\sinh(aE)$, which has exactly one zero at $\sinh(aE)=a/t$. Substitution gives (23), with the stated small-$a/t$ asymptotics. No optimization algorithm is required.

A coupling with susceptibility no larger than its interval average exists. This single selection controls all the spectral tests because the inequalities hold pointwise in energy and for every positive time. Chebyshev's inequality gives (24). Choosing $\epsilon_N\to0$ with $a_N/\epsilon_N\to0$ then makes all fixed bounded-energy weights and fixed positive-time autocorrelations vanish at that selected family. The same choice works simultaneously for every such test; no uncountable choice of separate couplings is needed.

The statement is about cutoff-dependent vectors in differing Hilbert spaces, expressed through their spectral probability measures. It does not claim convergence of those vectors to a continuum state. Relative coupling closeness does not establish equivalence of continuum limits. The qualification about arbitrarily narrow isotropic-endpoint peaks is necessary and correctly retained.

## 6. Every square-integrable source shape

At an integer lag, the ground-state transform gives the stationary vacuum Markov law. The source density's normalization removes its constant component. Its vector norm is exactly $M_s(g)-1$, and the target vector is the actual normalized spatial-sum fluctuation. Selfadjointness and Cauchy–Schwarz yield

$$
|d_s(g;t)|^2\le(M_s(g)-1)\|e^{-tH_s}v_s\|^2
=(M_s(g)-1)\langle v_s,e^{-2tH_s}v_s\rangle.
$$

Thus (26) has the right doubled time and the coefficient $a/(4et)$. The supremum over centered unit source vectors is the semigroup norm of this one target vector. It is not the full transfer norm. The supremum over positive source densities with a fixed second moment may be smaller, so the derived cost is correctly presented as necessary rather than an attained optimum.

A uniform second-moment ceiling can be factored out of the coupling integral, giving (27). At the common selected coupling, rearranging the same inequality gives the required cost growth in (28). The positivity of the density is needed only for reweighting interpretation; the vector estimate itself applies more generally. The earlier Gaussian source-cost result concerns a different channel and is not substituted for Wilson dynamics.

## 7. Conclusion of the review

The variance floor is an actual finite-volume compact Wilson result, uniformly over the specified coupling interval and even spatial lattices. Conditional on the sharp isotropic pressure mean estimate, it yields the stated normalized susceptibility average, selected-coupling ultraviolet spectral escape and all-source second-moment obstruction. The artifact consistently distinguishes these from an isotropic endpoint bound, a gap estimate for all physical states and a nontrivial continuum construction.

No mathematical edits were requested after this exact complete read. This same-model-family review does not promote the result to external or formal certification.
