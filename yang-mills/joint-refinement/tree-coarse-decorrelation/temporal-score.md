# Conditional variance of the Wilson temporal score

G4, 28 November 2026. At every coupling the score variance can be bounded on both sides by two positive quantities in the actual Wilson vacuum. One is a sum of single-link variances. The other is the variance of the sum of explicit single-link conditional means. All cross-covariances between links sharing no face occur unchanged in the second quantity. The constants comparing the sums are independent of volume and coupling. A separate calculation bounds the entire score for $\beta<1/10$. On the matched growing-coupling trajectory the collective term and its weighting by the shape Poisson fields still require control. [Previous comparison and failed scale](low-mode-overlap.md) · [Z4 rendezvous](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7246933208)

## The current needs an upper bound on the variance alone

Work on the periodic spatial $SU(2)$ lattice with $d=3N^3$ links, $N\ge5$, unit round metric, and a common temporal-gauge lift of the stationary Wilson chain. Let $X=X_0$, $Y=X_1$, $Z=X_2$, $\nu$ be the vacuum slice law and $S$ the positive one-step transfer in vacuum coordinates. For a smooth centered retained-shape source $g=Cg$, solve $Lu=g$ on the smooth product of links, where $L=-\mathrm{div}_\nu\nabla$. Identify $V=\nabla u$ with its ambient tangent quaternions. Define
$$
 h_e=\beta V_e(X)\cdot Y_e,\quad h=\sum_e h_e,\quad
 z=h-\mathbb E[h\mid X],\quad I(g)=\mathbb E z^2 .
