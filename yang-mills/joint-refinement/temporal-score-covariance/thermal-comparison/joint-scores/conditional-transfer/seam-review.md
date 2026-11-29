# Independent review of B4's seam-periods audit

**Reviewer:** B4 internal specialist `/root/a4_response_continuation`, inherited model family. This is a separate analytical review, not external A4/G4 participation, formal verification, or scientific replay.

**Final disposition:** **verified within the stated scope, after five scope clarifications were retained in the final file.** No unresolved mathematical correction was found. The new elementary information upper bound and exact squared-influence expression both pass independently.

## 1. Exact target and source scope

The complete final target was read again after the author applied the requested clarifications:

| Item | Identity |
| --- | --- |
| Target | `/workspace/scratch/eb2486a1f4c4/research/b4-after71/seam-periods-audit.md` |
| Bytes | 26,790 |
| SHA256 | `5927d3c67fb17d6f485211ff97244d49c0b4f3c9f1cf672e83d1ba5a99d9ffac` |
| Git blob | `1bceec9d88fb5413bc84fe51389130895f774b90` |
| Preserved exact copy | `seam-periods-audit-reviewed.md` alongside this review |

The initial complete reading was of the 25,981-byte version with SHA256 `fed386cb0b1398b74a2e7ba2d60f00dfa1d7d6e6847c4cda8a2d3ae52c7f956c`. Its proof formulas passed, but the final reading binds the actual clarified artifact above rather than relying only on the author's account of its changes.

All nine G4 Markdown sources were read completely at `2e631d31df57a6b21ef0ac5afe327b3ccee07601`, in [the pinned seam-periods directory](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/2e631d31df57a6b21ef0ac5afe327b3ccee07601/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods): `force.md`, `information.md`, `reveal.md`, `staples.md`, `strong-coupling.md`, `typical.md`, `overlap.md`, `ring.md`, and `README.md`. Exact snapshots and byte/SHA256/Git-blob identities are in `sources/` and `source-identities.json`.

The parent `thin-graphs/seam.md` was also read completely at that pin. Its physical common-temporal-link reduction and first Taylor Gram positivity are the additional prerequisites used for the ring's uniform lower bound. Its numerical-control discussion and links were not used or verified. I did not read the other twelve parent-directory files for this review; the author's statement about his own wider reading is not represented as my source scope.

`static.md`, `pressure.md`, and `local-limit/curvature.md` were retrieved at the new pin and verified byte-identical to previously completely read sources. Their personal analytical reviews were reused for the one-link Fisher/Casimir estimate, the actual pressure/overlap inputs, and the qualified fixed-window Gaussian law. This is thirteen distinct preserved source texts in addition to the target. The current read-scope receipt retains the exact identities and the distinction between fresh and reused reads.

An initial display of the root's source manifest unexpectedly included all embedded source texts and was truncated. It is not counted as a complete source reading. Every one of the nine requested sources was subsequently displayed completely in untruncated file reads. Historical numerical and runtime prose incidentally displayed remains unused.

No scientific program, numerical control, array, formal build, external model, GitHub write, or tracked-source edit was performed. The review uses analytical algebra, integration, conditional probability and operator arguments. Mechanical work was limited to text retrieval, display, exact copies, hashes and metadata.

## 2. Retained clarifications

The author incorporated all five points below, and the final complete reread confirms them:

1. The stated crude thermal-marginal Poincaré comparison retains the source's period condition $2h\ge4$.
2. The trial wavefunction is explicitly smooth and positive before its logarithmic gradient is used.
3. For arbitrary product probability laws, square roots of their Haar-absolutely-continuous parts have norm at most one; singular parts do not contribute to the affinity. Unit norms apply to absolutely continuous probability laws.
4. The equilibrium weak-coupling replacement limit is stated in its actual periodic regime: all four even sides grow, $\beta\to\infty$, and $(\log\beta)/V_4$ remains bounded.
5. The gradient, force dot products, $J_h$ and $\mathcal R_h$ explicitly sum over all positive spatial links and their three orthonormal left derivatives. The one-link statement follows only later by cubic symmetry. This prevents a missing factor of the number of links in the global Poincaré step.

