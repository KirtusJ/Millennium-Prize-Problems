# An explicit center-even Wilson trial with falling energy in lattice units

Work in the true finite-spatial-volume vacuum of exactly isotropic four-dimensional $SU(2)$ Wilson theory. Let $U=e^{-aH}$ in its positive vacuum Markov representation, with vacuum energy zero. For $N,\beta$ sufficiently large the center-even sector contains an explicit centered unit trial with
$$
 a\langle H\rangle_{\rm trial}
 \ \le\ C\,\min(N,\beta^{1/7})^{-1/24}.                              \tag{1}
$$
At the logarithmic coupling this gives a decreasing lattice energy and an upper bound in physical units that grows under refinement. It does not produce a finite physical mass or disprove a positive physical gap. The estimate is intentionally conservative. We give the scale calculation because the unquantified fixed-window limit does not justify using any prescribed growing lag.

On each spatial slice let $F_1,F_2$ be the two vectors $\sqrt{\beta}\operatorname{Im}U_{xy}$ of adjacent parallel faces displaced by $e_1$ (the $x$ direction), transported to the first vertex along the joining $x$ edge. Let $O=|F_1-F_2|^2-\nu(|F_1-F_2|^2)$. All loops are contractible and the connecting adjoint rotation is center blind. This is a physical, gauge-invariant, center-even observable. We use $U^l O/\|U^lO\|$ with an explicit growing lag $l$ below. Its spatial momentum is unrestricted.

### Quantitative curl integration on a growing box

Let $h$ be a unit coefficient difference of the two neighbouring parallel face coordinates, in any one colour and possibly translated to time $l$ (or $2l$). Work on the infinite lattice of test forms inside a box that embeds in the finite spatial torus. Put $\Delta=d d^*+d^*d$, the positive componentwise nearest-neighbour Laplacian on two-forms, $P=I-\Delta/16$. For $n\ge1$, set
$$
 g=\tfrac1{16}\sum_{j=0}^{n-1}P^j h,\quad b=d^*g,\qquad
 h=d b+d^*d g+P^n h .
$$
All forms are supported within distance $n+O(1)$ of the original test and $\|b\|_1+\|dg\|_1\le C n$. Also $\|P^n h\|_1\le C/\sqrt n$. Indeed one step picks one of four axes uniformly then takes a lazy displacement on it with probabilities $(1/4,1/2,1/4)$. Conditional on the axis choices and movements along the other axes, the displacement in the differenced direction is a shifted $\operatorname{Bin}(2M,1/2)$, $M\sim\operatorname{Bin}(n,1/4)$. The $\ell^1$ distance from its unit translate is twice its maximum mass, at most $C/\sqrt{1+M}$. Split at $M=n/8$ and use the binomial tail bound. This step concerns test weights, not a Markov update of the Wilson field.

Use the Wilson moment bound $\sup_p\|\sqrt\beta\,|1-U_p|\|_r\le C_r$ for any fixed finite $r$ in the vacuum. For $l\le n$ take all common framing paths and the alternative paths to the varied edges inside a contractible box of diameter $C n$ and length $C n$ per path. Coordinate paths from the root, with a single elementary-face detour to avoid the differentiated edge, suffice. The box can be chosen embedded when $n\le N/100$ by lifting its coordinates from the center. A comparison loop of length $C n$ in this box fills with $C'n^2$ conjugates of elementary faces: sort its coordinate steps by adjacent interchanges and cancel opposite steps. Thus any change between the specified ways of transporting a given curvature changes it in $L^r$ by at most $C_r n^2/\sqrt\beta$. Constants do not grow with the number of paths in the test once their coefficient $\ell^1$ norm is charged.

