# Variance and response in the original periodic Wilson law

Use the one-face local insertion $G$ and the middle-slice test specified in [the preceding note](../witness.md). For definiteness the root is the translated spatial origin of the source. The tree paths take positive coordinate steps in $x_1,x_2,x_3$ order, using representatives $0,\ldots,N-1$ on the observation slice. Put $q=d_s\psi$ for the real, band-projected wave there. Take the vector part of each unit quaternion plaquette and conjugate it by its tree transport to the root. The scalar observable and its signed standardized change are
$$
 F=\beta\left|\sum_p q_p\,\operatorname{Ad}(g_p)\operatorname{Im}U_p\right|^2,\qquad
 d_W=\frac{\mathbb E[GF]/\mathbb E G-\mathbb E F}{\sqrt{\operatorname{Var}(F)}} .
$$
The factor $\beta$ cancels from $d_W$. Every expectation uses the same unmodified periodic law. Here $G$ uses the additive change in the principal logs in the local face tree with an independent uniform direction. The test uses unflowed spatial curvature. An isotropic source probes a change in the second moment of a colour vector, so vanishing of each unconditional colour component is compatible with a nonzero signal.

## A variance floor in the interacting theory

For all sufficiently large $N/\ell,\ell$ in the previous band, and $\beta\ge1$,
$$
 \operatorname{Var}(F)\ \ge\ c\,\beta^2(1+\beta)^{-32}\ell^{-8}.
$$
The constant is positive and independent of the torus periods. This is a crude lower bound for the denominator. It gives no sign for the change in the numerator.

**One plaquette with weight.** Before the projection the spatial source is $(2/\ell)$ times a product of the longitudinal indicator on $0,\ldots,\ell-1$ and the two transverse sine sequences on $0,\ldots,\ell$. Each sequence is nonnegative and even about its own center. In its one-dimensional Fourier transform, removal of the center phase leaves a real number at least $\cos(1/2)$ times its sum for $1/2\le\ell|p|\le1$. Each sum is comparable to $\ell$. There are $\asymp N/\ell$ positive retained frequencies on each axis. Evaluate the filtered $12$-face difference at $x_1$ closest to $(\ell-1)/2$, $x_3$ closest to $\ell/2$, and $x_2=\ell$. In the un-differenced axes the cosine at this point stays bounded below. In the second axis the paired forward difference has absolute factor $2\sin(p/2)\sin(p(\ell/2+1/2))\ge c/\ell$ of the same sign throughout the positive band. Dividing by $N$ in each inverse transform gives $|q_p|\ge c/\ell^2$. Since $x_3>0$, the four perimeter links of this $12$-face lie outside the specified tree. Periods are large enough that distinct elementary plaquettes have distinct perimeters.

**Conditional variance.** Fix all middle-slice and spacetime links except those four. All tree frames are now fixed. As a function of the four free unit quaternions, $F$ has coordinate polynomial degree at most two in each. Under product Haar project in *every* free link onto the spin-one matrix coefficients. A product of two curvature terms can contribute only if each of its two plaquettes uses all four links: otherwise at least one link has polynomial degree at most one, whose matrix coefficients are only trivial or fundamental. The squared term for the selected plaquette is
$$
 \beta q_p^2(1-(\operatorname{Re}U_p)^2)=\tfrac14\beta q_p^2(3-\chi_1(U_p)).
$$
The character here is the adjoint character. Its nonconstant term lies in the joint spin-one subspace and has product-Haar norm one by orthogonality and the Haar product law for $U_p$. For every constant $b$, the Haar mean of $(F-b)^2$ is therefore at least $\beta^2q_p^4/16$.

To compare the conditional Wilson density with Haar, perturb all four links by independent Haar elements of eigenangle at most $r=(1+\beta)^{-1}$. Each touched plaquette changes its action by at most $4r$ and there are at most 24. Hence convolution of the conditional law by these perturbations has density at most $e^{96}$ times the original one. Uniformly in the four centers and in every such polynomial $f=F-b$, the normalized product-ball average of $f^2$ is at least $c_0 r^{32}\|f\|^2_{L^2(\mathrm{Haar}^4)}$. To see this, left-translate the centers to the identity, preserving the degree and the Haar norm. Stereographic coordinates express a unit quaternion as $(1-|z|^2,2z)/(1+|z|^2)$. The numerator polynomial after clearing four squared denominators has degree at most four in each three-vector and total degree at most sixteen. On the four balls $|z_i|\le\tan(r/2)$ the denominators and normalized Haar densities are uniformly comparable to constants and normalized ball Lebesgue measures, respectively. Rescale to four unit balls. The polynomial Gram matrix there has a strictly positive smallest eigenvalue in the fixed monomial basis. Every coefficient loses at most a factor $c r^{16}$ on rescaling in the lower bound. Conversely its unscaled coefficient norm bounds the global Haar norm by a fixed constant, since every numerator monomial divided by those denominators is bounded globally. This proves the product-ball estimate. Average it over the four centers under the conditional law, apply the convolution bound and take $b$ equal to the conditional mean. Total variance gives the displayed Wilson bound.

