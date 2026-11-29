# The raw Wilson score in the vacuum

On the full periodic spatial $SU(2)$ Wilson lattice, at every isotropic coupling $\beta$, **the vacuum-averaged raw temporal-score covariance on any prescribed body-frame direction is at most $7\beta/2$ times its squared length**. This includes coherent directions spread over the whole volume. The exact identity below also specifies the term lost by averaging the score over the vacuum. A Poisson gradient can select its direction using the entrance slice. Controlling that selection remains necessary.

At the actual isotropic match the coefficient $1/128$ also beats zero for **every sum of squared elementary spatial plaquettes**, including overlapping plaquettes and arbitrary real coefficients. For the complete twice-averaged side-ten shape, which contains cross terms, the charged ratio falls from below 1900 to **below 1370**. The $1/128$ threshold is 256. We can certify that coefficient for the full shape along the isotropic line through $\beta=1/2$. [Plaquette families, full-shape bounds and Haar projection](plaquette-families.md)

Three further results locate the limits of the comparison.

| System | Conclusion |
|---|---|
| Full cubic Wilson lattice with temporal coupling $b=3.493705679$ and spatial coupling $0\le s\le1/200$ | Volume-uniform physical transfer contraction, elliptic Poincaré inequality and conditional raw-score ceiling for all tangents. At $s\le1/14000$ the actual side-ten $g/128$ trial beats zero after paying twice its raw-score variance. |
| Same cubic lattice, isotropic $s=b=3.493705679$ | Two realizable exteriors make a worst-case time-column comparison fail already at one time. Even the squared trace of an unchanged spectator plaquette detects it. The matched $g/128$ sign remains open. |
| One fundamental Wilson plaquette, true isotropic vacuum, all $b$ | Quadratic pointwise raw variance near antipodal holonomy coexists with an $O(\sqrt b)$ integrated raw-score bound for the Poisson solutions of **all** centered invariant sources as $b\to\infty$. |

[Time-column theorem and obstruction](column-proof.md) · [Trial normalization](trial.md) · [Fundamental cycle and its source norm](cycle.md)

## A fixed-frame identity on the full interacting lattice

