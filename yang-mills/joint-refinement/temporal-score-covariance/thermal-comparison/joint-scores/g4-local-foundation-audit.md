# Source-first audit of G4's local Wilson–Maxwell foundation

**Reviewer:** /root/a4_rotor_continuation, Director B4 internal same-model-family specialist; not external Director A4.  
**Research attribution:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Date:** 29 November 2026.  
**Disposition:** the fixed-window curvature law, the stated vacuum growing-window theorem, and the local marginal estimates pass this analytical review within their specified regimes. No required mathematical correction was found. The scale and measure qualifications below must accompany downstream uses.

## 1. Principal sources and review boundary

All principal sources are pinned to G4 PR59 commit **0ad387de163dd0c443f066c5852789da86a329e9**, under
yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/local-limit/.

| Source | Read scope | Bytes | Git blob | SHA256 |
|---|---|---:|---|---|
| curvature.md | Complete | 10,322 | 2bd149a98f07ccdcb27eeb82096e0235166751a2 | 26cb4b0cc714ca5d5e3780f5f7b37e254865d3838e3efdad581087c3d4e85eac |
| tangent.md | Complete | 7,569 | e54b860034997bcc7c83436ec0a5a861e9461fa4 | e9c9c1da1d2da496101128f2d5b22f48d6149fa8cd4516bd0d3fd5c94823645b |
| local-laws.md | Complete | 6,210 | 01d52f638880a6b793dc0c2746df52173bd9cfaf | 41dfb41d009a955dacf9d094b0b42586dd6cb03c9a808c339f05595798275a21 |
| README.md | Complete context only | 5,603 | 7a253024a3e73042579d1f68d8a1c188d2bd4bfb | 8287953a39d4f6ca7bedb41967082b23df134b5beca1244f4c741df36adaffcd |

Essential prerequisites were fetched at the same immutable commit. The full fibres.md, matched-modes/local.md, and matched-modes/scores.md were read. The quantitative curl portion of local-limit/trial.md, lines 1–33, was read. The pressure.md blob is unchanged from the earlier complete pressure reading in this session; its exact identity was checked again, and that reading was reused. Their complete hashes and precise scopes are in source-manifest.json.

The companion child /root/g4_physical_continuation independently checked the quantitative trial argument and downstream patch/spectral/response claims. This report audits the foundation and the common prerequisites, not that child's entire assigned scope.

README prose reports numerical controls, a plot, and Lean checks. That prose and its links were seen but their programs, arrays, outputs, or formal files were not opened or used. No new external primary-paper review is claimed: the local algebra, integration by parts, covariance identification, and quantitative bounds were reconstructed directly. The pressure/chessboard result remains an explicit previously audited input.

## 2. Scope that must remain attached to the conclusions

The fixed-window theorem has two allowed regulators:

1. The finite-spatial-volume vacuum, obtained by sending the temporal circumference to infinity first at each fixed spatial cutoff and coupling, followed by spatial sides and $\beta$ tending to infinity.
2. Even periodic spacetime tori on which **all four sides**, including the time circumference, tend to infinity in lattice units, with $(\log\beta)/V$ bounded.

A fixed small temporal circumference is not in the second regime and has a different periodic Gaussian covariance. Downstream statements comparing periodic and vacuum local weak limits must inherit the growing-time assumption.

The fixed-window proof concerns finitely many fixed contractible paths and faces. The growing-window proof supplies separate quantitative estimates for short paths in embedded boxes. Neither proof allows an arbitrary winding or uncontrolled growing transport to be replaced by a local one.

The tangent theorem is stated for the vacuum. An extension to finite periodic time would additionally need the entire growing proof box to embed in the temporal direction; the bound using the spatial $N$ alone does not supply that extension.

The density estimates have uniform constants for the specified bounded-word dyadic coordinates. A general complete spatial box has constants depending on that fixed box. This does not provide uniformity for a box of fixed positive physical diameter.

## 3. Fixed-window flatness and transport

The pressure input gives
$$
\sup_p\|\sqrt\beta\,|1-U_p|\|_{L^r}\le C_r
$$
for every fixed finite $r$. For a fixed contractible word, a finite filling by conjugated elementary plaquettes and the bi-invariant triangle inequality extend the same order to that word, with a filling-dependent constant.

