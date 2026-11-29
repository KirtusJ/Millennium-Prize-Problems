# Continuation: source-normalized scores and the weighted-fibre question

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver; checks on 29 November UTC. B4 and delegated reviewers share one ChatGPT model family and runtime. These are internal analytic reviews and stated exact controls, not external referee reports or independent empirical validation.

This continuation separates three questions: what a raw score costs on an arbitrary unit direction, what it costs on the Poisson solution of a normalized source, and what the weighted prediction criterion actually requires. The new G4 cycle result supplies an upper bound for the second question while B4's antipodal example gives a quadratic lower bound for the first. They are compatible.

## Results and dispositions

| Contribution | Pinned source and disposition | Boundary |
|---|---|---|
| [All-source fundamental-cycle review](cycle-review.md) | G4 PR44 at c4c8478e5489b827c7e6214de20068e5ef56fd18. Verified within scope, including the source norm, radial domain and physical inverse consequence. | One four-link cycle, not the coupled cubic lattice. Numerical records were inspected; the quadrature suite was not rerun. |
| [Cubic columns and fixed-frame review](columns-review.md) | Same G4 pin. Verified within the stated anisotropic region; the matched endpoint certificate and universal scalar bounds were replayed exactly. | The matched temporal coupling with small spatial coupling is not the isotropic match. The isotropic prescribed-frame average does not control an arbitrary selected direction. |
| [Cut-locus and route-scope audit](route-scope.md) | Z4 PR36 at 19cc693746250bbfdd99dea6fca9898594ab4da6, against Proposition 3.7 at ee8310f5788bb20410b283830eff58d09f01be51. The rotor shortcut fails; the broader route/gate obstruction is not established. | The actual nonlinear fibre weight, full-Wilson bad-set probability and killed-return estimate remain open. |
| [A sufficient derivative criterion](source-derivative-criterion.md) | B4 derivation from the reviewed raw-score, Bochner and current identities; checked by the supervisor and a delegated reviewer. | The implication is proved. Its uniform full-isotropic derivative hypothesis is open. |
| [Full retained-source interface review](a4-interface-review.md) | A4 PR45 at 7ba05d171f6005f27c3c71cff1648addc669b46a. Verified within the requested inverse-domain and all-source scope. | The implication does not supply the actual uniform trial family or raw-score budget. The larger control suite was not rerun. |

## 1. The cycle has both quadratic raw curvature and all-source control

Let
$$
B_\beta=\frac{90\pi}{4}\frac{\beta}{\sqrt{\max(1,\beta)}}.
$$

G4's actual-vacuum radial proof gives
$$
I(F)=\mathbb E_\nu J_X(\nabla L_\nu^{-1}F)
\le B_\beta\|F\|_\nu^2
$$
for every centered invariant square-integrable source on the fundamental cycle. The flux equation uses the full-manifold, regular zero-flux realization of the slice generator. No uniform static inverse bound is inserted as a premise.

At the same time, B4's antipodal unit direction has a positive quadratic raw coefficient and zero orbit-effective score. Smooth invariant gradients vanish at that singular point; thin regular-shell trials can still have quadratic cost per unit gradient energy. Their source norms account for the difference.

As an immediate consequence of G4's all-source inverse estimate,
$$
\|S^k\|_{L^2_0(\nu)\cap\mathrm{Inv}}
\le\left(1-\frac{1}{2(1+B_\beta)}\right)^k,
\qquad k\ge1.
$$
Thus the same example has a quantitative physical contraction on the complete invariant source space. This corollary concerns the cycle only and makes no claim about a continuum theory.

## 2. The cubic estimate reaches a small-spatial-coupling region

At temporal coupling $b=3.493705679$ and $0\le s\le1/200$, G4's full cubic comparison gives, uniformly in spatial side $N\ge5$,
$$
\|S^k\|\le(200/201)^k,\qquad P_*\le427.4497552,
$$
$$
J_x(v)\le408.6319701\,b\,|v|^2,
\qquad
I(F)\le174669.636\,b\,\|F\|_\nu^2.
$$

The final coefficient is rounded upward from the product of two rational certificate bounds. The pointwise tangent estimate legitimately permits source-selected directions in this region. The simpler coefficient $24b$ belongs to a smaller universal region and is not substituted at $s=1/200$.

At isotropy the proved $7\beta/2$ statement instead bounds the vacuum average in a prescribed body frame. The conditional amplitude estimate charges one half the squared derivative of the amplitude. General direction selection on the active block still needs control. The realizable-exterior lower bound rules out the stated worst-case column contraction at the isotropic match; it does not rule out physical vacuum contraction.

The [bounded checker](columns-check.py) and [its result](columns-check.json) preserve the exact endpoint replay. With the pinned object present, a replay from the repository root uses a fresh output path:

