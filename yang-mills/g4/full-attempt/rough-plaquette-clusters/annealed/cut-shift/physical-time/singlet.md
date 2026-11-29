# A periodic midpoint statistic for the full finite-volume Wilson vacuum gap

Fix the four-dimensional pure $SU(2)$ Wilson regulator, spatial lattice spacing $a$ (also the temporal spacing), positive finite $\beta$, and a finite connected spatial torus. Use the full gauge-invariant slice space, including winding sectors. Let $T$ be the physical one-step transfer, $\lambda_0$ its largest eigenvalue and $\Omega$ its unit positive vacuum. Write $U=T/\lambda_0$, with eigenvalues $1=r_0>r_1\ge r_2\ge\cdots\ge0$. We use $r_1>0$. The finite regulator has a strictly positive continuous one-step kernel after integrating temporal gauge links, a simple vacuum with positive wavefunction, and a compact positive transfer. Its square is trace class by boundedness of the kernel on normalized Haar space. All formulas below involving a partition function use a trace-class power, in particular integer $k\ge2$. These are finite-regulator properties. [Lüscher, Wilson transfer construction](https://doi.org/10.1007/BF01614090) · [Osterwalder–Seiler, gauge fields on a lattice](https://doi.org/10.1016/0003-4916(78)90039-8)

**Proposition.** There is a bounded, explicitly computable kernel $K(X,Y)$ on a pair of spatial slices with the following property. On the ordinary periodic Wilson lattice of time circumference $2k$, let $X_0,X_k$ be opposite slices; let $Y$ be a slice of an independent configuration at the same period. Define
$$
 D_{2k}(k)=\mathbb E_{2k} K(X_0,X_k)-\mathbb E_{2k}^{\otimes2} K(X_0,Y).
$$
Then
$$
 \lim_{k\to\infty}D_{2k}(k)^{1/k}=r_1,\qquad
 \Delta_{a,L}=-a^{-1}\log r_1 .
$$
The kernel and its full set of feature weights are held fixed as $k$ varies at this regulator. There is no assumed overlap with a particular glueball, lattice momentum or symmetry type. Time circumference varies in the limit. A reading at one period does not determine the gap.

## Building the kernel from two spatial slices

Choose the same rooted spanning tree and cotree edge order on each slice. Tree gauge transports the $b=|E|-|V|+1>0$ cotree links to based holonomies. This identifies the gauge orbit with a tuple of unit quaternions up to one common conjugation. Indeed the tree links can all be set to identity; after this the residual gauge transformations are constant over the connected tree. Write $x=b^{-1/2}(q_1,\ldots,q_b)\in\mathbb R^{4b}$, $\|x\|=1$. The root action is $SO(3)$ acting identically on the vector parts and fixing the real parts. Use normalized Haar measure and put
$$
 K(X,Y)=\int_{SO(3)}\exp\langle x,Ry\rangle\,dR,\qquad e^{-1}\le K\le e .
$$
The two root frames can be changed independently. The average retains oriented triple invariants; replacing $SO(3)$ by the full orthogonal group can identify inequivalent configurations. The construction needs no gauge connector between the two times. [Watson on the $SU(2)$ lattice orbit variables](https://arxiv.org/abs/hep-th/9311126)

Let $P_d$ be the orthogonal Haar projection in degree $d$ of the real tensor representation. The feature vector $\Phi$ is the orthogonal direct sum of $P_d x^{\otimes d}/\sqrt{d!}$ over all $d\ge0$. Absolute convergence and the projection identity give $K(X,Y)=\langle\Phi(X),\Phi(Y)\rangle$ and $\sup\|\Phi\|^2\le e$. Coordinate polynomials on the compact product of spheres are uniformly dense by Stone–Weierstrass. Averaging a polynomial approximant to any invariant continuous function preserves its accuracy. Every such averaged polynomial is a finite linear combination of the feature coordinates. Thus the coordinates span a dense subspace of continuous orbit functions and of the physical vacuum $L^2$ law. Universality here follows from this explicit representation; general relations between kernel embeddings and density are discussed by [Sriperumbudur, Fukumizu and Lanckriet](https://www.jmlr.org/papers/v12/sriperumbudur11a.html).

Let $m_0=\langle\Omega,\Phi\Omega\rangle$. Coordinate multiplication by $\Omega$ identifies $L^2(\Omega^2\,dX)$ with the physical Hilbert space because $\Omega>0$ almost everywhere. The centered features multiplied by $\Omega$ therefore span a dense subspace of $\Omega^\perp$. For the stationary infinite-time vacuum chain its connected score is
$$
 D_0(k)=\sum_{j>0} r_j^k\,\|\Phi_{0j}\|^2,\qquad
 (\Phi_{ij})_\alpha=\langle i,\Phi_\alpha j\rangle .
$$
Here the subscript 0 on $D_0$ denotes the vacuum. The weights sum to at most $e$, and their sum over the top excited eigenspace is strictly positive. If all those weights vanished, the whole eigenspace would be perpendicular to a dense subspace. Thus $D_0(k)/r_1^k$ tends to a finite positive constant. Positivity improvement of the finite Wilson kernel is important. With a vacuum supported on only part of a disconnected slice space, dense functions on the slice need not create all excited states from the vacuum.

## Removing the thermal boundary without knowing the vacuum wavefunction

Set $z_s=\operatorname{Tr}U^s=1+R_s$. Let $m_{2k}$ be the thermal feature mean. The normalized trace with two insertions, centered by $m_{2k}$, gives the exact series
$$
 z_{2k}D_{2k}(k)=
 \sum_{i,j\ge0}(r_i r_j)^k\|\Phi_{ij}-m_{2k}\delta_{ij}\|^2 .
$$
All terms are nonnegative. Both orderings of the vacuum–excited pairs occur with the same coefficient, giving the lower bound below. To obtain the upper bound, first center by $m_0$. The $00$ term is then zero. Subtract $z_{2k}\|m_{2k}-m_0\|^2$ to return to the thermal covariance. Every remaining excited–excited matrix element has squared norm at most $4e$ by the pointwise feature bound and Cauchy–Schwarz. All exchanges of coordinates and trace sums follow by positivity or bounded feature norm. This proves
$$
 0\le z_{2k}D_{2k}(k)-2D_0(k)\le4e R_k^2.                 \tag{1}
$$
The two-center argument uses the same one-slice marginal in both terms of the measured covariance. It also explains why an uncentered subtraction using a different temporal period would give another quantity. For comparison the earlier [B4 periodic-correlator bound](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/68c96ba2d5b33404eebb9c4d270c43b312997c9d/yang-mills/transfer-operator/periodic-time/thermal-gap-test.md) controls a specified reading via a different combination of time lags.

For $\Gamma(s)=Z(s)^2/Z(2s)$ with the same bare action, the vacuum probability $1/z_s$ is at least the purity $1/\Gamma(s)$ because each normalized spectral weight is at most its largest one. Hence data at periodic circumferences can enclose the vacuum score:
$$
 \max\{0,[D_{2k}(k)-4e(\Gamma(k)-1)^2]/2\}
 \le D_0(k)\le \Gamma(2k)D_{2k}(k)/2 .
$$
At fixed regulator $R_k\le r_1^{k-s}R_s$ for any fixed trace-class power $s$. Equation (1) now gives $D_{2k}(k)/(2D_0(k))\to1$, proving the proposition. A strictly sub-two purity assumption is unnecessary for this fixed-volume limit. At a proposed physical lower gap $\Delta>0$, an eventual bound $D_{2k}(k)\le C_{a,L}e^{-ka\Delta}$ at **each** regulator yields $\Delta_{a,L}\ge\Delta$. The prefactors may depend on the regulator for this order of limits. The common physical exponent and arbitrarily long times at each regulator are essential.

## Kernel evaluation and finite checks

For raw pairs $(a_i,v_i),(a'_i,v'_i)$ and $H_{ij}$ collected by a single sum over the cotree, the exponent is $A+\sum_i v_i\cdot R v'_i/b$ with $A=\sum_i a_i a'_i/b$. Write $R$ as a unit-quaternion rotation. The exponent is then $q^\top M q$ for a real symmetric $4\times4$ matrix $M$ constructed explicitly in [singlet.py](singlet.py). Its eigenvalues lie in $[-1,1]$. Haar $q$ has squared components distributed as Dirichlet$(1/2,1/2,1/2,1/2)$ in any orthonormal eigenbasis. Expansion of its moments gives
$$
 K=\sum_{d\ge0}\frac{h_d}{(d+1)!},\quad
 h_0=1,\quad d h_d=\tfrac12\sum_{j=1}^d\operatorname{tr}(M^j)h_{d-j}.
$$
Indeed $\sum h_d z^d=\det(I-zM)^{-1/2}$. The absolute degree-$d$ Taylor tail after that degree is at most $e/(d+1)!$ in exact arithmetic. The cost of constructing $M$ is linear in $b$. A fixed numerical truncation has an absolute tolerance; an exponentially small long-time score requires corresponding control of that tolerance and of subtraction errors.

On a spatial circle of $b_{\rm links}$ links in $1+1$ dimensions the Wilson transfer has vacuum one and spin-$j$ ratios $(I_{2j+1}(\beta)/I_1(\beta))^{b_{\rm links}}$ by link convolution and Gauss projection. Its slice reduces to one holonomy. Schur orthogonality in the averaged exponential gives feature-kernel character coefficients $2I_{2j+1}(1)$, including strictly positive weight for the lowest excitation. Direct class quadrature at $\beta=4$ and three links gives $r_1=0.28495171$ and $D_{16}(8)/(2D_0(8))=1.00000355$. The 4D pilot uses the full Wilson heatbath, independent replicas for the subtraction, and separate hot and cold ensembles. [Circle and orientation controls](singlet_checks.py) · [Four-dimensional readings](readings.md)

## What can disappear in refinement

On a comparison slice of $b$ independent fair central signs the same kernel is $\exp(\sum_i s_i s'_i/b)$. Refresh every sign at each time step except one whose transition has correlation $q$ per step. Direct averaging gives $D_0(k)=q^k\sinh(1/b)\cosh(1/b)^{b-1}$. Even with $q=e^{-1/b}\to1$, the fixed-time score tends to zero. The uniformly bounded kernel remains total at every finite $b$. This example isolates overlap loss and uses a different measure from Yang–Mills.

An alternative continuum criterion is available **if** one has a constructed vacuum measure with a time-slice Markov representation and a countable measure-determining family of bounded real slice observations $|f_j|\le1$ whose polynomials are dense in its $L^2$. Use $K_*=\exp(\sum_{j\ge1}2^{-j} f_j(X)f_j(Y))$. Its feature polynomials are total by the positive weights and the same expansion. Thus its vacuum connected score has exponential rate equal to the bottom of the spectrum on the vacuum complement, by the spectral theorem even without compactness. Truncation after $J$ changes the kernel by at most $e\,2^{-J}$ uniformly. Finite-regulator approximants with convergent finite joint laws and matching normalization consequently preserve this continuum statistic at fixed times. The existence of those observables and laws, the long-time exponent, and the reconstruction and nontriviality of a four-dimensional theory are separate obligations. The finite $SU(2)$ theorem supplies an observable on which to attempt the exponent estimate. It supplies no value for the continuum mass gap.
