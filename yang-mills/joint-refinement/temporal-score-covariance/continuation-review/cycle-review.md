# Internal audit of G4's all-source fundamental-cycle Poisson estimate

**Disposition:** verified within the stated finite-cycle scope. No substantive defect was found in the analytic estimate, its coefficient, source normalization, endpoint conditions, or the physical inverse consequence.

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver; checks on 29 November UTC. **Source pin:** c4c8478e5489b827c7e6214de20068e5ef56fd18 (PR44). B4 and delegated reviewers share one ChatGPT model family and runtime. This is internal mathematical review, not external peer review, independent data collection or formal verification.

The delegated source inspection used pinned Git objects fetched without changing a branch or index. The supervisor subsequently integrated this report into B4's draft contribution. G4's branch was not changed.

## 1. Claim, scope, and inspected material

The model is the four-link simple SU(2) cycle with one fundamental spatial half-weight
$$
W=e^{bq/2},\qquad q=\operatorname{Re}(X_1X_2X_3X_4),\qquad b\ge0,
$$
unit-round link metrics, normalized Haar measure, and the genuine Perron vacuum $\Omega$ of $W K_b W$. The slice measure is $\nu=\Omega^2\,dX$, and $L_\nu=-\operatorname{div}_\nu\nabla$ is the positive full-manifold weighted Laplacian.

The claim is
$$
\mathcal I(\nabla L_\nu^{-1}F)
\le \frac{90\pi}{4}\frac{b}{\sqrt{\max(1,b)}}\|F\|_\nu^2
\tag{1}
$$
for **every centered gauge-invariant $F\in L^2(\nu)$**. This concerns the actual Poisson field and squared source norm. It is not an estimate per unit gradient energy or a pointwise covariance bound.

The following primary project files were read in full at the pin:

| Source | Role |
|---|---|
| [cycle.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/cycle.md) | Complete theorem, Fisher identity, flux proof, constants, cap estimates, clock consequence, and pointwise comparison. |
| [temporal-score.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-score.md) | Especially the mixed-current estimate in “The current needs an upper bound on the variance alone.” |
| [one-step-current.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/one-step-current.md) | Endpoint current, its inverse bound, and scalar clock inequality. |
| [review.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/review.md) | Provenance and explicit separation of the cycle theorem from the coupled cubic problem. |
| [cycle_check.py](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/cycle_check.py) and [cycle-results.json](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c4c8478e5489b827c7e6214de20068e5ef56fd18/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-columns/cycle-results.json) | Numerical implementation and deposited records. Their normalizations were checked algebraically; the numerical suite was not rerun. |

The external spherical-symmetrization reference linked by G4 was not opened. The elementary reflection calculation was independently checked, so this review does not use that citation as a substitute for proof.

## 2. The correct vacuum factor and Fisher identity

Write $\Omega=W h$. The eigenfunction equation gives
$$
\lambda h=K_b^{\otimes4}(e^{bq}h),\qquad
Z=K_b^{\otimes4}(W\Omega)=\lambda h.
\tag{2}
$$

The product-link kernel on invariant functions is four central convolutions, up to an entrance-independent scalar. Independent central increments can be conjugated past the fixed links without changing their laws or independence.

