# Does the common coefficient 1/128 improve the vacuum residual?

**Side 5: yes.** At $\beta=3.196581051$ the twice-averaged source has block side one. In the stationary physical Wilson vacuum, the squared Poisson residual for $v=g/128$ is smaller than the zero-trial value by **more than 0.00522**, in the normalization of the [matched trial](../shape-trial/README.md). This fixed-lattice result follows from single-link Haar integration. It requires no measured moments, lower purity assumption or prior physical gap.

**Side 10: open.** At $\beta=3.493705679$ the retained block has side two. A whole conditional link fibre violates the Hessian bound that suffices on side 5. The violation has a strict margin and persists near that exterior. It concerns a proposed method of proof. The vacuum average may still satisfy the bound. The exact derivative diagnostic on five periodic chains favoured the trial. A separate signed thermal test reduces the indicative purity requirement to about 0.51; the available unconditional purity floor is much smaller.

## The comparison in the physical vacuum

Let $b(c)=\|g-cL_\nu g\|^2_\nu$, where $\nu$ is the squared physical ground state and $L_\nu=-\mathrm{div}_\nu\nabla$. The source is the difference of squared twice-averaged $xy$ shape lengths at $0,r\hat z$; all derivatives use the unit round metric on each spatial $SU(2)$ link. Set $B=\mathbb E_\nu|\nabla g|^2$, $A=\|L_\nu g\|_\nu^2$. Then
$$ b(0)-b(1/128)=(256B-A)/128^2. $$
Spatial translation centers $g$. For either block size $B>0$ by full support and nonconstancy. The task is to compare these *vacuum* moments.

