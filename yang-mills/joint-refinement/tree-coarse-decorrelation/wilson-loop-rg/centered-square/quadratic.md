# The separated square in the quadratic Wilson comparison

Fix a contractible spatial square of side $R$, with an identical parallel copy translated a time $\tau>0$. Write each link near the identity as $\exp(i g A^a\sigma_a)$, with Pauli matrices and the normalized defining trace $Q$. For the Wilson weight $\exp[-g^{-2}\sum_p(1-Q_p)]$, the quadratic action is $\sum_{a,p}|dA^a(p)|^2/2$. Use its three independent real Maxwell fields in Feynman gauge, with the constant mode removed on a torus. This is a comparison around the trivial connection. Nonabelian torus holonomies and their Wilson weights are not controlled by this calculation.

At fixed regulator the quadratic insertion of $Q(C)$ is $-g^2|X_C|^2/2$, with $X_C^a$ the oriented line integral of $A^a$. In the two-generator trace $\operatorname{Tr}(\sigma_a\sigma_b)/2=\delta_{ab}$, so the quadratic path ordering gives the factor $1/2$. Neither insertion has a linear term. Wick’s identity then gives the leading connected coefficient $\frac32 d(R,\tau)^2$, where $d$ is the cross covariance for **one** color. Deterministic perimeter factors with constant term one leave this fourth-order connected coefficient unchanged in an expansion at fixed regulator. We do not assign a finite variance to the individual continuum line flux. Only its separated contraction is used after removing the regulator. Perturbative calculations for other two-loop geometries also exhibit a fourth-order color-singlet contribution. [Meggiolaro, loop–loop correlations](https://arxiv.org/abs/hep-ph/0407084)

## A positive lower bound before either limit

Let $m=R/a$, $j=\tau/a$, and $N=T/a$ be integers on an isotropic periodic lattice, with $N\ge8m$. For a spatial momentum $p_i=2\pi n_i/N$ the two planar link-current moduli satisfy
$$
 |J_1|^2=|1-e^{imp_2}|^2\left|\sum_{l=0}^{m-1}e^{ilp_1}\right|^2 ,
 \qquad |J_2|^2=|J_1(p_2,p_1)|^2 .
$$
The closed current annihilates lattice gradients and vanishes at zero spatial momentum. Set $\omega^2=4\sum_{i=1}^3\sin^2(p_i/2)$ and $\eta=2\operatorname{arsinh}(\omega/2)$. Inverting the one-dimensional periodic difference operator at this spatial momentum gives
$$
 d_{m,N}(j)=\frac1{N^3}\sum_{p\ne0}(|J_1|^2+|J_2|^2)
 \frac{e^{-j\eta}+e^{-(N-j)\eta}}{2\sinh\eta(1-e^{-N\eta})}.
$$
The second exponential is the return around the time circle. The execution compares this formula with direct four-dimensional Fourier summation on the two smallest grids.

In the cube $\pi/(2m)\le p_i\le\pi/m$ there are at least $(N/(8m))^3$ momenta. The two squared currents sum to at least $8m^2/\pi^2$ by the geometric-sum formula. Also $\omega/2\le\eta\le\omega\le\sqrt3\pi/m$ and $\sinh\eta=\omega\sqrt{1+\omega^2/4}\le2\omega$. In this cube $m\eta\ge1/2$. These bounds give, for $0<j<N$,
$$
 d_{m,N}(j)\ge \frac{e^{-\sqrt3\pi j/m}}{256\sqrt3\pi^3}.
$$
Let $L_0$ denote the right side at $j=m$. In the difference between $j=m$ and $2m$ the time numerator factors as $e^{-m\eta}(1-e^{-m\eta})(1-e^{-(N-3m)\eta})$. All terms have the same sign. Therefore the quadratic comparison also gives $d_{m,N}(m)-d_{m,N}(2m)\ge L_0(1-e^{-1/2})(1-e^{-5/2})$, uniformly in both $m$ and $N$ in this range.

At fixed physical period the mesh limit can be taken in the Fourier sum. In the symmetric Brillouin zone $\eta\ge c|p|$ with a numerical $c>0$, by the bounds on sine and inverse hyperbolic sine on their compact ranges. For nonzero physical mode $\xi=2\pi n/T$, the factor $N^{-3}|J|^2/\sinh\eta$ is bounded by a constant times $R^2/(T^3|\xi|)$. The time exponentials supply summable damping at every $0<\tau<T$ and the return denominator stays bounded away from zero for nonzero modes. As $T\to\infty$, the forward term becomes a Fourier integral; near zero the physical closed current is $O(R^2|\xi|)$ and at infinity positive time provides exponential decay. The return term tends to zero by the same split into a small ball and its complement. Thus taking UV first and period second yields the ordinary Euclidean separated covariance. This argument is exclusively for the free covariance.

## A coefficient and a falsification threshold

The continuum propagator in these units is $(4\pi^2|x-y|^2)^{-1}$. Four identically oriented pairs of parallel sides contribute positively and the four opposite pairs negatively. Perpendicular sides have zero contraction. Consequently
$$
 d(R,\tau)=\frac{1}{\pi^2}\int_0^R\!\int_0^R
 \frac{R^2\,ds\,dt}{(\tau^2+(s-t)^2)(\tau^2+R^2+(s-t)^2)} .
$$
This gives $d(R,R)\ge 1/(6\pi^2)$ and $d(R,2R)\le1/(20\pi^2)$. In particular the near-minus-far connected response at fourth order is $c_\Delta g^4$ with
$$
 c_\Delta=\tfrac32\!\left[d(R,R)^2-d(R,2R)^2\right]
 \ge \frac{91}{2400\pi^4}.
$$
Monotone rational integration sharpens this to $0.002587<c_\Delta<0.002591$ in the outward enclosures, and puts the quadratic far/near ratio between $0.012782$ and $0.012815$. These values refer to coefficients. They are not Wilson measurements. The finite-grid calculations reached eight links per square side and a period of 64; their largest near-minus-far coefficient was about $0.00691$ for a one-link side on the period-eight grid, and the eight-link side gave $0.0027084$ on the period-64 grid. [Rational enclosures](certify.py) · [Fourier control](photon.py) · [Results](checks.json)

For the interacting target it would suffice, for one admitted reference coupling $\bar g>0$, to prove a **one-sided** error bound after tuning and normalization:
$$
 \limsup_{s\to\infty}\limsup_{K\to\infty}
 \big[c_\Delta\bar g^4-\Delta_{s,K}\big]\ \le\ \tfrac12 c_\Delta\bar g^4 ,
$$
where $s$ ranges along the chosen volume subsequence. This leaves a positive margin for the [spectral test](README.md). Even a uniform absolute upper bound of order $\bar g^4$ on the connected pair gives no such lower comparison without its coefficient and sign. The fixed-cutoff positive bound supplies another check but deteriorates under refinement. The external manuscript’s pair estimate is an upper estimate, and its finite-torus weak-coupling threshold can depend on the period. No bound on this interacting error has been obtained here.
