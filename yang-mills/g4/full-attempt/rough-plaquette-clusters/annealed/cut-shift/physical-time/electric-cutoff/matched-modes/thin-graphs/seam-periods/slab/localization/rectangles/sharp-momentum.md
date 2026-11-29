# The physical transfer measure at a specified spatial momentum

Work in the four-dimensional isotropic $SU(2)$ Wilson vacuum, taking infinite temporal extent at each finite cubic spatial regulator first. Let $C$ be a spatial elementary $ij$ plaquette or a spatial $1\times2$ rectangle in that plane, long along $i$. Use its centered trace energy $X_C=\beta(1-W_C)$ and its spatial translates. For an allowed character $k_N$, take the spatial Fourier sum normalized by $V_s^{-1/2}$ and then by its vacuum standard deviation. This is a full-volume coherent observation. As $N,\beta\to\infty$, if $k_N\to k$ and **each component** of $k$ is nonzero modulo $2\pi$, its probability measure for the one-step physical transfer converges weakly to the following measure:
$$
 \frac{w_C(p)w_C(k-p)\,dp}{\int_{\mathbb T^3}w_C(q)w_C(k-q)\,dq}
 \quad\hbox{pushed forward by}\quad
 p\longmapsto e^{-\omega(p)-\omega(k-p)} .
 \tag{1}
$$
Here $\ell_j=4\sin^2(p_j/2)$, $\ell=\sum_{j=1}^3\ell_j$, $\omega(p)=2\operatorname{arsinh}(\sqrt\ell/2)$, and
$$
 w_C(p)=|\varphi_C(p)|^2\frac{\ell_i+\ell_j}{\sqrt{\ell(\ell+4)}} ,
 \qquad \varphi_C=1\ \text{or}\ 1+e^{ip_i}
$$
for the plaquette or rectangle respectively. Assign value zero at $p=0$. This identifies the limit along **every** such sequence of single characters. Joint weak convergence in momentum and energy alone would allow exceptional grid characters. [Local Wilson law](../../../../../local-limit/curvature.md) · [Unresolved-momentum physical measure](../../../../../local-limit/spectrum.md) · [Lüscher's transfer construction](https://doi.org/10.1007/BF01614090)

### Smoothing in momentum from spatial reflections

Fix an integer physical-transfer lag $l$ in lattice units. For the real spatial fields $Y=X_C(0)$ and $Y=X_C(0)+X_C(l)$, subtract their means. Consider the nonnegative equal-spatial-frequency structure factor $S_Y(k_N)$, normalized so its average over the grid equals $\operatorname{Var}Y$. The latter is bounded uniformly for this fixed lag by the Wilson pressure moments. The fields are reflection symmetric about the spatial midpoint of their loop in each spatial axis; a holonomy may invert, which preserves its normalized real trace. This remains true for the sum at two times.

For precision, first take a finite even time circumference. Choose a spatial propagation coordinate and Fourier transform in any subset of the transverse spatial coordinates, fixing the others. Let $c_j$ be the longitudinal covariance of that transverse sum at displacement $j$, and $c_0$ its variance. The corresponding Fourier transform is $\sum_{j=0}^{N-1}c_j e^{ipj}$. Put $b=\max(1,\text{template width in the propagation axis})\le2$. At $b\le j\le N-b$, the positive spatial transfer gives $c_j$ as a positive mixture of $r^{j-b}$ and $r^{N-b-j}$ for $0\le r\le1$. Indeed the two insertions are the reflected adjoint pair, with factors $t_i^{j-b}t_h^{N-j-b}$ in the transfer eigenbasis. Order $t_i,t_h$ and absorb $t_{\max}^{N-2b}$ into the nonnegative coefficient. For a template inside a section one can use its ordinary multiplication insertion and absorb one power of each eigenvalue to use $b=1$. The two-time sum has the same spatial width and adjoint relation. All contact lags outside this interval have $|c_j|\le c_0$. The total mass of the two mixtures is at most $c_b+c_{N-b}\le2c_0$. These estimates also hold if some transverse positions are kept fixed. [Underlying reflected-slab argument](../../../../../scalar.md)

At a nonzero grid frequency the first geometric sum is exactly
$$
 \sum_{j=b}^{N-b} r^{j-b}e^{ipj}
 =\frac{e^{ibp}-r^{N-2b+1} e^{i(1-b)p}}{1-r e^{ip}} .
$$
The reflected sum is its complex conjugate at grid points. Contact lags near $N$ use their short negative representatives for interpolation. On a closed arc with $|1-e^{ip}|\ge s>0$, $|1-r e^{ip}|\ge s/2$. Both the displayed rational interpolation and its first derivative are bounded by $C_b(1+s^{-2})$, independently of $r,N$. This includes $r=1$ by the same expression away from zero. Consequently the longitudinal Fourier values and their local Lipschitz constants on that arc are bounded by $C_{b,s}c_0$.

The transverse contact value $c_0$ is itself a transverse structure factor at a fixed longitudinal position. Apply the value bound in each remaining transformed coordinate, ending at $\operatorname{Var}Y$. Taking differences one coordinate at a time now gives boundedness and equicontinuity of the grid values on compact subsets where every spatial component stays away from zero. The constants are independent of the time circumference. Taking its vacuum limit preserves the discrete value and difference bounds.

### Passing to a single character and reading energies

The finite-displacement covariances converge by the local curvature law and its two-face filling. Thus the measures given by the structure-factor values times normalized grid counting converge weakly on the spatial momentum torus. They are positive with bounded total mass and their Fourier coefficients determine the limit. For each of the two choices of $Y$ the limiting density is continuous, by the Gaussian projector formula and convolution. Equicontinuity identifies the grid values locally uniformly with this density: a fixed discrepancy along a subsequence would persist on a small neighborhood with positive grid density and contradict weak convergence there. Polarize the two structure factors, subtracting the two equal-time terms. The time-lag covariance at fixed character is real by self-adjoint positive physical transfer. This gives its locally uniform pointwise limit for every fixed $l$.

The Maxwell same-face temporal kernel at momentum $p$ is $w_C(p)e^{-l\omega(p)}$. Wick contraction gives the limiting unnormalized time-lag structure factor
$$
 \frac32\int_{\mathbb T^3} w_C(p)w_C(k-p)
                e^{-l[\omega(p)+\omega(k-p)]}\,\frac{dp}{(2\pi)^3}.
$$
Its contact value is strictly positive since both weights are positive almost everywhere. Divide by that value. All moments of the normalized transfer coordinate in $[0,1]$ now converge, which proves (1).

The lower endpoint of the limiting **dimensionless** energy support is exactly $\omega(k)$. The lattice chord length $\sqrt{\ell(k)}$ is subadditive by the triangle inequality in each complex coordinate followed by Minkowski. The increasing concave function $2\operatorname{arsinh}(x/2)$ is subadditive, so $\omega(p)+\omega(k-p)\ge\omega(k)$. Neighborhoods of $p=0$ approach equality with positive measure. Therefore the weight below $\omega(k)-\epsilon$ goes to zero for every fixed $\epsilon>0$, and there are actual excited transfer states at the particular characters $k_N$ with $aE\le\omega(k)+\epsilon$ eventually. These conclusions concern the spectral weight of the indicated operators and an upper witness for the lowest energy at these characters. The momentum $k$ is fixed in lattice units, so the result leaves the rest-energy limit at physical momentum near zero open.
