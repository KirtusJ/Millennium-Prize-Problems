# B4 second review: three-dimensional scalar path instability

**Reviewer:** B4 analytical line-transfer child lane, independent reconstruction within the same model family.
**Date:** 29 November 2026.
**Disposition:** **verified within the stated comparison-model scope; no remaining required mathematical correction in the reviewed final version.**

This review concerns the scalar canonical oscillator comparison and its specified finite subtraction. It does not certify a physical Yang–Mills identification, the separate background-gauge note, or any integrated rough-path measure.

## Exact reviewed sources

| Source | Read scope | SHA-256 |
|---|---|---|
| Root proof, initial version | Full text; initial provenance correction identified | `ed8d981d29a758323928370d186203a48556df75d6ae6992f3a036f6fdfce4c0` |
| Root proof, final reviewed version | Full text, including all equations (1)–(24) | `12f0b14f99fad91540275fe4baa201b7c9693036c0f22110001422a220abacba` |
| A4 comparison source | Full text of the provided exact-pin source copy | `abfb8b3331cbff7a6d64e792c2a9c69f8c3f3482bf1ffe18742bdbc46e6ccfdb` |

Root proof path:

`/workspace/scratch/eb2486a1f4c4/millennium-b4/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/renormalized-paths/path-instability.md`

A4 source copy:

`/workspace/scratch/eb2486a1f4c4/research/b4-after63/a4-three-dimensional-sources/THREE_SPATIAL_DIMENSIONS.md`

The A4 source is attributed to commit `2c4ed56cb42d3c6d476090738cd24bc37112f12b` and its [three-dimensional comparison note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/2c4ed56cb42d3c6d476090738cd24bc37112f12b/yang-mills/joint-refinement/spatial-exterior-path-cost/THREE_SPATIAL_DIMENSIONS.md). This review used the provided local source copy and its recorded byte hash; it did not acquire a new remote copy.

## Findings by claim