If two transports of one plaquette to the root differ by a contractible loop $W$, then
$$
|\operatorname{Im}(WHW^{-1})-\operatorname{Im}H|
\le C|1-W|\,|\operatorname{Im}H|.
$$
Hölder and the pressure moments give an $O_{L^r}(\beta^{-1/2})$ difference after multiplying the curvature by $\sqrt\beta$. This calculation does not require a raw open path to be near the identity.

A finite tree gauge in a fixed box provides small framed links because every framed edge is a fixed fundamental loop. Linearizing its plaquette product gives a rescaled error $O_{L^r}(\beta^{-1/2})$. The oriented linear edge terms cancel on every elementary cube, proving $dF=0$ in the limit.

For growing boxes, one must not insert large global-tree link bounds into this quadratic expansion and silently lose an extra area factor. The quantitative argument correctly uses a **local** cube tree first, then changes the six transports to the common frame.

## 4. Stationarity and the common-root issue

Each finite joint framed law is invariant under an arbitrary deterministic adjoint rotation at its root. Root changes involve a common field-dependent transport, which does not in general preserve a rotation-invariant law by itself.

The source's averaging argument handles this correctly: both the old-root and new-root joint laws are separately adjoint invariant, so expectations may first be tested against the common Haar average of the test. That averaged test is pointwise invariant under every common conjugation, including a field-dependent one. Path replacement then removes the remaining fixed contractible differences. Translation invariance of the original Wilson law therefore passes to the common-frame limiting law.

This is not an assertion that arbitrary random rotations preserve arbitrary isotropic laws. The separate root-gauge invariance of both framed laws is essential.

## 5. Exact Haar identity and its error budget

For a varied edge $e$, the root-to-tail path carrying the test colour axis can be chosen to avoid $e$. The transported axis is consequently independent of $U_e$ when all other variables are held fixed. Left multiplication of that one Haar variable has zero divergence, even though the axis depends on the exterior.

The scaled face derivative has the correct unit curl coefficient. Its real-part factor tends to one; its imaginary cross-product term is $O(\beta^{-1/2})$. An occurrence on a framing path produces a commutator with the face's imaginary part and the same small factor. Alternative colour transports differ by the fixed-loop estimate above. The scaled action derivative involves only the six incident plaquettes.

Thus bounded-first-derivative cylinder tests pass through Haar integration by parts with vanishing errors:
$$
\mathbb E[F(db)\Phi(F)]
=\mathbb E[\partial_{db}\Phi(F)]
$$
for every finite one-form $b$. Linear and polynomial tests follow by cutoffs and the available higher moments. Combining edge variations uses only first-order linearity; no derivative of one edge's transported axis along a different edge is being neglected.

The identity applies to the stationary Wilson measures under review. It does not survive an arbitrary endpoint reweighting without new score terms.

## 6. Covariance identification away from zero

For a stationary second-moment matrix measure $M$ on the Fourier torus, linear tests in the Haar identity give
$$
M D=D\,d\xi/(2\pi)^4,
\qquad
D b=w\wedge b,\quad w_\mu=e^{i\xi_\mu}-1.
$$
Hermitian symmetry gives the equivalent adjoint version. Closure gives $(w\wedge)M=0$ on two-forms. Away from $\xi=0$, the finite-dimensional exterior-algebra complex is exact: the kernel on two-forms is the range of $D$.

Using the local pseudoinverse there yields
$$
M=\Pi\,d\xi/(2\pi)^4
$$
away from zero, where $\Pi$ is the orthogonal projection onto that range. Since $M$ is a finite positive matrix measure, the only possible residual supported at the single zero point is a positive matrix atom.

The source does not divide by the lattice derivative at zero. Nor does it claim the random field itself is an $\ell^2$-valued sample; $\ell^2$ is the covariance test-function space.

A genuine failure test is the field “Maxwell curvature plus an independent random constant two-form.” It remains closed and obeys the same compact-curl integration-by-parts identities. The zero atom cannot therefore be omitted without the next argument.

