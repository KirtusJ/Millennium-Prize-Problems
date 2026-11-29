# Second analytical review of the vacuum-matched block criterion

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** internal child `/root/a4_response_continuation`, for Director B4.  
**Date:** 29 November 2026.  
**Disposition:** Pass for the conditional theorem, identities, examples, iteration, and spectral inheritance statement at the exact final file identified below. The required uniform weak-coupling Wilson estimates and continuum construction remain unproved, as the source explicitly states.

## 1. Exact version and scope

Reviewed file: `yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/vacuum-blocks/vacuum-blocks.md`.

Final publication-source identity:

- **16,693 bytes**.
- **SHA-256:** `ca6d43a6e26d63ac60a04bcf86341f80378597aed32ad820425ae1043c8a0c5b`.
- **Git blob:** `871638b585c03c77c2680e4f636be3241095cc76`.

The reviewer read the complete proof at SHA-256 `8983134291f8eadc1ec64974c065d83aefb7853d4d2b16f1b8bb4a93dbf47014` (16,823 bytes). Deterministic replacement of the inline and display math delimiters produced the 16,621-byte version `819516072f42ddf1e475e586af130e2d3a4a51291e1f826825cb11c705f3a5de`. The final version adds only the accepted probability-reference clarification in the first sentence of section 2. A complete comparison confirmed no other differences. The final mathematical content is therefore covered by the full read and this exact delta review.

The clarification was requested by this reviewer: conditional expectation with respect to the raw measure in equations (3)–(4) should have an explicit probability/disintegration setting. The final file now assumes that $X$ is standard Borel and $\mu$ is a probability measure. This is the normalized Haar reference setting of the intended finite Wilson application. It also makes the optional raw-measure identities unambiguous. No substantive mathematical error was found in the block argument.

The external G4 manuscripts linked in the introduction and closing disposition were not reopened by this reviewer. This review verifies the self-contained new mathematics and its stated scope, not a fresh independent certification of those linked source theorems. No scientific code, numerical arrays, formal build, source-moment simulation, or external-model prompt was used. Hashing, text comparison, and report creation were mechanical operations only. This is same-model-family analytical review, not external or formal certification.

## 2. Ground-state transform and the exact fibre lift

Since $\Omega>0$ almost everywhere and has unit norm, $d\pi=\Omega^2d\mu$ is a probability measure. Multiplication by $\Omega$ is a unitary from $L^2(\pi)$ onto $L^2(\mu)$, with inverse division by $\Omega$ on the corresponding almost-everywhere classes. The transformed transfer is self-adjoint and positive as an operator, preserves constants, and remains contractive. Operator positivity and pointwise positivity are correctly distinguished; only the latter gives the Markov interpretation.

The pullback $J$ from the actual marginal $\pi_B$ is isometric. Its adjoint is conditional expectation, so $E=JJ^*$ is an orthogonal projection containing constants and $Q=I-E$ annihilates constants. The compressed operator $D_t$ is positive and self-adjoint and has vacuum $1$. It need not satisfy the semigroup law, as the source states.

For the raw reference, $\rho_B=\mathbb E_\mu[\Omega^2\mid B]$ is positive almost everywhere in the marginal and has integral one. The weight $w=\Omega^2/(\rho_B\circ B)$ has conditional mean one. Thus
$$
\|J_wu\|_{L^2(\mu)}^2
=\int |u(z)|^2\,d\mu_B(z),
\qquad
J_w\sqrt{\rho_B}=\Omega.
$$
No replacement by an independently constructed coarse vacuum occurs. The isometry is also related to the ground-state transformed compression by the unitary multiplications with $\Omega$ and $\sqrt{\rho_B}$; hence the raw compressed vacuum used later is the correct one.

## 3. Full-space block and Schur bounds

The centered Hilbert space splits into its retained coarse functions and the complete fibre complement. The off-diagonal operator maps the fibre complement into centered coarse functions: its vacuum component vanishes because $P_t1=1$ and $Q1=0$. Therefore the source's three norms are precisely the norms of the two diagonal blocks and their coupling on the centered space.

For a vector with coarse and fibre component norms $u,v$, the Rayleigh quotient is bounded by
$$
\alpha_tu^2+2\beta_tuv+\gamma_tv^2.
$$
The largest eigenvalue of the displayed $2\times2$ matrix gives equation (6). The full centered operator is positive, so the upper Rayleigh bound is its operator-norm bound. Testing each diagonal subspace supplies the lower bound. Zero subspaces are explicitly covered by the source's convention.

Under the stated strict condition $\gamma_t<r$, the Schur complement of the lower-right entry of $rI-M$ is nonnegative exactly when
$$
\alpha_t+\frac{\beta_t^2}{r-\gamma_t}\le r.
$$
The energy conclusion follows when the transfer is the stated Hamiltonian semigroup, or the normalized positive discrete transfer at its permitted slab times. The source does not assume arbitrary fractional powers preserve a positive kernel.

The deficit estimate (8) is also valid. The deficit matrix is bounded below by $(1-\eta)\operatorname{diag}(g_c,g_f)$, because the middle normalized matrix has eigenvalues $1\pm\eta$. This gives the claimed lower bound $(1-\eta)\min(g_c,g_f)$ on its smallest eigenvalue. These are sufficient estimates; their separate norms can lose directional information, so no necessity claim is warranted or made.

## 4. Compressed semigroup defect and refinement budget

