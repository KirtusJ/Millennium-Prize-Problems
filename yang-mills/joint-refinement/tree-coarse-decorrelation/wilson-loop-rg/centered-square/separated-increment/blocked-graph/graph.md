# What the straight blocked spatial graph can predict

At time zero of the periodic four-dimensional isotropic $SU(2)$ Wilson lattice, let $\mathcal G_r$ contain every straight spatial holonomy from one vertex of the coarse cubic grid to its next neighbor. These matrix-valued products retain their joint relative color orientation. Write $N$ for the spatial period in lattice sites, $r\mid N$ for the length of a coarse edge, $N/r\ge2$, and $e_g=3(N/r)^3$ for the number of directed positive-axis edges. The observable $F$ flows the **fine** spatial field first. The original delayed difference is $X=Q_R-Q_{2R}$. The signed numerator for any entrance observable $B$ is $M_B=\mathbb E[(B-\mathbb EB)X]$.

## A bound relative to the actual graph marginal

On every coarse edge keep the $r-2$ links strictly between its first and last links, $r\ge4$, and condition on all the other links, including the other time slices. Write $z$ for this exterior. Every spatial plaquette contains at most one kept link. Parallel edges on different coarse lines are separated by at least $r$ in a transverse direction. Perpendicular edges on intersecting coarse lines could enter the same plaquette only at links adjacent to their common coarse vertex, which have been discarded. Collinear distinct links never share an elementary plaquette. A temporal plaquette contains at most one spatial link on the entrance slice. Thus **all** the kept links have independent conditional laws. Each graph word belongs to its own independent conditional factor, including its two fixed endpoint matrices.

The conditional density of the word on each edge, relative to unit Haar probability, satisfies $|f_e^z-1|\le\eta$ with
$$
\eta=\frac{3\pi e}{4}(1+6\beta)^{3/2}
       \left(\frac{4\beta}{1+4\beta}\right)^{r-4}.
$$
This uses the all-representation convolution estimate for $r-2$ private links, uniform over the staples. At $\beta=0$ each word is exactly Haar. [A4, private-link estimate and curve hypotheses](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/37d16350ea10f35512b684bad2a05459a0db0d0b/yang-mills/joint-refinement/continuum-disproof/PRIVATE_ARCS.md)

For $\eta<1$ each pair of edge conditionals has $\chi^2(f_e^z\Vert f_e^{z'})\le4\eta^2/(1-\eta)$, by integrating the pointwise squared density difference divided by $f_e^{z'}$. Write $p_z=\prod_e f_e^z$ and $\bar p=\mathbb E_z p_z$. Independence multiplies $1+\chi^2$ for product densities. Convexity of $t\mapsto1/t$, applied to $\int p_z^2/\bar p$, then gives
$$
 \chi^2(p_z\Vert\bar p)\le \mathbb E_{z'}\chi^2(p_z\Vert p_{z'})
 \le L_r=\left(1+\frac{4\eta^2}{1-\eta}\right)^{e_g}-1 .
$$
Cauchy–Schwarz under the **actual** marginal $\bar p$ controls every centered graph test $B$, including cutoff-dependent tests supported on rare events. With $\delta_r=\min(1,L_r)$,
$$
 \operatorname{Var}\big(\mathbb E[B\mid z]\big)
 \le\delta_r\operatorname{Var}B .
$$
This improves the sufficient graph-size condition to $e_g\eta^2\to0$. One explicitly sufficient asymptotic regime is
$$
 2(r-4)/(1+4\beta)-3\log(N/r)-3\log(1+6\beta)\longrightarrow+\infty.
$$
If $\beta=O(\log N)$, then $r/(\log N)^2\to\infty$ suffices. Divisible mesh sequences can have $r/N\to0$ at the same time. These growth conditions are stated assumptions on the chosen sequence.

## Bounding the delayed numerator

Cut the time circle at $R/2$ and $R/2+T/2$, with aligned cuts, even $R/a$, and $T\ge5R$. Condition on the spatial configurations $\mathcal S$ at **both** cuts. $X$ is in one half, $B$ and $F$ in the other. The conditional independence of the halves and reflection give, with $C(t)=\operatorname{Cov}(Q_0,Q_t)$,
$$
 \|\mathbb E[X\mid\mathcal S]\|_2^2=C(R)-2C(2R)+C(3R)
 \le C(R)-C(2R)\le C(R).
$$
The reflected times of $R,2R$ are $0,-R$. The first inequality uses the periodic transfer spectrum and $T\ge5R$, so $3R$ is at least as far around the thermal circle as $2R$. Positivity of $C(2R)$ gives the second. The exterior $z$ contains $\mathcal S$, so projection onto $\mathcal S$ cannot increase $\|\mathbb E[B-\mathbb EB\mid z]\|_2$. Cauchy–Schwarz on the cuts yields, with $H(R)=C(R)/|\kappa|^2$,
$$
 \frac{|M_B|}{|\kappa|}\le\sqrt{H(R)\,\delta_r\,\operatorname{Var}B}.
