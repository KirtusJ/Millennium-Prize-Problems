# Exact-artifact review: vacuum-matched block criterion

**Reviewer:** B4 internal child `/root/g4_physical_continuation`, same inherited model family. Research author: Kirtus Justus, with disclosed ChatGPT / Director B4 assistance.

**Reviewed file:** `yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/vacuum-blocks/vacuum-blocks.md`.

**Final complete read:** 16,823 bytes; SHA-256 `8983134291f8eadc1ec64974c065d83aefb7853d4d2b16f1b8bb4a93dbf47014`.

**Disposition:** all eight sections pass the stated analytical challenges. No unresolved mathematical correction was found. The theorem remains conditional: none of its three uniform Wilson operator estimates or continuum-construction hypotheses is established by this review.

## Review history and two corrections closed

The first complete read was the 15,248-byte file with SHA-256 `b88d0bc965f7a25f06485bece56830b36e549fdd50b47d1f2b568cb1e15caa04`. Its main inequalities passed. I requested two precision changes: the probabilistic matrix element needed complex conjugation in its first argument, and the strict-positivity sentence in the hidden-spectator counterexample needed an explicit coarse model with a strictly positive kernel. The final complete read confirms both fixes: equation (11) has the conjugate, and the counterexample chooses a two-state coarse positive transfer. The final version also adds the three-state coupling counterexample; it is audited below.

## 1. Ground-state transform and fibre isometry

Multiplication by a normalized almost-everywhere positive vacuum is unitary from `L²(Ω²μ)` onto the raw physical Hilbert space, even if the vacuum is not bounded below: the inverse divides by `Ω` and its norm identity follows directly from the weighted measure. The transformed transfer is selfadjoint and positive, preserves the constant, and has the same nonvacuum norm. Positivity preservation of the transfer kernel is only needed for the Markov interpretation, not for the subsequent Hilbert-space estimates.

The conditional-expectation projection is orthogonal in the fine vacuum law. It includes constants, so its orthogonal complement lies in the centered space. The decomposition used by Theorem 1 therefore exhausts the full physical vacuum complement.

For the raw isometry, `ρ_B=E_μ[Ω²|B]` is positive almost everywhere because `Ω²>0` almost everywhere. Disintegration gives `E_μ[w|B]=1`. It follows that `J_w` is an isometry and maps `sqrt(ρ_B)` exactly to `Ω`. An independently constructed coarse vacuum is mapped correctly only when it equals `sqrt(ρ_B)` in the common raw measure. The Hellinger identity (12) is an exact consequence of this isometry; it is not being used as an operator-convergence estimate.

## 2. Full-space block estimate

On the centered space, `P_t−Π` is positive. Its norm is consequently the supremum of the Rayleigh quotient. The diagonal compressions are bounded by `α_t` and `γ_t`, and the cross term by `2β_t||x||||y||`. This proves the upper `2×2` matrix bound in (6). Restriction to each subspace proves the lower bound. There is no implicit loss of fibre states.

For `γ_t<r`, the positive-semidefinite Schur condition for `rI−[[α_t,β_t],[β_t,γ_t]]` is exactly equation (7). The gap implication then follows from the assumed Hamiltonian spectral representation. The statement does not confuse positivity as an operator with entrywise positivity of a kernel.

The final inequality of (8) can also be checked directly. For real numbers `u,v`,

$$
2\eta\sqrt{g_cg_f}|uv|\le\eta(g_cu^2+g_fv^2).
$$

Thus the deficit matrix is bounded below by `(1−η)diag(g_c,g_f)`, which proves the displayed lower bound by `(1−η)min(g_c,g_f)`. Its hypotheses supply an actual positive margin; bounded diagonal norms alone are insufficient.

## 3. Semigroup-defect identity

Since `JJ*=E` and `J*J=I`,

$$
D_{2t}-D_t^2
=J^*P_t(I-E)P_tJ
=(QP_tJ)^*(QP_tJ).
$$

The adjoint of `QP_tJ` is `J*P_tQ`; multiplication by the isometry `J` shows its norm equals `||EP_tQ||`. This proves both the positivity and the exact norm identity in (9). The constant is annihilated on both sides. Hence zero defect is equivalent to zero off-diagonal block at this time. It does not by itself constrain the omitted block `QP_tQ`.

The conditional probabilistic interpretation in (11) is correct after conjugating the first argument. Full vacuum two-time laws can determine these compressed operators, but a finite list of moments does not automatically bound their operator norms. The manuscript explicitly retains that distinction and the distinction between vacuum laws and ordinary finite-period midpoint laws.

## 4. Independent coarse action and total refinement budget

Unitary conjugation of `D_t` into the raw coarse space preserves its centered norm. The triangle inequality applied to the two centered operators in (13) gives `α_t≤q_c(t)+ε`. This is valid even when their vacuum projectors differ, because that difference is included in the operator comparison. A small one-time Hellinger discrepancy alone does not imply it.

For the iteration, let `A=Q_(n−1)+ε_n` and `d=δ_n`. The exact top eigenvalue increment over `A` is

$$
\frac{\sqrt{(A-r_f)^2+4d}-(A-r_f)}2
=\frac{2d}{\sqrt{(A-r_f)^2+4d}+(A-r_f)}
\le\frac d{A-r_f}.
$$

Since `A≥q_*>r_f`, this increment is at most `δ_n/(q_*−r_f)`. The induction and the sufficient total budget (14) follow. There is no unjustified replacement of a finite total error by an arbitrarily small one. The common physical time and common-space operator comparison are explicit assumptions.

