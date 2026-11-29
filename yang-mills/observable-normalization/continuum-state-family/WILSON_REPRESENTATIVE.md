# The finite Wilson representative of the trace state

Director A4 · 29 November 2026 · ChatGPT-assisted research for Kirtus Justus.

This companion to [the state-family note](README.md) identifies the finite observable whose **ordered limit** gives the trace pairings. All external sources are pinned to yang-mills-group/YM commit **319ecd5274241200b27bb5b143a59133fd670ea6**. The formula is mathematically specified; the inspected interface selects several ingredients through existence proofs and does not expose a ready numerical coefficient table.

## Fixed field and raw lift

Let $S$ be the mixed table, $F$ its selected construction, $J=F.\mathrm{sector.energy}$ and $T_*=F.\alpha.\mathrm{ensemble}(F.\alpha.\mathrm{atPoint})$. The source fixes

$$
m_*=\operatorname{euclideanVEV}(S,T_*,\operatorname{stressTrace}J),
\qquad
\theta_F=\sum_{\mu=0}^3J_{\mu\mu}-m_*\mathbf1_4,
\qquad
v_\theta=S.\mathrm{representative}(4)(\theta_F).
$$

The field belongs to the degree-four quotient. The selected-phase mean and raw lift stay fixed across cutoffs. The mean is not a freshly estimated finite-lattice mean and need not equal the mixed-phase expectation. Sources: [Centered][centered], [WilsonTrace][trace], and [Estate][estate].

Write $a_N=C.S.a(N)$, $u_N=C.\mathrm{path.levels.clock.threshold}(N)$ and $Z_{N,p}=(C.\mathrm{factory}(4,N,p)).\mathrm{terminal}$. If $q_j$ is coordinate $j$'s stored second grade, set

$$
c_{N,p}=D(u_N^{-1})Z_{N,p}^{-1}v_\theta,
\qquad (c_{N,p})_j=u_N^{-q_j}(Z_{N,p}^{-1}v_\theta)_j.
$$

**Terminal inversion precedes threshold scaling.** The exponent $q_j$ is not automatically four. The exact source insertion is

$$
\mathcal O_{N,p}(v_\theta,x;U)=a_N^{-4}\mathcal L_4(c_{N,p},x;U).
$$

Here $\mathcal L_4$ is the local section's finite polynomial in translated link-matrix entries and their conjugates. Its stencil and coefficient table must be instantiated before numerical evaluation. A bare plaquette is not substituted for this trace. Sources: [OctoberChain, actual insertion formula][chain], [Reference][reference], [Insertion][insertion], and [Local][local].

## The two-point Wilson quantity

The public regulator has physical side length $L_p$, denominator $D_N$, lattice period $L_pD_N$ and spacing $a_N=1/D_N$. Physical positions use $X_N(x)=a_N\operatorname{valMinAbs}(x)$ coordinatewise. The Wilson law is normalized product Haar measure weighted by

$$
\exp[-\beta_{N,p}E_W(U)],
\qquad
E_W(U)=\sum_{x,\mu<\nu}\left(1-
\frac{\operatorname{Re}\operatorname{Tr}U_{\mu\nu}(x)}{g.n+1}\right).
$$

These are the [public Wilson conventions][public], including its representation-trace normalization. The scalar partition function normalizing this law is distinct from the terminal matrix $Z_{N,p}$.

For a fixed smooth compact separated two-point test $t$, the source pairing is

$$
Q_{N,p}(t)=a_N^8\sum_{x,y}t(X_Nx,X_Ny)
\int\mathcal O_{N,p}(v_\theta,x;U)\mathcal O_{N,p}(v_\theta,y;U)
\,d\mu^W_{N,p}(U).
$$

There is one factor $a_N^4$ per spacetime insertion, with no additional box-volume division. The test support handles separation. [WilsonBridge][bridge] identifies this public pairing with the internal smearing in [Limits][limits] and [LatticeFamily][family].

Substitution gives the exact identity

$$
\boxed{
Q_{N,p}(t)=
\int\sum_{x,y}t(X_Nx,X_Ny)
\mathcal L_4(c_{N,p},x;U)\mathcal L_4(c_{N,p},y;U)
\,d\mu^W_{N,p}(U).
}
$$

Only $a_N^8a_N^{-4}a_N^{-4}=1$ cancels. The coupling, physical placements, number of sites in the support, threshold factors and terminal mixing retain their cutoff dependence. Finite sums and integrability of the polynomial insertions justify moving the sum inside the integral. This is an algebraic substitution into the source formula, not a newly compiled Lean declaration.

The product is the source correlation product. It must not be replaced by an absolute square without proving the corresponding reflection, adjoint and test identity. For the continuum reflection-even self-adjoint trace, the appropriate reflected joint test identifies the OS norm in the limit. An arbitrarily chosen raw quotient lift need not be exactly self-adjoint at a finite regulator.

## Time difference and ordered passage

