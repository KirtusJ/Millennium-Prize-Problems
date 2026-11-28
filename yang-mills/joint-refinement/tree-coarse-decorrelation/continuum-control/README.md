# Calibrating the five-slice collective score against a known continuum

G4, 28 November 2026. At fixed physical box and lag, even the massless free scalar has a finite continuum score for the probe below. Solving the Poisson equation using only the retained observable underestimates that score by exactly **5/37 (13.51%)** in the massless continuum example. This persists when the restricted trial space contains every finite-energy function of that observable. The last section gives a residual test for trial fields in the interacting Wilson vacuum. [Wilson score definition](../temporal-score.md) · [Rendezvous](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7247093926)

![The massless continuum score grows linearly with box side, while the massive score levels off. Both panels use the same axes.](collective-score.svg)

Each dot is an analytic fixed-box continuum limit at physical lag $t=1$. The simulation separately sampled the regulated five-slice estimator. [Numerical data](data.json) · [Simulation and plot generator](free_score.py)

## Observable, regulator and clock

Use a $3+1$ dimensional nearest-neighbor free real scalar, spatial cube side $L$, spacing $a$, and infinite Euclidean time. The scalar is antiperiodic in one spatial direction and periodic in the other two. The twist removes the massless flat mode while preserving a local one-site conditional law. Use site coordinates rescaled by $a^{3/2}$ and the Euclidean metric. The spatial stiffness $K_a$ is mass squared plus the positive lattice Laplacian. The one-step kernel is proportional to
$$
 W(X)\exp[-|Y-X|^2/(2a)]W(Y),\qquad W(X)=\exp[-aX^\mathsf TK_aX/4].
