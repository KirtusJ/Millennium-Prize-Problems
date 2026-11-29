# A4 audit of the time exterior and its normalization

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Assessment:** Same-model-family internal analytical review.  
**Source pin:** G4 PR59, 4d310e9510e69ea1bbb0676902f0d50a93093fd6.  
**Scope:** The spatially confined Wilson tube in periodic-time.md; its mobile-seam and local-comparison inputs; the four-link variance argument in cut-shift/wilson.md. No review of G4's numerical evidence or a full audit of PR59 is claimed.

## Disposition

The challenged tube theorem survives the checks below on its written domain. I did not find a counterexample to its positive standardized shift while the lateral walls remain prescribed. In particular, the proof retains the changed exterior normalization rather than replacing an averaged ratio with a ratio of conditional means.

This result concerns a tube of spatial width $\ell$ and source separation $m=j\ell$ satisfying $\ell\le\beta^{1/256}$, with $j>0$ fixed, $m$ even, and $N/\ell$ sufficiently large. Its stated conclusion is uniform over even $P\ge2m+2$. The spatial walls, Fourier coefficients and ordered transports are part of the experiment. The proof supplies neither a lower bound under the unrestricted spatial marginal nor a result at fixed positive physical separation.

A new quantitative conditional-moment lemma appears below. It explains exactly what protects the sign against arbitrary exterior reweighting. A separate positive-kernel argument removes temporal parity from the isolated tube result; it does not remove spatial walls or supply the two-cut reflection formula for odd periods.

## 1. A period-uniform one-step bound

Let $T_b$ denote the symmetric kernel with the full temporal action and half the spatial action on each end. For even $P\ge2$,
$$
Z_P(b)=\operatorname{Tr}T_b^P=\|T_b\|_P^P.
$$
The insertion of $\exp(\beta A_t/2)$ gives exactly
$$
\frac{\operatorname{Tr}(T_{\beta/2}T_\beta^{P-1})}
{\operatorname{Tr}T_\beta^P}.
$$
Schatten Hölder bounds its absolute value by
$$
\frac{\|T_{\beta/2}\|_P\|T_\beta^{P-1}\|_{P/(P-1)}}
{\operatorname{Tr}T_\beta^P}
=\left(\frac{Z_P(\beta/2)}{Z_P(\beta)}\right)^{1/P}.
$$
Self-adjointness and even $P$ suffice here; positivity of the transfer is not needed for this step. A bounded kernel on a compact probability space is Hilbert–Schmidt and belongs to every Schatten class of index at least two. There is no unproved one-step trace-class premise.

Restricting all free links to eigenangle balls of radius $\beta^{-1/2}$ costs at most $C P\ell^3(1+\log\beta)$ in the logarithm of the partition. There are $O(P\ell^3)$ links and plaquettes, including those adjacent to the fixed walls. The $P$th root removes the period. The numerator partition is at most one because the Wilson deficits are nonnegative. This gives the stated exponential moment with no union bound over all time slices.

The source estimate also has the required uniformity. Bounded incidence gives a total squared displacement $O(\ell/\beta)$, since $\|S\|^2=\ell$. The chord-distance identity for the Wilson deficit and Young's inequality imply, for every fixed colour,
$$
|\log G(u)|\le\epsilon\beta A_0+C_\epsilon\ell.
$$
The same pointwise bounds pass to the positive colour average. Taking $\epsilon$ small enough controls both $\mathbb E G^2$ and $\mathbb E G^{-1}$ by the one-step moment; Jensen gives
$$
1/\mathbb E G\le\mathbb E G^{-1}.
$$
Thus the changed-law tail bound includes the actual denominator.

For the two specified faces, failure of the plaquette cutoff forces $A_t\ge\eta_e/2$ for one specified step. Here $\eta_e=\beta^{-1+1/32}$. The source estimate and Cauchy–Schwarz yield
$$
\mu(E^c),\quad\frac{\mu(G\,1_{E^c})}{\mu G}
\le \exp[-c\beta^{1/32}],
$$
after changing $c$. The entropy cost $\ell^3(1+\log\beta)$ is smaller because $3/256<1/32$. This is a two-face statement even when $P$ is arbitrarily large.

## 2. Geometry and the boundary-induced mean

The face gauges in the source keep every lateral vertex fixed. The residual last normal link on a direction-1 column cannot simply be gauged away. The rectangular transport to the wall bounds it using at most $O(\ell^2)$ good plaquettes. This is the needed check against dropping an upper-face holonomy. It gives the displayed $C\ell^2\sqrt{\eta_e}$ logarithm bound.