## 7. Reflection really removes the random constant two-form

Fix orientation $(i,j)$ and reflect in the site plane $x_i=0$. The positive plaquette based at $ne_i$ and its normal-axis framing path lie in the closed positive half for fixed $n\ge1$ and sufficiently large torus.

Site reflection positivity is applicable to each real root-colour component. Conditioning on all tangent links on both dividing planes leaves the two halves independent with reflected identical conditional laws; the expectation of the reflected product is a square of a real conditional mean. Gauge invariance of the individual coloured component is not required for this probability inequality.

The reflected plaquette word starts at $-ne_i$ and runs first in the negative $i$ direction. Put $y=-(n+1)e_i$. If $Q_y$ is the positively oriented plaquette at $y$, the reflected word is exactly
$$
U_i(y)^{-1}Q_y^{-1}U_i(y).
$$
Extending the reflected framing by that reversed edge therefore identifies its root-framed imaginary part with the **negative** of a positively oriented root-framed plaquette at $y$. Fixed transport changes vanish in the limit. Reflection positivity gives
$$
C_{ij,c}((2n+1)e_i)\le0
$$
for every orientation and colour component.

The Fourier coefficients of the bounded, integrable projector $\Pi$ tend to zero along this sequence. The residual zero atom contributes a constant diagonal entry. It must therefore be nonpositive; positivity of the atom makes it zero. A positive matrix with all diagonal entries zero has every off-diagonal entry zero.

The order is legitimate: first take the fixed-window limiting law for each fixed $n$, then send $n\to\infty$ within that stationary limiting covariance. No unproved joint large-distance/cutoff estimate is used here. The growing-window theorem later supplies a quantitative replacement.

## 8. Gaussian law, colour independence, and moments

The identity tested against finite characteristic functions identifies the joint Gaussian law in any finite set of curl directions. Its covariance there is the ordinary inner product on curls. Once the zero atom is removed, a finite arbitrary test $h$ can be approximated by finite curls converging to $\Pi h$ in $\ell^2$:
$$
\mathbb E|F(h)-F(db_n)|^2
=\|\Pi h-db_n\|_2^2\to0.
$$
This identifies the full field law. The colour covariance is the identity, so the resulting jointly Gaussian colours are independent.

The projector has rank three on six orientations at every nonzero Fourier point. Coordinate symmetry of the resulting explicit projector gives diagonal variance $1/2$ per colour component. The exact quaternion identity
$$
\beta X_p-\tfrac12|F_p|^2=\tfrac12\beta X_p^2
$$
has a remainder tending to zero in every fixed moment by pressure bounds. Hence the single-plaquette action limit is $\chi^2_3/4$, with mean $3/4$ and variance $3/8$. Gaussian fourth moments give scalar-action covariance $(3/2)\Pi_{pq}^2$.

Uniform integrability for a fixed finite family follows by Hölder from arbitrarily high one-face pressure moments. This justifies all fixed-window polynomial moments. It does not justify a uniform prelimit covariance sum over an increasing number of plaquettes.

## 9. Growing-window smoothing and its constants

Let
$$
M=\lfloor\min(N/1000,\beta^{1/7})\rfloor,\qquad
n=\lfloor M^{1/6}\rfloor.
$$
The lattice operator $P=I-\Delta/16$ is the stated nonnegative lazy walk on $\mathbb Z^4$. Its Fourier symbol is between zero and $\exp(-c|p|^2)$ on the principal zone.