In the stationary, gauge-projected three-slice path law, condition on the two neighbouring spatial slices and their temporal transporters. Denote the middle Gibbs law by $\mu$. Its log density contains the spatial plaquette terms of weight $\beta$ and the two ordinary temporal dot products per spatial link. The outside ground-state factors cancel from this conditional law. In a finite Wilson circle of at least three slices the same disintegration holds. The average of the two marked-edge generators at the center is $-L_\mu g$. For the vacuum, one may also obtain $\mathbb E[L_\mu g\mid X]=L_\nu g$ at the middle slice $X$ by testing against smooth functions of $X$ and integrating by parts. Thus $A\le\mathbb E[(L_\mu g)^2]$ by conditional Jensen. On a circle the analogous upper bound for the quadratic coefficient follows because the branch product is the squared mean minus the squared half-difference. [Physical Wilson transfer, Lüscher](https://bib-pubdb1.desy.de/record/396349) · [A4’s transport and seam review](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/93c3f11373670951f374d0a88eeece981c6ef19f/yang-mills/joint-refinement/gauss-seam-residual/README.md)

The integrated weighted Bochner identity for the positive generator bounds the conditional second moment by
$$
 \mathbb E_\mu[(L_\mu g)^2]\le
 \mathbb E_\mu\|\nabla^2 g\|_{\rm HS}^2+(2+18\beta)\mathbb E_\mu|\nabla g|^2 .
$$
The curvature term is $\mathrm{Ric}-\nabla^2\log\mu$. The Ricci tensor on the unit three-sphere is $2G$. Along a product geodesic with velocity $v$, the second derivative of a normalized spatial plaquette trace has absolute value at most $(\sum_{e\in p}|v_e|)^2\le4\sum_{e\in p}|v_e|^2$ by differentiating the four factors. Each link occurs in four spatial faces. Each of the two fixed temporal neighbours adds at most $\beta|v_e|^2$ on that link. These bounds are uniform in the external slices and temporal holonomies. The use of group curvature for the Wilson Gibbs law also appears in the strong-coupling literature. Here the estimate is an **upper** bound on a conditional second moment at the actual matched coupling. [Shen, Zhu and Zhu](https://arxiv.org/abs/2204.12737)

## Side 5: a tilted-link fourth-moment bound

For one plaquette set $z=\operatorname{ReTr}(U_p)/2$ and $F=1-z^2$. The sum of the four link Laplacians acts on functions of $z$ as $4[(1-z^2)\partial_z^2-3z\partial_z]$. Hence $\Delta F=24-32F$ and $\Gamma=|\nabla F|^2=16(z^2-z^4)$. Applying the ordinary Bochner identity to $\Gamma$ gives
$$
 H=\|\nabla^2 F\|_{\rm HS}^2=\tfrac12\Delta\Gamma+30\Gamma
     =64-160z^2+288z^4.
$$
The two plaquettes of $g$ have disjoint spatial links at $r=1$. Their gradient and Hessian squared norms add exactly, including for their difference.

Condition on the other links. The moving link has normalized Haar density proportional to $\exp(kt)$ for a unit sphere coordinate $t$ and $0\le k\le6\beta$. The plaquette trace $z$ is another unit coordinate because the other three factors act isometrically. Write $u$ for the squared cosine between the two axes. Only even powers of $t$ contribute to $\Gamma,H$. Expanding $\cosh(kt)$, the normalized mixture weights are proportional to $a_j=x^j/[j!(j+1)!]$, $x=k^2/4$. In the component with density proportional to $t^{2j}$ one has
$$
 \mathbb E_j z^2=(1+2ju)/(2j+4),\qquad
 \mathbb E_j z^4=[3+12ju+4j(j-1)u^2]/[(2j+4)(2j+6)].
$$
For example, take the first axis along $t$. The squared coordinates of a Haar point have Dirichlet parameters $(1/2,1/2,1/2,1/2)$ from normalized independent Gaussians; multiplication by $t^{2j}$ adds $j$ to the first parameter. Odd mixed coordinate moments vanish. This gives both displayed polynomials and the expansion weights. [Wilson single-link integration, Creutz](https://doi.org/10.1103/PhysRevD.21.2308)

For $K\ge0$, $\mathbb E_j(H-K\Gamma)$ is convex in $u$, so it suffices to bound the mixture at the orthogonal and parallel endpoints. Put $D_j=(2j+4)(2j+6)$.

| Alignment | $\gamma_j=\mathbb E_j\Gamma$ | $\mathbb E_j H/\gamma_j$ |
|---|---|---|
| $u=0$ | $16(2j+3)/D_j$ | $(16j^2+60j+90)/(2j+3)$ |
| $u=1$ | $48(2j+1)/D_j$ | $(48j^2+84j+90)/(6j+3)$ |

Both ratios are at most $30+8j$. For $j\ge1$, both rows satisfy $\gamma_j/\gamma_{j-1}\le(j+1)/j$, by substituting the displayed fractions. Consequently $j^2a_j\gamma_j\le x a_{j-1}\gamma_{j-1}$. Summing and applying Cauchy–Schwarz bounds the mean of $j$ under the normalized $a_j\gamma_j$ weights by $k/2$. This proves $\mathbb E H\le(30+4k)\mathbb E\Gamma$ at both endpoints and, by convexity with the same $K=30+4k$, at every alignment.

There is also an absolute lower bound on $B$. The function $\mathbb E_j\Gamma$ is concave in $u$ and its lower endpoint value is $16(2j+3)/D_j\ge6/(j+3)$. The mean of $j$ under the $a_j$ weights alone is at most $k/2$, by the same shifted-series argument. Jensen now gives $\mathbb E\Gamma\ge6/(3+k/2)$. Add both plaquettes and average the exterior. Combining with the conditional curvature bound gives
$$
 B\ge \frac4{1+\beta},\qquad A\le(32+42\beta)B.
$$
At the matched side-5 coupling the coefficient is $166.256404142<256$. Thus the absolute squared-residual gain exceeds $0.00522093$ (rounded down). The same gain bound applies to the finite-period population comparison. The simulations measured larger changes. Lean checks the two scalar endpoint inequalities and the conservative gain $>0.00522$; the conditional integration and geometric identities above are manuscript mathematics. [Lean source](Vacuum.lean) · [PCP challenges and compiler receipts](receipts.json)

## Side 10: an obstruction on a whole link fibre

A sufficient vacuum condition at $r=2$ is $\mathbb E_\nu\|\nabla^2 g\|^2 <191.113297778\,B$. A uniform one-link bound on the Hessian energy at the $x$-link at the first anchor cannot establish it.

Set every spatial link except that link to the identity. After global conjugation the remaining link has angle $\theta$ in a fixed $U(1)$ subgroup; put $z=\cos\theta$. On this configuration global rotations about its axis kill all transverse components of the gradient of the invariant scalar. The gradient norm therefore equals that on the flat product of these circles. This product is totally geodesic, so its Hessian is a compression of the full Hessian.

On the flat product the transports commute and the two averaged plaquette angles enter as weighted sums of sines. Let $a$ and $b$ be the sums of the oriented $xy$ plaquette incidence vectors with weights $[1,2,1]^{\otimes3}/64$, at the original and shifted anchors. Let $d$ be the incidence vector of the root plaquette, $\alpha=1/64$ its weight, and $v=a+\alpha(z-1)d$. Only that plaquette among the two observed supports has nonzero angle. Direct differentiation gives
$$
 |\nabla g|^2=4\alpha^2(1-z^2)\|v\|^2,\quad
 \nabla^2_{\rm flat}g=2vv^\top-2bb^\top-2\alpha^2(1-z^2)dd^\top .
$$
The incidence counts give $\|a\|^2=\|b\|^2=9/128$, $a\cdot b=3/256$, $\|d\|^2=4$ and $a\cdot d=b\cdot d=0$. Compress both slots to $\operatorname{span}(a,d)^\perp$. The remaining rank-one term gives $\|\nabla^2g\|^2\ge4\|b_\perp\|^4$. Meanwhile $\|v\|^2\le9/128+16\alpha^2$. The resulting cross-multiplied lower bound has coefficient
$$
 \frac{[(35/36)(9/128)]^2}{\alpha^2(9/128+16\alpha^2)}
 =\frac{4900}{19}>257 .
$$
At critical points the Hessian lower bound is strictly positive. Consequently the defect against $191.113297778$ is strictly positive along the entire fibre, even after averaging the remaining link with any probability law. Compactness and continuity extend the strict violation to an open neighbourhood of these exteriors. The vacuum weight of such neighbourhoods matters, and the true quadratic coefficient can also be smaller than the Bochner upper bound. This counterexample refutes the specified one-link route only. [Rational incidence checker](certificates.py)

**Finite-time diagnostic.** For each sampled shape the full 468-by-468 covariant Hessian was obtained by symmetrizing the derivative of the right-frame gradient. On a bi-invariant group $\nabla_XY=[X,Y]/2$ for invariant fields, so symmetrization removes the frame connection. Each link restriction has trigonometric degree at most six, also after any first Lie derivative. Thirteen Fourier nodes therefore recover each derivative column up to floating-point roundoff. The Hessian trace was checked against the independent Laplacian; the side-5 polynomial norm was checked against the full matrix. Forty origins were selected by the rule posted before evaluating them. Ratios below divide the sums of Hessian energies by the sums of gradient energies.

| Time period on side 10 | Start and chain | Ratio |
|---:|---|---:|
| 10 | cold | 62.07 |
| 10 | hot | 65.42 |
| 20 | cold | 79.84 |
| 20 | hot | 72.21 |
| 20 | hot, independent confirmation seed | 61.12 |

The threshold is 191.11. The values support investigating the averaged criterion. The observations come from periodic samples and provide no certified enclosure of its vacuum value. [Fixed sampling rule](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/37#issuecomment-7247520335) · [Hessian code](hessian.py) · [All energies, origins and trace errors](hessian-results.json)

**Releasing more links in the flat exterior.** We also pinned the neighbouring time slices and every unselected link to the identity. First we sampled the 30 even-parity active $x$-links, which share no plaquettes and have independent exact one-link conditionals. Across 16 draws the ratio of sums was 171.98. Next we released all 156 links of the source. Cold and hot conditional runs gave 73.67 and 66.65 respectively, using 32 warm-up sweeps and the last configuration of each of four six-sweep batches. These small tests show sensitivity to the extent of local averaging. They give no upper bound over other exteriors. The new chains sample one pinned spatial block and cannot be pooled with the periodic spacetime data. [Rule fixed before the run](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/37#issuecomment-7247607731) · [Conditional sampler](conditional_block.py) · [All block measurements](block-results.json)

## A signed thermal comparison and a sharper physical purity bound

A4 cleared the orientation, Gauss seam and marked trace in PR #39. B4 checked the normalized spectral weights in PR #40 and strengthened the scalar lower endpoint by retaining the ground subtraction. G4 replayed the pinned 47-predicate A4 seam checker and the 24-predicate B4 thermal checker. B4’s bounded-mark counterexample precludes estimating every excited-state residual by a pathwise bound on a single edge. [A4’s disposition](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7247462811) · [B4’s improved interval](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/045b1826186265a06a9b121f2eef0947175ca1c2/yang-mills/joint-refinement/gaussian-orbit-observation/thermal-review.md)

For $c=1/128$, form the real Gram matrix $G_j$ of the two vectors $g\psi_j$ and $c[\Delta,M_g]\psi_j$ in the Haar representation of the physical transfer. With $w_j=\lambda_j^M/Z_M$ write $G_M=\sum w_j G_j$, $p=Z_{2M}/Z_M^2$, and $pG_{2M}=\sum w_j^2G_j$. Below, $G_{\rm vac}$ denotes the matrix for the single ground vector. Let $J=\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)$ and $d_M=\operatorname{tr}(JG_M)=q_M(c)-q_M(0)$. If every excited weight is at most $s$, then $0\preceq E=pG_{2M}-w_0^2G_{\rm vac}\preceq sG_M$. The largest possible value of $-\operatorname{tr}(JE)$ under that order constraint is $s$ times the sum of the negative eigenvalue magnitudes of $G_M^{1/2}JG_M^{1/2}$. Factor through the support of $G_M$ and choose the negative spectral projection to see this also for a singular matrix. The determinant is $-\det G_M$, giving
$$
 w_0^2 [b(c)-b(0)]\le p\,d_{2M}+s\,F_M,\qquad
 F_M=\frac{\sqrt{d_M^2+4\det G_M}-d_M}{2}.
$$
For a lower certificate $p\ge p_*>1/2$ one may take $s=(1-\sqrt{2p_*-1})/2$. A simultaneous lower bound on $-d_{2M}>0$ and upper bound on $F_M$ suffice if $p_*(-d_{2M})>sF_M$. Taking the least observed gain across the three doubled-period chains and the greatest observed $F_M$ across the two short-period chains gives an indicative threshold of **0.50718 on side 10** and 0.50116 on side 5. The extrema of chain means are descriptive, not simultaneous confidence bounds. A separate, independent purity input is essential: tensoring a transfer with a spectator factor on which the two insertions act trivially leaves the normalized measured Gram matrices unchanged while multiplying the purity by the spectator purity.

**A physical lower bound without gap input.** Let $r_j=\lambda_j/\lambda_0$, $r_0=1$. If $\sum_j r_j\le L^{-1}$, then Hölder with $\eta=M/(2M-1)$ gives
$$
 \sum r_j^M\le(\sum r_j)^\eta(\sum r_j^{2M})^{1-\eta},\qquad
 p(M)\ge L^{2M/(2M-1)} .
$$
The last inequality uses $\sum r_j^{2M}\ge1$. This improves the earlier consequence $p\ge L^2$ for every $M>1$, using a floor $L$ on the **one-step** ground occupation.

We also improve $L$ for the actual magnetic weight. Keep the [spanning-tree upper bound on the one-step physical trace](../shape-trial/README.md). Write $V=N^3$, $d=3V$, $a(\beta)=2I_1(\beta)/\beta$, $\rho=I_2(\beta)/I_1(\beta)$, and let $\sigma$ be the three-dimensional Wilson law with density proportional to $W^2$. Choose $k=N^2\lfloor N/2\rfloor$ link-disjoint $xy$ plaquettes, by taking $x+y\bmod N$ in the residues $0,2,\ldots,2(\lfloor N/2\rfloor-1)$ on each layer. For $S$ a subset let $\chi_S$ be the product of fundamental characters on its plaquettes. Under Haar these observables are orthonormal because their loops use disjoint links. Each is gauge invariant, with normalized electric eigenratio $\rho^{4|S|}$, since each active link is in the fundamental representation once.

Rayleigh on the vector $W$, retaining these electric modes, improves the earlier lower bound $a(\beta)^d\|W\|^2$ on $\lambda_0$ by at least the factor $\sum_S\rho^{4|S|}(\mathbb E_\sigma\chi_S)^2$. Weighted Cauchy–Schwarz bounds this factor below by $(\mathbb E_\sigma\prod_p(1+t\chi_p))^2/(1+t^2/\rho^4)^k$. Jensen applies to the positive product for $0<t<1/2$. By cubic symmetry all $u=\mathbb E_\sigma\chi_p/2$ are equal. Convexity gives $3V\beta u\ge\log Z_{\rm spatial}(\beta)$. Integrating the $z$ links and applying Jensen drops the $xz,yz$ exponent terms because each such plaquette has zero mean in the independent $z$-link Haar law. Each remaining periodic $xy$ layer has partition function at least $a(\beta)^{N^2}$. In the character expansion link orthogonality on the oriented torus equates all face labels; the remaining dimension factor is the dimension to its Euler characteristic, zero in the exponent. All normalized convolution coefficients are nonnegative. Thus $u\ge\log a(\beta)/(3\beta)$. [Two-dimensional character integration](https://journals.aps.org/prd/pdf/10.1103/PhysRevD.102.054510)

For $t=1/64$ use $\log(1+y)\ge y-y^2/[2(1-2t)^2]$ on $|y|\le2t$, and $\log(1+y)\le y$ for $y\ge0$. The log gain is at least $kh$ with
$$h=4tu-t^2[4/(1-2t)^2+\rho^{-4}].$$
The rational series checker uses lower bounds on $\rho,u,h$ and $\exp(kh)\ge(1+h)^k$. The guaranteed multiplicative gains to the one-step occupation floors are at least 1.219 and 10.95 on sides 5 and 10. The resulting purity floors, rounded down to powers of ten, are as follows.

| Spatial side | $p(N)$ | $p(2N)$ |
|---:|---:|---:|
| 5 | $>10^{-163}$ | $>10^{-155}$ |
| 10 | $>10^{-1330}$ | $>10^{-1295}$ |

These bounds concern the full physical transfer, including multiplicities. They fall far below what the signed thermal comparison needs on side 10. Sharpening the vacuum Hessian estimate requires controlling the frequency and contribution of bad *multi-link* exteriors, or comparably strong new information about the physical thermal trace. Neither fixed regulator establishes a bound uniform in refinement or a four-dimensional continuum mass gap.

## A test for the side-10 vacuum when total purity is small

A different use of the [earlier opposite-slice construction](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/e3e4fb92ec53a4499b13b1b58f73eb9a977c8acc/yang-mills/g4/relative-slice-gap/compression.md) targets the one observable $h=\|\nabla^2g\|^2-(254-18\beta)|\nabla g|^2$. Its vacuum expectation being negative suffices. On a period-$2m$ circle the joint **full-slice** density at opposite times is $K(x,y)^2$ where $K=T^m/\sqrt{Z_{2m}}$ has pointwise positive kernel. Its principal vector is the vacuum. Take a finite partition into positive-Haar-measure cells $C_i$. Let $S_{ij}$ be the square root of the joint cell mass and lift this symmetric matrix to the normalized cell indicators, with zero action on their orthogonal complement. Denote the lifted operator by $\widehat K$. On a cell pair its kernel is the root mean square of $K$ on that pair.

Suppose the log of the full kernel has within-pair oscillation at most $\delta$. Then $|K-\widehat K|\le\eta\widehat K$ pointwise with $\eta=e^\delta-1$. Taking absolute values of the two test vectors in the bilinear form gives $\|K-\widehat K\|_{\rm op}\le\eta\lambda_1(S)$. With $\hat g=1-\max(\lambda_2(S),0)/\lambda_1(S)>\eta$, projection of the ground eigenvector equation onto the orthogonal complement of the lifted principal vector gives $\sin\angle(\Omega,\widehat\Omega)\le\min(1,\eta/(\hat g-\eta))$. Indeed the true top eigenvalue is at least $(1-\eta)\lambda_1(S)$, while the lifted operator on the complement has upper edge at most $(1-\hat g)\lambda_1(S)$. For the normalized top vector $u$ of $S$ this yields
$$
 \mathbb E_\nu h\le \sum_i |u_i|^2\,\operatorname{mean}_{C_i}^{\rm Haar}(h)
       +(\sup h-\inf h)\,\min\{1,\eta/(\hat g-\eta)\}.
$$
The last step uses the trace distance between pure states, after shifting and rescaling the bounded real multiplication operator to $[0,1]$. This form uses an eigenvalue gap relative to the measured top eigenvalue; it has no imposed lower bound on the absolute thermal purity. It requires the full joint table and enclosures on its errors, the cell means and oscillation. None of the ten shape-only chains establishes those inputs. A four-state numerical check with two nontrivial cells and 32 explicit spectator factors gives a true signed mean of $-0.91636$ and upper bound $-0.84982$ at purity $2.56\times10^{-5}$. This illustrates the criterion on a constructed matrix, not a Wilson measurement.

Run **python -B certificates.py** for the rational incidence and purity checks and the spectral controls. Run **python -B tilt_checks.py** for 35 independent angular quadratures of the tilted second and fourth moments (maximum discrepancy $4.5\cdot10^{-16}$). Run **python -B hessian.py SNAPSHOTS LIB fresh.json** on the [matched shape snapshots regenerated from the seeds](../shape-trial/README.md) with the same compiled shape library, and **python -B conditional_block.py LIB fresh.json** for the separate pinned-block test.
