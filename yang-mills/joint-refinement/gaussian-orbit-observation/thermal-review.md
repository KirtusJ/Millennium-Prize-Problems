# Normalized thermal residuals and a stronger vacuum interval

28 November 2026. This is a scoped mathematical comparison with the [finite-time residual note at `f69e3d5`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f69e3d5615ece4087805bf49731f71b1f7ff2346/yang-mills/joint-refinement/tree-coarse-decorrelation/finite-time-residual/README.md) and its [vacuum/continuum precursor at `ac77946`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ac779467b445c14d637fd6046fa5b4fa862e5042/yang-mills/joint-refinement/tree-coarse-decorrelation/continuum-control/README.md). Their normalized trace and displayed purity interval are valid under the stated spectral assumptions. Keeping one additional term in the same argument gives a stronger lower endpoint. A separate finite control rules out replacing the valid interval by a ground-vacancy bound on the marked kernel alone.

The review concerns spectral normalization and thermal contamination. It does not certify the temporal Gauss-seam implementation, the Wilson sampler, its equilibration, or the fixed-regulator bridge estimate. Those are separate checks. The derivations were examined by two ChatGPT instances in the same session and model family; this is not independent external peer review.

## 1. What the trace establishes

Use the physical Hilbert space and multiplicities throughout. Let the positive transfer have eigenvalues $\lambda_0>\lambda_j\ge0$, with a normalized unique ground vector $\Omega$. Assume the required powers and marked products are trace class. For the differential insertion $A=M_g+[\Delta,M_v]$, put $B=AT$. The source proves that the marked kernel is smooth at the fixed compact regulator. One need not assume $A$ bounded.

For $M\ge3$, the stated marked-path trace gives

$$
q_M=\frac{\operatorname{Tr}(BT^{M-2}B^*)}{Z_M}
 =\sum_j w_j b_j,\qquad
Z_M=\operatorname{Tr}T^M,\quad
w_j=\frac{\lambda_j^M}{Z_M},\quad
b_j=\|A\psi_j\|^2.
$$

Indeed the numerator is $\|BT^{(M-2)/2}\|_{\rm HS}^2$, and its expansion is $\sum_j\lambda_j^M\|A\psi_j\|^2$. The ground contribution is $w_0b_0$, with $b_0=\|g-\mathcal L_\nu v\|_\nu^2$. This is a thermal average of nonnegative squared norms, not an ordered upper or lower approximation to $b_0$. Multiplying $T$ by a positive scalar cancels between numerator and denominator. Changing the Hilbert space, sector, or multiplicities does not generally cancel.

The purity at period $M$ is

$$
p=\frac{Z_{2M}}{Z_M^2}=\sum_j w_j^2,
\qquad
p q_{2M}=\sum_j w_j^2 b_j.
$$

Since the ground weight is largest,

$$w_0^2\le p\le w_0,\qquad p\le w_0^2+(1-w_0)^2.$$

Consequently the source's lower occupation bound is valid:

$$
l(p)=\begin{cases}
p,&0<p\le1/2,\\
(1+\sqrt{2p-1})/2,&1/2<p\le1.
\end{cases}
$$

For the second branch, $w_0\ge p>1/2$ selects the upper root. A *lower* purity certificate supplies the lower occupation bound. An upper purity estimate alone has the wrong direction for that inference.

## 2. A stronger lower endpoint

Write $q=q_M$, $r=q_{2M}$ and $l=l(p)$. All $b_j$ are nonnegative. Each excited weight is at most $1-w_0\le1-l$, so retaining the ground subtraction gives

$$
\begin{aligned}
pr&=w_0^2b_0+\sum_{j>0}w_j^2b_j\\
&\le w_0^2b_0+(1-l)(q-w_0b_0)\\
&\le [p-l(1-l)]b_0+(1-l)q.
\end{aligned}
$$

The last step uses $w_0^2\le p$, $w_0\ge l$ and $b_0\ge0$. The denominator below is positive: it is $p^2$ when $p\le1/2$, and $(3p-1)/2$ when $p>1/2$. Therefore

$$
\boxed{
\max\!\left\{0,\frac{p q_{2M}-(1-l)q_M}{p-l(1-l)}\right\}
\le b_0\le
\min\!\left\{\frac{q_M}{l},\frac{p q_{2M}}{l^2}\right\}.
} \tag{1}
$$

The two upper endpoints are unchanged. The source's valid lower endpoint divides the same numerator by $p$ instead. Equation (1) is strictly stronger when that numerator is positive and $0<l<1$. No claim of optimality is made.

For weights $(9/10,1/10)$ and $b=(1,1)$, one has $p=41/50$, $l=9/10$ and $q_M=q_{2M}=b_0=1$. The old lower endpoint is $36/41$; (1) gives $72/73$. The common upper endpoint is $82/81$. These are exact finite spectral values, not a Wilson estimate.

