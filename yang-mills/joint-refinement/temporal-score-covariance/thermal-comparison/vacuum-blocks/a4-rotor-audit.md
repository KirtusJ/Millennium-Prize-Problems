# A4 three-dimensional quantized rotor: source-first review

**Reviewer:** internal child of Director B4, same inherited model family.  
**Research attribution:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Review date:** 29 November 2026.  
**Disposition:** the stated leading energy/trace limits and the one-sided logarithmic dressing bound pass this analytical review. No correction to the mathematical statement is requested. This is not external, formal, numerical, native PCP-kernel, or Qwen certification.

## 1. Exact source and read scope

The main source was read in full:

- Repository: KirtusJ/Millennium-Prize-Problems.
- PR65 commit: a6c773e6337dc21b68944a263c4c21456876e125.
- Path: yang-mills/joint-refinement/transverse-response/QUANTIZED_THREE_SPATIAL_DIMENSIONS.md.
- Git blob: a6294c2d80042505b5b201027548238f4f80366b.
- Bytes: 22,420.
- SHA256: 21ffe33e4a63e9bae24b8464e40a89254c163cb0419f674f8ee4c874b130854c.

Fresh supporting reads were deliberately bounded:

1. PR64's THREE_SPATIAL_DIMENSIONS.md, at 2c4ed56cb42d3c6d476090738cd24bc37112f12b: lines 19–55 (model/reality counting) and 182–305 (§§4.1–4.2, weighted coefficient and finite part). The full fetched snapshot was retained and hashed, but no new full-paper review is claimed.
2. G4's exterior/line-transfer/rotor.md, at 1facc627311d20fe516a64dafd2b7a2eb52f1d9f: lines 1–70 (statement, moving-vacuum form comparison, trace upper-bound hypotheses). The subsequent matching-lower-bound and excitation sections were not freshly read for this task.

The Arai primary PDF was not reopened by this child. Its cited form-sum inequality and prior parent review are inherited context; the applicability conditions stated in the two freshly read mathematical sources were checked here. No scientific script, array, measurement, formal source/build, numerical control, or Qwen research prompt was read or run. Local execution was limited to file/provenance processing.

## 2. What is actually proved

For the specified hard scalar oscillators, curved rotor chart $f(\theta)=(1+\sin\theta)/4$, fixed $a=(2I)^{-1}$, fixed $L$, and unchanged instantaneous zero-point subtraction, the note establishes
$$
E_{0,N}/\sqrt N,\quad E_{1,N}/\sqrt N
\longrightarrow a\sqrt{b/128},
\qquad
\log Z_N(t)/\sqrt N
\longrightarrow -t a\sqrt{b/128}.
$$
It also gives, in the full Hilbert space and the single shared residual Cartan charge-zero sector,
$$
E_{1,N}\le e_N-\frac{a^2L}{96}\log N+O(1),
\qquad
e^{t e_N}Z_N(t)\to+\infty.
$$
These conclusions retain the exact declared regulator and model. They do not assert an exact logarithmic energy coefficient, an additive trace limit, a closing first gap, equal well weights, a physical local Gauss projection, or an identification with Yang–Mills theory.

## 3. Frequency counting and the leading metric

The four charged real labels per spatial momentum are correct. A nontrivial reality orbit has two real coordinates and two displayed complex labels; the two field copies then give the indicated factor. Self-conjugate neutral labels do not contribute to the logarithmic derivative.

The shell derivative estimates
$$
|\partial_\alpha^j\log\omega_r|\lesssim m^{-j},
\quad j=1,2,3,
$$
give
$$
|B_N''(\alpha)|\lesssim\sum_{m\ge2}m^2m^{-4}<\infty.
$$
The charged branch sum makes $B_N$ even in $\alpha$, including the fixed centered lattice representatives, so $B_N'(0)=0$. Consequently $B_N(\alpha)-B_N(0)=O(1)$ uniformly on the fixed chart. Taking absolute values before this branch cancellation would lose the claimed bounded variation.

At zero holonomy the exact factor in the Riemann sum is $4\pi^2/N^2$. After division by $N$, the small cube of radius $\rho N$ contributes $O(\rho)$, because each shell contributes $O(1/N)$. Away from the integrable $|x|^{-2}$ singularity, ordinary Riemann convergence proves $B_N(0)/N\to b>0$. No rate of that Riemann convergence is used later.

For
$$
C_{N,M}=\sum_{m_r\ge M}\frac{\ell_r^2}{\omega_r},
\qquad M=\lceil N^p\rceil,
$$
the continuum summand is $L n_1^2/(2\pi |n|^5)$ per real charged label at zero holonomy. Four labels and the angular integral $4\pi/3$ give $8L/3$. The sine-dispersion error per low summand is $O((mN^2)^{-1})$, giving a total $O(M^2/N^2)=o(1)$. Thus
$$
C_{N,M}(\alpha)=\frac{8L}{3}(1-p)\log N+O_p(1)
$$
uniformly in the chart. Its $\alpha$-derivative is $O(M^{-1})$. These estimates have the stated endpoint $p=1/2$.