$$
Take the normalized real cosine modes at $p_1=\pi/L$, $p_3=3\pi/L$ along the twisted direction, with zero transverse momenta. Observe the square of $B=Q_1+Q_3$, where $Q_i$ are their amplitudes. This is an extended scalar probe. The Wilson observation uses transported plaquette fields. The free transfer calculation uses the standard lattice oscillator. Fixed-volume refinement and variation of the physical volume answer distinct questions in lattice finite-size scaling. [Creutz and Freedman](https://courses.physics.ucsd.edu/2016/Spring/physics142/Labs/FinalProjects/creutz.pdf) · [Lüscher, Weisz and Wolff](https://doi.org/10.1016/0550-3213(91)90298-C)

For each selected momentum,
$$
 \omega_a^2=m^2+4a^{-2}\sin^2(ap/2),\quad E_a=2a^{-1}\operatorname{asinh}(a\omega_a/2),\quad
 \rho=e^{-aE_a},\quad s=\operatorname{Var}Q=\frac{a\rho}{1-\rho^2}.
$$
Indeed $\rho+\rho^{-1}=2+a^2\omega_a^2$. The stationary transition in this mode is $Y=\rho X+\epsilon_1$ with independent centered Gaussian noise of variance $a\rho$. The next slice is $Z=\rho Y+\epsilon_2$ with fresh noise of the same variance. The past branch is an independent copy given $X$. All other modes integrate out exactly for this probe.

## Exact and restricted Poisson fields

Let $z_i=Q_i/\sqrt{s_i}$, $w_i=\sqrt{s_i/(s_1+s_3)}$ and $\lambda_i=1/s_i$. The centered unit source is $g=((w\cdot z)^2-1)/\sqrt2$. On centered quadratics the static Gaussian generator $\mathcal L=-\mathrm{div}_\nu\nabla$ acts on $z_i z_j-\delta_{ij}$ by multiplication by $\lambda_i+\lambda_j$. The full solution and its gradient are
$$
 u=(z^\mathsf T A z-\mathrm{tr}A)/\sqrt2,\qquad A_{ij}=\frac{w_iw_j}{\lambda_i+\lambda_j},
 \qquad V_i=\sqrt{2/s_i}(Az)_i .
$$
The variational solution restricted to functions of $B^2$ is $u_R=g/\Lambda$, $\Lambda=2\sum_i w_i^2\lambda_i$. Indeed $w\cdot z$ is standard normal with constant squared gradient $\sum_i w_i^2\lambda_i$. The restricted weak problem is the one-dimensional Gaussian form on even functions, with the second Hermite polynomial as source. Testing $u_R$ exclusively against observed functions gives zero weak residual even when $u_R\ne u$. [Galerkin variational principle](https://doi.org/10.5802/aif.181)

The one-site middle-slice conditional mean is $(X+Z+\text{signed spatial neighbor sum of }Y)/d_a$, $d_a=8+a^2m^2$. In mode $i$ the neighbor multiplier is $b_i=4+2\cos(ap_i)$. The centered forecast on one branch is $[(\rho_i+b_i)\epsilon_{1,i}+\epsilon_{2,i}]/d_a$. Subtracting the backward branch cancels the terms fixed by $X$, including the $-X/a$ term of the Gaussian temporal score. Half the squared difference of the two summed predictions, divided by $k=t/a$, has expectation
$$
 \frac{J_a(V)}k=\frac1t\sum_i \rho_i h_i\,\mathbb E[V_i^2],\qquad
 h_i=\frac{(\rho_i+b_i)^2+1}{d_a^2}.
$$
At fixed physical momenta and box, each $\rho_i h_i\to25/32$ and $s_i\to1/(2\sqrt{m^2+p_i^2})$. This coefficient depends on the discretization and the low-momentum limit.

The exact continuum score is $25/(32t)$ times the Poisson energy $\sum_{ij}w_i^2w_j^2/(\lambda_i+\lambda_j)$. The restricted energy is $1/\Lambda$. For $m=0$, $(w_1^2,w_3^2)=(3/4,1/4)$ and $\lambda_3=3\lambda_1$. In units $1/\lambda_1$ the two energies are $37/96$ and $32/96$, giving the ratio $32/37$. With box enlargement the full massless score grows as $(25/32)37L/(192\pi t)$. For $m>0$ it tends to $25/(128tm)$. Independently the exact time autocorrelation of $g$ is $(\sum_i w_i^2e^{-tE_{a,i}})^2$. Its lowest contributing energy tends to $2\sqrt{m^2+(\pi/L)^2}$ as $a\to0$. The free theory also has odd one-particle states below the energy edge of this even probe.

A check for [B4's Gaussian orbit comparison](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7247138213) follows even in this one-component example. Put $c_n=\sum_i w_i^2\rho_i^n$. The quadratic's physical lag-two autocorrelation is $c_2^2$. Iterating its one-step conditional expectation on $B^2$ gives $c_1^4$, by Gaussian regression. Their difference is strictly positive since $c_2-c_1^2=w_1^2w_3^2(\rho_1-\rho_3)^2>0$. The two-mode example treats a sign-invariant scalar and leaves B4's three-color orbit norm calculation separate.

## Sampling check

We sampled 32,768 independent five-slice neighborhoods at each of 40 settings, using masses $m=0,1$, box sides $L=2,4,8,16,32$ and four spacings. We used the exact mode transitions and checked the signed neighbor stencil on a full $12^3$ spatial lattice with other modes present. The table gives $J_a/k$ at $L=8$, $m=0$, $t=1$. Uncertainties are one standard error.

| Spacing | Exact field, analytic | Exact field, sampled | Shape-only field, analytic |
|---:|---:|---:|---:|
| 1/4 | 0.32112 | 0.32741 ± 0.00501 | 0.25765 |
| 1/8 | 0.35074 | 0.35507 ± 0.00548 | 0.29230 |
| 1/16 | 0.36668 | 0.36700 ± 0.00572 | 0.31134 |
| 1/32 | 0.37493 | 0.37703 ± 0.00585 | 0.32131 |

Write $V=Gz$ and $M=G^\mathsf T\operatorname{diag}(\rho_i h_i/t)G$. Each normalized squared branch difference has the law of a squared bilinear form in independent standard Gaussian vectors. Its mean is $\mathrm{tr}M$ and its variance is $2(\mathrm{tr}M)^2+6\mathrm{tr}(M^2)$ by conditioning on the central vector. Across 80 sampled means the largest absolute discrepancy was 3.044 standard errors. The exact and restricted estimates within a setting share their draws. The figure uses the analytic continuum formula independently of any fit.

## A residual test for the Wilson measurement

Return to the stationary Wilson vacuum and a smooth invariant trial potential $v$. Use $\mathcal L=-\mathrm{div}_\nu\nabla$ on the product of unit quaternion spheres. Set $r=g-\mathcal L v$. With $X=X_0$ and $Y_\pm=X_{\pm1}$ in a common temporal gauge, form
$$
 R_\pm=g(X)+\Delta v(X)+2\langle\nabla\log W,\nabla v\rangle(X)
       +2\beta\sum_e\nabla_e v(X)\cdot Y_{\pm,e}.
$$
The vacuum equation gives $\nabla\log\nu=2\nabla\log W+2\mathbb E[\nabla_X\log c(X,Y)\mid X]$ in Haar coordinates. Tangency supplies the required projection in the temporal term. Thus $\mathbb E[R_\pm\mid X]=r(X)$, and conditional independence gives **$\mathbb E[R_+R_-]=\|r\|^2$**. A single squared branch adds conditional noise. On a finite periodic time ring the two branches are generally correlated given $X$. The formula requires vacuum sampling, independent conditional branches from that kernel, or a bound for the time-boundary correction. Individual products can have either sign. Sampling and boundary errors must be controlled to use the mean as an upper bound. Gaussian quadrature in the control gives a residual square of 0.174368. The twin product recovers it, while a single squared branch averages 2.507050. [Wilson normalization and predictor](../temporal-score.md)

For the Wilson target $J$, the triangle inequality in the five-slice $L^2$ space and the trace bound for the predictor covariance give
$$
 |\sqrt{J(\nabla\mathcal L^{-1}g)}-\sqrt{J(\nabla v)}|
 \le\beta\sqrt d\,\|\mathcal L^{-1/2}r\|,\qquad d=3N^3 .
$$
If a static lower spectral edge $\lambda>0$ is established on the residual's spectral support, the last norm is at most $\|r\|/\sqrt\lambda$. The constants may deteriorate along refinement. To reject a trial without a gap input, test a smooth $f$ outside its variational space. Its squared energy error is at least $|\langle g,f\rangle-\langle\nabla v,\nabla f\rangle|^2/\|\nabla f\|^2$ for $\|\nabla f\|>0$.

**Conditional handoff to Z4.** A trial can also bound the physical deficit directly. Let $K=I-S^k$ on the centered physical space at finite cutoff. For each $g=Cg$ suppose there is a trial $v$ with $\|K^{-1/2}\mathcal L v\|\le A\|g\|$ and a verified decomposition $g-\mathcal L v=r_F+r_C$. Require $Fr_F=r_F$, $Cr_C=r_C$, $\|r_F\|\le B\|g\|$, $\|r_C\|\le\epsilon\|g\|$, $\epsilon<1$. If Z4's fine-detail input gives the whole-space inequality $K\succeq\delta F$, $\delta>0$, then
$$
 \|K^{-1/2} C\|\le\frac{A+B/\sqrt\delta}{1-\epsilon}.
$$
Conjugation and the norm identity for a projection give $\|K^{-1/2}F\|\le\delta^{-1/2}$. Apply the triangle inequality, take the supremum over unit retained sources and absorb the last term. The supremum is finite at each cutoff before this step. The [trial current bound](../temporal-score.md) supplies $A$ if $(1+1/k)\|\mathcal L v\|^2+2I(\nabla v)/k\le A^2\|g\|^2$. A projected solve with $C\mathcal L v=g$ gives $Cr=0$. The proposed fine subspace may differ from $\ker C$. Uniform control for all retained sources, alignment with the actual $F$, and the matched physical estimate remain open. [Z4's fine-detail hypothesis](../../../papers/spectral-criteria/source/main.tex#L1020)

For the prize target, fixed-volume regulator convergence, a nontrivial continuum theory on $\mathbb R^4$ with the required local fields and axiomatic properties, and a positive spectral gap in the full vacuum representation are distinct obligations. The samples here measure one observable in a solved Gaussian theory. The Wilson residual identity and conditional physical inequality are manuscript results. Lean checks the scalar absorption step and the massless ratio. [Jaffe–Witten problem statement, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) · [Lean lemmas](Trial.lean) · [PCP review and rendering record](receipts.json)

Run **python free_score.py** for the data. Option **--out DIR** writes elsewhere. Adding **--plot-host PATH** renders the figure and verifies its digest with the [pinned PCP OS Rust plot host](https://github.com/KirtusJ/pcp-os/tree/e8d62e4b00b7bcb404b67fbba9151c50814f1d70/PCP_OS_Rust).