**Weighted rare exteriors.** The unfiltered spatial curl has $\ell^1$ norm $O(\ell)$. On each axis the symmetric band projector is the difference of two Dirichlet kernels. Its normalized discrete $\ell^1$ convolution norm is $O(1+\log N)$, by the geometric sum bound $C\min(N,|\sin(\pi x/N)|^{-1})$ and the harmonic series. Thus $0\le F\le C\beta\ell^2(1+\log N)^6$. Combine this with the variance floor on sequences $\log N=O(\beta)$ and the [source moment, mean floor and bad-set estimates](../wilson.md). For the bad event $E^c$ defined there, the contributions
$$
 \mathbb E\!\left[\frac{G}{\mathbb E G}
   \frac{|F-\mathbb E F|}{\sqrt{\operatorname{Var} F}}\,\mathbf1_{E^c}\right],
 \qquad
 \mathbb E\!\left[\frac{|F-\mathbb E F|}{\sqrt{\operatorname{Var}F}}\mathbf1_{E^c}\right]
$$
vanish faster than any inverse power of $\beta$. Indeed the standardized supremum grows at most polynomially and Cauchy–Schwarz leaves an exponential bounded by $\exp[C(\ell^4+\log\beta+\ell)-c\beta^{1/10}/m^2]$ for $\ell\le m\le\beta^{1/64}$. This also holds for the common successful-frame insertion with its stipulated unit fallback. The bound suppresses exceptional configurations even when measuring the *standardized* shift. On the good event the earlier multiplicative replacement bound alone need not control the difference of two standardized means.

## Integrating the changing links

For $\ell=2$ the only nonzero source links are two collinear direction-1 edges with no common action plaquette. Neither belongs to the face tree, and the middle-slice observable uses neither. Given all other links, the action and product Haar factor over them. Use one independent unit direction $u$ common to the two links until the final colour integral. For a changed link in the same tree frame, let $I$ be the sum of its five inside staples and $O$ its one outward temporal staple, both transported from endpoint to start. Set $s=1/\sqrt\beta$. The **exact conditional ratio for the original additive source** is
$$
 \frac{\int_{SU(2)} \exp\{\beta\operatorname{Re}[UO+\exp(\log U+su)I]\}\,dU}
 {z(\beta|O+I|)},\qquad z(t)=2I_1(t)/t,\quad z(0)=1 .
$$
Multiply the two conditional ratios and then average over $u$. Replacing $G$ by this conditional expectation preserves both $\mathbb EG$ and $\mathbb E GF$. Its exact first and mixed moments therefore give the original signed shift; the quadrature used for readings has its own numerical error.

Write $U=\exp(rn)$, $v=n\cdot u$, $R=|rn+su|$, $B=-\sin r\,O_{\rm vec}-r\,\mathrm{sinc}(R) I_{\rm vec}$ and $C=\cos r\, O_0+\cos R\, I_0-s\,\mathrm{sinc}(R)u\cdot I_{\rm vec}$. The azimuth integral is exactly
$$
 e^{\beta(C+v B\cdot u)}
 I_0\!\left(\beta\sqrt{(1-v^2)(|B|^2-(B\cdot u)^2)}\right).
$$
Integrate against $(2/\pi)\sin^2r\,dr\,dv/2$ for $0\le r\le\pi$, $-1\le v\le1$. This implements the original noncommuting source. [Estimator and gauge controls](pilot.py) · [Parisi, Petronzio and Rapuano, link integration](https://doi.org/10.1016/0370-2693(83)90930-9)

There is a second exact estimator for the **left-multiplication** source $\exp(su)U$. On a general rectangle, every changed link is nontree, so Haar translation on all of them fixes the frame and preserves the cut observable. Translating the variables cancels all changed inside plaquettes. Only the outward temporal plaquettes remain altered by inverse shifts; the source vanishes on all transverse rims. At $\ell=2$ the corresponding one-link conditional ratio is $z(\beta|I+O\exp(-su)|)/z(\beta|I+O|)$ by cyclicity. We report it separately. At the two simulated couplings the source prescriptions can give different signed shifts.