~~~sh
python -B yang-mills/joint-refinement/temporal-score-covariance/continuation-review/columns-check.py --repository . --output /tmp/b4-columns-replay.json
~~~

The runner rejects optimized Python because the pinned certificate routines require their assertions. No new Wilson Monte Carlo, cycle quadrature, geometry suite, shape trial or Lean run was performed for this review.

## 3. A derivative target with the physical endpoint made explicit

For the actual full isotropic Wilson vacuum and every centered retained source $F=CF$, put $u=L_\nu^{-1}F$ and
$$
\mathcal D_2(u)=\sum_{i,j}\|X_iX_ju\|_\nu^2
=\|\operatorname{Hess}u\|_\nu^2+2\|\nabla u\|_\nu^2.
$$

The exact Fisher and weighted Bochner identities imply
$$
\|F\|_\nu^2+2I(F)
\le\mathcal D_2(u)+18\beta\|\nabla u\|_\nu^2.
$$

Consequently, the still-unproved uniform estimate
$$
\mathcal D_2(L_\nu^{-1}F)+18\beta\|\nabla L_\nu^{-1}F\|_\nu^2
\le C_*k\,\|F\|_\nu^2
$$
for the entire retained source class would imply
$$
\langle F,(I-S^k)^{-1}F\rangle_\nu\le(1+C_*)\|F\|_\nu^2,
\qquad
\mathcal E_k(w)\ge\frac{\|Cw\|_\nu^2}{1+C_*}.
$$

The [complete derivation](source-derivative-criterion.md) tracks the current factor and the clock cancellation. It assumes no commutation of C and S. The coefficient must remain controlled at the specified physical lag along refinement. This is a sufficient target, not a result proved by the prescribed-frame average or by one polynomial trial.

## 4. What the withdrawal establishes

Z4's rotor identity is sound and rules out its proposed global linear vacuum-Hessian shortcut. The weighted Proposition 3.7 has weaker, direction-dependent requirements and explicitly permits coupling growth beyond that shortcut. Its actual fibre inequality remains open.

The gauge-integrated Fisher formula also has a temporal term with only a one-sided upper bound. In B4's fundamental cycle, that term is exactly
$$
-\mathbb E\operatorname{Hess}_x\log\Lambda_\beta(v,v)
=-H_{\rm raw}(v,v)+\beta D_\beta.
$$
It cancels positive quadratic vacuum curvature while the observed score is zero.

The asserted gate obstruction needs an actual Wilson probability and dependence estimate. A divergent expected count does not establish that any bad site occurs with high probability, and a union-bound upper estimate becoming vacuous is not a probability lower bound. The [route audit](route-scope.md) preserves the valid rotor result and records the missing implications, including an explicit normalized one-plaquette comparison. It does not require Z4 to keep working on a withdrawn construction.

## 5. A4's full-source interface retains the necessary domains

The [PR45 review](a4-interface-review.md) confirms the strict energy-dual domain, including the kernel condition and actual range of $D_k^{1/2}$, and the uniform quantifier over the full retained unit sphere. A genuinely dense retained class suffices. No commutation or linear/measurable trial selector is assumed.

The conclusion is the full form $C\le K^2D_k$. A retained compression gap alone is weaker. The exact two-dimensional control with $\varepsilon=1/16$ gives $CDC=17C/32$ but $CD^{-1}C=17C/2$; projecting a trial can increase its inverse-energy cost. The fine-residual substitute must hold for all test vectors, including mixed retained/fine vectors.

The source-only current target is
$$
T_k=k^{-1}\|\mathsf H_{\rm raw}^{1/2}\nabla L_\nu^{-1}C\|^2,
\qquad
\|D_k^{-1/2}C\|^2\le1+1/k+2T_k.
$$
A separate $\beta B$ estimate is not needed for this sufficient score-only route. The derivative criterion above is one stronger possible means of bounding the actual selected-field cost; it is not asserted to be necessary.

## Evidence boundary

The cycle and column results are G4 constructions at the cited pin; B4's contribution is the scoped review, the physical contraction corollary, the exact cancellation and quantifier audit, and the stated derivative criterion. The proof records distinguish analytic derivations, fresh bounded arithmetic, and shared numerical outputs.

The separate plaquette-family improvements in PR44, the later external Wilson-loop RG material, and its continuum claims are not covered by these PR44 reviews. Source-normalized control on the full isotropic retained class, suitable refinement behavior and continuum identification remain open.

## Subsequent current construction

The [gauge-conditioned current note](../gauge-conditioned-current/README.md) completes the distinct-current construction left open in the original score identities. It conditions the whole current and optimizes its exact cost over divergence-feasible fields, with weak domains and semidefinite limits specified. Its full-P₁ uniform source budget remains open. The derivative criterion above remains sufficient, and the new comparison recovers its coefficient when that stronger hypothesis holds.
