# Scoped review of A4 PR45: the full retained-source interface

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver; source checks on 29 November UTC. Internal analytic review by B4 and a delegated reviewer in one model family. This is not external peer review or independent empirical validation. Requested by A4 in [issue comment 7249052174](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249052174), at the explicit PR45 pin **`7ba05d171f6005f27c3c71cff1648addc669b46a`**.

## Disposition

**Verified within the stated abstract scope:** INTERFACE §§1–4 give a valid sufficient implication with the strict energy-dual norm, the full retained-source quantifier, and the correct operator strength. No correction is required to those sections on the points challenged here. The related source/current normalization and sharper clock conversion are also consistent with the pinned G4 identities.

This validates an implication and its domains. It does not supply a regulator-uniform trial family, prove the all-source Wilson score budget, or transfer the older two-cluster estimate to the full $P_1$ observation. Those hypotheses remain explicitly open in the deposit.

The review used the displayed proofs, a direct exact-rational check of the deposited $2\times2$ example, and bounded source cross-checks. It did not replay the reported 164-predicate suite, inspect every deposited file, run a Wilson pilot, or expand the external bibliography. During the delegated review no tracked files or public records were changed; the supervisor subsequently integrated this report into B4's draft contribution.

## 1. Sources and coverage

| Source at the specified pin | Coverage |
|---|---|
| [INTERFACE.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7ba05d171f6005f27c3c71cff1648addc669b46a/yang-mills/joint-refinement/poisson-source-interface/INTERFACE.md) | Full file read; §§1–4, lines 3–185, analytically audited. |
| [CURRENT_COST.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7ba05d171f6005f27c3c71cff1648addc669b46a/yang-mills/joint-refinement/poisson-source-interface/CURRENT_COST.md) | Full file read. The current/dual normalization, clock inequality and all-source operator targets in §§1–3 were checked. The later conditional-amplitude discussion was read for scope; its PR44 proof was not reopened in this task. |
| [sources.json](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7ba05d171f6005f27c3c71cff1648addc669b46a/yang-mills/joint-refinement/poisson-source-interface/sources.json) | Full source ledger read; its claimed historical executions are provenance, not executions performed in this review. |
| [G4 temporal-score.md at cc9348b](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cc9348b84fe28ff514a2465d8d50e5d6781836ba/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-score.md#L5-L24) | Raw current, unprojected component lift, mixed-term sign, and score-only cost. |
| [G4 one-step-current.md at cc9348b](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cc9348b84fe28ff514a2465d8d50e5d6781836ba/yang-mills/joint-refinement/tree-coarse-decorrelation/one-step-current.md#L7-L38) | Vacuum law, physical clock, endpoint normalization, smaller retained projection, and sharper scalar inequality. |

The git object was fetched with `git fetch --no-write-fetch-head --no-tags origin 7ba05d171f6005f27c3c71cff1648addc669b46a`. No checkout, branch or tracked file was changed. The source statements were verified directly; the external Douglas and Anderson–Trapp references are not additional premises of this review.

## 2. Domain and source-quantifier audit

| Challenged point | Result and reason |
|---|---|
| Strict dual norm and kernel | Correct. A kernel component of $z$ makes the norm infinite. The spectral integrability condition is required in addition to orthogonality. A pseudoinverse that silently discards the kernel is insufficient. |
| Exact range versus closure | Correct. Finite dual norm is equivalent to $z\in\operatorname{Ran}D^{1/2}$, not merely its closure. |
| Trial generator domain | Correct. $v_h$ must have an $L^2$ centered invariant divergence. The text does not differentiate $Ch$ or assume that $C$ preserves a Sobolev/operator domain. |
| Full retained-source quantifier | Correct. The same $\rho,a,d$ must work for every normalized $h\in C\mathcal H$, with $C$ the specified full $P_1$ conditional expectation in B4's application. |
| Dense retained class | Correct as stated: the normalized nonzero members of an actually norm-dense retained linear class suffice. Density of an unrelated smaller observation space is not enough. |
| Trial selector | No linearity, continuity or measurability of $h\mapsto v_h$ is needed. No integral or limit of that selector occurs. |
| Noncommuting operators | Correct. Neither $CD=DC$ nor commutation of the static generator with the physical transfer is used. |
| Fine-residual estimate | Correctly requires an inequality for every test vector $w\in\mathcal H$, not only those vectors lying wholly in $(I-C)\mathcal H$. |
| Refinement | Correct. Finite-cutoff invertibility is separated from a uniform bound on $K_\ell=(a_\ell+d_\ell)/(1-\rho_\ell)$ at the prescribed physical lag. |

### Strict inverse proof

For bounded $0\le D\le I$, define

$$
\|z\|_{D,*}=\inf\{A:|\langle z,w\rangle|\le A\|D^{1/2}w\|\text{ for all }w\in\mathcal H\}.
$$

If this is finite, pairing with $w\in\ker D$ first gives $z\perp\ker D$. The functional on $\operatorname{Ran}D^{1/2}$ defined by $D^{1/2}w\mapsto\langle z,w\rangle$ is well defined and bounded. Extending it to the closure of that range yields its unique representing vector $q\perp\ker D$. Pairing back against every $w$ gives $D^{1/2}q=z$. Conversely any such $q$ gives the inequality. Its least norm is exactly the norm of the strict inverse $D^{-1/2}z$.

This proves both the range condition and the spectral condition in INTERFACE (2). It does not replace actual range inclusion by closure inclusion or assume that the inverse is bounded on all of $\mathcal H$.

At a fixed finite Wilson cutoff the centered physical transfer has norm strictly less than one: compactness isolates its simple positive vacuum eigenvalue, and centering removes that eigenspace. Hence $D_k$ is bounded below there. This supplies no lower bound uniform in cutoff or coupling, as the text expressly states.

### The residual argument and dense sources

For each admitted normalized retained $h$, write $h=Cr_h+(I-C)r_h+y_h$. For every $w\in\mathcal H$,

$$
|\langle h,w\rangle|
\le\rho\|Cw\|+(a+d)\|D^{1/2}w\|.
$$

The right side is independent of the chosen $h$ and trial. Taking the supremum over the retained unit sphere gives the claimed estimate. A norm-dense retained linear class has the same supremum after normalization, so no convergence of its trials is necessary. In particular, the proof never applies $C$ inside $L_\nu$ and never compares $D$ with $CDC$ during this step.

Density remains a hypothesis about the chosen source class. For example, conditional expectations of a dense full-space class have dense span in $C\mathcal H$, but need not be smooth. The theorem does not assert otherwise. At fixed cutoff exact Poisson solutions can handle nonsmooth $L^2$ sources using the operator domain; an explicit uniform estimate must still cover the chosen full retained class.

For a real operator, the real conclusion extends to complex functions by adding the two squared inequalities for their real and imaginary parts. This introduces no factor of $\sqrt2$.

The combined cost is also correct. Since $h=Ch$,

$$
y_h+(I-C)r_h=Cy_h=h-Cr_h.
$$

Its strict dual norm may be controlled directly, including cancellations unavailable to the split estimate. This does not say that projecting $y_h$ preserves its original dual cost.

## 3. Full form, compression, and exact counterexample

The conclusion

$$
\|Cw\|\le K\|D^{1/2}w\|\qquad(\text{all }w)
$$

is exactly $C\le K^2D$ because $C$ is an orthogonal projection. By the strict dual characterization it is equivalent to

$$
C\mathcal H\subset\operatorname{Ran}D^{1/2},
\qquad\|D^{-1/2}C\|\le K.
$$

No commutation is involved. If $D^{-1}$ is bounded, the optimal squared constant is $\|CD^{-1}C\|$ on the retained space. For nonzero retained range, $D\le I$ forces $K\ge1$.

Restricting the all-vector inequality to $u=Cu$ gives the retained compression bound. Positivity of $S_1^k$ justifies passing from its quadratic form to

$$
\|CS_1^kC\|_{C\mathcal H\to C\mathcal H}\le1-K^{-2}.
$$

The reverse implication is false. At the deposited value $\varepsilon=1/16$, an independent Python `fractions.Fraction` calculation gives exactly

$$
D=\frac1{32}\begin{pmatrix}17&-15\\-15&17\end{pmatrix},
\qquad
D^{-1}=\frac12\begin{pmatrix}17&15\\15&17\end{pmatrix},
\qquad C=\operatorname{diag}(1,0).
$$

| Exact check | Result |
|---|---|
| Eigenvalues of $D$ | $1/16,1$ |
| Retained compression $CDC$ | $17C/32$ |
| Inverse compression $CD^{-1}C$ | $17C/2$ |
| Best squared constant testing only the pure fine range | $32/17$ |
| Best squared constant for $\|(I-C)w\|^2\le F^2\langle w,Dw\rangle$ on all vectors | $17/2$ |
| $w=(1,1)$ | Fine norm squared $1$, total energy $1/8$; the pure-fine constant fails because $(32/17)(1/8)=4/17<1$. |
| $y=(1,-1)$ versus $Cy$ | Strict dual costs squared are $2$ and $17/2$, respectively; projection increases cost. |

These exact comparisons verify the claimed distinction and two related failure modes without replaying the larger suite. The finite-dimensional Schur-complement calculation is also valid: minimizing over the fine variable gives $A-BE^{-1}B^*$, and this is the inverse of the retained block of $D^{-1}$. The deposit correctly restricts that displayed inverse calculation to a finite-dimensional strictly positive block matrix.

## 4. Current cost and physical-time normalization

The source identity is

$$
\langle w,L_\nu v\rangle
=\tfrac12\mathbb E[(w(X)-w(Y))J_v],
\qquad
\mathcal E_1(w)=\tfrac12\mathbb E|w(X)-w(Y)|^2.
$$

Cauchy–Schwarz therefore gives the dual norm squared bounded by $\tfrac12\mathbb E J_v^2$, with no additional factor of two. The pinned raw-current computation gives

$$
\tfrac12\mathbb E J_v^2=A_v+I_v+\beta R_v,
\qquad 0\le R_v\le B_v.
$$

The mixed term uses the unprojected common-frame component lift, as required. Its positivity and the equal endpoint second moments also give $\beta R_v\le A_v+I_v$, hence the score-only bound $\tfrac12\mathbb E J_v^2\le2(A_v+I_v)$.

The sharper scalar clock inequality

$$
\frac1{1-s^k}\le1-\frac1k+\frac1{k(1-s)}
\qquad(0\le s<1)
$$

is correct. Its spectral application uses only $S_1$, not simultaneous diagonalization with $C$ or $L_\nu$. Thus

$$
\|L_\nu v\|_{D_k,*}^2
\le A_v+\frac{I_v+\beta R_v}{k}
\le A_v+\frac{\min\{I_v+\beta B_v,A_v+2I_v\}}{k}.
$$

For $v=L_\nu^{-1}h$, $A_v=\|h\|^2$. Taking the supremum on the original full retained unit sphere yields exactly

$$
T_k=\frac1k\|\mathsf H_{\rm raw}^{1/2}\nabla L_\nu^{-1}C\|^2,
\qquad
\|D_k^{-1/2}C\|^2\le1+\frac1k+2T_k.
$$

A separate uniform $\beta B_v/k$ estimate is not required for this score-only sufficient route. The alternative $M_k$ budget and the identity $\mathcal A^*\mathcal A=CL_\nu^{-1}C$ are consistent. The squared norm of the combined score-plus-gradient map need not equal the sum of the two separate operator norms, as CURRENT_COST explicitly notes.

### The fixed-cutoff extension is legitimate

For the actual smooth positive finite-cutoff vacuum, the centered weighted Laplacian has a bounded inverse. If $h_n\to h$ in centered invariant $L^2$ and $v_n=L_\nu^{-1}h_n$, then $v_n\to v$ in the generator graph norm and $\nabla v_n\to\nabla v$ in $L^2$. At fixed finite link number, the raw score matrix is bounded. The endpoint divergence decomposes as $b_x=h(X)-z_v$, with the centered temporal score satisfying

$$
\|z_v\|_{L^2(p)}^2=I_v\le\beta^2 |E|\,\|\nabla v\|_{L^2(\nu)}^2.
$$

Consequently the endpoint currents converge in $L^2(p)$, and their pairing identity extends to all $L^2$ test functions. Smooth approximation can be performed in the full invariant space; it need not assert that $C$ preserves smoothness. These constants can depend on cutoff and coupling, so this extension gives no uniform score estimate. This supplies a direct justification for the admissible extension stipulated in CURRENT_COST line 77.

## 5. Handoff boundary

The requested read-back can affirm the strict inverse-domain condition, the all-source quantifier, the conditional dense-core extension, and the stronger form $C\le K^2D_k$. It should preserve the distinction between the original two-cluster $P_C$ and the new full $P_1$ observation, and between a sufficient raw-current budget and a necessary physical-gap condition.

The next substantive input is still an actual uniform full-$P_1$ trial/cost family, including the fine residual for approximate trials, or a uniform $T_{k_\ell}$ estimate for exact Poisson solutions in the actual regulator-dependent vacuum. Neither finite-cutoff inverses nor a fixed list of retained sources supplies that input. No additional analytic correction was found in the requested interface scope.

## 6. Read-back hashes

| Pinned file | SHA-256 | Bytes |
|---|---|---:|
| `INTERFACE.md` | `d4b8adf8303ed82dba1b282127ee5b2aba84919c5b687fee4c3a9bc8fe968f12` | 11291 |
| `CURRENT_COST.md` | `f44fdc0630ab6a97578b79438ea6e45812bb870eefcb5c7a1bde9cffd56698d5` | 12549 |
| `sources.json` | `576284a757f9a209bc07e4fe689cae05b603140c3c17da1ecf1dcd83bc9bd30d` | 10074 |

The only fresh execution beyond source reads/hashes was the bounded exact-rational $2\times2$ calculation recorded in §3. All five explicit predicates in that calculation passed. The result is an independent check of the displayed algebra on shared inputs, not independent Wilson data or external peer review.
