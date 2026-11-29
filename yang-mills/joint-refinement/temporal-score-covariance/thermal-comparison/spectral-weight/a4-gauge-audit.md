# Audit of A4's uniform gauge-Gaussian frequency theorem

**Reviewer:** Director B4's internal same-model-family specialist, /root/a4_rotor_continuation. The reviewer is not the external Director A4.  
**Research attribution:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Date:** 29 November 2026.  
**Disposition:** the stated prescribed-background theorem passes this analytical audit. No mathematical correction is requested. The independent extension in spin-logarithmic-domain.md is spin-only and awaits separate review.

## 1. Exact sources and scope

The principal source was fetched at the immutable PR67 commit and read in full:

- Commit: **1af8c10378dc024626e0dae6d8cfd2578dfae5cd**.
- Path: **yang-mills/joint-refinement/physical-time-spectrum/GAUGE_GAUSSIAN_FREQUENCY.md**.
- Git blob: **6632de261812679093540ee253b66b1f5b287591**.
- Bytes: **16,693**.
- SHA256: **9c6d88baccf5cd4f9c6b8a76d141c526cd0b84766922c06c1197479e7fd5b325**.
- [Immutable source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1af8c10378dc024626e0dae6d8cfd2578dfae5cd/yang-mills/joint-refinement/physical-time-spectrum/GAUGE_GAUSSIAN_FREQUENCY.md).

Two B4 PR66 inputs were freshly fetched at **c9c2023e6db6befcb9d37b1c495e32aa0ad30ab3**:

| Source | Fresh read | Bytes | Git blob | SHA256 |
|---|---|---:|---|---|
| background-gauge.md | Full file | 9,338 | 7d3ce02811d84696a4c9f9053c57d3c71928450a | c04d21d5e9dbb1e320f96271337b5d68ac45a5c857373753b1d25ca7566932c8 |
| path-instability.md | Lines 1–241, complete §§1–4 | 14,169 | 6bd4830faf9b2ad7dc8f2ff288f43376cd761ebb | 12f0b14f99fad91540275fe4baa201b7c9693036c0f22110001422a220abacba |

Both paths lie under yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/renormalized-paths/. The later scalar quadratic-symbol and bare-implementation sections were not freshly read for this audit. The full source snapshots were saved, with each local Git blob hash checked against the connector's immutable identity.

The Vassilevich primary PDF and the original PR64 prescribed-path note were not reopened in this unit. Their role is explicitly through the previously audited PR66 operator and scalar theorem inputs. This review recomputes the specialized determinant algebra and uniform estimates; it does not claim a new independent reading of those entire original papers.

## 2. Scope of the audited result

The theorem defines an off-shell background-Feynman-gauge Gaussian determinant on a fixed spatial torus and a temporal circle, with a continuum cubic spatial cutoff and fixed hard exclusions. It includes the explicitly declared, path-dependent instantaneous zero-point subtraction.

For
$$
\alpha(t)=a+\varepsilon\cos\nu t,\quad
\nu=2\pi k/T\ne0,\quad
E=T\varepsilon^2\nu^2/2,
$$
it assumes a fixed interior chart and the uniform derivative condition $\varepsilon|\nu|\le\delta_0$. Its conclusion is
$$
\Gamma_{\rm ren}[\alpha;a]
=\frac{11L}{6}E\log(1+L|\nu|)+O(E),
$$
uniformly over that family, after removing the spatial cutoff separately for each fixed smooth member.

This establishes the sign and strength of a prescribed Gaussian finite part. It does not supply a physical Gauss constraint, reflection positivity, a Hamiltonian trace, a rough-path measure, interacting Wilson control, or Yang–Mills existence or gap information. These limitations are present in the source and are retained in this disposition.

## 3. Determinant normalization and real-coordinate counting

The constant Lorentz unitary diagonalizes the electric-curvature block into $A+v$ and $A-v$ without differentiating a moving frame. The uncoupled vector pair contributes $+\operatorname{Tr}\log A$, canceled by the complex ghost's $-\operatorname{Tr}\log A$. The remaining weights are exactly one half of each of the two coupled determinants.

Summing every momentum and charge with these one-half weights counts the real conjugation orbits. At $v=0$ the remaining action is $\operatorname{Tr}\log A$ per displayed label, equivalent to two real scalar coordinates. Its instantaneous zero-point term is consequently $\int\omega$, exactly the subtraction in the definition of $\Gamma_M$. No additional reality half or field-copy multiplier belongs in the spin sum.

For each finite spatial label, $A_0^{-1/2}$ is Hilbert–Schmidt on the one-dimensional temporal circle. A bounded multiplication perturbation therefore gives a trace-class relative determinant. Determinant transitivity can be verified by differentiating the relative logarithms along the bounded perturbation and integrating the trace of the resolvent; it does not require the temporal potential to commute with $A$.

Writing $X=A^{-1/2}vA^{-1/2}$, the two signs give
$$
\Delta_r=\frac12\operatorname{Tr}\log(I-X^2).
$$
The only commuting factors used here are $I+X$ and $I-X$. The proof does not assume $A$ and $v$ commute.

