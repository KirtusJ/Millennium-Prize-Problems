# B4 path-instability proof: independent A4 audit lane review

Research author: Kirtus Justus. Analytical assistance: ChatGPT, Director B4 delegated audit lane /root/a4_three_dimensional.

## Exact reviewed artifact

- Path: /workspace/scratch/eb2486a1f4c4/millennium-b4/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/renormalized-paths/path-instability.md
- Read scope: entire file, including every displayed estimate and the final local-Hamiltonian qualification.
- Final reviewed SHA-256: **12f0b14f99fad91540275fe4baa201b7c9693036c0f22110001422a220abacba**
- Bytes: **14,169**
- Review date: 29 November 2026.
- Method: direct analytical derivation and comparison against A4 PR64 at commit 2c4ed56cb42d3c6d476090738cd24bc37112f12b. No scientific executable, data array, formal build, or public write.
- This report is bound to those bytes. It does not automatically certify a subsequently edited version.

## Disposition

**The principal nonlinear theorem, quadratic-symbol asymptotic, limiting order, and shared-global-charge extension pass analytical review at the final hash above. No unresolved defect was found within the stated scope.** Three local corrections were communicated to the root director and verified as applied in a complete reread: one citation locator, one thermal-index clarification, and one quantifier in the bare-action example. None changes the main instability estimate.

### Corrections verified as resolved

The initial fully read version had SHA-256 ed8d981d29a758323928370d186203a48556df75d6ae6992f3a036f6fdfce4c0 and 13,896 bytes. The following findings describe that initial version; all three are resolved in the final reviewed version.

1. **Source section locator:** The opening link formerly said A4 §§5–7. It now correctly identifies §4, especially §§4.1–4.4. The exact-commit URL remains correct.
2. **Neutral modes in Eq. (18):** Section 2 now explicitly includes all real hard coordinates in the r sums and products, including neutral modes with zero loss/coefficient but nontrivial frozen thermal factors. This resolves the ambiguity in the full thermal-product limit.
3. **Uniform negativity in §6:** The local test interval is now explicitly compact with inf|f′|>0. The uniformly negative coefficient and localized action/form tests therefore follow with the correct quantifier.

## Independent check of the nonlinear theorem

The proof does not use A4's fixed-path C² constants uniformly over an unbounded-frequency family. It first obtains the finite-part identity for each fixed smooth path and then estimates that already convergent continuum expression with explicit frequency dependence. This avoids a joint cutoff/frequency interchange.

For a charged continuum frequency w=e|n+σαe₁| and hard shell m≥2, w and the periodic Riccati solution q are comparable to m uniformly on a fixed chart compactum. The first derivative of w with respect to α is bounded, and its second derivative is O(m⁻¹). The Riccati invariant interval makes |w−q|≤Cε for α=a+εcosνt. Hence the low-shell loss is at most Cε²Σ_{m≤R}m≤Cε²R².

For high shells set ζ=w−q and v=w′/(2w). The exact equations are

$$
\zeta'+(q+w)\zeta=w',
\qquad
(\zeta-v)'+(q+w)(\zeta-v)=-v'+\zeta v.
$$

The periodic inverse of d/dt+b(t), with b≥cm, has sup norm at most (cm)⁻¹. It follows that

$$
|\zeta|+|v|\le C\varepsilon|\nu|/m,
\qquad
|\zeta-v|
\le C(\varepsilon\nu^2/m^2+\varepsilon^2\nu^2/m^3).
$$

The integrand decomposition used in the proof is exact up to the displayed absolute-value bound:

$$
\frac{\zeta^2}{4q}-\frac{v^2}{4w}
=\frac{\zeta^2-v^2}{4w}
+\frac{\zeta^2}{4}\left(\frac1q-\frac1w\right).
$$

The first term is bounded by Cε²|ν|³/m⁴+Cε³|ν|³/m⁵. The second is bounded by Cε³|ν|³/m⁵. Counting O(m²) real coordinates per shell and summing above R gives the claimed C(ε²|ν|³/R+ε³|ν|³/R²).