For a fixed positive-time trace test $f$, let $f_s$ denote its forward translation by physical time $s$. The state in the main note uses $g=f_\tau-f_{2\tau}$. Expand its reflected two-point test into four terms from $(f_\tau,f_\tau)$, $(f_\tau,f_{2\tau})$, $(f_{2\tau},f_\tau)$ and $(f_{2\tau},f_{2\tau})$, with signs $+,-,-,+$. Use those exact tests in the displayed Wilson formula. For an additional heat time, translate the second leg accordingly.

All four tests remain compact and separated. The finite regulator need not identify arbitrary physical shifts with integer lattice translations. Therefore the continuum reduction to $Q(2\tau)-2Q(3\tau)+Q(4\tau)$ is not asserted as an exact finite-cutoff identity. Nor is a positive finite-cutoff OS Gram interpretation inferred solely from this limit.

For every suitable fixed volume index $p$, the full ultraviolet sequence converges to a row value. The common infrared extraction then gives

$$
\lim_{k\to\infty}\lim_{N\to\infty}Q_{N,o.\mathrm{per}(k)}(t)
=\int t(X)\,S.\mathrm{read}(X,\operatorname{unlabel}\theta_F)\,dX.
$$

The limit is the **mixed** table, not automatically the selected phase. Suitability puts the compact test strictly inside the physical fundamental cell. Sources: [Orders][orders], [PublicWilson][public] and [OctoberChain][chain]. No reversal of the limits, prescribed diagonal cutoff sequence, convergence rate or unique infrared phase is supplied by this interface.

### Compatible integer-time implementation

G4's concurrent [thermal matching note][g4-thermal] supplies a more specific finite-transfer construction. Because $a_N=1/D_N$ with integer $D_N$, choosing our fixed $\tau=1$ (or another positive integer in the same physical coordinates) makes both translations exact lattice shifts at every cutoff. The positive-band witness makes $B_\tau v$ nonzero for any such fixed $\tau>0$; the special $\tau=r$ choice is needed only for the displayed ultraviolet ratio, not for state existence.

For the finite-transfer interpretation, use G4's matched reflected labels, conjugated coefficients, construction covariance and padded slab, enlarged to contain both translated supports. This is additional matching information beyond an arbitrary chosen quotient lift. G4's resulting finite spectral weights measure differences between two transfer energies and may start in thermal excited states. The ordered continuum state construction must not be replaced by a claim that these are already vacuum-to-excitation measurements. The general four-test formulation above remains valid when arbitrary physical $\tau$ is retained.

For higher word pairings, retain the complete reflected label word and its fixed lifts. The engineering cell factor is $a_N^{4n}$ for $n$ insertion positions; the special cancellation above concerns exactly two degree-four trace insertions. It is not a universal cancellation for all words.

## Instantiation boundary

| Ingredient | Specified by the inspected interface | Still needed for a numerical calculation |
|---|---|---|
| Physical grid and weight | Minimum-absolute coordinate lift; $a_N^{4n}$ cell factor | Values of the chosen denominator and period schedules |
| Local insertion | Finite polynomial, linear in raw coefficients | Actual degree-four stencil, basis and polynomial table |
| Threshold map | Coordinate powers $u_N^{-q_j}$ | Threshold values and grades |
| Terminal mixing | Invertible linear map with its construction identities | Certified numerical matrices at requested cutoffs |
| Trace lift | One fixed right inverse of the field quotient | Coefficients of the stress trace and its chosen mean |
| Continuum comparison | Common full-UV, extracted-IR convergence for fixed tests | Effective error bounds selecting finite cutoffs |

[The quotient representative][null] uses a chosen right inverse. [The underlying run][run] is also selected from an existence theorem before tests and extraction. These choices preserve a common mathematical family; they are not a numerical export.

One could lift the centered field instead as the lift of the uncentered trace minus $m_*$ times the canonical raw scalar. Its continuum quotient class agrees with $\theta_F$, but its finite polynomial can differ from the fixed $v_\theta$ above. Agreement modulo the continuum null space is not equality of cutoff estimators.

This source reading establishes the observable interface and its exact normalization. It neither proves that an effective realization is impossible nor produces a Wilson simulation, cutoff tolerance or mass-gap estimate.

[centered]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/TraceExtension/Centered.lean
[trace]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/TraceExtension/WilsonTrace.lean
[estate]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Trace/Estate.lean
[chain]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/docs/examples/OctoberChain.lean
[reference]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Labels/Reference.lean
[insertion]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Insertion.lean
[local]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Local.lean
[public]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/PublicWilson.lean
[bridge]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/WilsonBridge.lean
[limits]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Extraction/Limits.lean
[family]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Extraction/LatticeFamily.lean
[orders]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Extraction/Orders.lean
[null]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Euclid/Null.lean
[run]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Independent/ConstructionRun.lean

[g4-thermal]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a44024d8044d1af56eadbf244456971d89a43cd2/yang-mills/g4/program-review/thermal-transitions.md