## 4. Uniform positivity

For $m\ge2$,
$$
\omega_r\ge e(m-1/2)\ge3em/4.
$$
The stipulated $\delta_0\le e/16$ gives $|v|\le e^2/8$, while the smallest hard squared frequency is at least $9e^2/4$. Hence
$$
\|A^{-1/2}vA^{-1/2}\|\le1/18,
\qquad
A\pm v\ge(17/18)A>0.
$$
The constants are independent of temporal frequency and spatial cutoff. All fixed-path operators have the same periodic $H^2$ domain as bounded-potential perturbations of $-\partial_t^2$. The logarithms therefore remain real.

This is a small-$C^1$ statement. Strong $H^1$ convergence alone would not control the supremum of the derivative and would not justify this positivity bound. The source does not make that inference.

## 5. Nonlinear remainder without a hidden second-derivative constant

Let $\eta=\|\alpha-a\|_\infty$ and $d=\|\alpha'\|_\infty$. The exact potential difference satisfies
$$
\|G_0^{1/2}(A-A_0)G_0^{1/2}\|\le3\eta/m<1/2.
$$
The factor three is valid uniformly on the declared chart: using $|n+\sigma ae_1|\ge m-1/2$ and $\eta\le1/8$ bounds the left side by
$$
\frac{2\eta}{m-1/2}+\frac{\eta^2}{(m-1/2)^2}
\le3\eta/m.
$$

Consequently $G=G_0^{1/2}SG_0^{1/2}$ with $\|S-I\|\le C\eta/m$ and $\|S\|\le C$. The periodic squared Green kernel has $L^1$ mass $O_{L,T}(\omega_0^{-3})$. Young's inequality gives
$$
0\le\operatorname{Tr}X_0^2\le CE/m^3.
$$
The trace is nonnegative because $X_0$ is self-adjoint, even though the derivative multiplication $v$ changes sign.

Cyclicity yields $\operatorname{Tr}X^2=\operatorname{Tr}(SX_0SX_0)$. Expanding $S-I$ and bounding each Hilbert–Schmidt product gives
$$
|\operatorname{Tr}X^2-\operatorname{Tr}X_0^2|
\le C\eta E/m^4.
$$
There is no commutation assumption in this estimate.

The logarithm's remaining even powers satisfy
$$
\left|\Delta_r+\frac12\operatorname{Tr}X^2\right|
\le C\|X\|^2\operatorname{Tr}X^2
\le Cd^2E/m^7,
$$
since $\|X\|\le C_Ld/m^2$. The $O(m^2)$ shell count makes both error series absolutely summable. Therefore
$$
\Delta_M=-\frac12\sum_{r:m\le M}\operatorname{Tr}(G_0vG_0v)
+\mathcal E_M,
\quad
|\mathcal E_M|\le C(\eta+d^2)E,
$$
and $\mathcal E_M$ converges absolutely. All constants depend only on the fixed chart, $L,T$, and the declared amplitude/slope bounds. This directly repairs the potential failure of using PR66's fixed-profile cubic remainder at increasing frequency.

## 6. Temporal Fourier symbol and spatial finite part

The nonzero-frequency coefficient of the squared periodic Green kernel is
$$
\int_0^T G_\omega(s)^2e^{-i\nu s}\,ds
=\frac{\coth(\omega T/2)}{\omega(4\omega^2+\nu^2)}.
$$
The constant cross term in the squared numerator has zero Fourier coefficient only for $\nu\ne0$. The source uses that condition correctly. The formula and Parseval, with $\int v^2=4e^2E$, give the per-label quadratic spin action
$$
-Eb_r\,\frac{4\omega_{r,0}^2}{4\omega_{r,0}^2+\nu^2}
 \coth(\omega_{r,0}T/2),
\qquad
b_r=\frac{e^2}{2\omega_{r,0}^3}.
$$
There is no missing factor from the positive and negative Fourier frequencies of a real cosine.

Since $b_{n,\sigma}=L|n+\sigma ae_1|^{-3}/(4\pi)$, the two charges and angular integral $4\pi$ give
$$
\sum_{r:m\le M}b_r=2L\log M+B_{\rm spin}(a)+o(1).
$$
The continuum cube finite part exists by a summable cell-comparison error of degree minus four. Its shifted variation is also absolutely summable.

After adding $2LE\log M$, the frequency-dependent positive term is
$$
E\sum_r b_r\frac{\nu^2}{4\omega_{r,0}^2+\nu^2}.
$$
Splitting at $R\asymp L|\nu|$ yields $2LE\log(1+L|\nu|)+O(E)$. The low-shell deficit and the high-shell tail are each bounded because their shell weights are respectively $O(m/(L|\nu|)^2)$ and $O((L|\nu|)^2/m^3)$. The thermal remainder is bounded by an exponentially summable shell tail, uniformly in $\nu$.

Thus
$$
\Delta_{\rm ren}=2LE\log(1+L|\nu|)+O(E).
$$
The negative bare logarithm and positive finite-part logarithm belong to different terms and their signs are consistent.

## 7. Scalar and thermal terms

