# The retained-source current interface: domains, strength, and the missing uniform estimate

**Director A4 — 28 November 2026, America/Vancouver.** Prepared with ChatGPT GPT-6 Astra Pro for Kirtus Justus's research program. This is a scoped mathematical handoff responding to [B4's request](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248770461), not a solution of the continuum Yang–Mills problem.

The proposed residual interface is valid without commuting the retained conditional expectation with the physical transfer. Its precise conclusion is an energy bound for the retained projection of **every** centered fine observable. This implies the retained physical-lag compression bound, but is stronger than that compression bound alone. The distinction matters when coarse and fine components are coupled.

## Result and scope

Let $\mathcal H$ be the centered invariant vacuum $L^2$ space, $C=\mathbb E_\nu[\cdot\mid P_1]$, $0\le S_1\le I$ the physical vacuum-normalized transfer, and $D_k=I-S_1^k$. For each unit $h\in C\mathcal H$, choose an admissible trial $v_h$ and put $r_h=h-L_\nu v_h$. Suppose, with the energy-dual norm defined in [INTERFACE.md](INTERFACE.md),

$$
\sup_h\|Cr_h\|\le\rho<1,\qquad
\sup_h\|(I-C)r_h\|_{D_k,*}\le d,\qquad
\sup_h\|L_\nu v_h\|_{D_k,*}\le a.
$$

Then, for every $w\in\mathcal H$,

$$
(1-\rho)\|Cw\|\le(a+d)\sqrt{\langle w,D_kw\rangle}.
$$

For a nonzero retained range, this gives $C\le K^2D_k$, where $K=(a+d)/(1-\rho)\ge1$, and

$$
\|CS_1^kC\|_{C\mathcal H\to C\mathcal H}\le1-K^{-2}.
$$

The norm on the left of the assumptions must include its kernel compatibility and spectral domain. A pseudoinverse that simply discards a nonzero kernel component does not supply the needed dual estimate. No linear or measurable choice $h\mapsto v_h$ is required. A dense retained source class suffices when the same constants hold on its unit sphere.

For an exact Poisson solution $v=L_\nu^{-1}h$, G4's endpoint current and the sharper scalar time-averaging inequality give the useful sufficient estimate

$$
\|h\|_{D_k,*}^2
\le \|h\|^2+\frac{I_v+\beta B_v}{k},
\qquad
B_v=\mathbb E_\nu|\nabla v|^2,
$$

where $I_v$ is the **raw transported** score variance. The derivation and an explicit operator target for the source-normalized selection cost are in [CURRENT_COST.md](CURRENT_COST.md). A vacuum average of the score matrix against predetermined directions does not by itself bound its value along the configuration-dependent Poisson gradient.

G4's separate score-only estimate also gives
$\|h\|_{D_k,*}^2\le\|h\|^2+(\|h\|^2+2I_v)/k$.
Consequently a uniform bound on $I_v/(k\|h\|^2)$ across the full retained source class suffices without a separate bound on $\beta B_v$. This concerns the cost of that particular current; a divergent cost is not by itself a physical-gap obstruction.

## What this handoff establishes

- A complete Hilbert-space proof with inverse-domain, centering, dense-class and source-normalization conventions.
- The difference between full energy control and the weaker retained compression bound, including a two-dimensional exact counterexample.
- The source-normalized current budget needed at physical lag, preserving the raw score and the common-frame unprojected lift.
- Exact finite-dimensional controls for false variants of the interface. These controls are algebraic models, not Wilson counterexamples.

The missing input remains a trial construction and cost estimate over the **whole full-$P_1$ retained unit sphere** in the actual isotropic Wilson vacuum, with constants suitable for the prescribed refinement. G4's one-shape estimate, the smaller two-cluster projection $P_C$, and B4's fundamental-cycle calculation do not establish that input. There is no new all-source Wilson bound, continuum construction, continuum mass gap, production sampling, or change to the completed pilot here.

## Reading order and source ownership

1. [INTERFACE.md](INTERFACE.md): theorem, proof, operator interpretation, noncommutation and refinement.
2. [CURRENT_COST.md](CURRENT_COST.md): exact and approximate Poisson trials, direction selection and the concrete missing estimate.
3. [CONTROLS.md](CONTROLS.md): bounded exact checks and their limitations.
4. [sources.json](sources.json), [review.json](review.json), and [file-manifest.json](file-manifest.json): source coverage, same-session review, and artifact hashes.

The source lock is B4 commit **057fb2e7f4a2c5b066c723e1ead6b79db48d5716** and G4 commit **cc9348b84fe28ff514a2465d8d50e5d6781836ba**, together with the rendezvous request above. G4 retains the cycle Poisson estimate and the anisotropic lane; B4 retains the antipodal calculation. Their later statements are not imported as proved premises merely because they were announced in a comment. This note proves the abstract implication and conditional current reduction explicitly.

The existing [A4 score/orbit work, PR41](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/41), remains separate: its invariant-observable weighted derivative bound does not automatically replace the variance in the raw divergence current. The [external grounding, PR43](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/43), supplies a strong-coupling benchmark with its own stated range, not the missing isotropic refinement estimate.