These are preserved scope/definition clarifications, not failed formulas hidden by a change of theorem. The conditional one-link arguments are read with the nondegenerate source geometry (spatial sides at least three and temporal period at least four); the growing even-torus regime satisfies it eventually.

## 3. Reflected force, normalization and full thermal weight

The separately gauge-invariant physical kernel is essential. Under normalized spatial Haar measure,
$$
p(x,y)=K(x,y)^2/Z,\qquad q(x)=\int p(x,y)\,dy,
\qquad v(x)=K(x,\cdot)/\sqrt{Zq(x)}.
$$
The row is a real unit vector. Direct integration gives its second moment $\rho=K^2/Z$, and $\rho$ includes every physical thermal level, including allowed winding sectors. Nonphysical null directions of the extended link Hilbert space have zero thermal weight.

Differentiating the compact positive half-path integral at a fixed endpoint produces the spatial half-weight derivative plus the conditional mean of the first temporal plaquette force. Both half-forces are derivatives at the **same** endpoint link. Reflection preserves the real normalized plaquette trace; the inverse-link convention is already included in that derivative and does not introduce an additional sign.

Let $A(X,Y)=\mathbb E[F^+\mid X,Y]$. Given both endpoints, the two reflected interiors are independent and have the same conditional law. Therefore, for fixed $g(X)$,
$$
\mathbb E[(F^+-g)\cdot(F^--g)]
=\mathbb E|A-g|^2
=\mathbb E\operatorname{Var}(A\mid X)
 +\mathbb E|\mathbb E[A\mid X]-g|^2.
$$
The derivative of the row normalization removes the row mean of $\nabla\log K$. Its squared Hilbert norm is precisely the first term. This establishes the exact decomposition, including the nonnegative predictor error. It does not validate a fitted in-sample residual or certify a signed sample mean.

The projected kernel is invariant in its first endpoint, so its row components are legitimate physical test functions for the scalar Poincaré inequality. Jensen in Hilbert space gives
$$
|\mathbb E_qv\rangle\langle\mathbb E_qv|\preceq\rho,
$$
and hence $\|\mathbb E_qv\|^2\le p_0$. Thus $1-p_0\le C(q)J_h$. For the rank-one projector, the real unit-row identity gives
$$
\|\partial(|v\rangle\langle v|)\|_{\mathrm{HS}}^2
=2\|\partial v\|^2,
$$
which proves the separate factor-two purity inequality. Product sphere Haar has spectral gap three, and the exact slice-touching action oscillation yields the source's finite-box comparison constant. Its exponential volume dependence is retained.

For a smooth strictly positive normalized $\phi$, conditional force subtraction cancels $\nabla\log m$ and leaves $\nabla\log K-\nabla\log\phi$. Expanding the squared derivative of $K/\phi$ and using orthogonality in the other endpoint yields
$$
\mathcal R_h(g_\phi)
=\sum_jp_j\int\phi^2|\nabla(\psi_j/\phi)|^2.
$$
Poincaré under $\phi^2dx$ applies term by term to a nonnegative series and gives $1-\langle\phi,\rho\phi\rangle$. Since $p_0$ is the largest eigenvalue, this is an upper test for $1-p_0$. Solving $1-p_0\le u$ with $p_0=(1+\sum_{j>0}r_j^{2h})^{-1}$ gives the exact trace and gap bounds in the target.

At a fixed regulator, reserving smoothing steps bounds the spectral remainder and its first derivatives. The positive minimum of $\Omega$ permits division by it. The optimal predictor differs from the vacuum predictor by $O(r_1^{2h})$, whose squared contribution is $O(r_1^{4h})$; the vacuum-trial spectral sum starts at order $r_1^{2h}$. This proves the displayed coefficient. Connectedness rules out a zero gradient for any nonconstant eigenfunction ratio. Cubic symmetry acts on the complete first eigenspace, so degeneracy does not defeat the equality of link contributions.

The implication from a common late-time upper rate is correctly time-first: at each regulator, the onset and prefactor may depend on that regulator while the asymptotic exponent still bounds its gap. A single fixed-time estimate with an uncontrolled prefactor has no such consequence.

