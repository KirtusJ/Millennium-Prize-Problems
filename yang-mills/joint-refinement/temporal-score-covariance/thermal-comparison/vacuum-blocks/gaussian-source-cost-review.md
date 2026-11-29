# Independent review of the optimal Gaussian source-cost theorem

**Reviewer:** /root/a4_rotor_continuation, internal child of Director B4.  
**Research attribution:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Date:** 29 November 2026.  
**Disposition:** passes after three recorded corrections. The exact optimizer, asymptotic cost, Gaussian channel bound, and direction of the conditional spectral inference are supported by the final text. This is a same-model-family analytical review, not external or formal certification.

## 1. Exact reviewed artifact and history

Final path: /workspace/scratch/eb2486a1f4c4/research/b4-after66/a4-response/optimal-gaussian-source-cost.md.

Final identity:

- Bytes: 13,273.
- SHA256: e033d64488cb048cc6f469a44838207fcdf2e2ce1d0f09e685ca217059f6069e.
- Git blob hash of these exact bytes: 2968740ab79f1ed8a43eae2007975d5b1550bef3.

The initial 12,499-byte version, SHA256 69c2393747e1e876930c0977144a07254988ed1f74653cba4575bc5bee18c9ae, was read in full. The corrected and expanded 13,241-byte version, SHA256 09c4d835015144e74cebb23b8b04469e475bcdaac3947154b1d37a191bcc4a34, was then read in full. The final changed paragraph was read directly. Reversing only its two declared wording changes in memory reproduced the entire preceding version's exact SHA256, verifying that nothing else changed.

Corrections retained in the record:

1. **Root's squaring quantifier correction:** the initial lower-bound argument displayed $(m-t)^2/B_2(t)$ without requiring $t<m$. A lower bound by a negative number cannot be squared. The final proof first fixes $t<m$ and checks that its optimizing threshold obeys this condition. The main optimizer was already valid at the selected threshold.
2. **This reviewer's source-positivity correction:** the original wording referred to unrestricted “linear sources.” A nonconstant affine function on a full Gaussian support cannot be a nonnegative density. The final statement correctly uses arbitrary centered $L^2$ functions for the unrestricted maximal-correlation assertion.
3. **This reviewer's approximation-parameter correction:** an added strictly-positive-source approximation initially said only $\varepsilon>0$, although its convex mixture and denominator require $0<\varepsilon<1$. The final statement gives that interval and explicitly takes $\varepsilon\downarrow0$.

The original mathematical claims were not silently certified before these repairs.

## 2. Supporting source reads

The pinned A4 source is [GAUSSIAN_PHYSICAL_SEPARATION.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a6c773e6337dc21b68944a263c4c21456876e125/yang-mills/joint-refinement/transverse-response/GAUSSIAN_PHYSICAL_SEPARATION.md).

- Commit: a6c773e6337dc21b68944a263c4c21456876e125.
- Git blob: a219ff471f0e8a326fd7b0aa8a67ea1bc1ff00c3.
- Bytes: 14,056.
- SHA256: 2bc420c9cbd29601539fe480e813d846cf6bdbb3378dfeba32c8935bddcbad27.
- Fresh scope: local source lines 1–245, including the model, covariance formulas, lattice scaling, transfer comparison, and source second moment. The remaining conclusion was not needed for the new theorem.