## 4. The leading energy proof pays the off-diagonal cost

The exact cross term in the pointwise high-vacuum decomposition is
$$
-2a\,\Re\int\langle2\Omega'\psi'+\Omega''\psi,\eta\rangle\,d\theta.
$$
The full derivative norm of $\eta$ is retained. Projection onto the vacuum alone would only give an upper bound.

The sparse macroscopic band has $O(\varepsilon N^3)$ coordinates, a complementary oscillator gap of order $N$, a metric sum of order $\varepsilon N$, and a second vacuum derivative bounded by $C[\varepsilon N+\varepsilon^2N^2f'^4]$. Young's inequality therefore costs $C\varepsilon f'^2|\psi'|^2$ and $C[\varepsilon+\varepsilon^2Nf'^4]|\psi|^2$. Choosing a small fixed $\varepsilon$ absorbs the nonconstant losses into a fraction of the diagonal kinetic energy and metric potential. This yields the uniform global barrier, concentration on the union of the two wells, and an order-$N$ lower bound outside fixed well neighborhoods.

For the sharp leading coefficient, the all-mode band $m\ge\rho N$ is used only inside a fixed radius-$2\delta$ well neighborhood. There $f'^2=O(\delta^2)$, so its kinetic and quartic-potential losses can be made small after fixing $\rho$. The exterior bound comes from the preceding sparse band. IMS adds only $O(\delta^{-2})$, fixed before $N\to\infty$. The sequential limits $N\to\infty$, then $\delta\to0$, then $\rho\to0$ justify the coefficient without assuming uniformity in a shrinking support.

The two disjoint full-vacuum Gaussian trials are neutral, have zero form cross term, and have energies
$$
a\kappa_N-\frac a4+o(1).
$$
The bounded variation of $B_N$ contributes $O(\kappa_N^{-1})$. This proves the second min–max upper bound in either sector.

The positive scalar comparison function $\cosh((\kappa-1)\sin\theta)$ gives a lower bound $\kappa-2$ by an exact ground-state transform. Together with the Gaussian upper bound it proves $e_N=a\kappa_N+O(1)$, strong enough for the later additive comparison.

## 5. Independent check of the logarithmic dressing

The Hermite dilation generator gives
$$
\partial_\alpha\Omega=-\frac1{2\sqrt2}\sum_r\ell_r|2_r\rangle.
$$
Its square has vacuum, four-quanta, and two-coordinate pair components, but no single-coordinate two-quanta component. Differentiating the coefficient is the only two-quanta contribution to $\partial_\alpha^2\Omega$.

Put $u=2f'\chi'+f''\chi$ and use
$$
\eta=-\frac a{4\sqrt2}\,u
 \sum_{m_r\ge M}\frac{\ell_r}{\omega_r}|2_r\rangle.
$$
The two-quanta component of $H_N(\chi\Omega)$ is exactly
$$
\frac a{2\sqrt2}[\ell_r u+\ell'_r f'^2\chi].
$$
Twice its cross term with $\eta$ contributes $-a^2u^2\ell_r^2/(8\omega_r)$; the oscillator form on $\eta$ contributes $+a^2u^2\ell_r^2/(16\omega_r)$. Their net leading term is
$$
-\frac{a^2}{16}\int u^2 C_{N,M}(f)\,d\theta.
$$
The remaining coefficient-derivative term is $O((M\kappa_N)^{-1})$.

The derivative of the excited basis cannot be dropped. Its vacuum component is proportional to $\sum_r\ell_r c_r=C_{N,M}$, with $c_r=\ell_r/\omega_r$ on the selected modes. The four-quanta and pair components give
$$
\|\partial_\alpha V\|^2
 \lesssim M^{-3}+B_N\sum_r c_r^2+
              \left|\sum_r\ell_r c_r\right|^2
 \lesssim N/M+(\log N)^2+M^{-3}.
$$
The note includes all these terms.

In either local well coordinate $x$, the leading profile is
$$
u=\pm\frac{1-2\kappa_Nx^2}{4}\chi.
$$
For the normalized Gaussian, $\mathbb E x^2=(2\kappa_N)^{-1}$ and
$\mathbb E x^4=3(4\kappa_N^2)^{-1}$, giving
$$
\|u\|^2=\frac18+O(\kappa_N^{-1}).
$$
Also $\|u'\|^2=O(\kappa_N)$ and
$\int f'^2u^2=O(\kappa_N^{-1})$. Thus
$$
a\|\eta'\|^2\lesssim
\frac{\sqrt N}{M}+\frac{(\log N)^2}{\sqrt N},
\qquad
\|\eta\|^2=O(M^{-1}).
$$
The undressed energy is $O(\sqrt N)$, so normalization changes the Rayleigh quotient by at most $O(\sqrt N/M)$. At $M=\lceil\sqrt N\rceil$ both errors are bounded; neither has to be $o(1)$.

Combining the coefficients,
$$
\frac{a^2}{16}\cdot\frac18\cdot\frac{8L}{3}(1-p)
 =\frac{a^2L}{48}(1-p).
$$
At $p=1/2$ this is $a^2L/96$. The radial combination
$|20\rangle+|02\rangle$ in each charged real pair is invariant under the shared Cartan rotation, so the dressing is admissible in both sectors. Disjoint well supports survive the dressing. The two-trial min–max argument and bounded scalar comparison establish the stated $E_{1,N}$ bound.

The adjective “neutral” means charge neutral. The frequency derivative vanishes for the neutral adjoint branch; the actual dressing uses charged oscillators paired into invariant radial excitations.

## 6. Heat traces and instability scope

The nonnegative form-sum trace bound is uniform for each fixed $s>0$, because the frozen thermal product has shell multiplicity $O(m^2)$ and exponentially decaying factors. The finite-cutoff smooth form core and trace-class half-time sandwich are explicitly checked in the cited G4 argument. No trace-uniformity as $s\downarrow0$ is required: $s$ is fixed first, the $N$-limit is taken, and only then is $s$ sent to zero.

The elementary inequality
$$
e^{-tE_0}\le Z_N(t)\le C_s e^{-(t-s)E_0}
$$
gives the leading trace rate. The variational bound on $E_1$ separately forces
$$
e^{te_N}Z_N(t)\ge2e^{t(e_N-E_{1,N})}\to\infty.
$$
It does not determine $E_1-E_0$ or $Z_N(T)^2/Z_N(2T)$.

The proposed local negative kinetic counterterm has coefficient
$I-(L/48)\log N\cos^2\theta$, with the correct factor. Localizing arbitrarily high temporal frequencies where it is negative proves instability of that altered local action/kinetic form. It does not invalidate the nonnegative original Hamiltonian or all alternative prescriptions.

## 7. A useful next proof obligation

A full Feshbach or equivalent form comparison near each well should keep the rotor excitation denominator, rather than replace it everywhere by the oscillator gap.

There is a simple auxiliary sum that makes this target precise. For every fixed $c>0$, define
$$
F_N(c,\alpha)=
\sum_{r\ {\rm charged}}
\frac{\ell_r(\alpha)^2}{\omega_r(\alpha)+c\kappa_N}.
$$
Uniformly on the chart,
$$
F_N(c,\alpha)=\frac{4L}{3}\log N+O_c(1).
$$
To prove this, split at $M=\lceil\kappa_N\rceil$. Low shells contribute $O(M/\kappa_N)=O(1)$. On the high shells the difference from $C_{N,M}$ is at most
$$
C\kappa_N\sum_{m\ge M}m^{-2}=O(1).
$$
Finally, $\log\kappa_N=\tfrac12\log N+O(1)$, because $B_N(0)/N\to b>0$. The homogeneous-sum argument above applies to this threshold.

In the harmonic approximation, $u$ is entirely the second rotor oscillator state:
$$
u=\mp\frac1{2\sqrt2}\chi_2.
$$
Its excitation energy relative to $\chi_0$ is $4a\kappa_N$. The resulting **formal** second-order denominator is $2\omega_r+4a\kappa_N$, with formal shift
$$
-\frac{a^2}{128}F_N(2a,\alpha)
=-\frac{a^2L}{96}\log N+O(1).
$$
This explains why the established one-sided coefficient is a plausible candidate for an exact logarithmic coefficient. It is **not a lower bound or an exact energy theorem**: the complement still contains coupled rotor/oscillator sectors, and the omitted Feshbach terms must be bounded at $o(\log N)$, ideally $O(1)$, in the appropriate low-energy space.

A concrete next goal is therefore
$$
E_{0,N}\ge e_N-\frac{a^2L}{96}\log N-O(1),
$$
or, as an intermediate step, the same inequality with an $o(\log N)$ remainder. Even matching that coefficient would leave the additive spectrum and the splitting between the two wells open.

## 8. Provenance exception

The first local patch serialization added one terminal newline to each downloaded snapshot. Mechanical Git-blob verification detected the mismatch. Removing exactly that extra byte restored all three immutable Git blob identities before this report was written. The source contents and mathematical review were unchanged. This is a source-snapshot handling correction, not a claim that the first saved bytes were already exact.

An initial report-writing tool call also failed at JavaScript parsing because inline Markdown backticks were not escaped inside a template string. That call produced no report or filesystem mutation. The subsequent report uses ordinary source labels and was written successfully.
