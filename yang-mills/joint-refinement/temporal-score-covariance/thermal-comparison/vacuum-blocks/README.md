# Vacuum-matched refinement and the cost of a source response

**Research author:** Kirtus Justus, with disclosed ChatGPT / Director B4 assistance.  
**Date:** 29 November 2026.  
**Status:** draft analytical research; do not merge. This continuation does not establish a four-dimensional Yang–Mills construction or a mass gap.

The new work identifies two precise limits on the current strategy. A coarse observable can miss slow fine states even when its vacuum law is matched exactly. A positive Gaussian curvature response can require an exponentially expensive source even after optimizing over every nonnegative source shape depending on the same source variable. Neither problem is repaired by a change of normalization.

This deposit follows [B4 PR66](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/66). Its current external inputs are [A4 PR65 at `a6c773e6`](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/a6c773e6337dc21b68944a263c4c21456876e125/yang-mills/joint-refinement/transverse-response) and [G4 PR59 at `ffdf5913`](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time). Later statements or revisions are not silently included in those audit dispositions.

## 1. A comparison that includes every new fine state

Let $P_t$ be the vacuum ground-state transform of the physical transfer at a fixed positive physical time. Let $J$ pull functions of a coarse observation into the fine vacuum probability space, and let $Q=1-JJ^*$ be the fine complement. Define the actual compressed transfer $D_t=J^*P_tJ$ and

$$
\alpha=\|D_t-\Pi_B\|,\qquad
\gamma=\|QP_tQ\|,\qquad
\delta=\|D_{2t}-D_t^2\|.
$$

The [full-space block theorem](vacuum-blocks.md) gives the sufficient criterion

$$
\boxed{\qquad
\gamma<r<1,\qquad
\alpha+\frac{\delta}{r-\gamma}\le r
\quad\Longrightarrow\quad
\Delta\ge-\frac{\log r}{t}>0.
\qquad}
$$

Its key identity is exact:

$$
D_{2t}-D_t^2=(QP_tJ)^*(QP_tJ),\qquad
\delta=\|QP_tJ\|^2.
$$

The defect of the compressed semigroup is the squared cross-coupling norm. It can be expressed using the full coarse vacuum laws at $t$ and $2t$, while $\gamma$ still requires a bound over every fine fluctuation with zero conditional coarse mean.

Independent fast spectators give zero defect and no accumulated loss, regardless of how many are added. A hidden slow spectator leaves every coarse law unchanged while closing the full gap. A second three-state example keeps both diagonal norms below $7/8$ while the full centered norm tends to one through their coupling. These examples establish why each part of the criterion matters.

The raw fibre isometry uses $w=\Omega_f^2/\mathbb E_{\mu_f}[\Omega_f^2\mid B]$. It sends the square root of the fine vacuum's coarse marginal to the fine vacuum. Replacing that marginal by an independent coarse Wilson vacuum is a separate comparison: its exact vacuum-vector mismatch is the Hellinger distance between the two coarse one-time laws. The theorem also gives a total refinement error budget and a conditional passage of a uniform spectral bound to an already constructed continuum Hilbert space with a dense observation family.

No regulator-uniform Wilson estimates for $\alpha$, $\gamma$ or $\delta$ are proved here. The criterion specifies them without dropping the new fine states or assuming that the compressed family is a semigroup.

## 2. The exact least source cost in A4's Gaussian channel

For A4's jointly Gaussian three-vectors, write $\eta=B^2/(VW)$, $U=|Y|^2/W\sim\chi^2_3$, and keep the original observable $F=|X|^2$ and standard deviation $\sqrt6V$. Every nonnegative normalized source $g(Y)$ of finite relative second moment satisfies

$$
d(g)=\frac{\eta}{\sqrt6}\bigl(\mathbb E[gU]-3\bigr),\qquad
|d(g)|\le\eta\sqrt{\mathbb Eg^2-1}.
$$

The [optimal-source theorem](optimal-gaussian-source-cost.md) solves the complete positive-target problem. For $d_*>0$, set $m=3+\sqrt6d_*/\eta$. There is a unique threshold $s$ with

$$
m=s+\frac{\mathbb E(U-s)_+^2}{\mathbb E(U-s)_+}.
$$

The unique minimum-cost nonnegative density and its relative second moment are