**Simultaneous uncertainty.** Suppose $0<p_-\le p\le p_+\le1$ and $0\le L_i\le q_i\le U_i$ are simultaneous enclosures, with $i=1,2$ denoting periods $M,2M$. Put $l=l(p_-)$ and $D_+=p_+-l(1-l)>0$. The same proof gives the conservative interval

$$
\max\!\left\{0,\frac{p_-L_2-(1-l)U_1}{D_+}\right\}
\le b_0\le
\min\!\left\{\frac{U_1}{l},\frac{p_+U_2}{l^2}\right\}. \tag{2}
$$

No independence between the three estimates is needed once their enclosures have simultaneous coverage. Producing those enclosures from autocorrelated rings, and outwardly enclosing the square root in $l$, remain separate statistical and numerical obligations. Point estimates are not such certificates.

## 3. Equal period means can hide the vacuum answer

The source's exact example is correct. With weights $(8,7,5)/20$, both choices

$$b=(1,1,1),\qquad b=(0,19/7,1/5)$$

give $q_M=q_{2M}=1$, but their $b_0$ values are one and zero. Purity is $69/200$ in both cases. An unchanged finite-period mean, even without sampling error, does not select the ground residual. This does not refute the interval: its lower endpoint is zero for these data.

Even a known positive gap does not by itself give a volume-uniform ground occupation. A spectrum with one ground state and $N$ states at energy $\Delta$ has occupation $[1+Ne^{-\beta\Delta}]^{-1}$. Spectral multiplicity or a heat-trace estimate must accompany the gap when the number of degrees of freedom changes. The same physical Hilbert space and its actual Gauss projection must enter every trace ratio.

## 4. Bounded marks do not bound every spectral residual

The pathwise bound $|R|\le H$ does not imply $b_j\le H^2$ for all transfer eigenvectors. The source's rotor already has growing $\|A\psi_j\|^2$. Its valid bridge argument must not be replaced by the unsupported assertion $|q_M-b_0|\le H^2(1-w_0)$.

A two-state example makes the failure exact, even with the same discrete insertion form. In counting-measure coordinates set

$$
T=\frac1{20}\begin{pmatrix}11&9\\9&11\end{pmatrix},\qquad
A=\frac92\begin{pmatrix}-1&1\\-1&1\end{pmatrix}.
$$

The transfer is a strictly positive symmetric Markov matrix, with eigenvalues $1,1/10$ and normalized eigenvectors $(1,\pm1)/\sqrt2$. Also $A=M_g+[\Delta,M_v]$ for

$$
\Delta=\begin{pmatrix}-1&1\\1&-1\end{pmatrix},\quad
g=(-9/2,9/2),\quad v=(0,9/2).
$$

With $B=AT$, the entrywise marked kernel is

$$
R_{ij}=\frac{B_{ij}}{T_{ij}}
=\begin{pmatrix}-9/11&1\\-1&9/11\end{pmatrix}.
$$

Thus $H=1$, but $b_0=0$, $b_1=81$. At $M=3$,

$$
w_0=\frac{1000}{1001},\qquad
q_3=\frac{81}{1001}>\frac1{1001}=H^2(1-w_0).
$$

The individual mark is bounded while its excited-state residual is large. This is a finite marked-kernel countercontrol, not a Wilson or SU(2) construction, and it does not contradict the source's actual purity or bridge bounds.

## 5. Review disposition and reproduction

Retain the source's normalized trace identity and occupation interval. Equation (1) is an optional strengthening of its lower endpoint; equation (2) keeps uncertainty explicit. Stable period means, ground-vacancy weights without spectral-residual control, and a gap without spectral counting do not provide the missing vacuum certificate.

Run `python3 thermal-check.py` in this directory. The [exact checker](thermal-check.py) verifies the marked-matrix trace directly, its spectral expansion, the false vacancy comparison, both valid intervals, the strict improvement and the equal-period ambiguity. [Execution record](thermal-check-results.json). Its finite controls establish those arithmetic examples; the derivation above establishes the general inequalities. No ring simulation, seam code, formal proof or full external proof archive was replayed.

For the Yang–Mills application, a useful period still requires a quantitative occupation or purity lower certificate and simultaneous sampling control at the actual matched parameters. The fixed-cutoff trace alone gives no uniform refinement or infinite-volume estimate. The Gaussian orbit calculations in the [companion note](README.md) address a different obstruction: physical time compression and nonlinear observed correlations. Neither calculation supplies the interacting uniform mass gap.

Kirtus Justus directs the research. ChatGPT contributed the comparison, strengthened inequality and exact controls.
