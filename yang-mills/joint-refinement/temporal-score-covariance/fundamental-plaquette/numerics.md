# Fundamental cycle: central-holonomy Perron diagnostics

**Author:** Kirtus Justus, with ChatGPT assistance.

**Date:** 28 November 2026, America/Vancouver. Computations recorded on 29 November 2026 UTC.

The prescribed four-link spatial half-weight is $W_\beta(\theta)=\exp[(\beta/2)\cos\theta]$. This calculation uses a finite Galerkin approximation to its own transfer operator's Perron vacuum. At the central holonomy $-1$, corresponding to $\alpha=\pi$, the true effective orbit score vanishes exactly. The numerical approximations to the true raw-score covariance and unit-cycle vacuum log Hessian are positive and of comparable finite size after division by $\beta^2$. Their finite-approximation scope is specified below.

The model-specific asymptotic claim is proved in the adjacent [analytic note](README.md) and has received internal review. This numerical report supplies a separate bounded deterministic calculation at $\beta=32,64$, with one precision/cutoff replay at $\beta=64$. It uses no Monte Carlo or numerical quadrature. It does not prove an asymptotic theorem or identify an exact limiting constant.

## 1. Full-character Galerkin reduction

Normalized class Haar measure is

$$
d\mu(\theta)=\frac2\pi\sin^2\theta\,d\theta,
\qquad \chi_k(\theta)=\frac{\sin(k\theta)}{\sin\theta},\qquad k\ge1.
$$

The characters are orthonormal. Set

$$
q_k=\left(\frac{I_k(\beta)}{I_1(\beta)}\right)^4,
\qquad
 a_\beta(\alpha,\theta)=\sum_{k\ge1}q_k\chi_k(\alpha)\chi_k(\theta).
$$

Remove the scalar $e^{\beta/2}$ from $W$:

$$
\widetilde W=e^{(\beta/2)(\cos\theta-1)},\quad
\widetilde T=\widetilde W A\widetilde W,\quad
B=A^{1/2}\widetilde W^2A^{1/2}.
$$

The nonzero spectra of $B$ and $\widetilde T$ agree, and their top eigenvectors are related below. Since $\widetilde W^2=e^{-\beta}e^{\beta\cos\theta}$, direct integration gives

$$
B_{kl}=\sqrt{q_kq_l}\,e^{-\beta}
\left[I_{|k-l|}(\beta)-I_{k+l}(\beta)\right],\qquad k,l\ge1.
$$

