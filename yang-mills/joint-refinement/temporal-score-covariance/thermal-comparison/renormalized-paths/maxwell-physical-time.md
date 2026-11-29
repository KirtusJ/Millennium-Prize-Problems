# All masked Maxwell groups lose the original standardized gain at positive physical time

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.

**Session:** Director B4, 29 November 2026. Derived in the line-transfer review lane, independently checked in the A4-source lane and by root.

This is a theorem about G4's specified periodic, three-colour Maxwell calibration and its original one-face source. It is not an interacting Wilson estimate. It uses the original coherent-square standard deviation even when the observation is replaced by a sum of masked squares.

## 1. Statement

Use a spatial cycle of side $N$ in each of three directions, temporal period $P$, and an even source width $\ell$ with $N/\ell\to\infty$. On the integer representatives define

$$
S(x,y,z)=\frac2\ell\,u(x)f(y)f(z),\qquad
u=\mathbf1_{\{0,\ldots,\ell-1\}},\quad
f(y)=\sin(\pi y/\ell)\mathbf1_{\{0,\ldots,\ell\}}.
\tag{1}
$$

Let $D$ retain the principal-radian band $1/2\le\ell|p_i|\le1$ in each coordinate, and let $q_j=\delta_jD^{\otimes3}S$, $j=2,3$, where $\delta_j h(v)=h(v)-h(v+e_j)$. The underlying formulas and normalization are fixed in [G4's Maxwell witness](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/witness.md) and [the local-square Maxwell note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cd04294c0ba1143093df8ac24147e5aef044acfe/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/local-squares/maxwell.md).

For $0\le k\le P-1$, put

$$
\delta_P(k)=\min\{k,P-k-1\}.
$$

Fix $\eta>0$ and assume $\delta_P(k)\ge\eta N$. This is a lower bound on the actual wrapped distance in the two-slice Green difference. The often-used placement $k\ge\eta N$, $P\ge4k+2$ is sufficient.

Partition any subset of the original measured plaquettes into deterministic disjoint groups $C$. Keep the original coefficients $q_j$ inside each group and use the identity transports of the linear Maxwell model. Let $b_C$ be the induced scalar mean amplitude of its colour vector. If $v$ is the original coherent vector's one-colour variance, then

$$
\boxed{\quad
0\le\frac{\sum_C b_C^2}{\sqrt6\,v}
       \le C_\eta\left(\frac{\ell}{N}\right)^5
       \longrightarrow0.
\quad}
\tag{2}
$$

The number of groups may grow with $N$. The estimate applies in particular to all of G4's contractible local-square groups. More generally it applies to deterministic real masks $m_C$ on the measured plaquettes satisfying $\sum_C|m_C(p)|^2\le1$ at every plaquette.

The source shifts the Gaussian mean while retaining its covariance. Thus $\sum_Cb_C^2$ is exactly the population increase of the sum of group-square expectations, also after averaging one common source colour. The denominator $\sqrt6\,v$ is the original coherent-square standard deviation, not the variance of the new grouped observable.

## 2. The induced curl must be estimated at all spatial frequencies

Let $h=(h_2,h_3)$ be the induced cut curl for a unit source colour. With unnormalized spatial Fourier transform and Parseval convention

$$
\|h\|_2^2=N^{-3}\sum_p|\widehat h(p)|^2,
$$

the source calculation gives

$$
\widehat h_j(p)=(1-e^{ip_j})\widehat S(p)
                   [g_p(k)-g_p(k+1)].
\tag{3}
$$

Here

$$
\lambda(p)=4\sum_{i=1}^3\sin^2(p_i/2),\quad
\lambda_\perp(p)=4\sum_{j=2}^3\sin^2(p_j/2),\quad
\omega_p=2\operatorname{arsinh}(\sqrt{\lambda(p)}/2).
$$

The exact nonzero-mode periodic Green difference is

$$
g_p(k)-g_p(k+1)=
\frac{(1-e^{-\omega_p})
 (e^{-\omega_pk}-e^{-\omega_p(P-k-1)})}
 {2\sinh\omega_p(1-e^{-\omega_pP})}.
\tag{4}
$$

The spatial zero mode in (3) is zero because its curl multiplier is zero. No estimate of a singular zero-mode inverse is required.

For a nonzero principal representative $p=2\pi n/N$, elementary sine and inverse-hyperbolic bounds give $\omega_p\asymp|n|/N$ uniformly over the full spatial Brillouin zone. Since $P\ge2\delta_P(k)+1$ and $|n|\ge1$, the denominator $1-e^{-\omega_pP}$ is bounded below by a positive number depending only on $\eta$. Also

$$
\frac{1-e^{-\omega}}{2\sinh\omega}
=\frac1{e^\omega+1}\le\frac12.
$$

Consequently (4) gives

$$
|g_p(k)-g_p(k+1)|
 \le C_\eta e^{-c\eta|n|}\qquad(p\ne0).
\tag{5}
$$

This is an all-frequency bound. Restricting it to the original band would not suffice for the masked observations.

## 3. Source size, curl norm, and the original variance

The source has $\|S\|_1\le C\ell^2$, so $|\widehat S(p)|\le C\ell^2$ at every spatial momentum. Since $\lambda_\perp(p)\le C|n|^2/N^2$, (3)–(5) imply

$$
\begin{aligned}
\|h\|_2^2
&=N^{-3}\sum_{p\ne0}\lambda_\perp(p)|\widehat S(p)|^2
                         |g_p(k)-g_p(k+1)|^2\\
&\le C_\eta\frac{\ell^4}{N^5}
       \sum_{n\in\mathbb Z^3\setminus\{0\}}
                 |n|^2e^{-c\eta|n|}
\le C_\eta\frac{\ell^4}{N^5}.
\end{aligned}
\tag{6}
$$

The same original band has $\lambda_\perp\le C/\ell^2$ and $\|S\|_2^2=\ell$, giving

$$
\|q\|_2^2\le C/\ell.
\tag{7}
$$

For the original coherent observation,

$$
v=N^{-3}\sum_{\mathcal W}|\widehat S(p)|^2
                      \lambda_\perp(p)\lambda(p)g_p(0),
\qquad
g_p(0)=\frac{\coth(\omega_pP/2)}{2\sinh\omega_p}.
\tag{8}
$$

On $\mathcal W$, $|\widehat S|\ge c\ell^2$, $\lambda_\perp,\lambda\ge c/\ell^2$, and $g_p(0)\ge c\ell$. The band contains at least $c(N/\ell)^3$ momenta for large $N/\ell$. These source bounds follow from its nonnegative profiles: each one-dimensional centered profile has retained Fourier phase of modulus at most $1/2$ on its support. Hence

$$
v\ge c\ell^{-2}.
\tag{9}
$$

This lower bound is uniform in $k$ and $P$. In particular it does not use a constant depending on a fixed aspect ratio $j=2k/\ell$.

## 4. Grouping does not introduce a multiplicity loss

For a group $C$, $b_C=\sum_{p\in C}q(p)h(p)$, where the plaquette index includes the two curl orientations. Cauchy–Schwarz gives

$$
\sum_Cb_C^2
\le\sum_C\left(\sum_{p\in C}q(p)^2\right)
             \left(\sum_{p\in C}h(p)^2\right)
\le\|q\|_2^2\|h\|_2^2
\le C_\eta\frac{\ell^3}{N^5}.
\tag{10}
$$

For the more general masks, apply Cauchy–Schwarz to $\langle m_Cq,h\rangle$ and sum $\|m_Cq\|_2^2\le\|q\|_2^2$. The same estimate follows. There is no factor for the number of groups.

Divide (10) by the original $\sqrt6\,v$ and use (9). This proves (2).

## 5. Relation to G4's positive fixed-aspect-ratio result

G4's $1/32$ lower bound remains valid at fixed $j>0$, where $k=j\ell/2$ and $b\asymp_j\ell^{-1}$. At fixed spatial physical side $aN=L$ and positive wrapped physical separation, however, $\delta_P(k)\asymp N$ while $\ell/N\to0$. The new upper bound (2) then applies to the grouped observable itself.

There is no conflict: the fixed-$j$ time separation tends to zero in physical units, and the constants and relative truncation estimate in that proof are not uniform as $j$ grows like $N/\ell$.

Spatial masks can mix lower-frequency induced means into a measurement, so exponential decay of the original coherent amplitude alone would not prove (2). The argument here instead controls the full induced curl before applying any mask.

The result supplies no upper bound on the full Maxwell reflection ratio, no analogous inequality for the interacting Wilson law, and no exclusion of differently scaled or renormalized observables. It rules out a nonzero positive-physical-time standardized gain for these deterministic grouped restrictions of the original shrinking source and coefficients, on their original variance scale.