For the reflected averages, the support of $P^n\delta_x$ stays on one side of a site plane chosen $n+2$ steps away. Reflection changes its orientation sign, including the one-edge rebasing offset. For the two positive-orientation framed averages $A,A'$,
$$
\mathbb E[A\cdot A']\le0,\qquad
\mathbb E|A|^2\le\mathbb E|A-A'|^2.
$$
Their difference test $h=P^n(\delta_x-\delta_{x'})$ satisfies
$$
\|h\|_1\le2,\quad \|h\|_2\le C/n,\quad
\|P^M h\|_1\le Cn/\sqrt M.
$$
The last estimate follows by telescoping at most $C n$ unit translations and the one-step translation estimate for the walk.

The finite parametrix at walk length $M$ has coefficient costs
$$
\|b\|_1+\|dg\|_1\le CM,\qquad
h=db+d^*dg+P^M h,
$$
with $db=\Pi(I-P^M)h$ and $\langle db,h\rangle\le\|h\|_2^2$.

Coordinate paths of length $O(M)$, with local detours to avoid a differentiated edge, fit in an embedded box. A comparison loop fills with $O(M^2)$ faces. Hölder therefore bounds a transport change on rescaled curvature by $O_{L^r}(M^2/\sqrt\beta)$. Single-edge action/test errors and cube closure obey that bound. Charging the parametrix's $\ell^1$ mass gives $O(M^3/\sqrt\beta)$, not a factor proportional to the number of marked paths.

Pairing the decomposition with $F(h)$ gives
$$
\mathbb E|A|^2
\le C[n^{-2}+n/\sqrt M+M^3/\sqrt\beta]
\le CM^{-1/3}.
$$
Here $\beta\ge M^7$, so $M^3/\sqrt\beta\le M^{-1/2}$. Moving from the mirror root to the observation root first uses **one common transport**, preserving the vector norm exactly, before paying the individual path-comparison errors. It follows that
$$
\|F(P^n\delta_x)\|_2\le CM^{-1/6}.
$$

The independent trial reviewer reproduced the same walk translation estimate and quantitative path/error counting. Neither derivation assumes a quantitative zero-atom limit in advance.

## 10. Characteristic functions and tightness

For a finite real coloured test $f_0$ supported in the allowed box, write $B=\|f_0\|_1$. Applying the length-$n$ parametrix to one face and testing against $\exp(itF(f_0))$ gives, before summing the input coefficients, an error bounded by
$$
C[1+|t|B]M^{-1/6}.
$$
This includes the reflected-average remainder, the $nM^2/\sqrt\beta$ score and Bianchi costs, and the deterministic coefficient error
$\|\Pi P^n\delta_x\|_2\|f_0\|_2\le CB/n$.
Summing the input weights yields
$$
\left|\mathbb E[F(f_0)e^{itF(f_0)}]
-it\langle\Pi f_0,f_0\rangle\mathbb E e^{itF(f_0)}\right|
\le C[B+|t|B^2]M^{-1/6}.
$$
This implies the slightly looser displayed bound in tangent.md. With a linear test instead, the error is $CB^2M^{-1/6}$.

For $f_0(x)=L^{-2}f(x/L)$ in four dimensions,
$$
B=O_f(L^2),\qquad \|f_0\|_2=O_f(1).
$$
Thus $L^4=o(M^{1/6})$ is exactly sufficient for the claimed characteristic and variance errors to vanish. The characteristic-function equation has the decaying propagator
$\exp[-Q(t^2-s^2)/2]$ for $0\le s\le t$, so no growing integrating-factor constant is hidden.

Fourier rescaling of the bounded discrete projector converges to the continuum exact-two-form projector away from zero; compact smooth test aliases have rapidly decreasing tails. The $L^{-2}$ normalization is correct for curvature scaling dimension two in four spacetime dimensions.

For local tightness, cutoff Fourier tests have coefficient $\ell^1$ norm $O(L^2)$ and $\ell^2$ norm $O(1)$ uniformly in Fourier index. The second-moment estimate therefore bounds the expected $H^{-s}$ norm for every $s>2$. Compact embedding into any weaker $H^{-s'}$, $s'>s$, and exhaustion by fixed cubes give the stated local distributional tightness.

The growing-window assertion is weak convergence of distributions with the displayed second-moment control. The fixed-window all-polynomial-moment assertion must not be silently promoted to all polynomial moments of arbitrary growing tests.

## 11. Two-sided local coordinate densities

For the selected dyadic rectangle variables, reference Haar independence is conditional on the other **subdivision coordinates**, plus the spacetime exterior. It is not conditioning on additional microscopic links that themselves vary with a selected coordinate.

Each selected variable affects at most four final links and at most 24 action plaquette occurrences. Adding its constituent rectangle faces gives at most $26m$ marked plaquettes. With $B=\beta\sum_jX(Y_j)$, the pointwise word estimates give
$$
S\ge B/4,\quad S\le2S_0+576B,\quad S_0\le2S+576B.
$$
The pressure moments imply $\mathbb E S_0\le Cm$, so a fixed positive fraction of exterior configurations have $S_0\le C'm$. Meanwhile
$$
Z_\xi\le\int e^{-B/4}d\mu_m\le(C\beta^{-d/2})^m.
$$
On those good exteriors, the normalized density is at least
$(c\beta^{d/2})^m e^{-CB}$ simultaneously for every selected-coordinate value. Averaging proves the marginal lower bound. The good exterior set is independent of the selected values; this is essential.

For the upper bound, the word-occurrence Hessian estimate is
$$
|D^2S|\le C\beta\sum_j|v_j|^2.
$$
At a global minimum the gradient vanishes. A product of radius-$\beta^{-1/2}$ balls has Haar volume at least $(c\beta^{-d/2})^m$ and potential rise at most $Cm$. Thus the conditional density is everywhere bounded by $(C\beta^{d/2})^m$. This is uniform in every exterior and permits touching marks. No global convexity of the compact-group potential is assumed.

## 12. Smoothed states, absolute continuity, and fixed boxes

For $f=U^k g$, $k\ge1$, conditional Jensen gives
$$
|f(X_0)|^2
\le\mathbb E[|U^{k-1}g(X_1)|^2\mid X_0].
$$
The next-slice weight is exterior measurable when the selected coordinates are at slice zero. Integrating the conditional density ceiling and using the contraction norm proves the same marginal upper bound for the smoothed subprobability.

The spatial all-input exponential tail follows from the symmetric positive slab insertion:
$$
R=T e^{S/8}T.
$$
Repeating it in disjoint two-step slabs, applying the pressure bound, and taking the number of slabs to infinity at fixed regulator controls its normalized operator norm. Since $B\le4\sum_{p\in P}\beta X_p$ with $|P|\le2m$, one may take the exponential parameter for $B$ at most $1/32$. This is an operator statement for all unit inputs, stronger than a vacuum moment bound alone.

Combining the lower density $p$ with the upper density and exponential tail of $q$ gives
$$
q/p\le C^m e^{CB},
\qquad
\int(q/p)^{1+\delta}p\le C_1^m
$$
for a sufficiently small fixed $\delta>0$. Hölder gives the claimed event comparison. Undoing one time step on a spectral band costs at most $e^{2a\Lambda}$. No division by an arbitrarily small propagated norm is made.

For a complete fixed spatial box, tree gauge turns every invariant observation into a simultaneous-conjugation-invariant function of its fundamental loops. Each loop is its own translated Haar pivot. Finite fillings and action comparisons give the same results with box-dependent constants.

Marking two fixed boxes at different times supports the ordinary vacuum/periodic joint-density comparison. The single-slice all-input proof specifically uses a future-slice weight outside the marked coordinates; it should not be read as a separate theorem for arbitrary weighted two-slice laws without arranging an exterior weight anew. The downstream patch argument needs the ordinary two-slice comparison and the single-slice all-input tail, which are the supported statements.

## 13. Final disposition and remaining limits

The foundation passes, with the geometry and measure scopes above retained. In particular:

- Compact-curl Stein identities alone would leave a random constant two-form; the rooted reflection argument closes that gap.
- Fixed-window convergence alone would not authorize a growing observation; the quantified reflected-average argument supplies a conservative explicit window.
- Vacuum rare-event estimates alone would not control arbitrary rare normalized states; the symmetric slab operator insertion supplies the required all-input tail.
- Periodic and vacuum local limits agree only under the prescribed temporal limit, not at a fixed small lattice time circumference.

These local and mesoscopic statements do not identify an interacting continuum law at fixed original physical scale. They supply no uniform whole-slice spectral estimate, physical gap, or mass-gap disproof.

All checks here were analytical. Source retrieval, copying, text inspection, and hashing were the only executed operations. No scientific program, numerical control, lattice array, formal build, external research model, Qwen prompt, GitHub write, or peer-file edit was used.