The primary [DLMF Mehler identity, 18.18.28](https://dlmf.nist.gov/18.18.E28), was also freshly opened and its formula and parameter domain were read. This is a bounded identity read, not a claim to have audited the whole DLMF chapter. The Gaussian conditional-expectation statement was additionally derived directly from the normalized generating function.

No scientific program, empirical data array, numerical control, formal source/build, Wilson pilot, or Qwen/model research prompt was read or run. Tool execution served only retrieval, text inspection, hashing, and report creation.

## 3. Regression and the admissible source class

For the isotropic joint Gaussian covariance,
$$
X\mid Y\sim N\left((B/W)Y,\ (V-B^2/W)I_3\right),
$$
including the degenerate endpoint $B^2=VW$ interpreted as zero conditional variance. Therefore
$$
d(g)=\frac{\eta}{\sqrt6}\big(\mathbb E[gU]-3\big),
\quad U=|Y|^2/W,\quad \eta=B^2/(VW).
$$
The normalization and variance are kept fixed. All moments exist by $g,U\in L^2$.

Cauchy–Schwarz with $Z=(U-3)/\sqrt6$ gives
$$
|d(g)|\le\eta\sqrt{M(g)-1}.
$$
The positive affine density $1+sZ$ is admissible exactly for $0\le s\le\sqrt{2/3}$, apart from the constant endpoint. Its cost and response are $1+s^2$ and $s\eta$, so the displayed constant is attained in that range.

The new negative-response floor
$$
d(g)\ge-\sqrt{3/2}\,\eta
$$
is also correct. Normalized indicators of shrinking balls around $Y=0$ have finite second moment at each fixed radius and attain this floor as an infimum. This concerns the nonnegative-density class; it does not extend the positive-response optimizer to negative targets.

If $\eta=0$, Gaussian independence makes every response zero. The theorem correctly removes that case before dividing by $\eta$.

Integrating out an independently added auxiliary direction preserves the response and can only reduce the second moment by conditional Jensen. The final text therefore distinguishes marginal source cost from joint source cost correctly.

## 4. Exact optimizer and uniqueness

For $m>3$, put
$$
A(t)=\mathbb E(U-t)_+,\quad B_2(t)=\mathbb E(U-t)_+^2,\quad
m(t)=t+B_2(t)/A(t).
$$
The density of $U$ is continuous and nondegenerate on every tail. Consequently
$$
m'(t)=B_2(t)\mathbb P(U>t)/A(t)^2-1>0.
$$
The inequality is strict because $U-t$ is not constant on the tail. For $t\le0$, the exact formulas are
$$
A=3-t,\quad B_2=(3-t)^2+6,\quad m(t)=3+\frac6{3-t}.
$$
They give the lower endpoint $m\downarrow3$ as $t\to-\infty$. The upper endpoint follows from $m(t)>t$. Thus $t\mapsto m(t)$ is a continuous bijection from $\mathbb R$ onto $(3,\infty)$.

At the chosen $t=t(m)$, one has $m-t=B_2/A>0$. For every admissible density,
$$
\sqrt{M(g)B_2(t)}
 \ge \mathbb E[g(U-t)_+]
 \ge \mathbb E[g(U-t)]
 \ge m-t.
$$
This proves the exact lower bound $M(g)\ge B_2/A^2$. The proposed density $(U-t)_+/A$ has mean one, belongs to $L^2$, reaches the target moment exactly, and attains the lower bound. Hence the inequality-constrained optimization has its minimum on the target boundary.

Equality in the first Cauchy–Schwarz inequality forces $g$ to be proportional to $(U-t)_+$ almost everywhere. Mean-one normalization fixes the proportionality. This proves uniqueness in the entire source space, including nonradial densities. No unstated KKT constraint qualification is needed.

The threshold $t=0$ corresponds to $m=5$. For $3<m\le5$, the optimizer is the affine density and
$$
M_{\min}=1+(m-3)^2/6.
$$
For $m>5$, the optimizer must vanish on a ball of positive Gaussian measure.

For strictly positive densities, the corrected family
$$
g_\varepsilon=\varepsilon+(1-\varepsilon)g_{m_\varepsilon},
\quad
m_\varepsilon=\frac{m-3\varepsilon}{1-\varepsilon},
\quad 0<\varepsilon<1,
$$
is valid. Its target moment is exactly $3\varepsilon+(1-\varepsilon)m_\varepsilon=m$. Continuity of $A,B_2,t(m)$ yields $M(g_\varepsilon)\to M_{\min}(m)$. Thus the infimum is unchanged, although for $m>5$ uniqueness excludes an attaining strictly positive density.

## 5. Tail asymptotics and the constant

The chi-square density is
$$
f(u)=u^{1/2}e^{-u/2}/\sqrt{2\pi}.
$$
The uniformly integrable Taylor remainder in the note is sufficient: the second derivative of $\sqrt{1+y}$ has magnitude at most $1/4$ for $y\ge0$, so the linear Taylor remainder is bounded by $y^2/8$. This avoids any unjustified restriction to bounded $x$ in the shifted tail integrals.

Using the exact exponential moments gives
$$
A(t)=4f(t)(1+2/t+O(t^{-2})),
\quad
B_2(t)=16f(t)(1+3/t+O(t^{-2})).
$$
Thus
$$
m=t+4+4/t+O(t^{-2}),\qquad
M_{\min}=f(t)^{-1}(1-1/t+O(t^{-2})).
$$
Inserting $t=m-4+O(m^{-1})$ gives
$$
\log M_{\min}
=\frac m2-\frac12\log m+\frac12\log(2\pi)-2+O(m^{-1}).
$$
The constant $-2$ comes from the four-unit shift between $t$ and $m$; it is not lost in the logarithmic inversion. For $m=3+\sqrt6d_*/\eta$, multiplication by $\eta$ proves
$$
\eta\log M_{\min}\longrightarrow\sqrt6d_*/2.
$$
The theorem proves the optimal coefficient over all nonnegative source shapes measurable with respect to $Y$, without claiming that A4's exponential family realizes it.

## 6. Lattice scaling

The pinned source proves, in its stated regime,
$$
V_\mu\asymp\ell^{-2},\quad W_\mu\asymp\ell,\quad
0<B_\mu\le C\ell^{-1}e^{-ck/\ell}.
$$
These give
$$
\eta_{\mu,N}\le C\ell^{-1}e^{-ck/\ell}
$$
after a permissible change of the exponent constant. In a fixed compact separation-to-width interval, the lower bound on $B_\mu$ gives $\eta\asymp\ell^{-1}$. The note correctly avoids extending that lower bound to an unbounded ratio.

The bounded-$M$ response obstruction then follows directly from regression. At a fixed ratio, the exact optimized logarithmic cost is $\Theta(\ell)$. At fixed positive physical time with shrinking source width, the supplied upper bound on $\eta$ yields the stated lower bound
$$
\log M\gtrsim \ell\exp(c\tau/(a\ell)).
$$
Only a lower bound is claimed in this latter regime; the available estimates do not give a matching asymptotic. The conclusion remains tied to the same three-component source variable and the same band observable.

## 7. Invariant observables and spectral inference

After unit-covariance standardization,
$$
\mathbb E[e^{t\cdot X-|t|^2/2}\mid Y]
=e^{\rho t\cdot Y-\rho^2|t|^2/2}.
$$
Comparing Hermite coefficients proves the multipliers $\rho^{|\alpha|}$. This also handles negative $\rho$; the singular values are their absolute values. For $|\rho|=1$, the conditional law is deterministic and the same bound follows by continuity or directly.

A rotation-invariant centered source has no degree-one part. Every remaining Hermite degree is at least two, so its conditional expectation has norm at most $\rho^2\|g-1\|_2$. This proves the bound for every centered unit-variance observable of $X$, whether or not that observable itself is radial. The source may be replaced by any centered function orthogonal to all linear modes; rotational invariance is a sufficient condition.

The affine radial densities in the admissible parameter range and the normalized quadratic observable attain the bound. For arbitrary centered $L^2$ functions, the full Gaussian maximal correlation is $|\rho|$, attained by linear Hermite modes. The corrected wording does not identify those arbitrary functions with nonnegative source densities.

Finally, a response lower bound supplies a lower bound on the relevant semigroup norm, if the independent physical Hilbert-space identification has actually been established:
$$
q(t)\ge d/C,\qquad q(t)=e^{-t\Delta}.
$$
This implies
$$
\Delta\le t^{-1}\log(C/d).
$$
The direction is an upper bound on the gap. A finite-dimensional Gaussian channel estimate cannot by itself bound the norm on the entire Wilson physical space. The final text preserves that distinction and does not infer a mass gap or its absence.

## 8. Review conclusion

The final exact bytes support the stated all-source Gaussian theorem. The principal mathematical gain is the optimal nonnegative-source cost, not a Wilson or continuum spectral theorem. Both the finite Gaussian channel and the physical identification limits remain explicit. All three corrections above are closed in the final file.

## 9. Acceptance of the publication math format

The repository copy at yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/vacuum-blocks/optimal-gaussian-source-cost.md has **13,027 bytes**, SHA256 **ac5bfea0d2975b067836750cfd700c76b51176da6a5128e656f1f7eb056cf283**, and Git blob **0b5de25fb34426f4bd95e86efd5f6df2fff053d5**.

Mechanical exact-byte comparison verified that this copy is obtained from the analytically reviewed 13,273-byte source, SHA256 e033d64488cb048cc6f469a44838207fcdf2e2ce1d0f09e685ca217059f6069e, solely by replacing its parenthesized LaTeX math delimiters with dollar delimiters and its bracketed LaTeX display delimiters with double-dollar delimiters. All 123 inline pairs and 30 display pairs map exactly. The original display delimiters occur on standalone lines, alternate correctly, and map to the expected 60 standalone double-dollar boundaries. Each original line's inline delimiters balance. No original delimiter tokens remain in the repository copy.

The earlier analytical disposition therefore applies to these exact publication bytes. This acceptance checks the deterministic formatting transformation and delimiter boundaries; it does not assert a separate renderer screenshot review or repeat the mathematical audit. The present review report itself now uses the same dollar math delimiters, with no mathematical change.
