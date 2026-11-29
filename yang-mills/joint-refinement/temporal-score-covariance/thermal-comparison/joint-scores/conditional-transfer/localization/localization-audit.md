# Physical-cube localization: source audit and analytical extensions

**Author:** Kirtus Justus.  
**Preparation:** ChatGPT, acting as Director B4, with three internal same-model reviewers.  
**Scope date:** 29 November 2026.  
**Disposition:** Verified within the stated finite-regulator and observable restrictions. The all-state physical-cube estimate and continuum construction remain open.

## 1. Source boundary and continuity

The audited G4 head is a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8 in [PR 59](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/59). Its three commits after fdc37c07133f22239dc940b133218fa99fcbd6f9 add the localization package and amend the parent README and check manifest. The earlier slab sources are unchanged in that comparison. B4's preceding analytical work is [PR 72](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/72), head f342b3d8904be0bea5a3ec1e04bf392dd3401ec0.

Root read all 17 Markdown files in the new localization directory completely and checked their Git blob identities against the immutable comparison. The 16 files other than the Z4 handoff are the analytical source scope here, including the package README. The Z4 handoff was read for context; its simulation, quadrature, seeds, statistical quantities and linked results were not independently audited or replayed. The joint pressure prerequisite was also completely reread and its unchanged identity checked at the new pin.

The source manifest and internal review receipts give exact bytes, hashes and per-reviewer scope. A4's PR 70 head remained c85cb26051e63abd1552a738bb1ac7d2f1721811 at the initial intake; its completed PR 72 audit is carried forward, not represented as a new review of new A4 work. The working external roster remains A4 and G4 under the user's last instruction. Internal reviewer task names do not denote these external directors.

All new mathematical verification here was analytical. No scientific code, numerical integration, simulation, Lean build or external model was run. File hashing, immutable retrieval, text packaging and Git operations establish artifact identity only. The peer's replay, formal-check and recursive-model claims remain peer provenance.

For compact citations below, the following links identify the relevant pinned source groups:

- [Threshold](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/threshold.md), [profile](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/profile.md), [boundary](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/boundary.md), [core](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/core.md).
- [Loops](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/loops.md), [adjacent lines](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/ribbons.md), [two links](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/two-links.md).
- [Full ribbon](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/full-ribbon.md), [typical ribbon](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/typical-ribbon.md), [collective curvature sum](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/collective.md).
- [Plaquette sector](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/plaquette-sector.md), [higher spin](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/higher-spin.md), [separated products](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/separated-products.md), [leakage](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/leakage.md), [gapless control](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/seam-periods/slab/localization/control.md).

## 2. The improved projection comparison is valid

Let \(Q_e=I-E_e\) be the orthogonal conditional update projections and \(G=\sum_eQ_e\). For the same weighted pinned cube as the source, average over the 16 choices of reflected link endpoints and all translations. Write \(W_j=\sum_xu(x)^j\), \(D_1\) for a one-axis unit-shift overlap loss, \(D_2\) for a two-axis unit-shift loss, and
\[
 C=(2D_1+D_2)/4,\qquad \alpha=(D_1+3C)/4.
\]
Reflection averaging makes the missing overlap exactly \(D_1\) for parallel cofacial links and \(C\) for perpendicular cofacial links. Every other distinct pair has at least its corresponding loss. A pair sharing no plaquette commutes.

Writing \(G_\mu=\sum_{e\parallel\mu}Q_e\), subtract the ordered-product form
\[
 CG^2+(D_1-C)\sum_\mu G_\mu^2
 =\alpha G^2+(D_1-C)\sum_\mu(G_\mu-G/4)^2.
 \tag{2.1}
\]
No commutativity of the four \(G_\mu\) is used in this identity. After subtraction, every potentially noncommuting off-diagonal coefficient is zero. The remaining off-diagonal coefficients multiply commuting projections and are nonnegative. The diagonal loss is exactly \(-D_1G\).

Thus a uniform conditional local gap \(\gamma_R\) gives
\[
 (W_2-\alpha)G^2\succeq(\gamma_RW_1-D_1)G.
 \tag{2.2}
\]
The comparison uses the weighted local generator's gap on the relevant invariant fibre space. It cannot be read as a bound for an unweighted gap without another comparison.

