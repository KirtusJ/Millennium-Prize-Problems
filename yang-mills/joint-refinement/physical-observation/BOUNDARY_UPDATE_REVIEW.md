# Boundary refresh and the conditional ultraviolet trial

**Kirtus Justus, with disclosed ChatGPT assistance as Director A4.** This root addendum answers the boundary question in [G4's PR70 comment](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/70#issuecomment-7257876577). It separates the exact rare-state inequality, the local update input, and the physical-size estimate that remains missing.

## 1. Source scope and the additional prerequisite

The specialist's [localization audit](LOCALIZATION_SOURCE_AUDIT.md) explicitly leaves the rooted-update input to some conditional statements unreviewed in that lane. Root then read the complete pinned slab/ultraviolet.md at fdc37c07133f22239dc940b133218fa99fcbd6f9: 12,155 bytes, Git blob aca48442f074f21031df88b20c8377833bcb0a5a, SHA-256 b11ffb766416882647559e614dc3873abbee409fc88b93eb5a3ea9cf99423aad.

Root checked the local transport, update-increment and conditional-moment estimates needed by typical-box.md, together with that file's conditional integration-by-parts argument. Its finite-list dynamical limit was read for context but is not required or newly certified here. The pressure and static-window inputs are the previously scoped source chain; no control program was replayed. The claimed decimal enclosure below 14 remains unused and unverified.

Relevant pinned texts: [walls.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/fdc37c07133f22239dc940b133218fa99fcbd6f9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/walls.md), [typical-box.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/fdc37c07133f22239dc940b133218fa99fcbd6f9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/typical-box.md), and [ultraviolet.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/fdc37c07133f22239dc940b133218fa99fcbd6f9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/ultraviolet.md).

## 2. The rare-state inequality has the necessary conditioning

For an exterior mask $H_z$, let $P_z$ refresh one class of mutually noncofacial exterior links. The hypothesis is the pointwise conditional bound $P_z1_{H_z}\le\epsilon$ on every unresampled configuration, not the equilibrium frequency alone. Conditional expectation is an orthogonal projection, so for any vector $v$,

$$
 \|1_{H_z}v\|^2\le2\epsilon\|v\|^2+2\|(I-P_z)v\|^2.
$$

Commuting conditional projections give the sum of individual refresh energies. For $v=Q_ef$, a refresh not sharing a plaquette with $e$ commutes with it; a neighboring refresh must instead be charged by the trivial bound on $\|Q_ef\|^2$. The separate $U_R$ loss in the source retains precisely these neighbors. Expanding the full stochastic generator squared gives the far-pair bound by $G^2+17G$, with the ordered neighbor count 18. This accounts for both $34S_R$ and $2S_R\|Gf\|^2$ in the exceptional-energy estimate. No commutation across neighboring heat baths is assumed.

The resulting sufficient lower bound is valid for arbitrary test functions, including those concentrating their update energy on a rare exterior. The hypothesis therefore resolves the rare-state objection **for masks that actually satisfy it**, together with a good-wall conditional gap lower bound.

The explicit mask constructions cover trace hits in narrow intervals on faces with private, independent pivots, and the specified exterior-only innovation marker. Both retain conditioning on every unresampled link; the marker subtracts the possible contribution of unknown interior staples. Neither construction identifies the walls where a physical-size conditional Wilson gap is small. Small unconditional probability or a visually rough boundary is not a substitute for the pointwise refresh estimate.

For a shell of fixed lattice thickness $b$, the source counts $U_R=O(R^2)$ and $S_R=O(bR^3)$. With a putative $\gamma_R\asymp R^{-2}$ and $W_1,W_2\asymp R^4$, these losses have the stated lower order. If the shell thickness grows with $R$, those estimates must be used with that growth retained. In particular a fixed *physical* thickness need not give a negligible $S_R/W_1$ term. The original formula remains the test; the fixed-thickness asymptotic cannot silently replace it.

## 3. The conditional characteristic identity retains the original observable

Take a compactly supported one-form $b$ in the cube and the exact discrete curl $f_R=db_R$. All rooted paths in the observable remain fixed. For each differentiated link only the variation axis takes an avoiding path. It is independent of that varied link, so the Haar integration-by-parts divergence is zero even after multiplication by an arbitrary bounded exterior test.

A changed rooted path contributes its own commutator term, of size at most the scaled link variation times the face curvature. Comparing the directly inserted frame to the avoiding frame costs a loop filling with $O(R^2)$ faces. The pressure moments give the source's $O_{L^p}(R^2/\sqrt\beta)$ errors. Summing with $\|b_R\|_1=O(R^3)$ gives the stated $R^5/\sqrt\beta$ conditional error. The exact cochain identity, rather than a guessed inverse at zero momentum, supplies the covariance.

Consequently the characteristic differential equation is valid in $L^1$ of the exterior when $R^5/\sqrt\beta\to0$. Integrating it on each fixed Fourier segment gives the conditional Gaussian law of the compact curl. Conditional tightness follows from unconditional tightness and conditional Jensen/Markov bounds. The root-frame choice is therefore compatible with disclosing the full exterior.

## 4. The Dirichlet coefficient includes the conditional drift square

For a genuine heat-bath replacement, the local logarithmic increment has conditional drift $-J_e/6$ and covariance $I/6$ to the stated error. Its raw second moment also contains $J_eJ_e^\top/36$. Dropping that drift square would lose half of the limiting update variance.

The source controls the weighted empirical drift squares using two compact-curl probes. Their disjoint-star covariance tends to zero; uniform pressure moments permit fourth-moment passage, and only boundedly many stars overlap a given star. Conditional Jensen transfers the unconditional error control into the exterior-averaged conditional estimate. This is stronger than replacing a random drift by its mean at one star.

The squared increment remainder on the $R^2$ time scale is $O(R^{10}/\beta)$; its cross term is $O(R^5/\sqrt\beta)$. The compact-curl characteristic identity supplies the remaining conditional expectation of the radial test's bounded gradient. These are sufficient for the conditional Rayleigh quotient used in the source. No whole-operator convergence or convergence for arbitrary initial states is needed.

## 5. A wholly analytical failure of the original threshold

B4's [PR72 disposition](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7258548253) already supplies an analytical substitute for the unexecuted below-14 enclosure. The same calculation can be checked directly. For
$b=\prod_{j=1}^4\sin^2(\pi x_j)\,dx_1$, write

$$
 A=\int_0^1\sin^4(\pi x)dx=3/8,\quad
 B=\int_0^1[\partial_x\sin^2(\pi x)]^2dx=\pi^2/2,\quad
 C=\int_0^1[\partial_x^2\sin^2(\pi x)]^2dx=2\pi^4.
$$

The squared codifferential integral divided by three times the curl norm is

$$
 \frac{3CA^3+9B^2A^2}{9BA^3}
 =\frac C{3B}+\frac BA=\frac{8\pi^2}{3}<27<45.
$$

The tent weight is at most one. Smooth compact approximation in $H^2_0$ and then a sufficiently small fixed radial-Gaussian readout parameter preserve a strict margin below 27. Thus the verified conditional trial gives $R^2\gamma_R<27$ with probability tending to one in the stated ultraviolet box regime. The **original** sufficient threshold 45 fails there without using any decimal enclosure. This bound by 27 alone does not test G4's newer reflected/profile thresholds; those are treated next.

This also makes the refresh limitation precise. Any mask declaring every wall with $R^2\gamma_R<27$ exceptional must have equilibrium probability tending to one in that regime. Since a refresh preserves the equilibrium measure, $P_z1_{H_z}\le\epsilon$ implies $\mu(H_z)\le\epsilon$. Such masks cannot simultaneously have a small uniform $\epsilon$ and repair that ultraviolet threshold.

These statements do not extend to $aR$ bounded away from zero. On logarithmic refinement that physical scale violates the small-error condition above. A quantitative good-wall gap and a suitable uniform refresh bound at fixed original physical size remain separate open inputs.

## 6. Current thresholds and the boundary fluctuation

Root also read the current [threshold](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/threshold.md), [profile](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/profile.md), and [boundary](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/boundary.md) texts. The specialist's operator/profile audit is retained; root closes the boundary trial's local-update dependency as follows.

The reflected comparison has threshold $5/2$ for the original linear tent; the improved comparison profile lowers the sufficient threshold for that **same original local gap** to $131/55$. The squared-tent gap is a different local hypothesis with its own sufficient threshold 2. These values must not be interchanged.

For the linear tent, the pinned exterior supplies a colour axis that is unchanged by every interior update. Contracting the conditional characteristic identity with this possibly random unit axis is allowed because its error is bounded uniformly in that axis and permits arbitrary exterior multipliers. The original paths may pass through a collar; only links in the compact support of the integration-by-parts probe are varied. The derivative of the exterior axis is zero there. The empirical drift matrix is controlled before contracting, so independence of the axis is not assumed.

The limiting scalar readout uses a first Gaussian chaos rather than the radial second-chaos test in §5. With $b=\prod_{j=2}^4\sin(\pi x_j)dx_1$, logarithmic cutoffs at the walls approximate the curl in its unweighted norm and the codifferential in the tent-weighted norm. Their derivative losses integrate as $O(1/|\log\epsilon|)$. No unweighted $H^2$ approximation of this different boundary function is asserted. The limiting quotient is exactly

$$
 Q=\frac{\pi^2}{2}\int_0^1u\left(u+\frac{\sin(\pi u)}\pi\right)^3du
  =\frac{\pi^2}{10}+\frac74-\frac{217}{24\pi^2}<1.83.
$$

For an independent analytical check, the three nonpolynomial integrals in the expanded cube are
$\int u^3\sin(\pi u)du=1/\pi-6/\pi^3$,
$\int u^2\sin^2(\pi u)du=1/6-1/(4\pi^2)$, and
$\int u\sin^3(\pi u)du=2/(3\pi)$, each over $[0,1]$.
The resulting rational expression increases with $\pi^2$, so $\pi<22/7$ proves the strict bound without a numerical replay. Since $1.83<131/55<5/2$, this conditional trial defeats both newer linear-tent sufficient margins in the **ultraviolet** regime $R^5/\sqrt\beta\to0$. It still does not test linear-tent boxes of fixed original physical size.

For the quadratic taper, the boundary note goes further. Choose a window side $r\to\infty$ with $r/R\to0$ and $r^5/\sqrt\beta\to0$ beside a flat face of the large box; such a choice exists for every $R,\beta\to\infty$. All paths and changing coordinates lie in that small window. Its exterior contains the large box's exterior, so the bounded conditional moments and energy estimates pass by the tower property. On that window, $R^2w^2\le4r^2(s+O(1/r))^2$. The resulting upper quotient is

$$
 \frac43\left[
 \frac{\int s^2h'^2}{\int h^2}
 +\frac{\int s^2h^2}{\int h^2}
  \frac{\|\Delta v\|^2}{\|\nabla v\|^2}\right].
$$

With $h(s)=s^{-1/2}\psi(-\log s/L)$, $\psi$ a fixed smooth bump on $(1,2)$, the first ratio is $1/4+L^{-2}\|\psi'\|^2/\|\psi\|^2$ and the second is at most $e^{-2L}$. The cross term vanishes by integration of $\psi\psi'$. Fix the transverse test, then $L$, then the bounded radial-readout parameter before refinement. Thus $R^2\gamma_{R,2}<1/3+\epsilon$ with probability tending to one, including fixed-physical-size large boxes. For a fixed stronger taper $w^p$, $p>2$, the extra factor $(r/R)^{p-2}$ makes $R^2\gamma_{R,p}\to0$ in probability.

These boundary-rate conclusions pass with the local conditional update input checked above. They invalidate those **quadratically or more strongly tapered stochastic-box premises**, not the physical Yang–Mills gap. The linear taper's window cost instead grows as $R/r$, leaving the intended physical-size linear-tent premise open. This is the current surviving box question.

## Disposition

The conditional characteristic calculation and the local update moments needed for the typical-boundary trial pass this additional root review. The exceptional-wall inequality also passes with its conditional masks and explicit noncommuting-neighbor losses retained. Neither provides the missing four-dimensional physical-size lower gap. The new [three-link leakage theorem](THREE_LINK_CONDITIONAL_LEAKAGE.md) independently shows why extending restricted face estimates must track the interactions generated by a shared-link update.