Indeed, class Haar cancels the sine denominators and $2\sin(k\theta)\sin(l\theta)=\cos((k-l)\theta)-\cos((k+l)\theta)$. The integer-order integral representation [DLMF 10.32.3](https://dlmf.nist.gov/10.32.E3) then gives precisely the displayed matrix. All positive character indices must be retained: $W_\beta(\pi-\theta)\ne W_\beta(\theta)$, so the odd-character reduction used for the squared-holonomy action would change the present problem.

For the true infinite-dimensional eigenpair $Bv=\lambda v$, with $\|v\|_2=1$, define

$$
b_k=\sqrt{q_k}v_k,\quad
F(\theta)=\sum_{k\ge1}b_k\chi_k(\theta),\quad
\Omega=\lambda^{-1/2}\widetilde W F.
$$

Here $\Omega$ is the positive normalized vacuum of the full operator. Write $\phi=\widetilde W\Omega$ for its positive tail. The full eigenfunction equation gives $A\phi=\sqrt\lambda F$.

For the finite compression, write the normalized eigenvector as $v^{(K)}$ and its eigenvalue as $\lambda_K$, and put

$$
b_{k,K}=\sqrt{q_k}v_k^{(K)},\quad
F_K(\theta)=\sum_{k=1}^K b_{k,K}\chi_k(\theta),\quad
\Omega_K=\lambda_K^{-1/2}\widetilde W F_K.
$$

This reconstruction has continuous $L^2(d\mu)$ norm one for an exact finite-matrix eigenpair. Define $\phi_K=\widetilde W\Omega_K$, proportional to $\widetilde W^2F_K$. With $A_K=P_KAP_K$, it satisfies $\widetilde W A_K\widetilde W\Omega_K=\lambda_K\Omega_K$. It need not satisfy the eigenfunction equation for the full $A$. In particular, multiplication by $\widetilde W^2$ can create modes above $K$, so $A\phi_K$ generally contains omitted-character contributions even though $A_K\phi_K=\sqrt{\lambda_K}F_K$.

Positive entries of the finite Gram matrix do not establish that the kernel of $A_K$, or the reconstructed $\Omega_K$, is everywhere positive. These functions are Galerkin approximations to the prescribed vacuum and tail; no everywhere-positive truncated conditional law is asserted.

## 2. Exact endpoint identities and metric conversion

Taylor expansion of the characters at the central endpoint yields

$$
\chi_k(\pi)=(-1)^{k+1}k,\qquad
\chi_k'(\pi)=0,\qquad
\chi_k''(\pi)=(-1)^{k+1}\frac{k(1-k^2)}3.
$$

For a unit cycle-horizontal direction, the holonomy angle changes at speed $\sqrt4=2$. Thus, denoting the corresponding unit product-round tangent by $X$, the exact identity for the true vacuum is

$$
\operatorname{Hess}\log\Omega(X,X)
=4\left[\frac\beta2+\frac{F''(\pi)}{F(\pi)}\right].
$$

No first-derivative-square term remains because $F'(\pi)=0$. The $\beta/2$ term is $(\log\widetilde W)''(\pi)$. The same local differentiation formula with $F_K$ gives the Hessian of $\log\Omega_K$, wherever $F_K(\pi)>0$; it does not make that Hessian equal to the true-vacuum Hessian.

For fixed $\theta$, $a_\beta(\alpha,\theta)$ is smooth and conjugation invariant in the initial holonomy. Its differential at $-1$ vanishes; equivalently every character derivative above vanishes. The true orbit-conditional score is therefore identically zero at this endpoint, as is its effective information. This is an exact symmetry statement, not a numerical zero test or an assertion of positivity for a truncated kernel.

## 3. Raw score and the temporal expectation

Let $m$ denote the expected temporal dot product averaged over the four links under the true positive law with tail $\phi=\widetilde W\Omega$. Holding this tail fixed, the raw temporal factor has single-link normalization $z_\beta=2I_1(\beta)/\beta$; the product kernel is $z_\beta^4 A$. The full eigenfunction equation gives $\langle\chi_k,\phi\rangle=\sqrt\lambda\,v_k/\sqrt{q_k}$. Differentiation of the temporal kernel, without differentiating the tail, therefore gives the exact full-series identity

$$
m=\frac{\sum_{k\ge1}b_k\chi_k(\pi)I_k'(\beta)/I_k(\beta)}{F(\pi)}
-\frac1\beta,\qquad
I_k'=\frac{I_{k-1}+I_{k+1}}2.
$$

The $I_1'/I_1$ terms from $q_k$ cancel the corresponding normalization terms from $z_\beta^4$. Since each temporal dot product belongs to $[-1,1]$, $|m|\le1$ is an exact range condition for this true probability-law mean.

Along the unit cycle geodesic, each link has squared speed $1/4$, so the expected second derivative of the raw temporal exponent is $-\beta m$. The raw score has zero mean by conjugation symmetry. Its covariance in the selected direction is therefore

$$
H_{\rm raw}=4\frac{F''(\pi)}{F(\pi)}+\beta m,
$$

and

$$
\frac{\operatorname{Hess}\log\Omega(X,X)}{\beta^2}
=\frac{H_{\rm raw}}{\beta^2}+\frac{2-m}{\beta}.
$$

### Finite quantities actually computed

The code substitutes the finite eigenpair into the preceding full-series formulas. Its outputs are

$$
m_K=\frac{\sum_{k=1}^K b_{k,K}\chi_k(\pi)I_k'(\beta)/I_k(\beta)}{F_K(\pi)}-\frac1\beta,
$$

$$
R_K=4\frac{F_K''(\pi)}{F_K(\pi)}+\beta m_K,\qquad
D_K=4\left[\frac\beta2+\frac{F_K''(\pi)}{F_K(\pi)}\right].
$$

They approximate $m$, $H_{\rm raw}$ and $\operatorname{Hess}\log\Omega(X,X)$, respectively. In exact arithmetic, $D_K$ is also the local Hessian of $\log\Omega_K$ at the endpoint when $F_K(\pi)>0$. The formula for $R_K$ uses the finite eigenfunction equation as an approximation to the full one. It is not an exact raw-score covariance for the untruncated law with tail $\phi_K$: that law, if $\phi_K$ is positive, uses the full normalizer $A\phi_K$ and its omitted-character terms. Nor does this calculation establish a positive conditional law for $A_K$.

The check $|m_K|\le1$ is a diagnostic comparison with the true mean's range. Passing it does not establish positivity of any truncated or reconstructed conditional law. The recorded difference-identity residual checks the arithmetic identity $D_K=R_K+\beta(2-m_K)$; it is not an independent covariance measurement. In the exact model, the vanishing effective score and positive raw score refer to different covariance quantities.

## 4. Observations

Run from the repository root:

```bash
python -B yang-mills/joint-refinement/temporal-score-covariance/fundamental-plaquette/spectral.py
```

| $\beta$ | Precision | Cutoff / basis dimension | Raw-score approximation $R_K/\beta^2$ | Vacuum-Hessian approximation $D_K/\beta^2$ | Mean approximation $m_K$ |
|---:|---:|---:|---:|---:|---:|
| 32 | 160 digits | 141 | 0.468495706958188002710228877596 | 0.507135925405061812172429524823 | 0.763513009700038097209579288742 |
| 64 | 160 digits | 185 | 0.481093174636704291721326081699 | 0.500180393922486031102508309093 | 0.778417965709968679604337446789 |

At $\beta=32$, the scaled eigenvalue was 0.0753859606998296622720258338260; at $\beta=64$, it was 0.0731792514408787117841748897287. Both positive matrix iterations stopped after 92 iterations. Their relative matrix residuals were $2.38353\times10^{-139}$ and $6.48652\times10^{-140}$; their relative Collatz spreads were $1.11721\times10^{-136}$ and $3.88699\times10^{-137}$.

The endpoint sums are cancellation-sensitive. At $\beta=32$, $F_K(\pi)\simeq1.70578\times10^{-11}$ while $F_K(0)\simeq5.32270$. At $\beta=64$, $F_K(\pi)\simeq1.03776\times10^{-24}$ while $F_K(0)\simeq8.85344$. The corresponding decimal losses $\log_{10}(F_K(0)/F_K(\pi))$ are 11.4942 and 24.9310. The working precision and the finite-iteration tolerance leave nominal cancellation margins above 123 and 110 digits, respectively. These margins are precision diagnostics rather than eigenfunction error enclosures.

The single replay used $\beta=64$, 190 digits and cutoff 209. The raw-score approximation $R_K/\beta^2$ changed by $-1.92760\times10^{-137}$, and the vacuum-Hessian approximation $D_K/\beta^2$ by $-1.92077\times10^{-137}$. Its relative matrix residual was $6.81406\times10^{-169}$. No further parameters were run.

The entire calculation took **16.171863 seconds**, including the 8.83968-second replay. Versions: Python 3.12.14, mpmath 1.3.0.

## 5. Tail rule and limits of verification

The recurrence $I_j-I_{j+2}=2(j+1)I_{j+1}/\beta$ gives

$$
\frac{I_{j+1}}{I_j}<\frac{\beta}{2(j+1)}.
$$

For the first omitted index $m$, the ratio of consecutive terms in $k^6q_k$ is at most

$$
 r_m=\left(\frac{\beta}{2(m+1)}\right)^4\left(\frac{m+1}{m}\right)^6.
$$

When $r_m<1$, the code uses $m^6q_m/(1-r_m)$ as a geometric majorant for the remaining sum. It selects a cutoff making this less than $10^{-2\mathrm{dps}-12}$. Cauchy--Schwarz then explains the absolute endpoint-tail scale for character values and second derivatives when coefficient vectors have norm at most one. The matrix compression estimate $2\sqrt{q_{K+1}}+q_{K+1}$ is also recorded. All bounds are evaluated in floating arithmetic; their numerical values are not certified enclosures.

Potential implementation or truncation warnings would include a negative or unstable $F_K(\pi)$, inadequate cancellation margin, $|m_K|>1$, loss of matrix positivity, a substantial precision/cutoff replay change, or a negative $R_K$. None occurred. Passing these checks does not establish global positivity of $\Omega_K$ or a truncated conditional law. The checks also do not supply a rigorous spectral-gap-to-eigenvector error conversion, certify nonlinear ratios at the endpoint, or prove asymptotic lower or upper bounds. No small collection of finite-$\beta$ values establishes an exact limit, including the visually nearby value $1/2$.

## 6. Stronger analytic coefficient and retained algebraic control

### 6.1. Stronger comparison using the full Perron equation

[G4's issue comment](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248507924), posted on 29 November 2026 UTC, supplied the sharper raw-coefficient bracket. The internally reviewed [analytic note](README.md) incorporates the lower coefficient

$$
L=\frac43\sin^2(\pi/5)=\frac{5-\sqrt5}{6}
\simeq0.460655337083368384.
$$

The improvement uses the true full-operator Perron equation. In the scaled notation of Section 1, $Z=A\phi$ gives $\phi=\widetilde W^{\,2}Z/\lambda$, hence $\phi\propto W^2Z$ after dropping a positive scalar depending only on $\beta$. The function $Z$ is increasing in $q=\cos\theta$. Set $\delta=\pi-\theta$, so $q=-\cos\delta$ is increasing on $[0,\pi]$. The actual conditional law is therefore an increasing-likelihood-ratio tilt of the baseline with tail $W^2$, rather than merely of the baseline with tail $W$.

The $W^2$ baseline has phase

$$
\Phi_2(\delta)=4\cos(\delta/4)-\cos\delta,
\qquad
\Phi_2'(\delta)=2\cos(5\delta/8)\sin(3\delta/8).
$$

Its unique global maximizer on $[0,\pi]$ is $\delta_*=4\pi/5$. The increasing fibre-limit function $g(\delta)=\tfrac43\sin^2(\delta/4)$ then gives $g(\delta_*)=L$. Monotone comparison uses only that $Z$ increases in $\delta$; it does not assume that the $\beta$-dependent factor $Z$ is subexponential. The full uniform asymptotic argument, including the upper coefficient $2/3$, belongs to the adjacent analytic note.

This is a stronger asymptotic coefficient for the true-law claim, not a certified error bound or a finite-$\beta$ acceptance criterion for $R_K$ or $D_K$. The finite-Galerkin qualifications in Sections 1–5 remain unchanged. No spectral calculation was rerun for this update.

### 6.2. Retained weaker control from the $W$ baseline

The unchanged `lower_coefficient()` function in [spectral.py](spectral.py), recorded under `analytic_lower_coefficient` in [spectral-results.json](spectral-results.json), computes the older, weaker algebraic control from comparison with $W$ alone. Its baseline phase is $4\cos(\delta/4)-\tfrac12\cos\delta$. Its coefficient

$$
y=\frac43(1-c_*^2),\qquad 4c_*^3-2c_*-1=0,
\quad c_*\in(1/\sqrt2,1),
$$

satisfies $9y^3-24y^2+20y-4=0$ and $c_*=1/(2-3y)$. Direct integer evaluation of the polynomial at consecutive rational points gives

$$
0.289868188410907069041647991168646122601010682160297448296344
<y<
0.289868188410907069041647991168646122601010682160297448296345.
$$

The denominator is $10^{60}$. The exact polynomial numerators at the endpoints have signs minus and plus, and are stored in the JSON. Since $p'(y)=27(y-2/3)(y-10/9)>0$ on $(0,2/3)$, these signs certify an enclosure of the unique algebraic root in that interval. They certify the algebraic enclosure separately from the spectral diagnostics. This remains a valid weaker comparison control. It is superseded as the reported analytic lower coefficient by $L=(5-\sqrt5)/6$ above; the script and result were preserved to retain the original numerical record. The full comparison argument is in the adjacent [analytic note](README.md). The numerical value of $c_*$ is 0.884646177119315707620204732168.

## 7. Record and sources

The complete floating record is [spectral-results.json](spectral-results.json); its source is [spectral.py](spectral.py). The script accepts a fresh `--output PATH` and refuses to overwrite an existing result.

External primary-source context and its limitations are recorded separately in [sources.md](sources.md). The spectral derivation above is direct and does not assume that the transfer vacuum is a heat kernel.

The final source was run once after integration, with the same two parameters and single replay. Its scientific outputs match the earlier scratch record exactly, excluding elapsed times and provenance. Both exact algebraic enclosure checks use explicit exceptions and remain active under Python optimization.

For a replay, select a fresh output path because the default adjacent result already exists:

```bash
python -B yang-mills/joint-refinement/temporal-score-covariance/fundamental-plaquette/spectral.py --output /tmp/fundamental-spectral-review.json
```

Source SHA256: `d48d11b4961b7fad08f80a5a00f2cabd8a4b9a829ed71352f6e27e7b09931196`.

Result SHA256: `5c5bc1bf444b808a038e9fdad01aedeccac4245bd7e6959c27ee93ed3105344c`.