For the linear tent, \(W_1/R^4\to1/5\), \(W_2/R^4\to1/15\), \(D_1/R^2\to1/2\), giving threshold \(5/2\). The source's larger comparison weight
\[
 u=m+k\,m(s-m),\qquad k=3/5
\]
dominates the original linear form before squaring and gives \(131/55\). Here \(m,s\) are the first two ordered inward distances. Its moments
\[
 A_k=1/5+k/30,\quad
 B_k=1/15+2k/105+k^2/420,\quad
 L_k=\tfrac12(1+2k^2/15)
\]
recompute directly from the Dirichlet spacing distribution. The common kernel is constant on a fibre because the finite Wilson density is positive and every active coordinate can be refreshed.

The inherited transfer comparison takes the temporal circumference to infinity first, at fixed spatial regulator, and then takes large separations. Its implication is
\[
 a\Delta\ge\tfrac18\operatorname{arsinh}(\sqrt g/18).
 \tag{2.3}
\]
Consequently a margin \(\delta>0\) above \(L/A\) in the scaled local gap, at \(aR\to\ell\), gives
\[
 \liminf\Delta_{\rm phys}\ge
 \frac{\sqrt{\delta A/B}}{144\ell}.
 \tag{2.4}
\]
This is a conditional transfer implication. The required Wilson physical-box lower bound has not been proved.

## 3. A further exact profile refinement

An internal B4 reviewer derived the following new profile. Root independently recomputed its derivatives and moments. Let \(m,s,t\) be the first three of the four inward distances, and put \(q=s-m\), \(r=t-s\). Choose
\[
 u=m+\tfrac12mq+\tfrac12mqr.
 \tag{3.1}
\]
It obeys \(m\le u\le1\), so the original linear-tent gap remains a lower bound for the comparison generator. To check the upper bound, \(q(1+r)\le q+r\le1-m\), and
\[
 u\le m[1+(1-m)/2]\le1.
\]
In the ordered coordinates its three potentially nonzero derivatives are
\[
 u_m=1+\tfrac12(q-m)(1+r),\quad
 u_s=\tfrac12m(1+r-q),\quad
 u_t=\tfrac12mq.
 \tag{3.2}
\]
All are nonnegative on \(m,q,r\ge0\), \(m+q+r\le1\); for the first, \(m(1+r)\le1\) suffices. The profile is continuous across tie planes, permutation symmetric, reflection even, and zero at the boundary. Coordinate monotonicity gives monotone autocorrelations by layer-cake overlap of centered intervals. Reflection averaging in Fourier coordinates gives \(D_2\le2D_1\). These are precisely the facts needed by (2.2).

Under uniform measure on the cube, \((m,q,r,1-t)\) has Dirichlet parameters \((1,1,1,2)\), hence
\[
 E[m^iq^jr^h]=\frac{24\,i!j!h!}{(i+j+h+4)!}.
 \tag{3.3}
\]
Set \(A=\int u\), \(B=\int u^2\), \(L=\frac12\int(\partial_1u)^2\). The resulting exact values are
\[
 A=\frac{23}{105},\qquad B=\frac{2953}{37800},\qquad
 L=\frac{1747}{3360}.
 \tag{3.4}
\]
For an explicit arithmetic check,
\[
 \begin{split}
 A&=\frac15+\frac1{60}+\frac1{420},\\
 B&=\frac1{15}+\frac1{105}+\frac1{840}
      +\frac1{1680}+\frac1{7560}+\frac1{75600}.
 \end{split}
\]
Fourfold symmetry and the factor 2 in each inward-coordinate derivative give
\[
 \int(\partial_1u)^2=E[u_m^2+u_s^2+u_t^2]
 =1+\frac14\left(
 \frac2{15}+\frac4{105}+\frac1{210}
 -\frac2{105}-\frac1{420}+\frac1{210}\right)
 =\frac{1747}{1680}.
\]
The zero-extended profile is Lipschitz. Rescaled first differences converge almost everywhere off its tie and reflection planes and have a uniform bound, so these integrals are the lattice limits required in (2.2).

Therefore the same original linear-tent hypothesis is sufficient at the lower threshold
\[
 \boxed{\displaystyle
 \liminf R^2\gamma_{R,1}>\frac{1747}{736},\qquad
 \frac{131}{55}-\frac{1747}{736}=\frac{331}{40480}>0 .}
 \tag{3.5}
\]
If the margin above \(1747/736\) is \(\delta>0\), (2.4) becomes
\[
 \liminf\Delta_{\rm phys}
 \ge\frac1{144\ell}\sqrt{\frac{8280}{2953}\,\delta}.
 \tag{3.6}
\]
This is a modest exact sufficient-threshold improvement. No optimality is claimed, and its unknown physical-box premise is unchanged.

