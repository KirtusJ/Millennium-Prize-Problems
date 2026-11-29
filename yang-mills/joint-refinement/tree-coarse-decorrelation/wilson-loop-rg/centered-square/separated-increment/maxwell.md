# The flowed entrance test in the free model

Fix a periodic four-dimensional Maxwell lattice, a contractible square of physical side $R=ma$, and a positive flow time $s=\lambda R^2$, with $\lambda=1/16$. For one color let $d_s(j)$ denote the covariance of its *linear flux* around the square flowed on one slice with the unflowed flux $j$ slices later. Write $v_s=d_{2s}(0)$ for the variance with both insertions flowed. The signed current $J$ is the one in the [quadratic comparison](../quadratic.md). The three-dimensional heat factor acts only on the transverse current, because a closed contour annihilates a lattice gradient. For a cubic spatial grid of side $N$ and time period $N_t$,
$$
 d_s(j)=N^{-3}\sum_{p\ne0}|J(p)|^2e^{-(s/a^2)\omega^2}
 \frac{e^{-j\eta}+e^{-(N_t-j)\eta}}{2\sinh\eta(1-e^{-N_t\eta})},
 \quad \omega^2=4\sum_i\sin^2(p_i/2),\qquad \eta=2\operatorname{arsinh}(\omega/2).
$$
The zero spatial mode has zero loop current. All terms are nonnegative. In particular $d_s(m)>d_s(2m)$ for $N_t>3m$ when the current is nonzero.

For a real Gaussian gauge field with the exact real observable $\cos(g X)$, use the single thin-loop factor $\kappa=\exp[-g^2d_0(0)/2]$. Its normalized uncentered pair at lag $j$ is $\cosh(g^2 d_0(j))$. Centering subtracts one from that expression. The variance of the flowed cosine is $e^{-g^2 v_s}[\cosh(g^2v_s)-1]$. The mixed numerator has the same exponential after it is squared and divided by $\kappa^2$. The test at $d=h=R$ therefore gives the exact projected lower bound
$$
 \frac{[\cosh(g^2d_s(m))-\cosh(g^2d_s(2m))]^2}{\cosh(g^2v_s)-1}.
$$
This uses a noncompact Gaussian field, the full cosine and fixed $g>0$. It is separate from compact Villain sectors in Z4’s paper. In the Gaussian *three-color quadratic comparison* with links $\exp(igA^a\sigma_a)$, Wick contraction of the two centered squared norms gives coefficient $3/2$. The projected coefficient and the target coefficient at order $g^4$ are respectively
$$
 \frac32\frac{[d_s(m)^2-d_s(2m)^2]^2}{v_s^2},
 \qquad \frac32[d_0(m)^2-d_0(2m)^2].
$$
For interacting Wilson weights an expansion at fixed cutoff gives no uniform remainder in the required order of limits.

## Uniform bounds for the comparison

Take $N_t=N\ge8m$. The cube $\pi/(2m)\le p_i\le\pi/m$ contains at least $(N/(8m))^3$ momenta. Its squared current is at least $8m^2/\pi^2$ and $m^2\omega^2\le3\pi^2$ there. Using the elementary bounds and the factored thermal return from the [unflowed calculation](../quadratic.md) gives
$$
 d_s(m)\ge L_*=\frac{\exp(-\sqrt3\pi-3\lambda\pi^2)}{256\sqrt3\pi^3},
 \qquad d_s(m)-d_s(2m)\ge L_*(1-e^{-1/2})(1-e^{-5/2}).
$$
Both hold simultaneously at every allowed grid. For the upper bound put $b=m/N$. A signed shell with $\max_i|n_i|=k\ge1$ contains at most $24k^2+2\le26k^2$ modes; even Nyquist representatives are counted once. At each mode $|J|^2\le8m^2$, $\omega\ge4k/N$, $\sinh\eta\ge\omega$, $\eta\ge\omega/2$, and $\coth(N\eta/2)<2$. Hence
$$
 0<v_s\le52b^2\sum_{k\ge1}k e^{-32\lambda b^2 k^2}
 \le52\left(\frac{1}{64\lambda}+\frac{b\sqrt\pi}{2\sqrt{32\lambda}}\right).
$$
For the last inequality integrate $(u+1)e^{-32\lambda b^2u^2}$ over $[k-1,k]$ to bound each summand. With $b\le1/8$, the denominator of each projected bound has a uniform upper bound. For the cosine numerator, $\cosh x-\cosh y\ge(x^2-y^2)/2$ for $x\ge y\ge0$. The displayed positive lower bounds thus give a uniform positive floor at fixed $g$ in the exact cosine model and for the three-color coefficient.

At fixed physical period the heat factor gives summable ultraviolet damping also at coincident time for $v_s$. At nonzero time the return term has exponential decay, uniformly away from zero momentum. Under the subsequent period limit the closed physical current is $O(R^2|p|)$ at zero; its square divided by $|p|$ is locally integrable in three dimensions. The direct term tends to the Fourier integral and the return term tends to zero, by first restricting to a compact annulus, then controlling the low and high tails. This gives the ordered limits of these free expressions. The free Fourier tests include the two pilot geometries separately, and cubes with $N=8,16,32,64$; they also reproduce a covariance by a direct sum over all temporal momenta. [Free sums and exact ring controls](controls.py)
