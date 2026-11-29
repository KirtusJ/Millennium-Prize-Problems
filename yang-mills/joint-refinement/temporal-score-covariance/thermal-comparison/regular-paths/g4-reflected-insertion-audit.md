# G4 annealed reflected-insertion audit

## Disposition and boundary of the review

**Pass at the stated regulator and geometry, with one conditioning clarification in the Gaussian witness prose.** At PR59 commit **24c389f73e9715784e358b0af8b755a98c644e65**, the lower insertion and its reflected upper insertion give an adjoint pair of physical Wilson transfer kernels. Centering gives the claimed nonnegative Hilbert–Schmidt square for both even and odd separations. The replacement of the actual exterior/frame averages by the local insertions has the required relative, rather than merely absolute, error. The Maxwell witness formulas and their positive lower bound in the declared aspect-ratio regime also withstand the checks below.

This is a bounded, source-first, same-family internal analytic review. It does not certify a strict uniform interacting witness, a continuum mass gap, or the other new branches of PR59. No production measurements, pilot arrays, controls, or scientific programs were opened or executed. Earlier reviews retain their original commit pins.

Sources are the exact-pin [Wilson insertion proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/24c389f73e9715784e358b0af8b755a98c644e65/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/wilson.md), [witness proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/24c389f73e9715784e358b0af8b755a98c644e65/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/witness.md), [Maxwell calculation](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/24c389f73e9715784e358b0af8b755a98c644e65/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/maxwell.md), [boundary-frame definition](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/24c389f73e9715784e358b0af8b755a98c644e65/yang-mills/g4/full-attempt/rough-plaquette-clusters/random-boundary.md), and [joint rough-cell bound](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/24c389f73e9715784e358b0af8b755a98c644e65/yang-mills/g4/full-attempt/rough-plaquette-clusters/clusters.md). Exact identities, full-read versus verified scope, and retrieval checks accompany this report in its JSON manifest.

## 1. Original law, geometry, and placement of the normalization

The Wilson result concerns the original unfixed, periodic, four-dimensional SU(2) Wilson law with probability Haar links. Every torus period is even and at least four. The embedded closed rectangle has no periodic self-identification, spatial room at least $\ell+2$, temporal length $m$, and
$$
2\le\ell\le m\le\beta^{1/64},\qquad P\ge m+2.
$$
The equal end amplitudes $A>0$ are fixed as $\beta$ grows. The source per direction-1 link is of size $2A/(\ell\sqrt\beta)$, with the two transverse sine factors and a unit colour direction.

At a fixed actual exterior and successful boundary frame, the insertion is the exponential of the change of the **block** action. It includes the entire change of each affected closed boundary spatial plaquette and the inward temporal plaquettes. It does not change the exterior plaquettes. This distinction is necessary for the insertion to represent the stated Dirichlet partition ratio.

The lower affected time layers are the spatial face at 0 and temporal plaquettes based at 0. The upper lists are the spatial face at $m$ and temporal plaquettes based at $m-1$. They are disjoint even at $m=2$, so the joint action change is the sum and the joint weight is the product.

The claimed ratio divides the **separately exterior-averaged** joint mean by the product of separately exterior-averaged single means. It is not obtained by averaging the conditional ratios. The exact Gaussian cancellation example in random-boundary.md remains a valid failed inference: a positive conditional mixed coefficient alone need not survive this exchange of operations. The new result supplies a different argument for the original ratio.

## 2. Frame averaging, locality, and the error estimate

The successful boundary-frame set is open and, when nonempty, has positive product Haar measure. Its normalized restriction is measurable. Common left multiplication by $H\in SU(2)$ conjugates the framed link array and preserves eligibility. Combining this common Haar rotation with the independent relative upper rotation $g$ gives the product-Haar pair
$$
(H^{-1},H^{-1}g).
$$
Thus the two colour directions can be integrated independently conditional on a selected frame. A common rotation alone would not establish this statement.

The ordered spatial tree on each end face is carried to the other tree by time reflection. After transporting the perturbation back, the only residual gauge action is a common conjugation at the root; sphere integration removes it. The principal-log fallback at $-I$ is covariant. With the tree links fixed, a nontree link equalling $-I$ is a Haar-null event in the finite smooth Wilson density.

The good event $E$, with every block plaquette at most
$\eta_c=\kappa\beta^{-9/10}/m^2$, provides both a successful boundary frame and small local face-tree links. An ordered path commutes an extra edge through at most $3m$ perpendicular steps, so its framed angle is bounded by $Cm\sqrt{\eta_c}<b_0/2$, where $b_0=\beta^{-9/20}$. Ineligibility is consequently contained in $E^c$.

