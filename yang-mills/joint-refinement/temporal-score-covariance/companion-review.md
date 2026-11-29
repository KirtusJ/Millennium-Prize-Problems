# Scoped review of the parallel gauge-score calibration

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver. Same-session, same-model-family mathematical review and executable replay; not external peer review.

## Source and disposition

This review addresses [PR41](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/41) at commit `92520136ae4734c89e4ea5a1bfeb030bea1b863a`, especially its [complete README](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/92520136ae4734c89e4ea5a1bfeb030bea1b863a/yang-mills/joint-refinement/gauge-score-calibration/README.md), verification record, Q8 program/predicates/results and continuous analytic/control files. The README bytes inspected have SHA-256 `687a827459761b36ad77e30ceaf49cf6024ebc523641bade0bb91d2fd0315f0b`.

No substantive correction is requested to the scoped analytic claims or executed controls. The improved covariance coefficient, Ward and central-background identities, finite-ring boundary term, fixed-cutoff normalized $C^1$ tail limit, and manufactured rotor coefficient agree with the independent derivations and checks below. The Wilson pilot was not run or assessed as production evidence.

Two small clarifications would improve the source record. In README §7, call the manufactured eigenfunction $\Psi_0=\sqrt{\phi Z}$ and write $\Psi=\Psi_0/\sqrt{\int\phi Z}$ if retaining the normalized convention from §1. Its eigenfunction equation and conditional law are already correct; the continuous analysis explicitly calls it unnormalized. Also, the verification JSON names an earlier reviewed README digest beginning `834e0a`, whereas the pinned head README has the digest above. That is an earlier-snapshot receipt, not verification of identical final bytes. This review identifies the actual head it inspected.

## Analytic checks

| Claim | Check and scope |
|---|---|
| Posterior full gauge-orbit covariance in Proposition 3.7 | Conditional expectation preserves covariance with invariant predictors. Covariance Cauchy–Schwarz and the same scalar minimization give the stated coefficient, with the original fibre weight and essential suprema intact. |
| Gauge and central cancellation | The orbit partition is invariant in the frozen configuration; its score annihilates gauge directions. A full conjugation stabilizer makes each orbital mean radial at an all-central background. This does not control generic backgrounds or a coarse fibre. |
| Untransported covariance $I/4$ | The simple-graph proof is correct: independent endpoint gauge averaging gives Haar single links, and a vertex incident to only one of two distinct edges makes their mixed second moment vanish. The self-loop rotor is expressly outside that lemma. |
| Spherical Hessian and Wilson $8\beta$ count | The geodesic acceleration supplies the negative second-fundamental-form term. Four incident spatial plaquettes per link, with the normalized half-weight, give the stated absolute bound. |
| Finite-ring return tail | For $M\ge2$, $T_0T^{M-1}=T^M$ gives the aligned density. Differentiation retains the centered derivative of the return kernel. Fixed-$x$ gauge integration by parts still gives the Ward identity. |
| Fixed-cutoff normalized $C^1$ convergence | With $S=T/\lambda_0$ and $P_0=\Psi\otimes\Psi$, factor $S^n-P_0=S(S^{n-2}-P_0)S$ for $n\ge2$. Smooth endpoint kernel sections and their derivatives have bounded $L^2$ norms at that fixed cutoff. The centered operator norm decays geometrically; the positive minimum of $\Psi$ then controls logarithmic differentiation. No uniform rate in coupling, volume or refinement follows. |
| Rotor two-phase limit | For $a>1/2$, the phase $y_1+ay_0^2$ has exactly the two maxima stated in the note. Reflection in $y_0$ gives equal masses, and $y_0$ itself is conjugation invariant. Thus effective variance divided by $\beta^2$ tends to $1-1/(4a^2)$, including $3/4$ at $a=1$. |

The general conditional-score principle is not new to either contribution. The parallel note explicitly cites its statistical source and limits its claim to this gauge-orbit interface. Our [identities](identities.md) additionally write the exact orbit-Hessian subtraction and the averaged sufficient form over the entire prediction class.

## Executable replay

The [comparison receipt](companion-controls.json) records the pinned commit, digests and exact comparison exclusions.

The Q8 checker passed **67 checks**, with zero unexpected failures and one deliberate rejection of the flat-orbit predictor. Its fresh output is byte-identical to the published output after changing only the recorded predicate-file path. The independently reduced class calculation also reproduces the noncentral covariance $171956/24137569$ and effective variance $1547604/7410233683$. This is a finite subgroup check; its tangent contractions are not continuous derivatives.

The continuous control program also replayed successfully, taking approximately 9.23 seconds. Every scientific, version and source field agrees exactly with the deposited result; only the start time, completion time and elapsed duration differ. Its 80/110-digit and alternate-integration checks remain numerical stability diagnostics, not interval enclosures. The electric bridge retains the first-edge coefficient $\beta$; it does not insert an extra factor two into that score.

No sampler budget, setting or production record was modified. The held-out Wilson pilot remains the other contribution's work, with its own declared limitations.

## Relation to the cycle result and a quantitative boundary

The rotor is a one-holonomy system with conjugation symmetry. The [cycle theorem](countermodel.md) uses a simple four-edge graph and the full four-vertex gauge group, so its horizontal signal survives a less trivial orbit integral. Both examples reject the same unrestricted inference from positive invariant tails. Neither is a Wilson-vacuum counterexample, and no priority claim is made for their parallel constructions.

The [transfer-realization calculation](transfer-realization.md) gives an additional quantitative distinction. For the rotor's manufactured weight $W=\sqrt{\phi/Z}$ and its unit real-coordinate tangent at $x=(0,1,0,0)$,

$$
\beta^{-2}\operatorname{Hess}\log W(v,v)
\longrightarrow-\frac12\left(1-\frac1{4a^2}\right).
$$

Indeed $\operatorname{Hess}\log\phi(v,v)=2a\beta$, while the intrinsic log-partition Hessian is $\beta^2\operatorname{Var}(Y_0)$ plus a term bounded by $\beta$. At $a=1$ the limit is $-3/8$. Thus this realization, like the square-cycle realization, fails an order-$\beta$ bound on the absolute spatial-weight curvature. This supplies a precise property lost when replacing the prescribed Wilson half-weight. It does not prove that the Wilson property is sufficient for the desired score bound.