## 4. Boundary and core qualifications survive the audit

The exterior-axis linear test is legitimate on a pinned fibre: a noncentral loop wholly in the fixed exterior supplies a colour axis, its central exceptional set has probability zero, and interior derivatives do not act on it. Under simultaneous gauge changes of exterior and interior, the axis and transported curvature rotate together. Uniform conditional characteristic estimates allow this varying exterior axis without assuming independence.

For the compactly approximated trial in the source, the linear quotient is exactly
\[
 \frac{\pi^2}{10}+\frac74-\frac{217}{24\pi^2}<\frac{183}{100}.
 \tag{4.1}
\]
The logarithmic cutoffs have vanishing weighted second-derivative error, including mixed longitudinal derivatives. The strict bound follows analytically from \(\pi<22/7\), without using the peer's numerical replay. This is a typical ultraviolet statement requiring \(R^5/\sqrt\beta\to0\). It does not establish failure of the original linear tent at fixed physical side.

For a squared taper, a window \(r=o(R)\) with \(r^5/\sqrt\beta\to0\) exists for every joint divergence of \(R,\beta\). The radial bounded curvature readout avoids any exterior colour reference. With
\[
 h(s)=s^{-1/2}\psi(-\log s/L)
\]
for a fixed compact bump, the weighted longitudinal quotient is
\[
 \frac{\int s^2h'^2}{\int h^2}
 =\frac14+L^{-2}\frac{\|\psi'\|^2}{\|\psi\|^2},
 \qquad
 \frac{\int s^2h^2}{\int h^2}\le e^{-2L}.
\]
Choose the smooth spatial trial, then fixed \(L\), then the fixed bounded-readout parameter, before refinement. The source's conclusion follows:
\[
 \mathbb P\{R^2\gamma_{R,2}<1/3+\varepsilon\}\to1.
 \tag{4.2}
\]
This holds also at physical box size and lies below the squared-taper sufficient threshold 2. For stronger fixed tapers \(p>2\), the additional factor \((r/R)^{p-2}\) makes the scaled gap tend to zero in probability.

The alternative core condition
\[
 \|Bf\|^2\ge\lambda_R\langle f,B_{\rm in}f\rangle
 \tag{4.3}
\]
does not charge the boundary window, whose denominator can be zero. Its global translation comparison retains \(D_1\) in the numerator and \(W_2-\alpha\) in the denominator. This is a useful change of hypothesis, provided it holds on the full relevant interacting sector.

The source's Gaussian calibration checks on first chaos: for precision \(K=d^*d+\mu^2I\), the conditional one-link Gram is \(K_C/(6+\mu^2)\). Hence the interior bound gains \(\mu^2\theta^2/(6+\mu^2)\). A boundary gradient \(v=d1_x\) instead has \(K_Cv=\mu^2v\) and contact covariance, demonstrating why an ordinary pinned auxiliary gap can be small while the physical Gaussian transfer energy is positive. Gaussian first-chaos invariance justifies that restricted transfer argument; it is not available for the Wilson plaquette sector.

## 5. What the ribbon estimates actually control

On separated rectangles the conditional link incidence graph splits into singleton and corner blocks. Relative to independent one-link staple tilts, one corner has one bounded plaquette factor, with density oscillation at most \(e^{2\beta}\). The conditional variance infimum and product tensorization give a block gap at least \(e^{-2\beta}\). This proves the interior form estimate on all joint functions of the selected links and the fixed outer exterior, uniformly in their number and lengths. Updating outside that support fixes such a function, even though applying an update inside it can produce new dependence outside the support.

For adjacent winding rows without intermediate rungs, each longitudinal column is a separate block. Its \(j-1\) mixed faces cost \(e^{-2(j-1)\beta}\). Two or three rows clear inverse-square scaling on the prescribed bare trajectory. Adding every rung connects the cells and calls for the source's genuine chain argument.

### All exteriors, one row of cells

A prefix splice of a one-row ribbon cuts at most one cell. The two-density ratio costs \(e^{4\beta}\). For an interval of \(n\) active links this gives
\[
 {\rm Var}(f)\le2n e^{4\beta}\sum_i\|Q_if\|^2.
 \tag{5.1}
\]
After integrating the private rails, rung transitions contract forward and reverse oscillations by at most \(q=\tanh\beta\), including arbitrary endpoint tilts. Across \(h\) cells the two conditional kernels have contraction \(q^h\), so their positive forward–reverse composition gives maximal correlation at most \(q^h\). This uses an \(L^2\) spectral argument, rather than inferring maximal correlation from weak convergence.

For \(h=\lceil2e^{2\beta}\rceil\), the selected-rung heat bath has gap at least \(1/2\). The two-colour sweep bound gives
\[
 c_0=1-(1+1/8)^{-1/2}>0.
\]
Conditioning on either selected colour leaves independent intervals of at most \(6h+1\) active links. Combining their variances gives
\[
 {\rm gap}_{\rm ribbon}\ge
 \frac{c_0e^{-4\beta}}{4(6h+1)}
 \ge\frac{c_0}{76}e^{-6\beta}.
 \tag{5.2}
\]
This is uniform in length and exterior, but exponent 6 does not clear the prescribed logarithmic trajectory.

### Typical exteriors

For an interior rung the four private faces give an exterior unary field \(b\). At \(|b|\ge4-K/\beta\), integrating that rung gives
\[
 M_b(u,v)=d_0(\beta|b+u+v|).
\]
The Hessian of its logarithm and the normalized row-ratio bound make the two-cell contraction deficit at least \(c_K e^{-\beta}\). Positive integration over the left and right rail variables preserves the cross-ratio bound, even with their arbitrary unary fields.

The unchanged joint pressure bound controls any specified set of distinct private faces:
\[
 E\exp\!\left(\alpha\beta\sum_{p\in P}X_p\right)
 \le C_\alpha^{|P|},\qquad 0<\alpha<1/4.
 \tag{5.3}
\]
The constant is uniform in the stated regime with bounded \((\log\beta)/V\); this condition absorbs the finite-volume pressure factor. A bad rung forces a private action sum at least \(K/\beta\). Choosing \(K\) so that \(p=C_\alpha^4e^{-\alpha K}<1/64\), the probability of any \(k\) specified bad rungs is at most \(p^k\). No independence between them is assumed.

For spacing \(h\asymp e^\beta\), failure of having enough good middle rungs in any full separator interval has probability at most \(Le^{-ch}\). The same interval comparison as above therefore proves, on its complement,
\[
 {\rm gap}_{\rm ribbon}\ge c e^{-5\beta}.
 \tag{5.4}
\]
At the prescribed slope \(\beta/\log R\to11/(3\pi^2)\), its scaled lower bound grows as
\[
 R^{\,2-55/(3\pi^2)+o(1)}.
\]
The exponent is positive. This is a ribbon of fixed physical length and one lattice cell of width. It does not control a four-dimensional physical cube.

### Averaging and coefficients

For deterministic signed plaquette coefficients \(b_i\), two private rail links per cell give
\[
 \langle F_b,B_{\rm in}F_b\rangle
 \ge\tfrac12w_{\min}e^{-12\beta}\sum_i b_i^2.
 \tag{5.5}
\]
Together with \(\|F_b\|_\infty^2\le L\sum_i b_i^2\), the exceptional-energy loss is relatively at most
\[
 2w_{\min}^{-1}e^{12\beta}L(3L+1)\mathbb P(H).
 \tag{5.6}
\]
The superexponential-in-\(\beta\) probability \(Le^{-c e^\beta}\) dominates this factor whenever \(\log L=O(\beta)\).

A new bounded extension makes the coefficient qualification quantitative. If \(b\) depends only on the pinned outer-cube exterior, let \(S=\sum_i b_i^2\) and suppose \(0<ES<\infty\). The same argument gives the relative error
\[
 \varepsilon_b\le
 2w_{\min}^{-1}e^{12\beta}L(3L+1)\frac{E[S1_H]}{ES}.
 \tag{5.7}
\]
For \(q>1\), Hölder bounds the last ratio by
\[
 \frac{(ES^q)^{1/q}}{ES}\,
       \mathbb P(H)^{1-1/q}.
 \tag{5.8}
\]
A moment ratio of at most exponential size in \(\beta\) therefore still gives \(\varepsilon_b\to0\). Without that concentration control, the unconditional bad-event probability does not by itself bound the coefficient-weighted error. If coefficients depend on active links outside the ribbon, the identity \(Bf=B_{\rm ribbon}f\) itself fails and this extension does not apply.

The accompanying ribbon review gives the full derivation and a direct width-two comparison. Repeating the same method on two rows of cells gives an interval splice cost \(e^{8\beta}\), separator spacing \(e^{2\beta}\), and a typical lower bound of order \(e^{-10\beta}\). That bound falls short of the matched inverse-square scale. It is a lower estimate from this method, not an upper bound on the true width-two gap. Keeping the \(e^{8\beta}\) splice loss already exceeds the allowable exponent \(6\pi^2/11\); improving screening alone cannot repair that particular comparison.

## 6. Two-link and score checks

For neighbouring links the transformed conditional density is
\[
 \rho(x,y)\propto e^{\beta(a\cdot x+b\cdot y+x\cdot y)}.
\]
The full normalized kernel satisfies the source's Gaussian domination near typical aligned fields \(a,b\to5n\). This is Hilbert–Schmidt convergence after rescaling about its unique maximizer, so it controls rare-value optimizing functions as well as bounded fixed tests. The Gaussian precision has diagonal \(6I\) and off-diagonal \(-I\); its maximal correlation is \(1/6\).

The bad-exterior construction is also available without relying on the incidence replay. For a parallel pair, the opposite longitudinal edge of each private face is a private pivot. For a perpendicular pair, use the opposite edge parallel to that face's active edge. For periods at least six these ten pivots are distinct and occur in no other of the eleven relevant faces. They realize \(a=b=0\), where a centered linear coordinate correlation tends to one. Positivity of the Wilson density makes every neighborhood have positive marginal probability. Thus typical convergence to \(1/6\) and essential-supremum convergence to one are compatible.

For the plaquette score, removing one link leaves six disjoint-interior return paths and no four-cycle. Four target derivatives therefore isolate its signed coefficient even in the full overlapping face sum. The quaternion word count is 21 scalar products and 20 in each imaginary direction, giving
\[
 J=20+W_p^2.
\]
The adjoint bound is \(K_\beta=81\cdot52(1+6\beta)^4\), with
\[
 52=\sum_{j=0}^{4}{4\choose j}{\rm Bell}(j)
   =1+4+12+20+15.
\]
The 456 Gram-row count uses integration by parts and closed-star support. It does not assume decorrelation of distant faces in the Wilson measure. Duality then verifies the source constant
\[
 \frac{400u_0}{6\cdot456(81\cdot52)^2(1+6\beta)^8}.
 \tag{6.1}
\]
The fixed-spin source proof is valid with its stated nonoptimal power. Its local polynomial Gram argument loses \(2d\) powers in the pairing; the [new finite-jet theorem](mixed-score-coercivity.md) shows that only \(\max\{0,2d-4\}\) are required. It also extends separated fundamental products to arbitrary character tensors at fixed \(d,k\):
\[
 \|BF\|^2\ge
 \frac{c_{d,k}u_0}{M(1+6\beta)^{\,k\max\{8,4d\}}}
 \langle F,B_{\rm in}F\rangle.
 \tag{6.2}
\]
The tensor proof conditions on one link per separated face, obtaining a product of tilted Haar laws only under that conditioning. Nontrivial characters in every factor and a fixed tuple size are required for the mixed-derivative isolation.

## 7. The missing closure is exact at every positive coupling

Let \(p,t\) be adjacent coplanar faces, \(e\) their shared edge and \(W_{\rm rec}\) the six-edge rectangle trace. On the full finite periodic torus, every additive elementary-face function has zero product-Haar pairing with \(W_{\rm rec}\): at least one rectangle edge is absent from that face's dependence. This holds for any single-face function, not just a fixed character cutoff.

Only \(-E_eW_p\) in \(GW_p\) can have nonzero pairing. If the two marked return paths have inner product \(X\), averaging the other four paths gives the conditional value \(r\phi'(r)/(2\beta)\), where \(r=\sqrt{2+2X}\) and \(\phi\) is a strictly convex radial averaged log-partition function. That value is strictly increasing in \(X\). Since \(EX=0\) and \(X\) is nondegenerate, the covariance is strictly positive. Hence
\[
 \int (GW_p)W_{\rm rec}\,d{\rm Haar}<0
 \qquad(\beta>0).
 \tag{7.1}
\]
At small coupling the value is \(-\beta/16+O(\beta^3)\).

There is a stronger finite-regulator closure statement. Write \(d\mu_\beta=\rho\,d{\rm Haar}\), with positive continuous density on the finite compact configuration space. The functional
\[
 {\cal L}(f)=\int fW_{\rm rec}\,d{\rm Haar}
 =\left\langle f,\frac{W_{\rm rec}}{\rho}\right\rangle_{L^2(\mu_\beta)}
 \tag{7.2}
\]
is continuous because \(\rho\) has a positive minimum. It annihilates the entire closed linear span \(\mathcal A\) of additive elementary-face functions. If \(c_\beta=-{\cal L}(GW_p)>0\), then
\[
 {\rm dist}_{L^2(\mu_\beta)}(GW_p,\mathcal A)
 \ge\frac{c_\beta}
 {(\int W_{\rm rec}^2/\rho\,d{\rm Haar})^{1/2}}>0.
 \tag{7.3}
\]
Thus taking the spin cutoff to infinity does not cure the additive sector's failure of invariance. This assertion is at fixed finite regulator. The denominator in (7.3) has no useful uniform control here; neither its positivity nor the Haar coefficient proves a nonvanishing leakage size in the continuum.

The distinction has an exact block identity. If \(P\) projects onto a proposed observable space, \(Q=I-P\), and \(A=PGP\) on that space, then
\[
 PG^2P=A^2+(QGP)^*(QGP).
 \tag{7.4}
\]
The nonnegative leakage term can supply the margin in a restricted second-to-first moment inequality even when the compressed energies are small. The projection-filter argument additionally needs control under individual update projections, not merely under their sum.

A unit-rate four-state example makes this obstruction explicit without small update rates or unbounded readouts. For two signs \(x,y\), put
\[
 \mu_\rho(x,y)=\tfrac14(1+\rho xy),\qquad
 \rho=1-\delta,\quad 0<\delta<1/2,\quad G=Q_x+Q_y.
\]
The strictly positive law has normalized eigenvectors
\[
 v_+=\frac{x+y}{\sqrt{2(1+\rho)}},\qquad
 v_-=\frac{x-y}{\sqrt{2(1-\rho)}}
\]
with eigenvalues \(\delta\) and \(2-\delta\). The third centered eigenvector \(xy-\rho\) has eigenvalue 2, so the full gap is \(\delta\). Take
\[
 f_\delta=\sqrt{1-\delta}\,v_++\sqrt\delta\,v_-.
\]
It is centered and has norm one and supremum norm \(\sqrt2\). Its first and second moments are
\[
 \langle f_\delta,Gf_\delta\rangle=\delta(3-2\delta),\qquad
 \|Gf_\delta\|^2=\delta(4-3\delta)
              \ge\langle f_\delta,Gf_\delta\rangle.
 \tag{7.5}
\]
Thus a uniform constant 1 holds on the entire linear span of this readout, while its spectral mass \(1-\delta\) lies at energy \(\delta\to0\). In particular
\[
 \langle f_\delta,G^{-1}f_\delta\rangle
 =\frac{1-\delta}{\delta}+\frac{\delta}{2-\delta}\longrightarrow\infty.
\]
This example concerns a linear space, not all nonlinear functions of the readout; those functions already recover the full four-state algebra. It is an auxiliary reversible heat-bath example, with no claim to model the Wilson continuum limit.

The Gaussian control provides a separate spectral warning on a larger restricted class. Its conditional separated-rectangle blocks have maximal correlation \(1/(6+\mu^2)\), hence a uniform restricted all-nonlinear-function gap at least \(5/6\). With \(\mu=a^2\), its actual smallest physical transfer energy is
\[
 2a^{-1}\operatorname{arsinh}(a^2/2)\longrightarrow0.
\]
It follows that even all functions on each allowed sparse support, with a common lower constant, do not imply the desired full physical gap.

## 8. Research disposition

The audited additions establish real finite-regulator control: the orientation comparison pays much less for noncommuting overlaps; the ribbon theorem clears matched scaling on its stated typical width-one support; the mixed-score construction treats arbitrary signs and all elementary faces uniformly in the exterior. The new profile, finite-spin power, character-tensor extension and controlled-coefficient estimate strengthen these results within their explicit domains.

The main open estimate is still collective. It must control coherent fields on supports enlarged by updates, or provide a quantitative substitute for invariance that suffices for the physical transfer argument. A large second-to-first stochastic spectral-moment quotient on a noninvariant class does not exclude a small low-energy component. No uniformly surviving physical overlap, full interacting core lower bound, nontrivial continuum construction or mass-gap theorem is supplied by this deposit.
