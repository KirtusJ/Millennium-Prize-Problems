# A normalized extensive family of colour-neutral fine excitations

For $SU(2)$, all $r=7N^3/4$ added rectangle coordinates can contribute to a **single** normalized excitation. We now control the physical propagation on an explicit $r$-dimensional subspace of the true vacuum-matched fine complement, uniformly over all deterministic linear combinations. The construction uses spatial transports fixed before seeing the field. It does not impose a cutoff on the spin content of the excitation.

Use the vacuum Markov representation of [the score estimate](scores.md). Fix a root coarse vertex, a rooted coarse spanning tree, and one elementary coarse spatial plaquette based at that root. The vector part of its based holonomy, divided by its norm, gives a unit adjoint vector $h$ almost surely. The coarse loop has eight final fine edges. At the measure-zero central holonomies take $h=0$. At each subdivision make a new spanning tree by retaining each old transverse tree edge, replacing each split tree edge by both halves, and attaching each new midpoint on a nontree axial edge by the first half. This adds one edge per new vertex to a connected tree. Every old tree path expands into the same parallel transport on the refined tree. The transport to a newly attached midpoint uses only its frame and previously retained data. Induction shows that every root-to-base tree transport is a function of the original coarse links and the three levels of frames, independent **as a coordinate function** of every new rectangle coordinate. When considering its physical action or conditioning on actual spacetime links it is also a simple path in the final fine tree.

Let $v_j$ be the parallel transport of $h$ from the root to the base $x_j$ of $Y_j$, using the adjoint or its inverse as required by the direction of the based colour. These are covariant unit axes. Put
$$
 W_j=v_j\cdot\operatorname{Im}Y_j,\qquad S_j=\mathbb E[L_{v_j}\mid X_0]
$$
where only $Y_j$ is varied in $L_{v_j}$. Let $P_{\cal S}$ be the physical orthogonal projection onto the span of the $S_j$. At sufficiently large $\beta$, uniformly in spatial volume, one has
$$
 \dim{\cal S}=r,\qquad
 \|U^k P_{\cal S}\|^2\le\min\{1,C(1+\beta)^3/(2k+1)\}.
 \tag{1}
$$
The same norm bounds coupling to every retained state. Every $S_j$ has conditional mean zero given the full coarse skeleton. Multiplication by the true fine vacuum turns these scores into ordinary physical state vectors. The source-free Hilbert space and the same $U$ occur on both sides of (1).

**Dual test.** For deterministic real coefficients $c_j$ let $S_c=\sum c_jS_j$, $W_c=\sum c_jW_j$. In fibre coordinates, differentiating $W_j$ along a different cycle gives zero; differentiating along its own unit axis gives $\operatorname{Re}Y_j$. Haar integration by parts and the area-two Wilson mean bound give
$$
 |\mathbb E S_c W_c|=\sum_j c_j^2\,\mathbb E\operatorname{Re}Y_j
                  \ge (1-C/\beta)\sum_j c_j^2 .
 \tag{2}
$$
The same pairing extends sesquilinearly to complex coefficients.

**An absolute covariance ceiling for these tests.** The two simple tree paths to $x_i,x_j$ have a single common prefix. Their symmetric difference contains at least the fine graph distance $d(x_i,x_j)$ edges. Exclude all edges of the root loop and the two rectangle loops, a total of at most 20. The remaining edges each appear in one adjoint factor exactly once. A spatial link at the same slice shares spatial plaquettes with at most 12 other links. Thus one can choose at least $(d(x_i,x_j)-20)_+/13$ eligible edges pairwise sharing no plaquette. Temporal plaquettes do not couple two distinct spatial links of the same slice. Conditional on the remaining spacetime links the selected variables are independent. The absolute dot products at the two endpoints are bounded by the product of the vector-part lengths after integrating the selected adjoint matrices in their order along the two unshared tails. The common prefix, even when it occurs twice, is outside the selected edges. All the test amplitudes and the root normalization are likewise untouched.

In the one-link Wilson conditional of concentration $s\le6\beta$, the norm of the adjoint mean is $I_3(s)/I_1(s)\le s/(4+s)\le\kappa_\beta=6\beta/(4+6\beta)$. This follows by central rotation, character integration, $I_1-I_3=4I_2/s$ and $I_2\ge I_3$; take the continuous limit at $s=0$. The estimate also holds for an inverse occurrence. These conditionings may first be made in periodic time before sending the circumference to infinity. By Cauchy–Schwarz and $\mathbb E|\operatorname{Im}Y_j|^2\le C/\beta$ we obtain
$$
 |\mathbb E W_i W_j|
 \le (C/\beta)\,\kappa_\beta^{(d(x_i,x_j)-20)_+/13}.
$$
This is a bound on the uncentered Gram matrix. There are at most six rectangle bases at any one site, two per subdivision step. A three-dimensional periodic lattice has at most $C(1+l)^2$ sites at graph distance $l$, uniformly in the size. Summing the geometric tail with its quadratic weight bounds every absolute row sum by $C(1+\beta)^3/\beta$. [One-link Wilson derivation](../../static.md) · [Modified Bessel recurrence](https://dlmf.nist.gov/10.29)

Using that row sum in (2) gives $\|S_c\|^2\ge c_0\beta(1+\beta)^{-3}\sum_j|c_j|^2$, proving linear independence. The extensive derivative estimate gives $\|U^k S_c\|^2\le576\beta\sum_j|c_j|^2/(2k+1)$. Together they give (1). In energy language $\|\mathbf1_{H\le\Lambda}P_{\cal S}\|^2\le C e^{2ak\Lambda}(1+\beta)^3/(2k+1)$. For $\beta=O(\log(1/a))$ and fixed $\Lambda>0$ choose $k$ of order $1/(a\Lambda)$. The spectral weight then vanishes as $O(a\Lambda(1+\beta)^3)$ uniformly over all unit vectors in the span. Time here is the Wilson transfer time.

The proof uses the specified transported axes to control the Gram matrix, and deterministic superpositions to pass to its row sum. For arbitrary coefficients depending on the tree links, the single-edge integrations in this dual test need not factor. Nonlinear colour-singlet functions of the rectangle magnitudes also form other sectors. A lower bound on the physical gap requires control there as well. [Geometry and Haar-integration controls](transport_check.py)
