# Testing the shifted norm against a conditional coupling of the whole slice

There is an exact test within a four-dimensional gauge theory. Take the anisotropic electric Wilson action for SU(2), with spatial coupling zero and temporal coupling $g>0$. Work on an even periodic spatial cube of side $N\ge 4$, with positive integer lag $k$ and spatial shift $d$ along axis one. Put $q=I_2(g)/I_1(g)$. The ordinary transfer $U$ has norm one in probability Haar normalization. In the physical gauge-invariant space,
$$
 \left\|U^k (I-S_d)/2\right\|_{2\to 2}
   = q^{4k}\max_{0\le j<N}|\sin(\pi jd/N)|.
$$
The translation difference kills the constant. All centered states have transfer at most $q^{4k}$, by the gauge-invariant spin-network bound. For each character along the shift direction, translate a single fundamental plaquette in the transverse plane and Fourier-sum these plaquettes. Their Haar pairings are orthogonal and they have the same transfer $q^{4k}$. Every shift multiplier in the displayed maximum is therefore attained. In particular, for $N$ a multiple of $2d$ the answer is exactly $q^{4k}$. This verifies the norm on the entire interacting-group physical state space of this electric calibration. Its dispersion is flat and the relativistic inference requires a separate continuum limit. [One-link Wilson multipliers and the physical electric spectrum](../electric.md) · [Moving-frame implication](moving-window.md)

### A whole-slice conditional coupling loses the signal

In this same calibration the sup over boundary conditions of the total variation distance between the endpoint distributions of the ordinary and translated slab approaches **one**, at any fixed $g,k,d$ along multiples of $2d$. This remains true when the physical $L^2$ norm above is arbitrarily small. It rules out a natural attempt to bound the shifted norm uniformly in volume by an absolute row sum of the differenced open kernel.

To see this, index sites by $(x,y,z)$ and set $b(x)=\lfloor x/d\rfloor\bmod 2$. Take an initial configuration with $z$-links $(-I)^{b(x)(y\bmod 2)}$ and all other links the identity. Its $yz$ plaquettes have normalized fundamental trace $(-1)^{b(x)}$. Shifting by $d$ reverses each sign. Use the $m=N^3/4$ plaquettes based at even $y,z$ and all $x$; their sets of four links are disjoint. In the preprojection product heat kernel the $m$ final plaquette traces are independent given these initial links. Gauge-projection of the endpoints leaves their joint law unchanged because each trace is gauge invariant. Multiply each by the initial sign and average. The resulting independent terms lie in $[-1,1]$ with mean $q^{4k}$ under the first endpoint law and $-q^{4k}$ under the second. The event that the average is positive gives by Hoeffding
$$
 \mathrm{TV}(K_k(X,\cdot),K_k(S_dX,\cdot))
 \ge 1-2\exp(-m q^{8k}/2).
$$
The finite-volume continuous kernels and the strict error separation allow neighborhoods of $X$ of positive Haar measure, so the essential supremum has the same lower bound. The normalized $L^\infty$ row estimate for $(K_k-K_k S_d)/2$ is precisely that total variation supremum. Taking absolute values before integrating the signed operator can discard all of the physical $L^2$ contraction. This obstruction uses two translates of the **same** boundary. The earlier electric comparison used a product law versus a stationary pair of orbit slices. The isotropic Wilson norm below the relativistic threshold still requires an independent estimate. [Open-slab test](open-slab.md) · [External concentration inequality, Hoeffding](https://doi.org/10.1080/01621459.1963.10500830)