With R comparable to L|ν|, both low loss and high remainder are O(E), where E=Tε²ν²/2. The uniform continuum coefficient sum is c logR+O(1), c=L/6, and B_lat is bounded. This proves

$$
D_{\rm ren}[a+\varepsilon\cos\nu t]
=-\frac L6 E\log(1+L|\nu|)+O(E)
$$

uniformly for small ε and large allowed periodic ν. The constants may depend on fixed a,L,T and the chart compactum. The harmless constants in R, including those from 2π/L, affect only the O(E) term.

For ε=|ν|⁻¹log(1+L|ν|)⁻¹/⁴, E=T/[2√log(1+L|ν|)] tends to zero and the loss has the stated leading value −(LT/12)√log(1+L|ν|), with error O(log(1+L|ν|)⁻¹/²). Both the L² difference from the constant and the derivative L² norm tend to zero, establishing strong H¹ convergence.

For ε²ν²log(1+L|ν|)→λ<∞, E→0 and D_ren→−LTλ/12. These are the correct constants and signs.

## Thermal factors and one shared global charge

Uniform convergence α→a forces the entire range of each fixed-mode frequency to approach its frozen value. The Riccati range property therefore gives fixed-mode q→w(a) uniformly in time regardless of temporal frequency. The positive hard-frequency lower bound and O(m²) shell count supply a uniform exponentially summable thermal tail. This proves the thermal-product convergence, including the neutral product once the index convention is clarified.

A charged real pair supplies the character generating factor with nonnegative occupation coefficients. Restricting the full product to total shared Cartan charge zero preserves the scalar loss factor and the vacuum contribution. Fixed finite-shell charge-zero coefficients converge, while the unrestricted product bounds the omitted thermal tail. Thus the same limit holds in that projected sector. This is precisely the declared single global charge, not local gauge invariance.

No inference that projection monotonically improves purity is needed. No spectral-gap conclusion follows from this conditional trace limit.

## Quadratic symbol

Linearizing at a constant gives

$$
\widehat\zeta(\nu)
=h\,\frac{i\nu}{2w+i\nu}\widehat u(\nu).
$$

Consequently the coefficient of ε², with the Fourier normalization in the proof, is

$$
K_N(a,\nu)
=\sum_r\frac{h_r^2}{4w_r}
       \frac{\nu^2}{4w_r^2+\nu^2}.
$$

The text correctly distinguishes this coefficient from the Hessian, which has an extra factor two. The identity

$$
K_N=\nu^2 A_N-\nu^4\sum_r\frac{a_r}{4w_r^2+\nu^2}
$$

is exact. For fixed ν the latter sum has a summable m⁻⁵ per-coordinate tail, uniformly in the sine-lattice cutoff, so the stated limit gives K_ren.

Its large-temporal-frequency asymptotic follows by comparison to a sharp spatial cutoff at m comparable to L|ν|. Below that scale, the difference of the weight from one contributes at most CΣ_{m≤R}m⁻¹(m/R)²=O(1). Above it, the weighted tail is at most CΣ_{m>R}m⁻¹(R/m)²=O(1). The uniform partial-sum asymptotic then gives

$$
K_{\rm ren}(a,\nu)
=-\frac L6\nu^2\log(1+L|\nu|)+O(\nu^2).
$$

The stated order ε→0 at finite N, then N→∞ at fixed ν, is explicit. The nonlinear result does not depend on exchanging this differentiation with the renormalized path limit.

## Scope

The consequences are stated at an appropriate level:

- D_ren is unbounded below in every H¹ neighborhood of an interior constant path.
- The renormalized conditional trace cannot have a finite continuous extension there agreeing with the smooth values.
- A finite correction continuous at that constant in H¹ cannot remove this particular action instability.
- A local kinetic coefficient becoming negative on a compact subinterval gives the stated localized bare-action obstruction; a differential operator with negative principal kinetic coefficient admits the indicated high-frequency negative quadratic-form tests.

The file expressly does not prove divergence of every path integral or nonexistence of every renormalized positive Hamiltonian. It also separates the scalar fibers and one global Cartan constraint from the full locally constrained Yang–Mills problem. Those limitations are essential and are correctly retained.