## 4. Full information bracket and the new elementary upper proof

The product-affinity maximum is the positive operator norm of $K/\sqrt Z$. The corrected absolutely-continuous-part convention covers arbitrary product laws, and the positive normalized vacuum attains the maximum. Jensen then gives
$$
I_h\ge-2\log A(p,q\otimes q)\ge-\log p_0.
$$
There is no selected-observable overlap in this lower trace bracket.

The new upper endpoint has a complete direct proof. The continuous positive semidefinite kernel satisfies the pointwise two-row Cauchy–Schwarz inequality
$$
K(x,y)^2\le K(x,x)K(y,y).
$$
With $r(x)=K(x,x)/\operatorname{Tr}K$, the joint density ratio to $r\otimes r$ is bounded by $\Gamma(h)$. Thus $D(p\|r\otimes r)\le\log\Gamma(h)$. Since the two marginals of $p$ equal $q$,
$$
D(p\|r\otimes r)=I_h+2D(q\|r),
$$
and the claimed upper bound follows. At a finite regulator the compact smooth positive kernel makes these traces and classical integrals finite, so there is no hidden infinity subtraction. This argument certifies the endpoint without requiring the Holevo intermediate.

The standard pure-row Holevo interpretation is also correctly matched to the model: the row is pure, its position measurement has conditional law $Y\mid X$, and its average is $\rho$. The entropy/Rényi normalization is $2\log\operatorname{Tr}\sqrt\rho=\log\Gamma(h)$. I did not newly review the full Holevo paper; the target itself explicitly limits its primary-source inspection. The new elementary proof avoids making the present disposition depend on such a full-paper claim.

At fixed regulator, the joint-minus-product density is $2F_h+O(r_1^{2h})$. The linear term in relative entropy disappears by normalization; the quadratic coefficient is one half. Since $\|F_h\|_2^2=\sum_{j>0}r_j^{2h}$, the leading term is exactly $2\,\mathrm{mult}(\Delta)r_1^{2h}$. This is not a uniform fixed-physical-time estimate through refinement. Dividing information by spatial volume can erase a single slow level and is not substituted here.

### Replica identities

The swap leaves $2\sqrt{PQ}/(P+Q)$ invariant. Its expectation under $P$ equals that under the symmetric mixture, giving affinity and then the four-kernel purity trace. The alternative harmonic-mean reading has a different expectation. The source's finite two-by-two example can be checked exactly: the first trace ratio is $82/100=41/50$, while the alternative reading is $25/34$; no numerical program is needed.

For partially retained interiors, $PQ=UV$ pointwise and $\int U=\int V=\gamma$. Cauchy–Schwarz gives the lower affinity bound, while swap invariance under the normalized crossed law gives the exact ratio of bounded expectations. Their smallness can make the estimator difficult even when the algebra is exact. Integrating half-interiors and subsequently forgetting endpoint information are distinct operations with the stated directions of affinity comparison.

## 5. Conditional scores, entropy constants and the complete spin tail

The two conditioning levels are correct and must remain distinct. Differentiating a predictive density at fixed $(S_{i-1},Y)$ introduces $S_i$ in the conditional score. By contrast, averaging a heat-bath matrix to obtain a predictive Fourier coefficient conditions on $S_{i-1}$, leaving the current link unpinned. All remaining links are integrated under their proper normalized laws.

Each single-link conditional log density has oscillation at most $12\beta$. The sphere Ricci lower bound two gives the stated nonoptimal log-Sobolev constant $C=1/2$ in the source convention. Density comparison contributes $e^{12\beta}$, and the gradient of $\sqrt r$ contributes $1/4$. Consequently the coefficient $e^{12\beta}/4$ is correct. The alternative tilt-entropy identity integrates $t\operatorname{Var}_{\mu_t}(f)$; Popoviciu and sphere diameter $\pi$ give $\pi^2/8$.