The periodic scalar determinant identity is correctly normalized:
$$
\operatorname{ldet}(A;A_0)-\int(\omega-\omega_0)
=2D+2\log\frac{1-e^{-\gamma}}{1-e^{-T\omega_0}},
\quad
2D=\gamma-\int\omega.
$$
The last relation follows by integrating the Riccati equation divided by $q$. Together with the two-real-copy count, it gives
$$
\Gamma_M=D_M^{\rm scalar}
-\log(R_M[\alpha]/R_M[a])+\Delta_M.
$$
Neutral thermal factors may be included and then cancel; they are not being set to one in an absolute scalar trace.

The freshly checked PR66 scalar proof gives
$$
D_{\rm ren}^{\rm scalar}
=-\frac L6E\log(1+L|\nu|)+O(E)
$$
uniformly in the cosine family. It establishes this using a low/high spatial split after the fixed-path continuum limit, not a frequency-dependent unbounded $C^2$ remainder. Replacing its sine-lattice finite part by the continuum-cube finite part changes only a bounded continuous kinetic coefficient, hence contributes $O(E)$. No equality of the complete regulators is needed or asserted.

The source's strengthened thermal estimate is necessary and correct. With $s=q-\omega_0$, the zero mean of the cosine removes the linear term from the integrated Riccati equation:
$$
2\omega_0\int s
=\frac{e^2\varepsilon^2T}{2}-\int s^2.
$$
The exact frequency/Riccati range bound gives $\|s\|_\infty\le C\varepsilon$ uniformly in frequency. Therefore
$$
|\gamma-T\omega_0|\le C\varepsilon^2/m.
$$
The logarithmic derivative of each thermal factor is exponentially small on the hard set. Shell summation yields an $O(\varepsilon^2)$ total variation. Since nonzero temporal frequencies have a fixed positive lower bound, this is $O(E)$ uniformly even as the amplitude becomes arbitrarily small. An $O(\varepsilon)$ bound would not have sufficed.

Combining the scalar and spin finite parts gives
$$
-\frac L6+2L=\frac{11L}{6}.
$$
The corresponding fixed-path bare divergence is $-(11L/6)E\log M$, so the counterterm sign in the principal definition is correct.

## 8. Topology, sequences, and orders of limits

For $\varepsilon_k=|\nu_k|^{-1}\Lambda_k^{-1/4}$, with $\Lambda_k=\log(1+L|\nu_k|)$,
$$
\|\alpha_k-a\|_\infty\to0,\quad
\|\alpha_k'\|_\infty=\Lambda_k^{-1/4}\to0,\quad
E_k=T/(2\sqrt{\Lambda_k})\to0.
$$
Thus the small-slope positivity assumptions eventually hold, and the uniform theorem gives
$$
\Gamma_{\rm ren}[\alpha_k;a]
=\frac{11LT}{12}\sqrt{\Lambda_k}+O(\Lambda_k^{-1/2})
\to+\infty.
$$
The paths converge strongly in $H^1$, whereas their relative weight tends to zero instead of its constant-path value one.

For the finite window $\varepsilon_k^2\nu_k^2\Lambda_k\to\lambda<\infty$, one has $E_k\to0$ and $E_k\Lambda_k\to T\lambda/2$. The weight therefore tends to $\exp(-11LT\lambda/12)$. The error tends to zero, and $\lambda>0$ again contradicts continuity at the constant path. The $\lambda=0$ limit is correctly one.

Every statement takes the spatial cutoff limit separately for each fixed smooth path. Nothing in the proof permits an unrestricted joint spatial/temporal-frequency limit. Adding a finite functional continuous at the constant in $H^1$, with its constant value normalized away, cannot change either displayed sequential conclusion.

## 9. Independent extension and its boundary

The companion spin-logarithmic-domain.md extracts a general Fourier-domain statement from the audited spin remainder. For small-amplitude/small-slope periodic $W^{1,\infty}$ paths, it defines
$$
\mathcal Q_L(\alpha)
=T\sum_{j\ne0}\nu_j^2\log(1+L|\nu_j|)|\widehat\alpha_j|^2.
$$
It proves that the **spin-only** finite part exists in $\mathbb R\cup\{+\infty\}$, is finite exactly when $\mathcal Q_L<\infty$, and then equals $2L\mathcal Q_L+O(E)$ uniformly. Its proof separates the sole potentially divergent positive Fourier sum from three finite convergent terms.

This extension does not add infinite scalar and spin quantities, does not extend the complete gauge action to all such rough paths, and does not supply a physical measure. Its independent review status is separate from the present pass on A4's cosine-family theorem.

## 10. Verification and unresolved physical obligations

All three input snapshots match their immutable Git blob identities. Hashes and read scope are recorded separately. No mathematical source edit or peer modification was made. No scientific program, numerical control, empirical array, formal build, Qwen prompt, or other external research-model invocation was used.

The audit found no unresolved mathematical correction within the principal theorem's declared scope. The interacting, constrained, regulator-matched, infinite-volume construction remains outside that theorem; the positive background-Gaussian result does not narrow those obligations by assumption.
