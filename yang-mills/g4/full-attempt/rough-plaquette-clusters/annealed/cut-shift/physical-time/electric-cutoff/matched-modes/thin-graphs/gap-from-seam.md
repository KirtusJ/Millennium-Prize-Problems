# One midpoint seam slope detects the full physical gap at fixed regulator

In Z4's replica interpolation, close two identical open Wilson strips either directly or after exchanging their entrance slices. Fix a finite spatial lattice with a nontrivial physical Hilbert space and $\beta>0$. Write $a_{\rm lat}$ for the time spacing and $\alpha$ for the interpolation parameter. At strip length $n\ge2$ define
$$
 b_n=-\frac{\beta}{2}\,
       \mathbb E_{\alpha=1/2,n}(S_{\rm rew}-S_{\rm orig}) .
$$
In the finite-regulator source-free Wilson theory,
$$
 b_n>0,\qquad
 \lim_{n\to\infty}-\frac{\log b_n}{n a_{\rm lat}}
 =\frac{1}{a_{\rm lat}}\log(\lambda_0/\lambda_1)=\Delta .
 \tag{1}
$$
Here $\lambda_0>\lambda_1>0$ are the largest and second largest physical transfer eigenvalues, counting multiplicity below the simple vacuum. In particular the statistic detects a lowest excitation in any symmetry sector of this Hilbert space even if a prescribed local plaquette has zero matrix element. The midpoint ensemble changes with $n$; this is a two-replica statistic. The exponential rate can be taken along odd $n$ only. Finite normalization factors independent of $n$, such as division by $\beta$ times the number of seam plaquettes, drop out of (1).

### Why no vacuum–excited pair is invisible

Use the [actual Wilson seam Gram expansion](seam.md), with $S=(x+y)/\sqrt2$, $D=(x-y)/\sqrt2$ for two full arrays of spatial link quaternions. Its coefficients $A_{k,n}$ give exactly $b_n=A_{1,n}/A_{0,n}$. The spatial half-weight on one slice is a strictly positive bounded function $m(x)$. Suppose $p=m\psi_i$, $q=m\psi_j$, for any two linearly independent real eigenvectors of the physical transfer; the real symmetric Wilson kernel admits a real eigenbasis. In fact the following test works for any such pair of real $L^2$ functions. Let $h(x,y)=p(x)q(y)-q(x)p(y)$.

If the first Taylor kernel had zero quadratic form on $h$, its tensor-feature sum would give $\int h(x,y)D\,S^{\otimes j}\,d\mu(x)d\mu(y)=0$ for every $j\ge0$, where $\mu$ is spatial product Haar. All features are bounded at fixed regulator. Expanding the exponential on the compact support gives
$$
 \int h(x,y)(x-y)e^{v\cdot(x+y)}\,d\mu(x)d\mu(y)=0
 \quad\text{for all real ambient vectors }v .
$$
Set $P(v)=\int e^{v\cdot x}p(x)\,d\mu(x)$ and similarly $Q$ for $q$. The displayed integral equals $2(Q\nabla P-P\nabla Q)$. For the vacuum, $P>0$. More generally $P$ cannot vanish identically, since the spatial coordinates distinguish configurations and their polynomials are dense in the continuous functions on the compact support. In a ball on which $P\ne0$, $\nabla(Q/P)=0$ implies $Q=cP$. Real analyticity extends this equality to every real $v$. Uniqueness by polynomial moments then gives $q=cp$ almost everywhere. This contradicts independence and proves strict positivity on **every decomposable antisymmetric pair**. It requires no pointwise bounds on derivatives of the eigenstates. For the zeroth Taylor kernel the symmetric vacuum pair has positive weight from the constant feature alone. Indeed every symmetrized eigenpair has positive weight, since the analogous Laplace test gives a nonzero product $P(v)Q(v)$. These tests do not assert injectivity on arbitrary sums of antisymmetric tensors.

### Taking the temporal limit