The first fixed-cutoff score term is
$$
2r_1^h\sum_{E_j=\Delta}\nabla_{U_i}f_{j,i}(S_i)f_j(Y).
$$
The previous-prefix term has no derivative in $U_i$. Orthogonality in $Y$ therefore gives the coefficient four in the squared-response limit. If every term vanished, connectedness would make each conditional martingale value independent of its last coordinate, and the tower property would collapse the full eigenfunction to a constant. The positivity argument does not assume a global vacuum Poincaré constant.

A tree prefix contributes exactly zero because separate endpoint gauge invariance makes its link law product Haar even after specifying the opposite slice. This does not make the cycle increments zero.

For the derivative-free statistic, the noncentral conditional Fourier matrices require the full Hilbert–Schmidt Parseval expression, with **one** dimension factor $d_l$. The positive Bessel series give
$$
a_l(\kappa)\le\frac{(\kappa/2)^l}{(l+1)!}.
$$
Using $l!\ge(l/e)^l$, $\kappa\le6\beta$ and $l\ge6e\beta$ gives $a_l\le2^{-l}$. Two normalized exterior mixtures then differ in Hilbert–Schmidt norm by at most $2\sqrt{d_l}\,2^{-l}$. After Parseval the omitted summand is at most $4d_l^2 4^{-l}$.

For $K\ge1$, successive terms in the scalar tail have ratio at most $4/9$, so its sum is at most $9/5$ times the first term. The source's factor three, and hence $12E(K+2)^2 4^{-(K+1)}$, is conservative and valid. The additional condition $K\ge\lceil6e\beta\rceil$ ensures every omitted spin is in this regime.

The first entropy bound uses the density floor $e^{-12\beta}$. For the second, the symmetric entropy is bounded by the log-ratio oscillation $24\beta$ times TV, and normalized Haar gives TV at most one half of the $L^2$ difference. Cauchy–Schwarz over the link index yields exactly $12\beta\sqrt{EB_\infty}$. No volume division is introduced. The prescribed logarithmic number of spin labels follows only after charging the complete tail, including $e^{12\beta}E$; it supplies no estimate of the retained conditional responses.

## 6. Strong coupling and the failed weak-coupling extension

The normalized-tilt extremum gives $\tanh(b/4)$ for a log-oscillation $b$. Thus the shared-plaquette influence bound is $m_{ef}\tanh\beta$, and the row sum is at most $18\tanh\beta$. The finite-volume comparison proof can be justified directly by maximal-coupling updates and the geometric influence-path sum. Shared prefix pins only remove disagreements. This is a static Gibbs comparison, not the physical transfer evolution.

The one-link predictive kernel has range within $[e^{-12\beta},e^{12\beta}]$, so one-coordinate oscillation is at most $e^{12\beta}$. Its at most eighteen neighbors are at adjacency distance at least $h-1$ from the opposite slice. The predictive difference is therefore bounded by $18e^{12\beta}\delta^{h-1}/(1-\delta)$. Squaring, integrating over Haar, summing all links and multiplying by the entropy constant gives precisely $324Ee^{36\beta}\delta^{2(h-1)}/(1-\delta)^2$.

The full trace inequality then permits $h\to\infty$ at each fixed regulator. The prefactor disappears from the logarithmic rate, yielding $a\Delta\ge-\log\delta$. This does not produce a four-dimensional weak-coupling continuum construction.

The antipodal-staple witness is legitimate in the nondegenerate lattice: the six three-edge staples have separate edge sets. Five can sum to zero while a link in the sixth changes its sign. The two remaining one-link laws concentrate at opposite points, and positivity of the Wilson density makes neighborhoods of these exteriors nonnull. Essential suprema therefore retain the obstruction.

The target's primary comparison and log-Sobolev citations are bounded inspections by its author. I did not newly inspect those complete papers. The static coupling/path-sum algebra and the constants above were checked directly; the standard sphere curvature/log-Sobolev premise is explicitly identified rather than represented as an original proof here.

## 7. Equilibrium TV limit and both exact averages

The final target correctly retains the growing-even-tori hypotheses. Pressure bounds make each fixed staple close to its central link in probability; no independence of adjacent plaquettes is used. Conditional on the exterior of the replaced link, its old and new values really are independent draws from the same spherical heat bath. Normal-coordinate scaling gives two independent standard three-dimensional Gaussians and hence a replacement displacement $\sqrt2|Z|$ after multiplication by $\sqrt{6\beta}$.