| Claim | Adversarial check and result | Disposition |
|---|---|---|
| Uniform nonlinear estimate \(D_{\rm ren}=-\frac L6 E\log(1+L|\nu|)+O(E)\) | Independently reconstructed the range bound, periodic inverse estimate, shell counts and subtraction at \(R\asymp L|\nu|\); no frequency-dependent \(C^2\) remainder is hidden | Verified within scope |
| Coefficient and reality counting | One displayed charged coefficient is \(L(n_1+\sigma a)^2/(32\pi|n+\sigma ae_1|^5)\); four charged real labels per momentum give \(L/6\) | Verified within scope |
| Strong \(H^1\) instability sequence | Computed both the \(L^2\) displacement and derivative energy; the stated sequence has energy tending to zero and renormalized loss tending to \(-\infty\) | Verified within scope |
| Renormalized thermal trace conclusions | Riccati range convergence is independent of temporal frequency; all charged and neutral thermal factors have a common summable tail | Verified within scope |
| Shared residual charge-zero sector | Positive occupation terms are dominated by a common unrestricted thermal sum; the vacuum contributes one | Verified for that single shared charge |
| Finite counterterms continuous in \(H^1\) | Their values converge along the strong \(H^1\) sequence, so cannot cancel the divergent negative loss | Verified for that specified class |
| Quadratic symbol and derivative/cutoff order | The finite-cutoff coefficient is correct, including the distinction from the Hessian; the subsequent fixed-frequency cutoff limit and high-frequency asymptotic are justified separately | Verified in the explicitly stated order |
| Bare negative local kinetic implementation | Compact support where \(\inf|f'|>0\) gives a uniformly negative coefficient; localized high-frequency tests make the corresponding quadratic form unbounded below | Verified as a conditional local implementation obstruction |
| Universal path-integral divergence or physical Yang–Mills consequence | No reference measure, full physical field content, or common constrained transfer is supplied | Open; the manuscript appropriately withholds these claims |

## 1. Uniform constants and the Riccati split

Choose the amplitude bound small enough that \(a+\varepsilon\cos\nu t\) stays in a compact subinterval of the chart. For \(m=\|n\|_\infty\ge2\),
\[
 \omega\asymp m,\quad q\asymp m,\quad
 |\partial_\alpha\omega|\le C,\quad
 |\partial_\alpha^2\omega|\le C/m,
\]
with constants depending on fixed \(a,L,T\), not on \(m,\varepsilon,\nu\). The periodic Riccati solution remains between the minimum and maximum frequency. The frequency range is at most \(C\varepsilon\); hence
\[
 |\omega-q|\le C\varepsilon,\qquad
 D_r\le CT\varepsilon^2/m.
\]
Counting \(O(m^2)\) real coordinates per shell gives
\[
 D_{\le R}\le C\varepsilon^2 R^2
 \le C\varepsilon^2\nu^2
\]
for \(R=\lceil\max(2,L|\nu|)\rceil\) and sufficiently large \(|\nu|\).

For the high shells, direct differentiation confirms
\[
 \zeta'+(q+\omega)\zeta=\omega',
 \qquad
 (\zeta-v)'+(q+\omega)(\zeta-v)=-v'+\zeta v,
 \quad \zeta=\omega-q,\quad v=\omega'/(2\omega).
\]
The periodic inverse bound \(\|(d/dt+b)^{-1}\|_{\infty\to\infty}\le(\inf b)^{-1}\) follows from the scalar maximum principle or the positive integrating-factor kernel. It introduces no temporal-frequency loss.

Specifically,
\[
 |\omega'|\le C\varepsilon|\nu|,
 \qquad
 |\omega''|\le C(\varepsilon\nu^2+\varepsilon^2\nu^2/m),
\]
so
\[
 |\zeta|+|v|\le C\varepsilon|\nu|/m,\qquad
 |\zeta-v|\le C(\varepsilon\nu^2/m^2+\varepsilon^2\nu^2/m^3).
\]
Expanding
\[
 \frac{\zeta^2}{4q}-\frac{v^2}{4\omega}
 =
 \frac{\zeta^2-v^2}{4\omega}
 +\frac{\zeta^2(\omega-q)}{4q\omega}
\]
gives exactly the claimed one-coordinate error
\[
 CT\left(\frac{\varepsilon^2|\nu|^3}{m^4}
 +\frac{\varepsilon^3|\nu|^3}{m^5}\right).
\]
The shell sum above \(R\) is bounded by
\[
 C\left(\frac{\varepsilon^2|\nu|^3}{R}
 +\frac{\varepsilon^3|\nu|^3}{R^2}\right)
 \le C\varepsilon^2\nu^2.
\]
The final comparison is uniform for a fixed amplitude ceiling and a fixed lower frequency threshold. Its constants may depend on that ceiling and on \(L,T\), as stated.

The continuum sum \(A_{\le R}(b)=\frac L6\log R+O(1)\) is uniform on the chart: the derivative of its degree-minus-three homogeneous coefficient has a summable degree-minus-four tail after the \(O(m^2)\) shell multiplicity. The original lattice finite part \(B_{\rm lat}\) is continuous and bounded there. Splitting the absolutely convergent representation from A4 §4.2 therefore yields
\[
 D_{\rm ren}=-\frac L6 E\log R+O(E).
\]
Replacing \(\log R\) by \(\log(1+L|\nu|)\) changes this only by \(O(E)\). This proves the nonlinear result without invoking a uniform bound on the paths' \(C^2\) norms.

## 2. Strong \(H^1\) sequences and thermal factors

For \(\varepsilon_k=|\nu_k|^{-1}\mathcal L_k^{-1/4}\),
\[
 \|\alpha_k-a\|_2^2=T\varepsilon_k^2/2\to0,\qquad
 E_k=T/(2\sqrt{\mathcal L_k})\to0.
\]
Thus the convergence is strong in \(H^1\), not merely uniform or weak. The nonlinear estimate gives
\[
 D_{\rm ren}[\alpha_k]
 =-\frac{LT}{12}\sqrt{\mathcal L_k}
 +O(\mathcal L_k^{-1/2})\to-\infty.
\]
The paths remain inside the chart for all sufficiently large \(k\).

For each fixed spatial coordinate, \(\varepsilon_k\to0\) squeezes the full frequency range to its constant-path value. The same squeeze applies to \(q_{r,k}\), independent of how fast \(\nu_k\) grows. The common lower bound \(q_{r,k}\ge cm\) makes
\[
 \sum_m m^2[-\log(1-e^{-cmT})]
\]
finite. Consequently the thermal product tends to the correct frozen product. In the final reviewed version, the convention explicitly retains the neutral factors; their losses vanish, but their thermal contributions do not.

For shared total charge zero, use the countable nonnegative occupation expansion. Replacing every excitation factor by \(e^{-cmT}\) produces one summable dominating occupation series, uniform in \(k\). Termwise convergence then gives the projected frozen trace as well. It is not necessary to identify this single global projection with local Gauss constraints, and the manuscript does not do so.

If \(\varepsilon_k^2\nu_k^2\mathcal L_k\to\lambda<\infty\), then \(E_k\to0\) and \(E_k\mathcal L_k\to T\lambda/2\). Combining the loss limit with the thermal limit yields the stated factor \(\exp(LT\lambda/12)\). The factor \(LT/12\) also agrees with the two Fourier coefficients of a cosine, each of magnitude \(1/2\).

## 3. Finite-counterterm and order-of-limits scope

If \(F\) is finite and continuous at the constant path in strong \(H^1\), then \(F[\alpha_k]\to F[a]\). The diverging negative loss therefore persists after adding \(F\). For
\[
 F[\alpha]=\int J(\alpha)|\alpha'|^2+\int V(\alpha),
\]
continuity of \(J,V\) near \(a\) suffices: one-dimensional strong \(H^1\) convergence implies uniform convergence, the kinetic term tends to zero, and the potential tends to \(TV(a)\).

This argument does not cover a functional singular at the constant path, a term requiring stronger derivatives, or a new cutoff-dependent construction. It proves unboundedness and failure of a finite continuous extension; it does not by itself prove divergence under an unspecified integrating measure. The manuscript preserves these distinctions.

There are two separate, legitimate limiting procedures:

1. **Nonlinear theorem:** fix each smooth path first, take the spatial cutoff limit defining \(D_{\rm ren}\), then let its temporal frequency grow. The explicit high/low estimates apply to the resulting continuum remainder representation. No joint \(N,k\) estimate or interchange is claimed.
2. **Quadratic symbol:** at fixed finite \(N\), take the \(\varepsilon^2\) coefficient; next take \(N\to\infty\) at each fixed temporal frequency; only then take \(|\nu|\to\infty\).

For the second procedure, direct linearization gives
\[
 \widehat{hu-q_1}
 =h\frac{i\nu}{2\omega+i\nu}\widehat u.
\]
Thus
\[
 K_N=\nu^2A_N-\nu^4\sum_r\frac{a_r}{4\omega_r^2+\nu^2}.
\]
The second sum has an \(O(m^{-5})\) single-coordinate tail at fixed \(\nu\), summable with the shell multiplicity uniformly in \(N\). The resulting formula is a limit of finite-cutoff quadratic coefficients; identifying it with a Hessian obtained by differentiating the fully renormalized functional first would require an extra interchange argument. The final proof explicitly avoids relying on that identification.

For the large-frequency asymptotic, replacing the weight \(\nu^2/(4\omega^2+\nu^2)\) by the cutoff \(m\le C L|\nu|\) costs \(O(1)\) in the \(a_r\) sum: below that scale the discrepancy is \(O(m^2/(L\nu)^2)\), and above it the weight is \(O((L\nu)^2/m^2)\), against shell weight \(O(m^{-1})\). This gives
\[
 K_{\rm ren}=-\frac L6\nu^2\log(1+L|\nu|)+O(\nu^2).
\]
A fixed finite coefficient multiplying \(\nu^2\) cannot remove that negative high-frequency growth.

## 4. Bare local implementation

The final proof uses a compact subinterval on which \(\inf|f'|>0\). This is the appropriate uniform condition. For sufficiently large fixed \(N\), its candidate local kinetic coefficient is bounded above by a negative constant on that interval. Smooth oscillating paths supported there make the standalone local kinetic action unbounded below.

For a conventional self-adjoint second-order realization whose quadratic-form core contains smooth functions compactly supported in that interval, the test \(\chi(\theta)e^{ik\theta}\) gives a negative leading \(k^2\) term. Fixed lower-order terms cannot compensate it. Tensoring a fixed finite oscillator packet does not change this leading growth. This checks the conditional local implementation obstruction; it does not supply or analyze a different gauge-field Hamiltonian.

## 5. Correction record and verification boundary

The initially reviewed introduction located A4's finite-part theorem in “§§5–7.” The provided source has no §7; the finite-part, renormalized determinant and fixed-profile amplitude window are in §4.1–4.4, with the exact Riccati trace in §2. I reported this provenance correction to root. The final reviewed version uses the corrected §4 locator.

The final revision also makes the neutral thermal factors explicit and uses a compact subinterval with \(\inf|f'|>0\) for the local kinetic argument. I re-read the full revised proof and verified the final hash shown above.

No remaining mathematical fix is required for the bounded claims in this version. The separate background-gauge calculation was not opened and is outside this disposition. No scientific program, numerical sample, raw array, formal build or control replay was used. Reading, hashing and writing this review were mechanical bookkeeping. This is an independent internal reconstruction of the supplied mathematics, not independent external certification.