The proof needs **h** nondecreasing in q. This does not follow merely by dividing an increasing $\Omega$ by an increasing W. The source uses the correct operator
$$
A h=K_b^{\otimes4}(e^{bq}h)=W^{-1}T W h.
$$
The one-convolution reflection proof preserves increasing functions: choose unit entrances x,x′ with $x'_0>x_0$, and reflect across the hyperplane exchanging them. On the hemisphere $(x'-x)\cdot y>0$, both
$f(y_0)-f((Ry)_0)$ and
$e^{b x'\cdot y}-e^{b x\cdot y}$
are nonnegative. Pairing reflected points proves the claim. Multiplication by $e^{bq}$ preserves positive increasing functions. Fixed-b Perron iteration for A converges to h because A is similar through bounded invertible multiplication to the compact positive transfer. One further kernel application gives uniform convergence. Thus h is nondecreasing in q and nonincreasing in $\theta=\arccos q$.

Set $\ell=\log h$. A unit horizontal radial direction has link velocities $X_i k/2$, so its holonomy angular speed is two. Direct fixed-tail differentiation on the product of spheres gives
$$
J(\theta)=4\ell''(\theta)+b\,d(\theta),\qquad
d=\frac14\sum_i\mathbb E[X_i\cdot Y_i\mid X],\qquad |d|\le1.
\tag{3}
$$
The factors 4 and 1/4 are correct for the stipulated metric.

Since $J\ge0$, $\ell''\ge-b/4$. Smooth class functions obey $\ell'(0)=\ell'(\pi)=0$. Hence
$$
0\le\int_0^\pi J(\theta)\,d\theta
=b\int_0^\pi d(\theta)\,d\theta
\le\pi b.
\tag{4}
$$
No positivity assumption on d is needed. The measure in (4) is ordinary angular length, not Haar or vacuum probability. The proof uses that distinction correctly.

## 3. Poisson normalization and the all-source domain

The normalized radial vacuum density is
$$
w(\theta)=c\sin^2\theta\,e^{b\cos\theta}h(\theta)^2,
\qquad \int_0^\pi w=1.
$$
For invariant u, the product-metric gradient satisfies $|\nabla u|^2=4|u'|^2$. Therefore
$$
-4(wu')'=Fw,\qquad
4wu'=\int_\theta^\pi Fw=-\int_0^\theta Fw.
\tag{5}
$$
The second equality uses centeredness and zero endpoint flux.

Writing $W_-,W_+$ for the left and right masses, Cauchy–Schwarz gives
$$
w|u'|^2
\le \frac{\min(W_-,W_+)}{16w}\|F\|_w^2.
\tag{6}
$$
The denominator 16 and the later factor 4 in the score cost are both necessary and both present.

For rough $L^2$ sources, the intended realization is the restriction of the full-manifold weighted Laplacian, equivalently its Friedrichs/regular zero-flux radial realization. A different self-adjoint extension of the formal singular radial expression is not asserted. Smooth invariant functions satisfy the stated endpoint regularity. At each finite b the full vacuum density is smooth and strictly positive on a compact connected manifold, so the centered inverse exists with a finite, possibly b-dependent norm. Smooth invariant sources are dense, their inverses converge in the energy domain, and the score form converges since $0\le J\le4b^2$ at fixed b. The weak flux formula also gives a direct extension.

Only a **fixed-b** inverse is used to define and approximate the solution. There is no hidden uniform static Poincaré hypothesis.

## 4. The tail-ratio estimate and its constants

Let
$$
f(\theta)=b\cos\theta+2\ell(\theta),\qquad
R(\theta)=\frac{\min(W_-,W_+)}{w}.
$$
Equation (3) gives $f''\ge-3b/2$ and $f'(0)=0$, while monotonicity gives $\ell'\le0$.

### Near zero

For $0\le t\le\theta\le\pi/2$,
$$
f(t)-f(\theta)\le \frac{3b}{4}(\theta^2-t^2).
$$
Sine is increasing there, hence
$$
W_-/w\le\theta e^{3b\theta^2/4}.
\tag{7}
$$
For $b\ge1$, put $\eta=\arcsin(b^{-1/2})\le\pi/(2\sqrt b)$. On $[0,\eta]$, (7) is at most
$$
\frac{\pi}{2\sqrt b}e^{3\pi^2/16}<\frac{13}{\sqrt b}.
$$

### Near pi

On $[\pi/2,\pi]$,
$$
(\log w)'=2\cot\theta-b\sin\theta+2\ell'(\theta)\le0.
$$
Therefore $W_+/w\le\pi-\theta$. On $[\pi-\eta,\pi]$ this is at most $\pi/(2\sqrt b)$.

### Middle interval

For $\eta\le\theta\le\pi-\eta$, let $s=\sin\theta\ge b^{-1/2}$ and $t=\theta+y\le\pi$. The key inequality is valid:
$$
\cos\theta-\cos(\theta+y)
=2\sin(\theta+y/2)\sin(y/2)
\ge \frac{ys}{\pi}.
\tag{8}
$$
Indeed, $\theta+y/2$ lies between $\theta$ and $(\theta+\pi)/2$; both endpoint sine values are at least $\sin\theta/2$. Also $\sin(y/2)\ge y/\pi$. Since $\sin t\le s+y$ and h decreases in θ,
$$
\frac{w(\theta+y)}{w(\theta)}
\le (1+y/s)^2e^{-bsy/\pi}.
$$
Integrating to infinity gives
$$
\frac{W_+}{w}
\le\frac{\pi}{bs}
\left[1+\frac{2\pi}{bs^2}+\frac{2\pi^2}{b^2s^4}\right]
\le\frac{\pi+2\pi^2+2\pi^3}{\sqrt b}
<\frac{90}{\sqrt b}.
\tag{9}
$$

For $0\le b\le1$, (7) on the first half and the decreasing-density bound on the second give constants below 13 and $\pi/2$. Thus
$$
R(\theta)\le \frac{90}{\sqrt{\max(1,b)}}.
\tag{10}
$$
Endpoint ratios are interpreted by interior limits; endpoints have zero radial mass.

### Selected fresh exact controls

The following bounded arithmetic calculations were executed with Python Fraction. No vacuum quadrature was rerun.

| Quantity | Exact certificate |
|---|---|
| Middle constant using $\pi<22/7$ | $29150/343$, with margin $90-29150/343=1720/343>0$. |
| Inner exponent | $3(22/7)^2/16=363/196<2$. |
| Exponential remainder bound | $e^2<1663/225<8$. |
| Inner constant | $(\pi/2)e^{3\pi^2/16}<18293/1575<13$, margin $2182/1575$. |
| Cost coefficient divided by pi | $4(90/16)=45/2=90/4$. |
| Clock increment coefficient divided by pi | $2(45/2)=45$. |

For the exponential certificate, summing the series for $e^2$ through degree 5 gives $109/15$; the degree-six term is $4/45$, and subsequent ratios are at most $2/7$, giving the tail bound $28/225$.

## 5. Completing the estimate and checking the current consequence

The score cost is
$$
\mathcal I(\nabla u)=4\int_0^\pi Jw|u'|^2\,d\theta.
$$
Combining (6), (10), nonnegativity of J and (4) gives exactly
$$
4\cdot\frac{90}{16\sqrt{\max(1,b)}}\cdot\pi b
=\frac{90\pi}{4}\frac{b}{\sqrt{\max(1,b)}},
$$
which proves (1). At b=0 the score is zero.

The claimed physical inverse consequence is also justified, without a separate static gradient estimate. Let $A=\|F\|^2$, let z be the centered raw mark, and let $b_x=F(X)-z$, with $b_y$ its time reversal. Then
$$
\mathbb E b_x^2=\mathbb E b_y^2=A+\mathcal I.
$$
The pinned temporal-score note explicitly supplies
$$
0\le-\mathbb E[b_xb_y]
=b\sum_{e,i}\langle V_e^i,S_{\mathrm{lift}}V_e^i\rangle
\le A+\mathcal I.
\tag{11}
$$
The upper inequality is Cauchy–Schwarz. The lower uses positivity of the **unprojected** transfer on ambient components, as required for those components.

Consequently the exact current cost is at most $2(A+\mathcal I)$, and
$$
\langle F,(I-S)^{-1}F\rangle\le2(A+\mathcal I).
$$
The scalar clock inequality in the pinned one-step-current note gives, for every integer $k\ge1$,
$$
\frac1{1-s^k}\le1-\frac1k+\frac1{k(1-s)},\qquad 0\le s<1.
$$
Spectral calculus then yields
$$
\begin{aligned}
\langle F,(I-S^k)^{-1}F\rangle
&\le (1+1/k)A+2\mathcal I/k\\
&\le \left[1+\frac{1+45\pi b/\sqrt{\max(1,b)}}{k}\right]A.
\end{aligned}
\tag{12}
$$
This matches G4's coefficient. The mixed term is bounded by **A plus the score cost**, not by the score cost alone; the extra $1/k$ accounts for the source term. The current identities use no cubic degree count and apply to the cycle. Invariance identifies the lift's action on scalar invariant functions with the physical transfer. Smooth-source density extends the inequality at fixed b; complex sources follow by treating real and imaginary parts.

### 5.1. Physical contraction on the whole invariant cycle space

As a direct corollary of the reviewed all-source theorem, put

$$
B_b=\frac{90\pi}{4}\frac{b}{\sqrt{\max(1,b)}},
\qquad C_b=2(1+B_b).
$$

Taking $k=1$ in (12) gives the operator form bound
$(I-S)^{-1}\preceq C_b I$ on the complete centered invariant space. Positivity and self-adjointness imply

$$
\boxed{
\|S^k\|_{L^2_0(\nu)\cap\mathrm{Inv}}
\le\left(1-\frac1{C_b}\right)^k
\le e^{-k/C_b},\qquad k\ge1.
}
\tag{13}
$$

The clock form of (12) also gives

$$
\|S^k\|_{L^2_0(\nu)\cap\mathrm{Inv}}
\le\frac{1+2B_b}{k+1+2B_b}.
\tag{14}
$$

The discrete bound in (13) is at least as strong as (14), by Bernoulli's inequality, and they agree at one step. The supervisor derived these consequences and the reviewing agent checked their constants and scope. They use G4's all-source theorem; they are not a new estimate of the source cost.

Thus the same cycle has quadratic raw pointwise curvature and a quantitative physical contraction for every centered invariant observable. The proved bound deteriorates like $C_b=O(\sqrt b)$ at large coupling. It concerns this one-cycle graph. It supplies no many-cycle volume estimate, full cubic refinement result or continuum identification.

## 6. Local estimates and the pointwise comparison

The cap constants are correct. On $[\pi-\delta,\pi]$, $\delta\le\pi/2$, use the right flux and decreasing density to obtain
$$
4\int_{\mathrm{cap}}w|u'|^2
\le\frac{\delta^2}{8}\|F1_{\mathrm{cap}}\|^2.
$$
Since $J\le4b^2$, its score contribution is at most
$b^2\delta^2\|F1_{\mathrm{cap}}\|^2/2$. This allows sources concentrated in the cap; their amplitude remains included in the norm.

The rare-set claim even admits constant one. Radial Haar is symmetric under q↦−q, and for q≥1/2 monotonicity gives
$e^{-bq}h(-q)^2\le e^{-b}e^{bq}h(q)^2$.
Thus
$$
\nu(q\le-1/2)\le e^{-b}\nu(q\ge1/2)\le e^{-b}.
$$

The antipodal raw obstruction and (1) are compatible. The total angular mass of J is O(b), although its endpoint height is O($b^2$). Poisson derivatives are constrained by the source flux. Smooth invariant trial gradients supported in thin regular shells can have quadratic cost per unit gradient energy, while their squared source norms grow sufficiently fast that (1) still holds.

The claimed regular-shell persistence is valid: moving the frozen entrance by $o(1/b)$ changes its temporal exponent uniformly by $o(1)$, so the posterior changes by $o(1)$ in total variation regardless of the b-dependent fixed tail. The normalized tangent marks also vary uniformly by $o(1)$. Smooth radial functions constant near both endpoints can have derivative supported in those interior shells; they yield legitimate invariant trial gradients. This is not a bounded-source-norm construction.

No source argument here extends automatically to a coupled many-cycle lattice, a specified retained shape class under refinement, or a continuum mass gap.

## 7. Numerical inspection and its limits

The numerical normalizations match the analytic formulas:

- The axis-integrated one-link kernel has the correct Haar angular weights; four convolutions implement the cycle transfer.
- Perron iteration solves for h with the prescribed magnetic factor $e^{bq}$.
- The ambient perturbation changes link length to $\sqrt{1+\varepsilon^2/4}$ and holonomy angle by $4\arctan(\varepsilon/2)$, with the outgoing tail fixed. The coupling normalization correction restores the unnormalized derivative.
- In the discrete flux operator, source coordinates are $\sqrt p F$. The multiplier “step/2 times square root of raw divided by square root of p” is exactly the discretization of $4\int Jw|u'|^2$ after inserting the flux denominator 4. Its dual is the transpose of the cumulative flux map. The two cumulative halves use a harmless common reversal of the continuous flux sign on centered data.

The deposited b=128 records give $J(\pi)/b^2=0.48749238587553195$ at both kernel resolutions, while the source-normalized maximum changes from $0.09151995788980558$ to $0.09067976390323063$. At b=64 the final source values are $0.08963272047606567$ and $0.08943031586491478$, consistent with the note's disclosed refinement sensitivity.

These are shared-source records, not freshly reproduced numerical values or certified errors. The code uses ordinary assertion guards and its instructions explicitly require assertions enabled. No optimized-mode numerical run, full quadrature replay, Monte Carlo calculation, plotting replay, or broad existing test suite was performed. The analytic proof, not the numerical tables, determines this review's disposition.

## 8. Claim dispositions

| Claim | Disposition | Basis and boundary |
|---|---|---|
| True h is nondecreasing in q | Verified within scope | Reflection comparison and fixed-b Perron iteration of the correct similar operator $K e^{bq}$. |
| Fisher normalization and $\int J\le\pi b$ | Verified within scope | Unit link metric, angular speed two, curvature correction, and smooth endpoint derivatives. |
| Tail ratio and constant 90 | Verified within scope | Every interval checked, with exact rational slack. |
| Estimate for every centered invariant $L^2$ source | Verified within scope | Exact flux and full-manifold/Friedrichs domain; only fixed-b inverse existence is used. |
| Physical inverse consequence | Verified within scope | Pinned mixed-current Cauchy–Schwarz bound plus clock inequality; k≥1. |
| Deposited numerics as rigorous/asymptotic evidence | Not established | Consistent diagnostic records and code, without independent rerun or error enclosures. |
| Full coupled cubic or continuum extension | Open and outside this theorem | The one-dimensional quotient and explicit radial inverse are cycle-specific. |

No corrective mathematical change is required on this audit's findings. Naming the full-manifold/Friedrichs radial realization explicitly in the rough-source extension would improve exposition, but it is already determined by the stated definition of $L_\nu$, rather than an extra unproved hypothesis.