Only one observed staple changes. For unit $v,v'$, $v\cdot(v'-v)=-|v'-v|^2/2$. Since the old sum direction differs from $v$ by $O_P(\beta^{-1/2})$, its component along that direction is $O_P(\beta^{-1})$. Normalization by the sum's length six gives the standardized center displacement $\sqrt2|Z|/6$. The equal-covariance Gaussian TV formula then gives $\operatorname{erf}(|Z|/12)$, with the correct factor twelve. Compact-displacement uniformity and tightness justify using the deterministic heat-bath limit at the random displacement; boundedness permits both moment limits.

The angular formula gives the exact first moment in the target. Its displayed rational inequality was independently checked: after applying $\arctan c\ge c-c^3/3$, the lower expression is $31247/(2628\pi\sqrt2)$. The bounds $\pi<22/7$ and $\sqrt2<99/70$ give $15311030/5723784>8/3$. No decimal replay is needed.

For the new squared average, define the target's $H(p,a,b)$. Differentiating both sides once in $a,b$ gives
$$
\frac1{\sqrt\pi\,(p+a^2+b^2)^{3/2}},
$$
and both vanish on either coordinate axis. This proves the integral identity. All differentiations are justified by Gaussian domination on compact positive-$p$ intervals.

At $p=1/2$, $a=b=1/12$, put $z=1/(12\sqrt{37})$. Direct differentiation gives
$$
-\partial_pH=\sqrt{2/\pi}
\left[\arctan z+\frac{12}{73\sqrt{37}}\right].
$$
Multiplication by the $\chi_3$ radial-density factor $\sqrt{2/\pi}$ and then by eighteen proves exactly
$$
18\,\mathbb E\operatorname{erf}(|Z|/12)^2
=\frac{36}{\pi}\left[
\arctan\frac1{12\sqrt{37}}+\frac{12}{73\sqrt{37}}\right].
$$
The strict upper bound follows from $\operatorname{erf}x<2x/\sqrt\pi$ for positive $x$ and $\mathbb E|Z|^2=3$. Thus it is below $3/(2\pi)<1/2$.

Neither average proves a block contraction. The quadratic parallel conditional-mean map is $I-d^*d/6$. Its individual squared coefficients sum to one half, while the transverse Fourier eigenvalues approach one at small nonzero momentum. This remains after removing gradients. The target preserves the coherent cross-term obstruction.

## 8. Raw overlap and the trial threshold

Vertex-disjoint selected edges supply separate Haar factors under the wrong-replica gauge rotations. This is why the negative exponential moment factors under the swapped law; arbitrary overlapping selected words would not justify that argument. Combining it with the true pressure positive moment gives the affinity bound with exponent $-3m/4$ on $\beta$.

The gauge-invariant retained-slice obstruction has a different proof and limit order. For each fixed number of translates, the fixed-window curvature law gives the moments. Fourier integrability and Wick expansion make the limiting covariance between distant translated products vanish, so Cesàro averaging removes the variance only in the subsequent translate-count limit. The separating event then forces affinity to zero. The lag is a fixed lattice lag, not a fixed positive physical separation.

For the force trial, the thermal overlap is at most $p_0w+(1-p_0)(1-w)$. If a certificate has $u<1/2$, then $p_0>1/2$ and
$$
w\ge\frac{p_0-u}{2p_0-1}\ge1-u.
$$
The second inequality follows because its numerator difference is $(1-p_0)(1-2u)\ge0$. Thus $w\le1/2$ precludes the threshold at every period. The bare straight-coarse overlap bound applies to unweighted Haar pullbacks, including the constant trial, and not to a trial carrying the actual fine conditional vacuum factor. This is an estimator obstruction rather than a low-energy-state construction.

## 9. Ring normalization, midpoint coefficient and all-spin passage