For a unit edge-colour variation with its independent transported generator as in [the exact Wilson identity](curvature.md), the scaled derivative of the action differs from $F(d\mathbf1_e v)$ in $L^r$ by at most $C_r n^2/\sqrt\beta$. Only six incident plaquettes enter. The scaled derivative of each $F(h_j)$, for any of the difference tests under consideration, differs from $\langle d\mathbf1_e v,h_j\rangle$ by the same order. An unperturbed real plaquette part differs from one in $L^r$ by $O_r(1/\beta)$. The cross product with its imaginary part and each occurrence on the simple framing path cost $O_r(1/\sqrt\beta)$; the longer-path cost is the change of colour transport just estimated. The test coordinates themselves have bounded $L^r$ norm since $\|h_j\|_1=2$. Similarly $\|(dF)_c\|_r\le C_r n^2/\sqrt\beta$ for each elementary cube: use a local tree rooted on that cube, where the linear edge terms cancel and the error after rescaling is $O_r(1/\sqrt\beta)$, then compare its six local transports with the common ones. A simultaneous adjoint rotation of the six components leaves the norm of their sum unchanged.

Apply Haar integration by parts to each term of $b$, tested against $\prod_j F(h_j)$ with at most three other factors. Sum the errors with weights $|b_e|$. The term $F(d^*dg)$ is bounded in the same pairing by the cube errors times $\|dg\|_1$. The $P^n h$ term costs at most $C/\sqrt n$ by Hölder and the face moments. In the exact pairing coefficients one may replace $db$ by $\Pi h$: $\Pi h=db+\Pi P^n h$ for the infinite-lattice Maxwell curl projection, and $\|\Pi P^n h\|_2\le C/\sqrt n$. Therefore
$$
 \mathbb E\!\left[F(h)\prod_{j=1}^s F(h_j)\right]
 =\sum_{j=1}^s\langle\Pi h,h_j\rangle
       \mathbb E\!\prod_{i\ne j}F(h_i)
   +O\!\left(n^{-1/2}+n^3/\sqrt\beta\right),\qquad 0\le s\le3 .      \tag{2}
$$
The implicit constants are uniform in $l,n,N,\beta$ in the range specified. The scalar square at each time can be formed in its own frame; transporting the pair at that time by one common path is an exact simultaneous rotation. Choose each displaced face path via its adjoining edge, or pay the already bounded path-comparison error. Iterating (2) yields the free Wick moments to this accuracy for the two-point and four-point terms. This quantitative estimate on difference tests cancels a constant background without using the zero-atom argument.

### Choosing the physical trial

For this difference the free per-colour covariance at same spatial location and time lag $j$ is
$$
 L(j)=\int e^{-j\omega(p)}\,w(p)\lambda_1(p)\,d^3p/(2\pi)^3 .
$$
The integrand is nonnegative. Its polar weight near zero is a nonzero nonnegative angular function times $\rho^5d\rho$, and $\omega\asymp\rho$. Hence $c/(1+j)^6\le L(j)\le C/(1+j)^6$ (restrict the lower integral to a fixed angular cone). For the centered three-colour square $C(j)=\langle O,U^jO\rangle$, Wick's rule and (2) now give $C(j)=6L(j)^2+O(n^{-1/2}+n^3/\sqrt\beta)$ uniformly at $j\le n$. The subtracted product of the two bounded means has the same error.

Take $n=\lfloor\min(N/100,\beta^{1/7})\rfloor$ and $l=\lfloor c_* n^{1/24}\rfloor$ with a fixed sufficiently small positive $c_*$. For sufficiently large $n$, $2l\le n$, the error is at most $C n^{-1/2}$, and is less than half the leading lower bound at $j=2l$. Both $C(l)$ and $C(2l)$ are then between fixed positive multiples of $l^{-12}$. In particular the trial exists. In its spectral mean use $z e^{-2lz}\le (el)^{-1}e^{-lz}$ for $z=aE\ge0$:
$$
 \frac{\langle U^lO,aH U^l O\rangle}{\|U^lO\|^2}
 \le \frac{C(l)}{el\,C(2l)}\le C'/l .
$$
The variational principle proves (1) for the lowest center-even excitation as well. Here the covariance is the **vacuum** correlation. A connected finite-temperature trace can contain transitions diagonal in excited states and would not support this trial-state conclusion. [Wilson transfer](https://doi.org/10.1007/BF01614090) · [The one-plaquette spectral normalization](spectrum.md)
