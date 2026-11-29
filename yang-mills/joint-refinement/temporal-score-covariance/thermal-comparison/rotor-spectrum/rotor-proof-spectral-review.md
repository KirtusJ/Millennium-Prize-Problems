# Exact-version independent challenge of the rotor-gap manuscript

**Reviewer:** Director B4 child /root/rotor_spectrum.
**Date:** 29 November 2026 UTC.
**Review type:** internal analytic challenge, same model family/runtime as the root.
**Execution scope:** prose reads, exact file hashes and hand derivations only. No numerical or scientific program was run.

## Reviewed version

Path:

/workspace/scratch/eb2486a1f4c4/millennium-b4/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/rotor-spectrum/rotor-gap.md

- Size: **19,685 bytes**.
- SHA-256: **5c8d7be23807045587e0fa4a1863186f4cf494c905f9aa4d9b7ce622a5a242e6**.
- Root manuscript title: **A closing gap in the specified compact rotor–Gaussian model**.
- Source pin: G4 PR59 **4d310e9510e69ea1bbb0676902f0d50a93093fd6**.

**Disposition: PASS.** No required mathematical correction was found in this exact version. This is an internal analytical review, not an external certification or formal proof build.

The final theorem concerns the displayed oscillator–rotor comparison model only. It does not establish a physical Wilson-transfer identity or a Yang–Mills mass-gap conclusion.

## 1. Metric and two-dimensional trial space

The exact real-coordinate count is four charged labels per retained momentum: two spatial copies times two charge labels. The reality involution replaces two complex-conjugate labels by two real coordinates; it does not introduce an additional factor of one-half. This gives
$$
 g_N(\alpha)=\frac18\sum_{\rm real\ charged}
       (\partial_\alpha\log\omega)^2
 =\frac{\pi}{2}\log N+O(1)
$$
uniformly in $\alpha\in[0,1/2]$.

The independent full derivation is in gaussian-metric-and-trials.md. It includes the entire centered Brillouin square, not only a low-momentum cone. The possible displacement of an even-$N$ Nyquist representative is covered by uniform sine bounds and changes only bounded errors.

For $\beta=\sqrt{(\pi/2)\log N}/4$, the two compactly supported Gaussians near the critical angles have exact uncut scalar expectation
$$
 \frac\beta2+\frac{\beta^2}{2}(1-e^{-1/\beta})
 =\beta-\frac14+O(\beta^{-1}).
$$
The bounded metric remainder contributes $O(\beta^{-1})$, since it is multiplied by $\cos^2\theta$. The product Gaussian states lie in the common Cartan charge-zero sector. Disjoint supports make both the inner product and the cross form entry zero. Thus the stated upper bound applies to the first two eigenvalues in both spaces, with constant term $-1/(8I)$.

This step does not assume an exact background-exchange symmetry and is only an upper bound until the block estimate is supplied.

## 2. Hermite derivatives and weighted sums

For one instantaneous oscillator basis,
$$
 \partial_\theta |n\rangle
 =\frac r4\left(\sqrt{n(n-1)}\,|n-2\rangle
       -\sqrt{(n+1)(n+2)}\,|n+2\rangle\right),
 \qquad r=\partial_\theta\log\omega.