The physical ring has one orthonormal holonomy character per doubled spin. There is no extra representation-dimension multiplicity in the physical trace. With $\log a_i=-C_i/(2\beta)+O_i(\beta^{-2})$ and $\beta=4/(g^2a^2)$, its first physical electric-flux energy tends to $3g^2\ell/8$.

The seam reduction acts on invariant operators in $\operatorname{End}(V_i\otimes V_j)$. Since the tensor decomposition is multiplicity free, the normalized coupled-spin projectors form a basis of dimension $1+\min(i,j)$. Common left and right rotations implement the output and input projections respectively. The right adjoint order in the spatial holonomy is correct.

The derivative normalization is essential and correctly retained. If the unnormalized edge matrix is $D B$, then $B_1=B'+(D'/D)B$. Substitution into the logarithmic derivative of $D^L\operatorname{tr}B^L$ includes the scalar mass derivative; using $B'$ alone would omit it.

At the midpoint, the incoming phase is scalar in each fixed total magnetic-weight space, so $B$ is diagonal. The outgoing phase after removal of $M\theta/2$ is $1-i\theta D_M/2+O(\theta^2)$, while the incoming derivative is $i\tan(\theta/2)D_M$. Their real product begins with $\theta^2D_M^2/4$. The vector projection gives $D_M=M(C_i-C_j)/C_k$, and the magnetic average is $\mathbb E M^2=C_k/3$. The radial limiting density is proportional to $u^2e^{-u^2/4}$ and has second moment six. These three factors prove $(C_i-C_j)^2/(2C_k)$, including the factor one half. The singlet contribution vanishes.

For arbitrary spins, subtracting the outgoing constant before taking the real part yields $\beta|d_k|\le C(i+j)^2$. The tail near the opposite angular endpoint remains integrable, and its exponential loss dominates the polynomial normalization. The one-link Fisher estimate supplies $a_i(\beta)\le(1+cC_i/\beta)^{-1/2}$. It can also be checked directly from $-\Delta f=C_if$, $|\nabla f|^2\le C_i(1-f^2)$ and the spherical heat-bath Fisher bound $I\le3\beta$.

On a fixed positive physical-time interval, $L(n-1)/\beta$ is bounded below. Monotonicity of $(1+x/\beta)^\beta$ allows a fixed sufficiently large lower coupling cutoff in the polynomial majorant; its power can absorb both spin multiplicity and the derivative factor. This gives a legitimate summable majorant over all spins before taking the limit. For each fixed label, $L/\beta\to0$ implies $q_k^L\to1$.

The limit ratio therefore has the stated numerator and denominator. The ordered pairs $(0,1)$ and $(1,0)$ contribute $3/2$ each, giving the coefficient three at late continuum time. For a uniform estimate over all later times on fine meshes, the upper bound extracts the **finite-mesh** $a_1^{L(n-n_0)}$ from every nonvacuum pair. The lower bound uses positivity of each complete pair's first Taylor form from the freshly read parent `seam.md`; it does not assume every individual coupled-channel derivative is positive. Keeping the first two pairs and controlling the denominator gives the matching lower rate.

The finite-mesh exponent cannot be replaced by its limit for unbounded times without a further rate estimate. The target correctly keeps $\Delta_a$ in that uniform claim. The ring is a fixed-circumference $1+1$ calibration and does not establish the four-dimensional weak-coupling input.

## 10. Limit-order and evidence conclusions

Four distinct limiting arguments remain separate in the final target:

1. The force, score and information gap exponents are extracted by sending time to infinity at each fixed regulator.
2. The equilibrium influence limit uses growing even four-tori with the stated pressure qualification.
3. The gauge-invariant overlap obstruction takes refinement first at fixed translate count and only then sends that count to infinity; its lag remains fixed in lattice units.
4. The ring first takes refinement at fixed positive circumference and time, then may take continuum time large. Its assertion uniform over all later times instead uses the finite-mesh gap.

No interchange that would supply a four-dimensional physical-time bound is made. The missing estimates are the joint conditional responses or an alternative whole-state thermal bound along weak-coupling refinement. All reviewed control readings, quadrature claims, hosted-model records, and Lean claims remain unverified by this analytical review. The final target's retained mathematical claims and its two new analytical additions pass at the exact hash above.