On the relative spatial one-form space, component $i$ uses midpoint cosines in coordinate $i$ and sines in the other two coordinates. For all positive mode indices, gradients span $s=(s_1,s_2,s_3)$ and the curl form is
$$
|s|^2|v|^2-|s\cdot v|^2.
$$
If one index is zero, only the component normal to that coordinate exists; it is transverse and retains the two nonzero sine frequencies. Two zero indices leave no one-form component. Consequently the transverse space has
$$
8\sin^2\!\left(\frac{\pi}{2\ell}\right)\le\lambda\le12.
$$
The constant normal cosine has a different normalization from a nonconstant cosine; using normalized coordinate bases gives the same curl multiplier and does not create a zero mode.

With $D=\lceil C_0\ell\log\beta\rceil$, the two end-to-cut coefficients solve the scalar Dirichlet recurrence. Their exponential decay is at least $\exp[-c_0(D-k)/\ell]$. Since
$$
\|q\|_2\le C\ell^{-1/2},\qquad
\|Y_\pm\|_2\le C\ell^{3/2}\beta^{1/32},
$$
the cut mean obeys
$$
|M|\le C_j\ell\beta^{1/32-c_0C_0}=o(\ell^{-1}).
$$
For example, $c_0C_0>1$ is more than sufficient: after multiplication by $\ell$, the worst polynomial power is $2/256+1/32=5/128$. The bound covers every good end polarization. It is not a statement about only the source mode.

The source shift and covariance are independent of these prescribed end values in the Gaussian comparison. Assigning the shared spatial seam action once gives
$$
J=\ell\left[\sinh\alpha\,\coth(D\alpha)+\lambda/2\right],\qquad
K=\ell\left[\sinh\alpha\,\coth(D\alpha)-\lambda/2\right].
$$
Both remain positive and comparable to one. In particular $\sinh\alpha>\lambda/2$ follows from
$\sinh^2\alpha=\lambda+\lambda^2/4$.
The shift is
$$
B=\langle q,d_sS\rangle
\frac{\sinh((D-k)\alpha)}{\sinh(D\alpha)}
\frac{K}{J+K}\asymp_j\ell^{-1}.
$$
The variance satisfies $V\asymp_j\ell^{-2}$. The lower bound retains the fluctuating seam amplitude. The upper bound follows by extending free zero-boundary potentials to the periodic torus and comparing the projection variational problem. This does not extend arbitrary prescribed boundaries by zero without their curl cost.

## 3. Compact comparison and normalized averaging

The buffer width still fits $H=2D\le\beta^{1/128}$ for sufficiently large $\beta$. The new raw boundary bound is $b_0=\beta^{-15/32}$. The required estimates have margin:
$$
H^2b_0=O(\beta^{-29/64})=o(\beta^{-2/5}),\qquad
H^4\beta b_0^2=O(\beta^{3/32})=o(\beta^{1/5}).
$$
The first estimate controls the affine boundary curl mean; the second is the extra fixed-boundary cost in the small-ball partition bound.

With $\rho=O(H^2\beta^{-2/5})$, the manuscript's conservative action budget is
$$
\beta H^5\rho^3=O(H^{11}\beta^{-1/5})
=O(\beta^{-73/640})=O(\beta^{-1/10}).
$$
The Haar error is smaller. The scaled observable error
$O(H^7\beta^{-3/10})$ also tends to zero faster than $\beta^{-1/10}$ in this window. Its source-frame dependence is controlled because changing a small log by $s_eu$ is exactly the identity transformation at $s_e=0$ and its displacement derivative differs from the identity by $O(H\rho)$.

The good-domain comparison controls the second and fourth moments, not merely bounded-test total variation. Gaussian moments through order eight remain bounded after the $\ell$ scaling; the compact observable has a deterministic polynomial bound and the two respective bad probabilities are exponential.

Crucially, good-end baseline and changed conditional moments have leading terms
$$
3\ell^2V,\qquad 3\ell^2V+\ell^2B^2,
$$
and the baseline fourth moment has leading term $15\ell^4V^2$.
These are independent of the exterior and the colour. They may therefore be averaged using different normalized baseline and changed laws. There is no need to identify those laws. The result is
$$
\frac{\mu(GF)/\mu G-\mu F}{\sqrt{\operatorname{Var}_\mu F}}
=\frac{B^2}{\sqrt6\,V}+o(1).
$$
A covariance that would be uncontrolled for general exterior data has been controlled here by the small uniform mean, rather than discarded.