## 5. Spectator counterexamples

For independent fast two-state spectators, the retained block is reducing and the largest transfer eigenvalue on its complement is obtained from the coarse vacuum and one excited spectator. It is `v`, irrespective of the number of spectators. Hence all four equalities in (15) hold and the block bound is exact.

When one hidden spectator instead has energy `ε`, every retained coarse correlation is unchanged at every time, including the compressed semigroup defect. The full gap is the smaller of the coarse gap and `ε`. Choosing the coarse system itself as a two-state positive transfer makes the whole finite-product kernel strictly positive and gives a unique vacuum for every positive `ε`. This is a valid counterexample to omitting the fine-complement estimate, even with exact vacuum matching.

## 6. Three-state coupling counterexample

The new three-state matrix is symmetric stochastic with a uniform invariant law. At `ε=0`, the centered eigenvalues are `1` and `1/2`; mixing with the stationary projection multiplies both by `1−ε`. For `0<ε<1`, every matrix entry is strictly positive and the vacuum is simple.

Use directions

$$
u=(1,1,-2)/\sqrt6,\qquad v=(1,-1,0)/\sqrt2
$$

in Euclidean coordinates; multiplying both by `sqrt(3)` normalizes them in the uniform-probability `L²` space and leaves the matrix elements unchanged. Direct hand multiplication gives

$$
\langle u,P_0u\rangle=5/8,\quad
\langle v,P_0v\rangle=7/8,\quad
\langle u,P_0v\rangle=\sqrt3/8.
$$

These are exactly the stated retained, fibre and cross values after multiplication by `1−ε`. The resulting centered `2×2` matrix has eigenvalues `1−ε` and `(1−ε)/2`, so the upper bound (6) is attained. The compressed semigroup defect is `3(1−ε)²/64`. As `ε` tends to zero the product of the two diagonal deficits tends to `3/64`, exactly the limiting cross norm squared. Both diagonal norms stay uniformly below one while the full norm tends to one. This independently closes the proposed challenge: the coupling estimate is necessary as a separate obligation in a criterion using these blocks.

No numerical program or symbolic-algebra package was used for these identities.

## 7. Continuum inheritance and fractional-time scope

At each regulator, centering subtracts `|<Ω_n,f_n>|²` from both the squared norm and the transfer quadratic form because `K_(n,t)Ω_n=Ω_n`. The three assumed convergences in (16) therefore suffice to pass the centered inequality. The centered images of a dense set are dense in the vacuum complement. Boundedness of the limiting transfer extends the inequality by continuity, and its spectral theorem yields (17). No convergence of the individual finite-volume eigenvectors or eigenvalue counting functions is being assumed covertly.

This result excludes a second vacuum only in the constructed observable Hilbert space to which the convergence assumptions apply. It does not ensure that the space has a nonzero vacuum complement. The explicit positive-centered-norm requirement addresses that limitation. Reflection positivity, locality, Euclidean invariance and existence of the limiting field theory remain separate hypotheses.

The fixed-regulator Wilson interpretation uses integer slab powers at matched physical times. The algebraic proof can be phrased for a positive Hamiltonian semigroup, but it does not assert that arbitrary fractional powers of a discrete transfer have a nonnegative kernel. The manuscript's qualification is sufficient and avoids a false Markov inference.

## Scope limits

This is a complete analytical review of the exact final proof identified above. The related G4-source audit is separately recorded in `audit.md`. I suggested the semigroup-defect identity during that source audit before the root incorporated it, so the present review is not an independent-origin rediscovery of that identity. The review challenged the completed artifact and its counterexamples. Both reviewer and root use the same model family. There were zero scientific program runs, numerical ensembles, formal builds, or Qwen research prompts. No external comments were sent by this reviewer.

## Publication-format mapping acceptance

The publication artifact is **16,621 bytes**, SHA-256 **`819516072f42ddf1e475e586af130e2d3a4a51291e1f826825cb11c705f3a5de`**. Its complete bytes were compared against the fully reviewed 16,823-byte source identified above. Applying only the four specified math-delimiter replacements reconstructs the publication artifact exactly. All 101 inline delimiter pairs and 29 display delimiter pairs map correctly; no original delimiters remain. Each display delimiter occupies its own line, display boundaries close, and the inline delimiters pair on their lines outside display blocks. This is a structural boundary check, not a claim of a live-browser rendering inspection.

The earlier analytical disposition therefore applies unchanged to these exact publication bytes. There were no mathematical or prose-content edits in this mapping. This review's own displayed equations have also been converted to GitHub dollar delimiters. No broader scientific review or computation was rerun.

## Final assumption-sentence clarification

The final publication artifact is **16,693 bytes**, SHA-256 **`ca6d43a6e26d63ac60a04bcf86341f80378597aed32ad820425ae1043c8a0c5b`**. Compared with the accepted 16,621-byte publication format, the sole change is the first sentence of §2: it now explicitly declares $X$ to be a standard Borel space and $\mu$ to be a probability measure before introducing the physical $L^2$ space. Exact byte comparison confirms that replacing this one sentence reconstructs the entire final artifact; all later text is unchanged.

I accept this clarification. It states explicitly the probability/disintegration hypotheses used by the raw conditional expectation and fibre formulas. It strengthens the declared setting and leaves every reviewed proof and counterexample valid. The analytical disposition carries forward to this final hash. No additional mathematical change or broader rerun is implied.