The bare transfer is compact, positive and positivity improving on its finite spatial Wilson vacuum sector. Its spatial half-weights are strictly positive and its kinetic convolutions have positive $SU(2)$ character coefficients on the physical space. Thus its vacuum is simple and there is a strictly positive second eigenvalue when centered physical vectors exist. [Lüscher](https://doi.org/10.1007/BF01614090) · [Transfer and trace normalization](../../../static.md)

Expand the two strip interiors in a physical transfer eigenbasis. Up to common scalar factors that cancel in $b_n$, the odd coefficient is a positive sum of $(\lambda_i\lambda_j)^{n-1}$ over $i<j$ with strictly positive weights from the first Taylor kernel. The zeroth coefficient is a positive sum in the symmetric space with leading product $\lambda_0^2$. Each sum is finite at any starting $n\ge2$ by bounded multiplication and the trace-class feature kernels on the compact raw slice. Consequently their $(n-1)$st roots tend, respectively, to $\lambda_0\lambda_1$ and $\lambda_0^2$. This follows by retaining one leading weight below and by factoring the largest product out of all remaining powers above. Taking the ratio gives (1). A strictly positive but extremely small lowest-mode weight can delay the observation of this slope at practicable $n$. There is no uniform overlap in this proof.

For a family of regulators a sufficient and necessary rate criterion for $\inf\Delta\ge c$ is that at each regulator $b_n\le C_{\rm reg}e^{-c a_{\rm lat} n}$ for all sufficiently large $n$, with a finite regulator-dependent prefactor. For necessity use the positive leading vacuum coefficient below in $A_{0,n}$ and the positive trace sum upper bound on $A_{1,n}$ just given. For sufficiency take (1). To pass to a continuum theory one still needs the construction and identification of its physical Hilbert space and its volume limit. An estimate at one or two $n$ values, or merely a nonzero slope, does not certify $c>0$.

### A conditional-square measurement for odd periods

For $n=2h+1$, $h\ge1$, the same slope has a nonnegative conditional-square representation at the *actual* midpoint coupling. Let $z$ be a standard Gaussian on the real space of spatial quaternion arrays and set
$$
 \phi_z(S)=\exp(\sqrt\beta\,z\cdot S-\beta|S|^2/2).
$$
Then $\mathbb E_z\phi_z(S_X)\phi_z(S_Y)=e^{\beta S_X\cdot S_Y}$. Write $C=(T^h)^{\otimes2}$ with its positive integral kernel on the two spatial arrays and $M(x,y)=m(x)m(y)$. Define
$$
 L(z,Y)=[CM\phi_z](Y),\qquad
 V(z,Y)=\frac{[CM(D\,\phi_z)](Y)}{L(z,Y)} .
$$
$L>0$. Under outer density proportional to $L(z,Y)^2$ relative to Gaussian times Haar, the exact identity is
$$
 b_{2h+1}=\beta\,\mathbb E_{\rm outer}|V(z,Y)|^2.
$$
Indeed the integrated squared norms in the ratio are precisely $A_{1,n}/\beta$ and $A_{0,n}$ by the Gram identity and self-adjointness. In probabilistic terms $Y$ is the pair of middle slices, and $V$ is the mean relative endpoint quaternion array of one half given $(z,Y)$. The other identical half is conditionally independent. Their dot product is an unbiased two-half reading; an individual reading can be negative. Given the two endpoints, $z$ has unit covariance and mean $\sqrt\beta(S_X+S_Y)$ in this ungauged seam-kernel representation. Absorb the two seam temporal gauges into the exit arrays as in the Gram proof before using this conditional. This construction retains both positive halves and the full spatial weights. At even $n$ the spectral formula still applies; a positivity-preserving square-root transition kernel was not assumed.

The exact [quaternion-group control](seam_check.py) separately checks the first-coefficient decay against the transfer eigenvalues and the two-half identity on a compact finite comparison theory. The continuum uniform decay of this observable in four-dimensional $SU(2)$ remains open. [Z4 rendezvous](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36#issuecomment-7256855572)