The current-pin clusters.md is byte-identical to the earlier reviewed d340d0 version; its joint-bound section was read again at the current pin. A one-cube mark bounds a specified plaquette, uniformly in the permitted torus periods. The union and moment estimates used here follow:
$$
\mathbb P(E^c)\le Cm^4\beta^6
 e^{-c\beta^{1/10}/m^2},\qquad
\mathbb E W^p\le
 e^{C_{A,p}(\ell^4+\log\beta)}.
$$
The latter also controls weights averaged over arbitrarily small successful-frame sets, because the underlying bound is pointwise and uniform in the frame. Averaging opposite source directions cancels the first derivative and yields a pointwise lower bound $e^{-C_A\ell}$ for each of the three direction-averaged weights. Hence the discarded tail is small relative to each mean. The decisive powers are
$$
1/10-2/64=11/160>4/64=10/160.
$$
The damping dominates the moment growth, the logarithms, and the lower-bound normalization.

On $E$, the gauge between a successful frame and a local face tree differs from its root value by $O(\ell b_0)$. Independent root rotations can be absorbed into the two independent colour integrals. The resulting difference of log weights is bounded by
$$
C\beta\ell^3(\sqrt{\eta_c}+s_*)\,\ell b_0s_*.
$$
Its two terms are at most $C_A\beta^{-2/5}\ell^2$ and
$C_A\beta^{-9/20}\ell^2$, respectively. The allowed window makes both smaller than the asserted $O_A(\beta^{-1/4})$. The same argument applies to the joint weight. Conditioning every mean on the common eligible event removes a subset of $E^c$ with the same relative control; it does not assert reflection positivity of that conditioned law.

## 3. Reflected kernel, centering, and parity

Let $T$ be the ordinary positive Wilson transfer on gauge-invariant spatial states, using the same Haar convention and half the original spatial action on each slab end. Positivity is consistent with the Wilson character expansion: the exponential of the fundamental character has nonnegative character coefficients, and multiplication by the spatial weight and gauge projection preserve the positive transfer construction.

Multiplying one ordinary slab by the local lower weight gives $K$. Endpoint gauge invariance makes it an operator on the physical slice space. Reflection reverses the temporal links, exchanges the endpoints, and leaves the spatial tree ordering unchanged. The upper weight is exactly the reflected lower weight, including the full change of boundary spatial plaquettes. Consequently its kernel is $K^*$. It is unnecessary, and generally unjustified, to assume that $K$ itself is self-adjoint.

At a fixed regulator all these compact-space kernels are bounded and Hilbert–Schmidt. With $Z=\operatorname{Tr}T^P$,
$$
c=\frac{\operatorname{Tr}(KT^{P-1})}{Z}>0,\qquad
J=\frac{\operatorname{Tr}(KT^{m-2}K^*T^{P-m})}{Z}.
$$
The reflected single mean equals $c$. Set $D=K-cT$. Both cross terms vanish by
$\operatorname{Tr}(DT^{P-1})=0$, giving
$$
\frac{J}{c^2}
=1+\frac{\|T^{(P-m)/2}DT^{(m-2)/2}\|_{\rm HS}^2}{c^2Z}.
$$
At $m=2$, the inner power is the identity. Odd $m$ causes no defect: the fractional powers exist for positive $T$, including zero eigenvalues, and all exponents are nonnegative. The argument keeps the finite-period trace and does not replace it by a vacuum matrix element.

For unequal bounded amplitudes the same construction yields a real Hilbert–Schmidt Gram matrix. Positive semidefiniteness constrains its matrix, but does not force every off-diagonal mixed excess to be positive. At zero amplitude $K=T$, $c=1$, and $D=0$.

For even $m$, the cuts at $m/2$ and its opposite plane are integer site slices. Given both spatial slices, the half histories factor and reflection identifies the two conditional means. This remains valid at $m=2$, when a local insertion touches the conditioned cut. Therefore
$$
R_{\rm loc}-1=\frac{\operatorname{Var}(H)}{c^2},\qquad
H=\mathbb E[G_-\mid\mathcal B].
$$
Conditional Cauchy–Schwarz gives the stated response bound for every real, gauge-invariant, square-integrable cut observable of positive variance. The full two-cut space attains equality at $F=H$ if $H$ fluctuates. A candidate on the middle slice alone need not attain equality. The literal site-cut witness construction is confined to even $m$; the operator identity is not.

## 4. Maxwell witness and the one wording clarification

The reference model has three independent real colours, zero random harmonic curvature, and the kernel of the periodic curl removed. Its curvature covariance is the projection onto exact two-forms. This is a declared Gaussian reference, not the interacting Wilson law or a sum over compact flux sectors.