Using $P_{2t}=P_t^2$ and $JJ^*=E$ gives exactly
$$
D_{2t}-D_t^2=J^*P_tQP_tJ=(QP_tJ)^*(QP_tJ).
$$
The operator is positive and annihilates constants. Since $J$ is isometric, the norm of $QP_tJ$ equals that of the off-diagonal block. Its squared norm is therefore exactly $\|D_{2t}-D_t^2\|$. There is no lost factor of two, and this is an equality, not a perturbative approximation.

The probability interpretation correctly refers to the vacuum Markov law. It does not identify those correlations with an arbitrary finite-period law. The source also explicitly requires enough coarse correlations to control operator norm; finitely many measured matrix elements do not establish it. The complement norm remains an independent obligation even when the compressed semigroup defect vanishes.

For the iterative refinement estimate, put $A=Q_{n-1}+\epsilon_n\ge q_*>r_f$. Rationalizing the largest matrix eigenvalue gives
$$
\lambda_{\max}\begin{pmatrix}A&\sqrt{\delta_n}\\\sqrt{\delta_n}&r_f\end{pmatrix}
-A
=\frac{2\delta_n}{\sqrt{(A-r_f)^2+4\delta_n}+A-r_f}
\le\frac{\delta_n}{A-r_f}
\le\frac{\delta_n}{q_*-r_f}.
$$
This proves the stated induction. A merely summable but too large total error would not suffice; the source requires the total budget to remain below one. All comparisons are at the same physical time, so the resulting gap bound has the stated physical units.

## 5. Vacuum discrepancy and the Hellinger identity

The exact lift obeys
$$
J_w\Omega_c-\Omega=J_w(\Omega_c-\sqrt{\rho_B}).
$$
Its isometry proves the first equality in equation (12). Choosing the normalized ground states positive gives the displayed squared Hellinger integral, without a missing marginal weight or an absolute-value ambiguity. The equality is a statement about a one-time vacuum marginal. It does not imply matching two-time operators.

The proposed independent coarse-theory comparison in equation (13) centers each operator by its own vacuum projector in a specified common raw space. The resulting $\alpha_t\le q_c(t)+\epsilon$ is a direct triangle inequality. This step does not require falsely identifying the two projectors. It does require the separate centered-operator estimate and the common-space identification, which the source retains as explicit obligations.

## 6. Spectators and the three-state coupling example

For independent spectators, the retained coarse subspace tensored with the spectator vacuum is reducing. The complement's largest eigenvalue is $v$, attained by the coarse vacuum with one spectator excited. Consequently the three block values are exactly $(q_c,v,0)$ and the full centered norm is $\max(q_c,v)$, independent of spectator number. Giving a hidden coordinate a small physical energy leaves every retained compressed operator and its defect unchanged while making the full gap small. The hidden-state counterexample therefore survives exact vacuum matching.

For the three-state example, the partition $\{1,2\},\{3\}$ produces centered coarse direction $(1,1,-2)$ and fibre direction $(1,-1,0)$. The uniform-probability inner product has the same ratios as the ordinary Euclidean inner product. Direct multiplication gives
$$
\frac{(1,1,-2)P_0(1,1,-2)^T}{6}=\frac58,
\qquad
\frac{(1,-1,0)P_0(1,-1,0)^T}{2}=\frac78,
$$
and the normalized cross element is $\sqrt3/8$. The centered part of $\Pi$ vanishes, so all three block entries are multiplied by $1-\varepsilon$. The complete transfer eigenvalues are $1$, $1-\varepsilon$, and $(1-\varepsilon)/2$. Its entries are strictly positive for every $0<\varepsilon<1$, and the vacuum is unique.

Hence both diagonal norms remain uniformly below one, while the coupled norm tends to one. The limiting Schur equality is
$$
\beta_t^2=\frac3{64}=(1-5/8)(1-7/8).
$$
The compressed semigroup defect is $3(1-\varepsilon)^2/64$, exactly as stated. This is a valid positive-transfer example showing that controlling both diagonal blocks without their coupling is insufficient.

## 7. Continuum spectral inheritance

For each approximating vector, subtracting its vacuum component gives the exact identities
$$
\|f_n^\circ\|^2=\|f_n\|^2-|\langle\Omega_n,f_n\rangle|^2,
$$
$$
\langle f_n^\circ,K_{n,t}f_n^\circ\rangle
=\langle f_n,K_{n,t}f_n\rangle-|\langle\Omega_n,f_n\rangle|^2.
$$
Thus the three convergence assumptions in (16) suffice to pass the uniform centered quadratic-form inequality to every vector in the stated dense observation set. No unasserted convergence of derivatives or generators is needed.

The centered image of a dense set is dense in the orthogonal complement of the limiting vacuum. Since $e^{-tH_\infty}$ is bounded, continuity extends the quadratic-form upper bound to that entire complement. Positivity and the spectral theorem then give the spectral inclusion in equation (17). A second vacuum would violate the strict sub-one bound, so its exclusion follows.

The argument assumes that the continuum Hilbert space, vacuum, nonnegative self-adjoint Hamiltonian, and observation identifications have already been constructed. It proves neither those objects nor a nonzero centered vector; the source says both explicitly. The same conditional logic applies to a volume limit only when the analogous hypotheses and uniform bound hold. These limitations are material and properly retained.

## 8. Final assessment

The theorem supplies a sufficient full-state spectral criterion with three independently necessary types of control in the proposed method: the actual coarse compression, the entire fibre complement, and their coupling. The exact defect identity is a useful way to express the coupling through coarse operators at two times, while the spectator and three-state examples show why it cannot replace either remaining obligation. The final probability-reference clarification resolves the only assumption-level point raised by this review. No actual weak-coupling Wilson contraction, continuum existence, or Yang–Mills mass gap is certified here.