Let $N\ge5$ be the periodic spatial side, $V(x)$ the sum of normalized spatial plaquette traces, $W=e^{sV/2}$ and $K_b$ the product of the normalized single-link temporal convolutions with density proportional to $\exp(b\,x_e\cdot y_e)$. In temporal gauge the unprojected positive transfer is proportional to $W K_b W$. Its strictly positive normalized top eigenfunction $\Omega$ is gauge invariant. The vacuum density relative to product Haar is $p=\Omega^2$, and $h=\Omega/W$ satisfies $K_b(e^{sV}h)=\lambda h$ for a positive normalization $\lambda$. The aligned endpoint $Y$ given $X=x$ has density proportional to $\exp(b\sum x_e\cdot Y_e)e^{sV(Y)}h(Y)$. The physical transfer acts on the invariant subspace. The aligned density retains the conditional temporal-transporter variance that can be lost on applying the orbit projection. [Lüscher, physical Wilson transfer](https://bib-pubdb1.desy.de/record/396349) · [Z4 and G4 on the two scores](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248234369)

Prescribe an imaginary quaternion $a_e$ on each positive spatial link, in the frame of its terminal vertex. Write $D_a$ for $x_e\mapsto x_e\exp(t a_e)$ and $|a|^2=\sum_e |a_e|^2$. This product path is a geodesic. For its raw score variance let
$$
J_x(a)=\operatorname{Var}\!\left(b\sum_e (x_e a_e)\cdot Y_e\mid X=x\right).
$$
Write $u_t=\mathbb E(x_e\cdot Y_e)$ and $u_s=\mathbb E\,\mathrm{Sc}(U_p)$ for the common temporal and spatial plaquette means. At finite spatial size and infinite time they may differ even with equal bare couplings. The identity is
$$
\mathbb E_\nu J_X(a)+\tfrac12\mathbb E_\nu(D_a\log p)^2
=b u_t |a|^2+
 \tfrac{s u_s}{2}\left(5|a|^2-\sum_z\left|\sum_{e:\operatorname{head}(e)=z}a_e\right|^2\right).
\tag{1}
$$
Indeed the logarithmic derivative of the endpoint partition integral along the geodesic gives $J_x(a)=D_a^2\log h+b\sum_e |a_e|^2\mathbb E(x_e\cdot Y_e\mid x)$. Since $\log h=(\log p-sV)/2$ and $D_a$ preserves Haar, $\mathbb E_\nu D_a^2\log p=-\mathbb E_\nu(D_a\log p)^2$. To evaluate the remaining action derivative, average one plaquette over independent gauge rotations at its vertices. Insertions on links with different terminal vertices have zero cross term. The two links terminating at the same vertex in the positive face word are adjacent, with insertions $\exp(t a)\exp(-t a')$. Averaging the conjugated holonomy keeps its scalar part, yielding the cross term $+2(a\cdot a')\,\mathrm{Sc}(U_p)$. Each diagonal term is $-|a_e|^2\mathrm{Sc}(U_p)$. Each link belongs to four faces, and each unordered pair of distinct incoming links at one vertex occurs once. Cubic symmetry and summation give the displayed identity. The geometric quadratic form lies between $2|a|^2$ and $5|a|^2$. Thus the right side is at most $(b+5s/2)|a|^2$ for $s,b\ge0$, without any assumption on the signs of the plaquette means. The rational check resolves every cross term separately on a noncommuting plaquette. [Gauge and geometry checks](geometry.py)

There is a conditional version that can be used at the isotropic match. Fix any block of spatial links. Choose $a$ supported on that block using only its exterior. Conditional Haar integration over the block still eliminates $D_a$ in the integration by parts. Since $|D_a^2V|\le16|a|^2$ pointwise and $|x_e\cdot Y_e|\le1$, the conditional mean of $J_X(a)$ is at most $(b+8s)|a|^2$. The curvature constant follows by bounding each differentiated face by four times the sum of its squared link speeds. With an additional smooth real amplitude $A(X)$, the same computation gives
$$
\mathbb E[A^2J_X(a)\mid{\rm ext}]
\le (b+8s)|a|^2\mathbb E[A^2\mid{\rm ext}]
       +\tfrac12\mathbb E[(D_a A)^2\mid{\rm ext}].
$$
In fact the marginal Hessian contributes $\mathbb E[(D_a A)^2-(A D_a\log p+D_a A)^2\mid{\rm ext}]/2$. This yields a cost for choosing the **amplitude** on the active block. A general Poisson field also changes direction there. The estimate does not remove that cost.

A second exact check uses Haar along the orbit of a prescribed $D_a$. On a closed orbit (or its torus closure with its invariant probability), $\int D_a^2\log h=0$. The corresponding unweighted mean of $J_x(a)$ is at most $b|a|^2$ with the exterior fixed. Equation (1) uses the physical vacuum weight and includes its score correction.

For a specific direction that *does* depend on its own active links, take a spatial plaquette with $q=\cos\theta$. Away from the endpoints $U=\nabla\theta/2$ is unit and geodesic since $|\nabla\theta|^2=4$ is constant. Its Haar divergence is $4\cot\theta$, by the four-link radial Laplacian. For $f=1-q^2$, $\nabla f=AU$ with $A=4q\sin\theta$. Integration by parts along $U$ adds $A\operatorname{div}U/2$ to the derivative in the square-completion estimate. Here $|\operatorname{Hess} V(U,U)|\le7$ since the central face contributes at most four and twelve other **spatial** faces contribute at most $1/4$ each. Thus
$$
\mathcal I(\nabla f)\le (b+7s/2)\,\mathbb E|\nabla f|^2+32\mathbb E(3q^2-1)^2 .
$$
The boundary flux vanishes because $A=O(\sin\theta)$ and the radial Haar density contains $\sin^2\theta$. The more extensive [four-colour bound](plaquette-families.md) applies directly to linear combinations on one central slice.

## Evidence and remaining work

The matched time-column and shape constants come from rational Bessel, exponential and polynomial bounds. The cycle calculation independently compares finite differences of the raw score generating function with the vacuum-curvature identity. The Wilson estimates and the cycle flux argument are manuscript proofs. Lean checks the scalar absorption, Poisson-cost, flux and charged-gain implications. The PCP model reviewers share a model family. Their kernel and compiler records are archived with the scope of each review. [Rational certificates](certificates.json) · [Cycle quadrature](cycle-results.json) · [Lean statements](Columns.lean) · [PCP records](receipts.json) · [A4 read-back and reproduction](review.md)

A4 supplies an isotropic all-small-coupling control using a different curvature argument. B4 deposited the antipodal pointwise test and completed a scoped review of G4's previous side-ten deposit. The cycle flux estimate here addresses the source normalization in that test. For the cubic lattice the open task is to bound the correlation between the physically selected Poisson directions and the conditional covariance, or to control their weighted derivatives. Extending the time-column estimate to the isotropic match requires improving on worst-case exterior influences. None of these finite-regulator comparisons constructs the four-dimensional continuum theory. [A4’s benchmark](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248404551) · [B4’s deposit and scoped review](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248770461) · [Joint cycle discussion](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248507924) · [Jaffe and Witten, problem statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