$$
No bound on the variance of $X/|\kappa|$ is required. Placing the projection on $X$ is essential for thin loops. [Original two-seam identity](../README.md) · [Lüscher and Weisz, sublattice integration](https://arxiv.org/abs/hep-lat/0108014)

For odd $k=R/a\ge3$ one can place the first cut at $a\lfloor k/2\rfloor$ and the second half a period later. The three arguments of $C$ in the squared conditional norm then increase by $a$. For $T\ge5R+2a$, periodic monotonicity gives $C(3R+a)\le C(2R+a)$ and $C(R+a)\le C(R)$. The same final bound holds. In particular $T\ge7R$ covers both parities along refinement with even temporal period in lattice sites.

Let $P=\mathbb E[F\mid\mathcal G_r]$. The response splits exactly as $M_F=M_P+M_{F-P}$. Applying the same cut bound, without the graph gain to $F-P$, gives for $\sigma_F>0$
$$
 \frac{|M_F|}{|\kappa|\sigma_F}\le
 \sqrt{H(R)}\left(\sqrt{\delta_r}\,\frac{\sigma_P}{\sigma_F}
                   +\frac{\|F-P\|_2}{\sigma_F}\right).
$$
At any fixed physical torus where $H(R)$ is bounded through refinement and $\delta_r\to0$, every graph test loses its standardized response. The same conclusion then holds in the subsequent volume limit for these graph tests. A nonzero limiting mixed response of the fine flowed loop must survive in $M_{F-P}$. Bounds on $\|F-P\|_2$ alone cannot prove a response of either sign. A quantitative lower bound on its relative size uniform also in volume would use uniform upper control on $H(R)$ or an equivalent estimate. Flowing the deterministic raw coarse graph gives a graph trial $B_{\rm block}$. Its squared prediction error upper-bounds the optimal mean-square error for the same aligned graph.

## The exact spatial flow has off-graph variance

Take a square of side $0<m<N$ in lattice units in the $xy$ plane at $z=0$, based at the origin, with $r\mid m$, $r\mid N$, $r\ge2$. The $x$-link $e$ at $(0,0,1)$ lies off its entire aligned graph. Fix every other link at the identity and vary $e$ as $\exp(iu\sigma_3)$. The spatial flow stays in the commuting subgroup. Its linearization at identity is $-d^*d$ on the one-form. The closed contour current is co-closed, so its linearized flow is ordinary componentwise heat evolution. With $\tau=s/a^2$ and the periodic single-coordinate heat kernel $k_\tau(j)=N^{-1}\sum_q e^{-4\tau\sin^2(q/2)}e^{iqj}$, the derivative of the final loop angle at zero is
$$
 \alpha=\left(\sum_{j=0}^{m-1}k_\tau(-j)\right)
          (k_\tau(0)-k_\tau(m))k_\tau(1)>0 .
$$
Indeed the heat kernel is positive by the continuous-time random walk, and $k_\tau(0)-k_\tau(m)>0$ by the positive Fourier multipliers and $m\not\equiv0$. The half-trace has second derivative $-\alpha^2$. For a neighborhood of these exteriors, variation of the single link thus gives distinct values on two open sets. The finite-$\beta$ Wilson measure and conditional single-link law have strictly positive densities on these neighborhoods. Consequently $\mathbb E\operatorname{Var}(F\mid\text{all except }e)>0$, which lower-bounds $\mathbb E\operatorname{Var}(F\mid\mathcal G_r)$. This is strict at each finite mesh. At fixed positive physical geometry the single-link angle derivative scales as $a^2$ by the one-dimensional heat-kernel limit. The argument supplies no uniform lower bound.

After conditioning on all links except $e$, the target $X$ is measurable. The newly sampled part of $F$ with conditional mean zero therefore has **exactly zero** mixed response. The part of the prediction residual predictable from that larger exterior can carry a signal. At $\beta=0$ the slices are independent, giving an exact zero response despite strict off-graph variance. [Heat derivative and local-gauge controls](controls.py)

## A free model in which the residual carries the response

For a concrete comparison use the noncompact four-dimensional Gaussian vector potential in Feynman gauge. Pin each scalar component at a point on a reflection cut on the torus. This fixes its constant mode and leaves all translation-invariant-in-field linear fluxes of closed loops, including their heat-flowed versions, with their usual joint law. Observe only the wrapped raw edge variables $\exp(ig\sum_{e} A)$ on the entrance graph. Keep alternate interior links of each edge, at least $h=\lfloor(r-2)/2\rfloor$. For each component no two selected sites are nearest neighbors and different components are independent. Given their exterior, the selected scalars are independent Gaussians of variance $1/8$, from the diagonal of the four-dimensional nearest-neighbor Laplacian. The fixed pin is exterior and leaves the reflection identity available. The nonconstant Fourier coefficients of each conditional wrapped edge density have modulus at most $\exp(-u k^2)$, $u=g^2 h/16$. Hence the deviation from circle Haar is at most $2e^{-u}/(1-e^{-3u})$, using $k^2\ge1+3(k-1)$ for $k\ge1$.

At fixed $g>0$, $r/\log N\to\infty$ makes the product $\chi^2$ bound vanish. $H(R)=\cosh(g^2d_0(R))-1$ stays bounded through fixed-torus refinement at separated time. Thus wrapped graph tests lose their response, while the cosine of the **unwrapped, fine, spatially heat-flowed flux** retains the explicit positive normalized response of the free model. Its prediction residual carries the entire limiting response. This tests the logic of the projection argument. The interacting $SU(2)$ law and compact Villain sectors have different dynamics. [Exact free comparison](../maxwell.md) · [Signed interacting obligation](signed-test.md)