For $P<4D+2$, the spatial relative forest fixes the periodic tube without leaving a free flat temporal holonomy: its value is pinned to identity on the lateral wall and flatness transports it to the interior. The one-face change of variables cancels the inward and spatial parts and leaves the outward temporal tilt. This gives
$$
B_{\rm per}=\langle q,d_sS\rangle[g(k)-g(k+1)].
$$
Its numerator factors as
$e^{-\alpha k}(1-e^{-\alpha})(1-e^{-\alpha(P-2k-1)})$.
The condition $P\ge2m+2$, with $2k=m$, keeps the final factor uniformly positive at fixed aspect. The time-tent lower variance bound can be supported over a distance comparable to $\ell$ with constants depending on $j$. This closes the short-period case without borrowing the long-buffer approximation.

## 4. Four-link variance floor: separate scope

The full-torus proof in cut-shift/wilson.md is consistent with the specified ordered spatial tree. Its selected 12-plaquette lies at $x_3>0$, so its four edges are absent from that tree. Fixing all other links therefore fixes every transport frame.

Projecting in every one of the four free links onto the spin-one matrix-coefficient space kills a product of two curvature terms unless both plaquettes use all four links. With distinct elementary perimeters, only the selected squared term survives. Its coefficient is
$$
-\frac14\beta q_p^2\chi_1(U_p),
$$
whose product-Haar norm is $\beta q_p^2/4$. Subtracting any scalar cannot remove this projection.

The comparison from Haar to the conditional Wilson law is also coherent. Perturbing four links within eigenangle $r=(1+\beta)^{-1}$ changes at most 24 plaquette terms, each by at most $4r$, giving the uniform $e^{96}$ density comparison. In stereographic coordinates the cleared numerator has degree at most four in each three-vector, total degree at most sixteen. Rescaling the four balls loses at worst $r^{16}$ in coefficient norm, hence $r^{32}$ in the squared integral. The finite-dimensional Gram matrix argument is uniform in the four centers. Combining this with $|q_p|\ge c/\ell^2$ gives the stated crude variance floor.

This check does not certify a signed full-torus numerator. Nor is that selected plaquette automatically a free four-link subsystem after spatial walls are pinned. The tube proof obtains its variance floor from its own Gaussian comparison, so it does not make that invalid substitution.

## 5. Quantitative protection against arbitrary normalization changes

The following lemma isolates the feature that succeeds in the time-exterior proof.

**Lemma.** Let baseline conditional vectors have law
$$
X\mid\xi\sim N(M_\xi,V I_3),
$$
and changed conditional vectors have law
$$
X\mid(\xi,u)\sim N(M_\xi+B u,V I_3),\qquad |u|=1,
$$
where $V>0$ and $B>0$ are the same constants for all conditions. Allow arbitrary, different normalized probability laws for baseline $\xi$ and changed $(\xi,u)$. Assume $|M_\xi|\le\delta$ on both supports. For $F=|X|^2$,
$$
\mathbb E_{\rm ch}F-\mathbb E_{\rm base}F
\ge (B-\delta)_+^2-\delta^2.
$$
For $0\le\delta<B/2$, this gives the strictly positive standardized lower bound
$$
\frac{\mathbb E_{\rm ch}F-\mathbb E_{\rm base}F}
{\sqrt{\operatorname{Var}_{\rm base}F}}
\ge
\frac{B^2-2B\delta}
{\sqrt{6V^2+4V\delta^2+\delta^4/4}}.
$$

**Proof.** Every baseline conditional second moment is at most $3V+\delta^2$. Every changed conditional second moment is at least $3V+(B-\delta)_+^2$ by the triangle inequality. These pointwise statements can be averaged with any respective laws. Conditional Gaussian fourth moments and total variance give
$$
\operatorname{Var}_{\rm base}F
=6V^2+4V\mathbb E_{\rm base}|M_\xi|^2
+\operatorname{Var}_{\rm base}(|M_\xi|^2).
$$
For a variable in $[0,\delta^2]$, its variance is at most $\delta^4/4$: if its mean is $z$, use $\mathbb E Y^2\le\delta^2z$ and maximize $z(\delta^2-z)$. This proves the bound.

The lemma permits an exterior-dependent colour law; it does not average the colour uniformly after conditioning unless that is the actual law. The hypothesis that $B,V$ stay common is substantive. Uniformly vanishing errors in the scaled conditional second and fourth moments, together with the respective weighted bad-tail controls, preserve any strict margin $\delta/B<1/2$.