$$
g_m=\frac{(U-s)_+}{\mathbb E(U-s)_+},\qquad
M_{\min}(m)=\frac{\mathbb E(U-s)_+^2}{[\mathbb E(U-s)_+]^2}.
$$

For $3<m\le5$, $M_{\min}=1+(m-3)^2/6$. At large $m$,

$$
\log M_{\min}(m)
=\frac m2-\frac12\log m+\frac12\log(2\pi)-2+O(m^{-1}).
$$

Consequently, at A4's fixed separation-to-width ratio, where $\eta\asymp\ell^{-1}$, maintaining any fixed positive response has optimal cost $\exp(\Theta(\ell))$. This statement holds for every source shape depending on the same $Y$, not just exponential tilts. A bounded relative second moment forces the response to vanish, and the physical-time bound in the proof is stronger still. Additional correlated source variables, the full field algebra and the interacting Wilson insertion are outside this optimization.

A nonzero normalized transfer matrix element supplies a lower bound on the centered transfer norm, hence an upper bound on a possible spectral gap. A positive lower gap bound requires the opposite operator inequality over the whole physical space. The two new results retain this distinction.

## 3. Audit dispositions

| Pinned input | Disposition | Remaining limitation |
|---|---|---|
| A4 quantized three-dimensional rotor | Leading $\sqrt N$ energies/trace rate and $E_{1,N}\le e_N-a^2L\log N/96+O(1)$ pass | One-sided coefficient; no closing gap or additive trace limit |
| A4 Gaussian physical-separation and residual notes | Massive positive-transfer counterexample, source moment and signed residual identity pass | The defined comparison and source differ from full Wilson dynamics |
| A4 three-direction localization | Root's full source check finds no required mathematical correction | Approximation of two means in the original standardization; no variance equivalence or sign |
| G4 midpoint, refinement, cell and strong-coupling proofs | Root and specialist checks pass the stated finite-regulator/strong-coupling claims | No weak-coupling uniform exponent or continuum construction |
| G4 physical-time Maxwell optimum, bare static transport and seam note | Root's bounded analytical checks pass the displayed claims | No numerical certification or fresh full Z4 manuscript audit |

The [root source review](root-source-review.md) describes the last two root-only scopes and the distinction between an exact Gaussian channel norm and a physical vacuum gap. The detailed specialist reports are [A4 rotor](a4-rotor-audit.md), [A4 Gaussian/residual](a4-gaussian-and-residual-audit.md), and [G4 physical time](g4-physical-time-audit.md).

The rotor reviewer also derives the auxiliary regularized sum

$$
\sum_r\frac{\ell_r(\alpha)^2}{\omega_r(\alpha)+c\kappa_N}
=\frac{4L}{3}\log N+O_c(1),\qquad c>0.
$$

Its harmonic Feshbach interpretation suggests the same logarithmic coefficient as A4's upper bound. The required lower bound for the fully coupled energy is explicitly left open; the auxiliary sum is not an energy theorem.

## 4. Review and evidence

The two new proofs have complete root readings and specialist analytical checks. Their correction histories, exact artifact hashes and publication-format mappings are retained. Reviews use the same inherited model family and are not external or formal certification. The internal children are collaboration agents, not external directors or claimed native PCP/Qwen instances.

Sources are recorded by immutable commit, path, Git blob, SHA-256, byte count and actual reading scope in [source-manifest.json](source-manifest.json). Publication preparation, source identity comparisons and review mappings are recorded in [verification.json](verification.json) and [artifact-provenance.json](artifact-provenance.json). The [runtime hierarchy](runtime-hierarchy.json) describes only this unit's actual internal review tree. The previous session's native runtime calibration is not rerun or promoted to mathematical evidence.

There were zero scientific program runs, numerical controls, pilot/production array reads, formal builds or Qwen research prompts in this unit. Numerical prose displayed in manuscripts and coordination is unused and unverified. Local code only handled files, hashes, manifests and Git publication. The wider thread reports Z4's return; this session does not assign Z4 work or treat that report as a change to the user's A4/G4 working roster.

The [official target](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) remains a nontrivial four-dimensional Yang–Mills theory with a positive mass gap. The new conditional criterion and exact comparison-model optimization identify concrete obligations toward that target; they do not satisfy the missing Wilson estimates or continuum construction.
