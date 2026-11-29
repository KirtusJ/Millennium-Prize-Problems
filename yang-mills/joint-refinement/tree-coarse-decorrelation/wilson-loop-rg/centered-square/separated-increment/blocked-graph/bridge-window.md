# Measuring the signed response in a finite physical time window

Fix a periodic Wilson law with real positive physical transfer, two spatial seams at $0,T/2$, $R/a$ even and all cuts on lattice slices. Write $\mathcal S$ for both full seam configurations, $F$ for the spatially flowed entrance square and $A=Q/|\kappa|$ for the normalized thin square. For two real bounded gauge-invariant slice observables, use thermal connected correlations $C_{UV}(t)$ and write
$$
 D_j(U,V)=C_{UV}(jR)-C_{UV}((j+1)R),\qquad
 Y_l(U)=\mathbb E[U_{(l+2)R/2}-U_{lR/2}\mid\mathcal S].
$$
At each fixed mesh $A$ is bounded, with a bound that can grow under refinement. The desired signed response is $D_1(F,A)$.

## The identity and the boundary error

Reflect one copy of the half-slab through the seams and integrate the two halves independently given $\mathcal S$. Time translation and reversibility identify the three separations in the product of increments:
$$
 \mathbb E[Y_l(U)Y_l(V)]
 =C_{UV}(lR)-2C_{UV}((l+1)R)+C_{UV}((l+2)R)=D_l(U,V)-D_{l+1}(U,V).
$$
The mixed correlation is symmetric here because the transfer kernel and the slice observables are real and reversible. For $p\ge1$, $T\ge(2p+3)R$, summing gives
$$
 D_1(U,V)=\sum_{l=1}^p\mathbb E[Y_l(U)Y_l(V)] + D_{p+1}(U,V).
$$
If $N_T=T/R\ge4$ is integral, summing instead through $N_T-3$ gives $2D_1$ on the left by thermal symmetry. Thus $D_1(U,U)$ is one half of a sum of squared conditional means, including the return around the time circle. The shorter-window equality works also when $T/R$ is nonintegral. [Two-seam Markov proof](../README.md) · [Lüscher and Weisz, sublattice integration](https://arxiv.org/abs/hep-lat/0108014)

Let $\alpha_p=p^p/(p+1)^{p+1}$. For $T\ge(2p+3)R$,
$$
 |D_{p+1}(U,V)|\le \alpha_p\sqrt{C_{UU}(R)C_{VV}(R)} .
$$
To see this, let $\lambda_i\ge\lambda_j>0$ be two transfer eigenvalues, $k=R/a$, $n=T/a$, $x=(\lambda_j/\lambda_i)^k$. The paired weight in $D_{p+1}$ is
$$
 \lambda_i^n\,x^{p+1}(1-x)(1-x^{T/R-2p-3}).
$$
It is nonnegative and is bounded by $\alpha_p\lambda_i^n x$, since $x^p(1-x)$ is maximized at $p/(p+1)$. At zero exponent the return cancels the whole weight. Zero eigenvalues give zero at these strictly interior lags. In $C_{UU}(R)$ the same matrix elements contribute $\lambda_i^n(x+x^{T/R-1})|U_{ij}|^2/\operatorname{Tr}K^n$. The centered diagonal terms are also nonnegative. These observations prove the diagonal bound. Cauchy–Schwarz in the positive form $D_{p+1}$ proves the signed one.

In particular, $H(R)=C_{QQ}(R)/|\kappa|^2$ gives the explicit physical error
$$
 \left|\frac{M}{|\kappa|}
 -\sum_{l=1}^p\mathbb E[Y_l(F)Y_l(A)]\right|
 \le \alpha_p\sqrt{C_{FF}(R)H(R)} .
$$
$C_{FF}(R)\le1$. Each term is a product of conditional means, measurable in principle using **independent** slab replicas given the seams. A product of two increments drawn in the same interior contains an additional conditional covariance. In equilibrium the independent-replica estimator is unbiased. The eight single-history runs in this deposit measure the total directly.

For an odd number of links per $R$, an integer-time conditional half-window is unavailable for some $l$. The unconditional second differences and the same error estimate still apply at every mesh with $R/a$ integral. Indeed the paired coefficient of the $l$th second difference is $\lambda_i^n(1-x)^2(x^l+x^{T/R-l-2})$. It is nonnegative, and its sum telescopes algebraically. Thus the signed window test covers these meshes through ordinary integer-time correlations. The interpretation using two independent interior replicas as written above uses aligned half-time slices.

## A sufficient Wilson estimate

Choose one $p$ and a sign at the fixed physical $R,s$ and coupling. If the signed partial sum exceeds its displayed error by a positive margin after refinement and then infinite volume, the same margin survives for the full response. The bound uses the separated thin variance $H(R)$ and has no coincident thin-loop variance. For example, $\alpha_1=1/4$ and $\alpha_2=4/27$. If $H(R)$ has a common upper bound for sufficiently large boxes, increasing a **fixed physical** window makes the upper error uniformly small. An upper bound valid at each torus with constants growing in volume does not imply this uniform conclusion. One can instead check the margin with the actual two diagonal correlations on each torus. The signs of the projected mixed terms still need control from the Wilson law.

The same identity provides a direct bridge measurement of $D(A-cF,A-cF)$ in the diagonal test. Form the combined slice insertion before conditional integration and square its conditional time change on independent replicas. This offers a way to study its size separately from subtracting three noisy ensemble correlations. For the shorter-window version use its own error bound with $C_{A-cF,A-cF}(R)\le(\sqrt{H(R)}+c\sqrt{C_{FF}(R)})^2$. [Diagonal sufficient condition](signed-test.md)

A nonsymmetric matrix representation of a reversible three-state kernel with exact rational arithmetic checks 126 truncated signed identities and bounds, 45 full sums, 28 negative mixed cases, and half-integral values of $T/R$. Two Lean lemmas check the finite telescope and signed-margin inference. The Wilson conditional-expectation and spectral-weight arguments above are manuscript proofs. [Rational bridge control](bridge_controls.py) · [Lean scope](BridgeWindow.lean)