$$
In particular the derivative of its vacuum is
$-r|2\rangle/(2\sqrt2)$. Differentiating the product vacuum a second time gives exactly the root manuscript's projected formula
$$
 Q\Omega''=-\sum_j\frac{r_j'}{2\sqrt2}|2_j\rangle
  +\sum_j\frac{\sqrt6\,r_j^2}{8}|4_j\rangle
  +\sum_{j<k}\frac{r_jr_k}{4}|2_j2_k\rangle.
$$
The omitted vacuum coefficient is $-\sum_jr_j^2/8$. Omitting it is legitimate only because the coupling is paired with $Q\eta=\eta$; this is explicit in the manuscript.

Squaring the orthogonal amplitudes and dividing by the excitation energies gives the three second-derivative terms
$$
 \frac{(r_j')^2}{16\omega_j},\qquad
 \frac{3r_j^4}{128\omega_j},\qquad
 \frac{r_j^2r_k^2}{32(\omega_j+\omega_k)}.
$$
Each coefficient and denominator was independently checked.

The first logarithmic frequency derivative is $O(m^{-1})$, the second is $O(m^{-2})$, the frequency is at least $2m/L$, and the charged shell count is at most $32m$. Consequently the single-index weighted sums are $O(M^{-1})$. The pair sum reduces to
$$
 \sum_{m,n\ge M}\frac1{mn(m+n)}
 \le2\sum_{m\ge M}\frac1m\sum_{n\ge m}\frac1{n^2}
 =O(M^{-1}).
$$
This estimate is uniform in the upper cutoff. There is no hidden $\log N/M$ factor.

## 3. Form split and the large complementary-sector gap

For $\Psi=\phi\Omega_>+\eta$ with $\eta\perp\Omega_>$ pointwise, the high and low oscillator off-diagonal forms vanish. The rotor cross form is
$$
 2K\operatorname{Re}\int\langle(\phi\Omega_>)',\eta'\rangle
 =-2K\operatorname{Re}\int
       \langle2\phi'\Omega_>'+ \phi Q\Omega_>'',\eta\rangle.
$$
The second derivative of $\phi$ cancels against $\eta\perp\Omega_>$; no control of that derivative is required. The coefficient $2$ in front of $\phi'\Omega_>'$ and the outer coefficient $2K$ are both correct.

Writing $F=2\phi'\Omega_>'+ \phi Q\Omega_>''$, the inequality
$$
 2K|\langle F,\eta\rangle|
 \le\tfrac12\langle\eta,H_>\eta\rangle
       +2K^2\|H_>^{-1/2}F\|^2
$$
has the correct Young constants. The resulting subtraction is
$O(M^{-1})(\|\phi'\|^2+\|\phi\|^2)$. Half of the high oscillator form remains and supplies at least $M/L$ times $\|\eta\|^2$.

Dropping the low oscillator forms is legitimate for this ground lower bound because each has the instantaneous zero ground-energy subtraction and remains nonnegative. It would not be sufficient for a count of all excitations: the low-coordinate Hilbert space is still infinite dimensional. The manuscript does not make that invalid count inference.

The form-domain extension is valid at fixed $N$: the high vacuum projection and its first two $\theta$ derivatives are bounded, smooth finite-rank operators in the high factor. The projection commutes with the low oscillator forms and maps the high factor to a Gaussian. Its finite-$N$ regularity constants need not be uniform because the explicit weighted estimate supplies uniform constants in the final form inequality.

The norm splits exactly, so the full lower bound is the minimum of the scalar block ground energy and $M/L$. Choosing $M=\lceil\log N\rceil$ makes the latter exceed the scalar energy for sufficiently large $N$. The manuscript explicitly makes this comparison.

## 4. Sharp scalar lower estimate

The independent scalar lemma in gaussian-metric-and-trials.md proves
$$
 \inf\operatorname{spec}(-\partial^2+\beta^2\sin^2x)
 =\beta-\frac14+O(\beta^{-1}).
$$
The local identity used in the manuscript,
$$
 W=\beta\sin u-\tfrac12\tan(u/2),\qquad
 W^2-W'=\beta^2\sin^2u-\beta+\tfrac14+
                               \tfrac12\tan^2(u/2),
$$
is exact.

The global lower estimate is justified by a fixed quadratic partition into two Dirichlet-supported well pieces and a barrier piece. Ground energy $O(\beta)$ gives both the IMS error and the local $\tan^2(u/2)$ remainders of size $O(\beta^{-1})$. This avoids an unaccounted Neumann boundary term.

For the root manuscript's convention
$-a\partial^2+b\cos^2\theta$, the rescaled energy is
$$
 \sqrt{ab}-\frac a4+O(a^{3/2}b^{-1/2}).
$$
Substituting $a=K-C/M$ and
$b=K(\lambda_N-C\log M-C)/16$ gives
$$
 B_N-O\left(
       \frac{\log M+1}{\sqrt{\lambda_N}}
       +\frac{\sqrt{\lambda_N}}M+\frac1M\right).
$$
With $M\asymp\log N$, this is the claimed error
$O(\log\log N/\sqrt{\log N})$, which tends to zero.

This is sufficient to match both trial energies to the actual ground energy and establish the first-gap limit in either common-charge sector.

## 5. Equality of ground energies and inverse-purity conclusion

Strict positivity of the scalar heat kernel on connected
$S^1\times\mathbb R^{|J_N|}$, compactness and the finite-cutoff continuous potential imply a simple positive ground vector. Any residual Cartan rotation preserves this vector by positivity and uniqueness. Hence the full and charge-zero ground energies agree exactly.

For either spectrum, the excitation trace satisfies $A(2T)\le A(T)$, since every excitation energy is nonnegative. Consequently
$$
 \Gamma^{\rm c}_N(T)\ge A_N(T)
      \ge1+e^{-T(E_{1,N}^{\rm c}-E_{0,N}^{\rm c})}.
$$
The common charge-zero version is the same. Thus the closing gap proves
$\liminf\Gamma^{\rm c}\ge2$. No monotonicity of inverse purity under a sector projection is needed.

For neutral coordinates, two spatial copies mean two real degrees of freedom per Fourier label in the complete frequency multiset. Thus the limit
$$
 \Gamma_\infty^\nu(T)
 =\prod_{\|n\|_\infty\ge2}
     \coth(\pi T|n|/L)^2
$$
has the correct exponent. The geometric shell bound ensures convergence for every fixed $T>0$.

The four lowest hard axis labels $(\pm2,0),(0,\pm2)$, across two copies, give eight real independent neutral coordinates. Their common finite-cutoff frequency is at most $4\pi/L$, so
$$
 \Gamma_N^\nu(T)\ge\coth(2\pi T/L)^8.
$$
Neutral coordinates factor exactly and the projection acts trivially on them. Therefore
$$
 \liminf_N\Gamma_N(T)
 \ge2\Gamma_\infty^\nu(T)
 \ge2\coth(2\pi T/L)^8>2
$$
is correct for both full and shared-charge-zero original models.

## 6. Nonblocking wording suggestion

The heading “Two neutral trial states” and the later phrase “neutral trial space” refer to common charge zero. Since the manuscript also uses “neutral” for separate spectator oscillators, **“Two charge-zero trial states”** and **“charge-zero trial space”** would be clearer.

This wording suggestion does not affect the mathematics or the PASS disposition of the exact digest above.