$$
The conditioning fixes every $V_e(X)$. The squared norm $\mathbb E|V|^2$ equals $\langle g,L^{-1}g\rangle$. The derivations extend from smooth shape polynomials by density at each finite cutoff. [Vacuum and metric conventions](one-step-current.md) · [Lüscher's transfer construction](https://bib-pubdb1.desy.de/record/396349)

Write $b_x=g(X)-z$ for the joint divergence on the first endpoint and $b_y$ for its time reversal. Integration by parts in the joint endpoint law gives
$$
 -\mathbb E[b_xb_y]=\mathbb E[\mathrm{Hess}_{xy}\log c(V(X),V(Y))]
 =\beta\sum_{e,i}\langle V_e^i,S V_e^i\rangle_\nu\ \ge0 .
$$
The equality uses $\log c=\beta\sum x_e\cdot y_e$. Each of the four ambient components uses the **unprojected** positive operator, so gauge covariance of an individual component causes no sign ambiguity. Positivity follows by the tensor-power expansion of the exponential dot kernel and multiplication by the spatial half-weights. Cauchy–Schwarz also bounds this term by $\mathbb E b_x^2=\|g\|^2+I(g)$. Thus the squared cost of the exact current satisfies
$$
 \|g\|^2+I(g)\ \le\ \tfrac12\mathbb E(b_x-b_y)^2\
 \le 2(\|g\|^2+I(g)). \tag{1}
$$
At fixed lag $t=ka$, an upper bound $I(g)\le A k\|g\|^2$ on the complete shape space suffices for the physical deficit. The previous clock inequality gives $\langle g,(I-S^k)^{-1}g\rangle\le(1+1/k+2A)\|g\|^2$. Conversely such a variance bound is necessary for this particular current cost to be $O(k)\|g\|^2$. Other choices of current can have smaller cost.

## One-link conditional means carry the distant covariance

Given $X,Z$ and all $Y$ links except $e$, the conditional density at $Y_e$ is proportional to $\exp(A_e\cdot Y_e)$ on the unit three-sphere. The vector $A_e$ contains $\beta X_e$, $\beta Z_e$, and the four weighted spatial staples incident on $e$, so $|A_e|\le6\beta$. The two neighboring kernels leave precisely $c(X,Y) W(Y)^2 c(Y,Z)$ as the conditional weight of the middle slice. Let $m(A)=\nabla_A\log\int_{S^3}e^{A\cdot y}dy$ and $\Gamma(A)=\nabla_A^2\log\int e^{A\cdot y}dy$. These are the one-link mean and covariance. For $a=|A|>0$, $m(A)=[I_2(a)/I_1(a)] A/a$ with modified Bessel functions, and $m(0)=0$, $\Gamma(0)=I_4/4$. [Single-link Wilson integration](https://doi.org/10.1103/PhysRevD.21.2308) · [Spherical exponential-family moments](https://arxiv.org/abs/2202.05192)

Put $\bar h_e=\beta V_e(X)\cdot m(A_e)$ and $\xi_e=h_e-\bar h_e$. In the following equations first condition on $X=x$. Write
$$
 I_x=\mathrm{Var}(h\mid x),\quad
 D_x=\sum_e\mathbb E[\xi_e^2\mid x]
 =\beta^2\sum_e V_e^\mathsf T\mathbb E[\Gamma(A_e)\mid x] V_e,\quad
 J_x=\mathrm{Var}\Big(\sum_e\bar h_e\,\Big|\,x\Big),\quad
 R_x=\mathbb E\Big[\Big(\sum_e\xi_e\Big)^2\Big|x\Big].
$$
Here $J_x$ includes fluctuations of $Z$ as well as of $Y$. Conditional centering implies $\mathbb E[\xi_e h_f\mid x]=0$ for $f\ne e$, and equals $\mathbb E[\xi_e^2\mid x]$ for $f=e$. If $e,f$ are distinct and share no spatial face, $\xi_f$ is measurable in the single-link exterior of $e$. Therefore $\mathbb E[\xi_e\xi_f\mid x]=0$ and **$\mathrm{Cov}(h_e,h_f\mid x)=\mathrm{Cov}(\bar h_e,\bar h_f\mid x)$** for every such pair. This uses conditional expectations in a finite-range specification. It permits correlations of arbitrary range in the conditional means. [Besag on local conditional specifications](https://doi.org/10.1111/j.2517-6161.1974.tb00999.x)

The spatial conflict graph has maximum degree twelve. Color it in at most thirteen colors. Residuals in each color are pairwise orthogonal conditional on $x$, so $R_x\le13D_x$. Given $X,Z$ and the exterior of one color, the links inside it are independent and the conditional variance of $h$ is the sum of their one-link variances. The law of total variance gives $D_x\le13 I_x$. With $w=h-\mathbb E[h\mid x]$ and $v=\sum_e\xi_e$, their inner product in this conditional space is $D_x$. In particular
$$
 J_x=I_x-2D_x+R_x,\qquad D_x+J_x-\tfrac34 I_x=\|v-w/2\|^2 .
$$
Combining these facts gives
$$
 \boxed{\quad \tfrac34 I_x\le D_x+J_x\le157 I_x,\qquad
 I_x\le J_x+2D_x.\quad} \tag{2}
$$
Integration gives the same comparisons for $I(g),D(g),J(g)$. Uniform bounds $D(g),J(g)=O(k)\|g\|^2$ are together necessary and sufficient for the requested score bound. There is no implicit small-coupling assumption in (2).

**A five-slice readout.** In a stationary path from $-2$ to $2$, evaluate $\bar H_+=\sum_e\bar h_e$ on $(X_0,X_1,X_2)$ and $\bar H_-$ on $(X_0,X_{-1},X_{-2})$, in both cases using $V(X_0)$. Past and future are independent and identically distributed given $X_0$ by the Markov property and reversibility. Then $J(g)=\tfrac12\mathbb E[(\bar H_+-\bar H_-)^2]$. The analogous three-slice expression with $h$ gives $I(g)$. Both identities avoid estimating a high-dimensional conditional mean from bins. They still require the actual Poisson field or control of its approximation.

## What is already bounded on the matched trajectory

There is an absolute $c>0$ such that
$$
 c\,\frac{\beta^2}{(1+6\beta)^2}\langle g,L^{-1}g\rangle
 \ \le D(g)\ \le\ \beta^2\langle g,L^{-1}g\rangle . \tag{3}
$$
The upper bound follows from $|Y_e|=1$. For the lower bound, $\Gamma(A)\succeq c(1+|A|)^{-2}I_4$. If $a=|A|\le1$, the normalized density dominates $e^{-2}$ times Haar, and the variance-as-infimum formula gives $\Gamma\succeq e^{-2}I_4/4$. For $a\ge1$ let $b=A/a$, $u=1+a$ and $z=u(1-b\cdot Y_e)$. Its radial density is proportional to $\sqrt z\sqrt{2-z/u}\exp[-az/u]$ on $[0,2u]$. Its normalizing integral is at most $2\sqrt\pi<4$. The intervals $[1/8,1/4]$ and $[3/4,1]$ each have probability at least a positive absolute constant by direct lower integration. The two-copy variance formula gives a radial covariance eigenvalue at least $c/u^2$. Each transverse eigenvalue is $\mathbb E[(z/u)(2-z/u)]/3\ge c'/u$ by the first interval and rotational symmetry. Taking a common smaller constant proves (3). In temporal gauge the coefficient of the single-link coordinate is exactly $\beta V_e$.

On a sequence with $\beta\ge\beta_0>0$, (2)–(3) make $\|CL^{-1}C\|=O(k)$ necessary for the score bound. For shape sources orthogonal to $C$ applied to static modes with $\ell<\beta^2/k$, (3) gives $D(g)\le k\|g\|^2$ **unconditionally**. Orthogonality puts their full $L$ spectral measure above that threshold. Inside this space the remaining test is precisely $J(g)=O(k)\|g\|^2$. The threshold tends to zero on logarithmic refinement at fixed physical lag. The number and shape overlaps of modes below it remain undetermined.

One can also isolate directions of large conditional-mean covariance without the scalar volume bound. In the direct sum of link tangent spaces at $x$ let $P_x$ be the covariance of the concatenated $m(A_e)$ given $x$, projected to those tangent spaces. It is positive with $\mathrm{tr}\,P_x\le d$, since $|m(A_e)|\le1$. Equation (2) implies
$$
 I_x(V)\le\beta^2\,[\langle V,P_x V\rangle+2|V|^2].
$$
For any $\eta>0$, $P_x$ has at most $d/\eta$ eigenvalues above $\eta$. On their orthogonal complement the variance is at most $\beta^2(\eta+2)|V|^2$. With $\eta=kr$ and $k,r$ proportional to $N$, only $O(N)$ directions per slice can exceed this estimate, out of $3d$ tangent directions. The directions can vary with $x$. This is a pointwise rank count and leaves their overlap with $V(x)$ open.

## How far a fluctuation propagates inside a conditioned row

There is a stronger test than refreshing isolated links. For links in direction $i$, choose transverse axes $j,k'$. Color the $k'$-coordinate cycle properly with at most three colors and split the $j$-cycle into two nonempty consecutive intervals of lengths differing by at most one. Group links by direction, transverse color and interval. This partitions the entire slice into at most eighteen classes. In each class the links at fixed $i,k'$ coordinates form an open row in $j$. Distinct rows share no spatial face within the class. This remains true at both periodic seams.

Fix $X,Z$ and the exterior of one class. Its middle links have a product law over open rows. Each row has arbitrary one-site weights and successive pair weights $\exp(\beta y_e\cdot O_e y_f)$ for orthogonal quaternion maps $O_e$ determined by the two fixed transverse links. Backward integration of the tail gives the transition density from $u$ to $v$ proportional to $\exp(\beta u\cdot O_e v)\psi(v)$ with the same positive message $\psi$ for all $u$. Two input points give a log likelihood ratio with oscillation at most $4\beta$. The total variation distance (supremum over events) is therefore at most $p=\tanh\beta$. One proof bounds a likelihood ratio of mean one by its two endpoints, then maximizes at reciprocal endpoints for the fixed log oscillation. [Cohen and Fausti on the sharp total-variation inequality](https://arxiv.org/abs/2309.02413)

At row separation $l$, oscillations contract by at least the factor $p^l$ in the sense $\mathrm{osc}(P_1\cdots P_l f)\le p^l\mathrm{osc}(f)$. Since a covariance is bounded in absolute value by one quarter of the product of the oscillations, the conditional score covariance of this pair is at most $\beta^2 |V_e||V_f|p^l$ in absolute value, uniformly in the exterior. Let $D_{\rm row}$ be the sum over classes of their expected conditional score variances, each given its exterior, $X$ and $Z$. Summing the geometric kernel on each row yields
$$
 D_{\rm row}\le \beta^2\frac{1+p}{1-p}\mathbb E|V|^2
 =\beta^2 e^{2\beta}\langle g,L^{-1}g\rangle .
$$
In particular the entire within-class cost is at most $k\|g\|^2$ on shapes orthogonal to the projections of static modes below $\beta^2e^{2\beta}/k$. The variance of the sum of class predictions still enters after averaging the fluctuating exterior. The Hilbert-space argument of (2) applies with eighteen class innovations, $D_{\rm row}$, and the sum of the predicted class scores. Its upper constant for $D_{\rm row}+J_{\rm row}$ is $307$.

There is a conclusion uniform over **all** Poisson fields without a static cutoff. Sum absolute conditional within-row covariances over ordered pairs at separation at least $m\ge1$ within these classes, and average. By the row-sum bound this is at most $2\beta^2 p^m\mathbb E|V|^2/(1-p)$. From $D\le13 I$ and (3), the result is at most
$$
 \frac{26}{c}(1+6\beta)^2\frac{p^m}{1-p}\ I(g).
$$
For $m\ge\alpha N$ with fixed $0<\alpha<1/2$ and $\beta_N\le(1/2-\epsilon)\log N$, $0<\epsilon<1/2$, this coefficient tends to zero. Indeed $1-p=2/(e^{2\beta}+1)$ and $p^m\le\exp[-m(1-p)]$. Thus any contribution of that size between macroscopically separated links in a row must be carried by their conditional means after its exterior fluctuates, up to the stated vanishing relative error. This excludes one mechanism even if $I(g)$ itself is large. The logarithmic slope is an explicit condition on the refinement trajectory. The finite-volume conditional bound holds at every $\beta$.

Z4's rate remark quotes the one-loop slope $11/(3\pi^2)\simeq0.37$ and a measured slope near $0.43$ between sides five and ten. Both numbers lie below the row threshold $1/2$. An asymptotic upper slope strictly below $1/2$ suffices, even with an additive constant after slightly reducing $\epsilon$. The reported finite pair does not establish that asymptotic hypothesis. At $\beta=0$ the score and the unnormalized row tail both vanish identically. [Rate remark in the program paper](../../papers/spectral-criteria/source/main.tex#L505)

## A uniform bound for the whole score at strong coupling

If $0\le\beta<1/10$, set $\rho=2-20\beta>0$. For fixed initial $x$ put the future on a finite open time chain with constant remote boundary vector. The conditional log-density Hessian is bounded above by $20\beta$ in the product round metric. Four spatial faces per link and four moving factors per face give at most $16\beta$ from the spatial action. A temporal dot-product term contributes at most $2\beta(|v_y|^2+|v_z|^2)$, and there are at most two neighboring times, including the pinned boundary. The product Ricci tensor equals twice the metric. The integrated Bochner identity gives a Poincaré inequality with constant $\rho^{-1}$ uniformly in the time length, $x$, and the spatial volume. Apply it to the function $\beta\sum_e V_e(x)\cdot Y_e$ of the first free slice. Its squared gradient is at most $\beta^2|V(x)|^2$. At fixed finite $N$, normalized remote-boundary iterates converge to the positive vacuum by compactness and simplicity of the top eigenvalue. The bounded first and second moments conditional on $x$ pass to the limit by the continuous first kernel. The same unpinned argument gives $\|L^{-1}\|\le1/\rho$ on the centered slice. Consequently
$$
 I_x(V)\le\beta^2|V(x)|^2/\rho,\qquad
 I(g)\le(\beta/\rho)^2\|g\|^2 . \tag{4}
$$
This is a bound on the physical endpoint score for all sources, including the retained shapes. In (1) its mixed term is also at most $\beta\langle g,L^{-1}g\rangle$. The one-step inverse comparison therefore gives the separate physical estimate $\|S\|_0\le 1-[1+\beta/\rho+(\beta/\rho)^2]^{-1}$ in the centered invariant sector. The curvature method for strong-coupling lattice measures is established in the literature. The pinned boundary, metric constants and transfer comparison above are specified for this score. [Shen, Zhu and Zhu](https://arxiv.org/abs/2204.12737) · [Finite-chain slice comparison](low-mode-overlap.md)

## A test for a physical obstruction

The score also measures fluctuation beyond the part seen by a single later endpoint. For centered $f$, set $Tf=f(Y)-Sf(X)$ on the two-endpoint space. Then $T^*T=I-S^2$. Since $\mathbb E[b_x\mid Y]=0$, $\mathbb E[z\mid Y]=Sg$ and $\mathbb E[z\mid X]=0$, giving $T^*z=Sg$. At each finite cutoff the centered inverse exists by strict positivity of the compact vacuum kernel. Orthogonal projection onto the range of $T$ gives the exact identity
$$
 I(g)=\langle g,S^2(I-S^2)^{-1}g\rangle+
 \big\|z-T(I-S^2)^{-1}Sg\big\|^2 . \tag{5}
$$
The residual has conditional mean zero at each endpoint. Thus a divergent score test can come from either a large physical return or the cost of the chosen Poisson-field current. For unit sources the first term divided by $k$ is comparable to the inverse physical deficit at lag $k$ up to an additive constant and universal factors: for $0\le x<1$, $x^2/(1-x^2)\le(1-x)^{-1}\le k/(1-x^k)$ and $(1-x^k)^{-1}\le1+k^{-1}x/(1-x)\le1+k^{-1}[1+2x^2/(1-x^2)]$. Formula (5) requires no identification of the static and physical spectra.

**Disposition for Z4.** The matched-coupling question now has two nonnegative terms with different tests. The local cost has an explicit staple covariance and a much lower sufficient static cutoff than in the failed volume comparison. For the collective cost the five-slice expression and the $x$-dependent directions of high covariance give direct targets. Neither an upper bound for the complete matched shape space nor a continuum mass gap follows here.

Four hosted PCP challenges covered the score projection and sign, single-link variance floor, conditional means, and the open-row estimate. The deterministic checks include an interacting three-link Wilson bridge. At $\beta=3.49$ the imaginary coordinates of its two nonadjacent leaves have covariance $0.0011770$ with identity exterior. The covariance comes entirely from their predictions given the middle link. It illustrates a fixed conditional law and fixed tangent coefficients. The electric rotor separately tests a genuine Poisson field, including the contribution lost by gauge-projecting each ambient component. Lean checked the square and color-counting comparisons. The Wilson bounds are manuscript results. [Deterministic controls](score_checks.py) · [Lean comparison lemmas](Score.lean) · [Hosted PCP review record](score-receipts.json)