For the observation, using a harmonic filling without moving the observed field would be wrong. The raw boundary change is instead the full periodic curl of $S\delta_{t=0}$, minus the omitted exterior $01$ sheet at time $-1$. The middle-slice spatial test has zero inner product with the full exact sheet. This leaves exactly the omitted-sheet overlap and gives
$$
b=N^{-3}\!\sum_{\mathcal W}|\widehat S|^2\lambda_\perp
[g_p(k)-g_p(k+1)],\qquad
v=N^{-3}\!\sum_{\mathcal W}|\widehat S|^2
\lambda_\perp\lambda\,g_p(0).
$$
The $A_0$ contribution has zero covariance with this spatial observation. The current $d_s^*d_s\psi$ has first component $\lambda_\perp\widehat\psi_1$ and squared norm $\lambda\lambda_\perp|\widehat\psi_1|^2$, so both numerators agree with the source.

**Clarification of conditioning, not a failure of the bound:** witness.md line 22 says the normalized tilt leaves covariance $vI$ unchanged and moves the mean a distance $b$. This is true for a **fixed colour direction**. After averaging directions, the tilted law is a mixture with mean zero and covariance $(v+b^2/3)I$. In either case its expectation of $|X|^2$ increases by $b^2$; the unperturbed variance is $6v^2$. Thus the displayed lower bound remains correct. A minimal edit would add “At each fixed source direction” to that sentence, then explicitly state that the $|X|^2$ mean shift is direction-independent and survives the average.

An independent Fourier check also verifies the bound. For a band mode put $r=e^{-\omega}$ and
$D_p=2\sinh\omega(1-r^P)$. Since $m=2k$,
$$
\lambda g_p(0)g_p(2k+1)
-[g_p(k)-g_p(k+1)]^2
=\frac{(1-r)^2r^{P-2k-2}(1+r^{2k+1})^2}{D_p^2}\ge0.
$$
Weighted Cauchy–Schwarz gives $b^2\le v\,c_{\rm ann}$, using only nonnegative terms of the displayed Maxwell coefficient. Therefore
$$
\frac{\sinh c_{\rm ann}}{c_{\rm ann}}-1
\ge\frac{c_{\rm ann}^2}{6}
\ge\frac{b^4}{6v^2}.
$$
This check does not import an interacting Markov or covariance claim into the reference model.

On the prescribed band, the positive source wave has phase span at most three radians, so rotating to the midpoint gives a strictly positive lower bound with factor $\cos(3/2)$. Thus $|\widehat S|\asymp\ell^2$. At fixed $j=m/\ell$, with even $m$ and $N/\ell,P/\ell\to\infty$, the band has order $(N/\ell)^3$ modes, $g_p(0)\asymp\ell$, and the Green difference is bounded above and below by positive constants depending on $j$. Consequently $b\asymp_j\ell^{-1}$, $v\asymp\ell^{-2}$, and $b^4/(6v^2)$ stays positive. This does not supply a lower bound uniform in $j$, nor does the minimal condition $P\ge m+2$ alone imply this asymptotic regime. The displayed witness is for a unit source; amplitude $A$ gives $A^2b^2$ response and $A^4b^4/(6v^2)$.

The proposed Wilson observable is gauge-invariant when all plaquette colour vectors are transported to the same middle-slice root with the same specified paths and normalization in both means. At finite cutoff it is bounded and square-integrable. Its interacting standardized overlap remains an open input.

## 5. Failed attacks preserved and scope that remains open

The following attempted objections do not invalidate the claim:

- Shared boundary plaquettes do not double the ordinary action: the transfer uses its usual half end weights, while the observable deliberately contains the full block-action change.
- The two end insertions do not share an affected plaquette at the smallest separation $m=2$.
- Odd separation does not invalidate the Hilbert–Schmidt formula; it only lies outside the literal integer site-cut witness argument.
- The normalized successful-frame measure cannot amplify the rough tails beyond the uniform pointwise moment bound.
- Averaging relative colour alone would not justify arbitrary independent local root rotations; the additional common-frame Haar invariance supplies the missing independence.
- The fixed-direction versus sphere-mixture covariance distinction changes no $|X|^2$ response or stated witness bound.
- The successful Maxwell witness does not resolve the interacting lower bound. The earlier exact Gaussian cancellation example remains relevant to unjustified exchanges of normalization and exterior averaging.

The Wilson conclusion is a normalized ultraviolet insertion identity. Its denominator $c^2\operatorname{Tr}T^P$ is intrinsic to these source means; no thin-loop counterterm or inverse thin normalization has been inserted. On a logarithmic bare trajectory, $a\,m\le a\,\beta^{1/64}\to0$, so the source size and separation shrink in physical units. A nonvanishing interacting normalized square in this window, a fixed-positive-physical-time estimate, and the Yang–Mills mass-gap conclusion are distinct unresolved steps.
