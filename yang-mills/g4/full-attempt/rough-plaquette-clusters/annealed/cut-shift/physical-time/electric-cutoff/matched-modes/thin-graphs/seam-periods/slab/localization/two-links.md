# The angle between two neighboring Wilson updates

Fix two distinct edges sharing a plaquette on a four-dimensional $SU(2)$ torus with even periods at least six. Pin every other link. Let $\rho$ be the maximal correlation of their two conditional coordinates, the supremum over all centered, unit-variance scalar functions of either coordinate. Along the isotropic weak-coupling trajectory of the [pressure estimate](../../../../../pressure.md), $\rho\to 1/6$ in probability for each such pair, uniformly with respect to its location and the ambient periods in that regime. Nevertheless the essential supremum over exteriors tends to one. These conclusions concern the full conditional Hilbert space of two links. They make different predictions for a typical wall and for a worst-wall argument.

### An integral kernel on two three-spheres

Using unit quaternions, absorb the two other links of the common plaquette and its orientation into orthogonal changes of variables on the two spheres. The conditional density becomes proportional to
$$
 \exp\{\beta(a\cdot x+b\cdot y+x\cdot y)\},\qquad |a|,|b|\le5 .
$$
Each other staple contributes a unit vector to its field. Let $d_0(k)=\int_{S^3}\exp(kx_1)\,dx$ with probability Haar measure. Conjugating conditional expectation by square roots of the marginal densities gives a compact kernel on the two Haar spaces. Its top singular value is one, simple by positivity. The second is $\rho$. If $L$ is the kernel, direct cancellation of the partition function gives
$$
 L(x,y)^2=\frac{\exp\{\beta(a\cdot x+b\cdot y+2x\cdot y)\}}
                 {d_0(\beta|a+y|)d_0(\beta|b+x|)} .
 \tag{1}
$$
Under the joint Wilson law each of the ten private plaquette real parts tends to one in probability, as does that of the common face. It follows that $|a-5x|+|b-5y|+|x-y|\to0$ in probability. For instance a sum of five unit vectors whose scalar product with $x$ tends to five differs from $5x$ by $o(1)$. Thus the pinned parameters typically approach the compact set $a=b=5n$, $|n|=1$.

### Convergence in operator norm

Here is the deterministic limit behind the probabilistic conclusion. Along any parameter sequence approaching that set, rotate the coordinates together and pass to a subsequence with common limiting direction. Eventually $|a|,|b|\ge4$. The two maps $X(y)=(a+y)/|a+y|$ and $Y(x)=(b+x)/|b+x|$ are Lipschitz on the unit ball with constant at most $1/3$. The joint maximizer is unique since any maximizer solves the two best-response equations, and their simultaneous map contracts the maximum product distance. Denote it by $(x_*,y_*)$. Both components tend to the common limiting direction. Uniform Laplace estimation on $S^3$ gives $d_0(k)\asymp e^k(1+k)^{-3/2}$ and $d_0(k)e^{-k}k^{3/2}$ tends to the Gaussian tangent integral with the normalized Haar volume factor. This follows by scaling polar angle by $\sqrt k$ in $\int_0^\pi e^{k\cos t}\sin^2t\,dt$.

The excess in the exponent of (1) after removal of $\beta(|a+y|+|b+x|)$ is exactly
$$
 -\frac{\beta}{2}\big[|a+y|\,|x-X(y)|^2+|b+x|\,|y-Y(x)|^2\big].
$$
The contraction bounds control $|x-x_*|^2+|y-y_*|^2$ by a common constant times the bracket. Hence $L^2\le C\beta^3\exp[-c\beta(|x-x_*|^2+|y-y_*|^2)]$, uniformly along these sequences. Use geodesic normal coordinates scaled by $\sqrt\beta$ at the two maximizers, with orthonormal frames tending to a common frame. Multiplying by the square roots of the two rescaled Haar Jacobians is an isometry onto the supported subspaces of Euclidean $L^2$. Extend by zero outside the coordinate balls. Chord distance dominates a constant times geodesic distance, and the rescaled volume factors are bounded by $C\beta^{-3/2}$ each. Thus the squared transformed kernels have a common integrable Gaussian majorant on $\mathbb R^6$.

Taylor expansion of the joint log density about its maximizer gives the tangent Gaussian precision with diagonal blocks $|a+y_*|I, |b+x_*|I$ and off-diagonal block minus the tangent overlap matrix. These converge to $6I,6I,-I$. The normalized kernel converges pointwise to the standardized conditional kernel of this Gaussian. To see the normalization explicitly, integrate out $y$ at each fixed $x$ using $d_0(\beta|b+x|)$, and similarly for the second marginal. The preceding polar asymptotic is exactly the leading Gaussian marginal integral. The constant joint normalization cancels in (1). Dominated convergence now gives Hilbert–Schmidt convergence and hence convergence of every singular value. This step controls even optimizing tests supported on rare values of a link. Weak convergence of the link coordinates alone would be insufficient.

The limiting Gaussian has three independent canonical pairs of ordinary correlation $1/6$. On products of normalized Hermite polynomials the conditional expectation singular values are $(1/6)^{|\nu|}$, including one constant. This follows by conditioning the Gaussian generating function $\exp(tX-t^2/2)$ in each standardized coordinate. The second singular value is $1/6$. Compactness of the aligned parameter set gives the asserted convergence in probability.

### Bad exteriors occur in the same Wilson measure

A common-face pair admits exterior links giving $a=b=0$. Fix the common plaquette's other edges at identity. For each of the ten private plaquettes choose one exterior edge that belongs to no other of these eleven plaquettes. To see the choices, orient a representative pair perpendicular at the origin or parallel across the face, list the two faces per transverse direction of each edge and remove the common face. Each private face has an edge of multiplicity one after removing the active edges. The [finite incidence replay](angle_check.py) enumerates both lists. They embed without wrap for the stated periods, and reflections and translations transport them to all pairs. Set all other exterior links to identity. Each private edge now independently specifies its staple unit quaternion, up to inversion and a fixed isometry. Choose the five fifth roots of unity on a great circle for each sum. At this exterior the two marginals are uniform and the centered linear coordinates have correlation $d_0'(\beta)/d_0(\beta)\to1$. At each finite $\beta$ their correlation is continuous in the exterior data and their variances are positive. Every open neighborhood of the constructed exterior has positive Wilson marginal probability by strict positivity of the finite-volume density. This proves the essential-supremum assertion.

There are 18 incident neighbors per link. Even the typical angle $1/6$ would cost three times the diagonal term if every possible negative anticommutator were charged separately. The result therefore supplies a local check on candidate [interior estimates](core.md). A uniform collective lower estimate requires the signs and correlations across links. [Lüscher, physical transfer](https://doi.org/10.1007/BF01614090)