For G4's tube, $\delta=o(\ell^{-1})$, $B\asymp\ell^{-1}$ and $V\asymp\ell^{-2}$ satisfy the criterion. To use it with released walls one must establish corresponding control for the original full transported cut, with its actual baseline and changed exterior laws. Small plaquette probabilities alone do not establish that premise.

## 6. An optional temporal-parity extension

The isolated positive tube shift can be stated for all integer $P\ge2m+2$, retaining even $m$. Here is the missing positivity argument, specialized to the actual prescribed lateral boundary.

Let $\mathcal H$ be the $L^2$ space of the free spatial links, $P_{\rm g}$ the orthogonal Haar projection for site gauges equal to identity on the wall, and $M_b$ multiplication by the spatial half weight. The temporal kinetic kernel before gauge averaging is the product convolution kernel
$$
C_b(U,V)=\prod_e \exp[-b(1-\operatorname{Re}(U_eV_e^{-1}))].
$$
For $SU(2)$, expanding $\exp[(b/2)\chi_{1/2}]$ in powers expresses it as a nonnegative sum of tensor-power characters. Every irreducible character therefore has a nonnegative coefficient. Thus $C_b$ is a positive operator. It commutes with the allowed gauge transformations by simultaneous endpoint covariance. The spatial multiplier is gauge invariant. Consequently
$$
T_b=M_b C_b P_{\rm g}M_b\ge0.
$$
This is the standard Wilson transfer mechanism, here checked with the restricted boundary gauge group. Lüscher's original construction proves positivity by the same character expansion and positive sandwich; its spatial setup is periodic, so the boundary adaptation above is an additional argument, not a claim copied from that theorem.

For every integer $P\ge2$, positivity now gives
$\|T_b\|_P^P=\operatorname{Tr}T_b^P$.
The one-step Hölder estimate and both exceptional-face bounds follow without parity. The long-buffer geometry and the short-period Gaussian Green function also use no parity of $P$. The relative spatial forest remains available. The same positive standardized shift follows.

This extension does not identify an odd-period two-cut reflection decomposition, alter the original torus source, or remove the spatial boundary.

## 7. What remains open, and failed challenges

The following attacks did not invalidate the tube theorem:

- A missing vacuum-occupation bound is not needed in the one-step Schatten argument.
- A factor proportional to the full temporal period is avoided because only two designated faces are tested.
- Random exterior partition weights are not assumed constant. Uniform conditional moments are averaged under their respective laws.
- The last axial link and the periodic temporal holonomy are not silently deleted; the prescribed lateral wall controls them.
- Colour mixing does not erase the conditional leading square because the residual end-induced mean is uniformly smaller than the shift.

The surviving gap is releasing the lateral data and controlling the original transported cut with its full spatial support. In the additive periodic theory the band filter removes low spatial momenta from the linear test; therefore merely pointing to low global Fourier modes is not a counterexample to that band test. The compact transported observable, its long ordered routes, and its joint source normalization require an actual estimate. The positive confined-tube result does not assign a lower probability to this wall environment under the full law.

No old pilot or production array, numerical control file, executable, Lean build, or local-model research prompt was opened or run. The proof markdown contains links and prose mentions of such checks. One source acquisition displayed the final finite-control paragraph in boundary-response.md; it was not used or verified. The retained analytical excerpt stops before it.

## Sources actually inspected

- [G4, periodic-time.md, pinned source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/periodic-time.md), all 61 nonterminal lines, especially lines 12–20, 30–48 and 52–59.
- [G4, two-slabs.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/two-slabs.md), full proof.
- [G4, cut-shift/wilson.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/wilson.md), source/observable definitions and variance proof; later estimator text read only for definition scope, with no quadrature or results validation.
- G4's pinned bridge.md, cavity.md, annealed/witness.md, annealed/wilson.md, local-gaussian.md and analytical portion of boundary-response.md, as recorded in the source receipt.
- M. Lüscher, *Construction of a selfadjoint, strictly positive transfer matrix for Euclidean lattice gauge theories*, Commun. Math. Phys. 54 (1977), 283–292, [DOI](https://doi.org/10.1007/BF01614090). The [DESY 76/54 original report](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf?version=1), printed pages 7–9, equations (17), (20)–(23) and Proposition 1 were inspected; PDF page 6 was visually checked because OCR degrades equations. No fermionic extension is used.
- M. Lüscher and P. Weisz, [hep-lat/0108014v1](https://arxiv.org/html/hep-lat/0108014v1), sections 3.2–3.3 and equations (3.6)–(3.9). These ground normalized sublattice expectations as boundary-dependent functions and the exact hierarchy of integration. They do not establish G4's sign or continuum uniformity.
