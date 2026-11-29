# Prescribed cycle action: true-vacuum Galerkin diagnostics

**Author:** Kirtus Justus, with ChatGPT assistance.

**Date:** 28 November 2026, America/Vancouver. Computations recorded on 29 November 2026 UTC.

This note records a deterministic Galerkin computation for the **true Perron vacuum** of the prescribed action $W_\beta(\theta)=\exp(\beta\cos^2\theta)$ on a four-link SU(2) cycle. The prescribed transfer was approximated in an exact reflection sector and checked in two independent representations. The bounded runs at $\beta=64$ and $\beta=128$ give the normalized effective information values recorded below. They are floating diagnostics, with no certified quadrature or asymptotic error bounds.

## 1. Physical reduction and the exact reflection sector

The product-Haar holonomy of a finite cycle has Haar law. Vertex-gauge-invariant functions are class functions of that holonomy, so the physical Hilbert space is

$$
L^2([0,\pi],d\mu),\qquad d\mu(\theta)=\frac2\pi\sin^2\theta\,d\theta.
$$

The characters $\chi_k(\theta)=\sin(k\theta)/\sin\theta$, $k\ge1$, form an orthonormal basis. With $n=4$ and $q_k=(I_k(\beta)/I_1(\beta))^n$, the gauge-integrated temporal operator $A$ has kernel

$$
a_\beta(\alpha,\theta)=\sum_{k\ge1}q_k\chi_k(\alpha)\chi_k(\theta).
$$

The factors $k$ in the central convolution expansion cancel under the final conjugation integral; there is no additional dimension factor in this kernel. Its eigenvalues are $q_k$.

The prescribed transfer is $T=WAW$. The reflection $R:\theta\mapsto\pi-\theta$ commutes with $T$, and its strictly positive Perron eigenfunction $\Omega$ is reflection-even by uniqueness. Since $\chi_k(\pi-\theta)=(-1)^{k+1}\chi_k(\theta)$, the vacuum belongs exactly to the **odd-k character sector**. Solving only that sector prevents a numerically chosen one-well vector when the full even/odd spectral splitting becomes very small.

This restriction applies to the vacuum solve, not the score derivative. At $\alpha=\pi/2$ the kernel value uses odd k, whereas its alpha derivative uses **even k**, with $\chi'_k(\pi/2)=k(-1)^{k/2}$. Omitting those terms would falsely give zero information.

## 2. An exact one-dimensional Galerkin matrix

Remove the irrelevant scalar $e^\beta$ from $W$ and write

$$
\widetilde W=e^{\beta(\cos^2\theta-1)}\le1,\qquad
\widetilde T=\widetilde W A\widetilde W.
$$

The vacuum is unchanged. The nonzero eigenvalues of $\widetilde T$ equal those of $B=A^{1/2}\widetilde W^2A^{1/2}$. For odd $k,l$ its matrix entries are exactly

$$
B_{kl}=\sqrt{q_kq_l}\,e^{-\beta}
\left[I_{|k-l|/2}(\beta)-I_{(k+l)/2}(\beta)\right].
$$

To check the factor, $\widetilde W^2=e^{-\beta}\exp(\beta\cos(2\theta))$, while the class measure cancels the sine denominators of $\chi_k\chi_l$. The product-to-sum identity then gives the difference of two Bessel coefficients above. Every entry is positive; it is also a Gram matrix and hence positive semidefinite.

For a normalized eigenvector $v$ of its finite odd-character compression with eigenvalue $\lambda_K$, define

$$
F_K(\theta)=\sum_{k\le K,\ k\text{ odd}}\sqrt{q_k}\,v_k\chi_k(\theta),\qquad
\Omega_K=\lambda_K^{-1/2}\widetilde W F_K.
$$

The continuous $L^2$ norm of $\Omega_K$ is one, by the defining Gram integral. It is an approximate vacuum, not an exact eigenfunction of the untruncated operator. The actual tail approximation is

$$
\phi_K=\widetilde W\Omega_K
=\lambda_K^{-1/2}\widetilde W^2F_K.
$$

This tail is computed from the prescribed transfer. It is never replaced by $\exp(\beta c\cos^2\theta)$. The common scalar $\lambda_K^{-1/2}$ cancels in conditional moments.

## 3. Score evaluation without endpoint divisions

At $\alpha=\pi/2$ set

$$
S(\theta)=\sum_{k\text{ odd}}q_k(-1)^{(k-1)/2}\sin(k\theta),\quad
D(\theta)=\sum_{k\text{ even}}q_k k(-1)^{k/2}\sin(k\theta),\quad
U_K(\theta)=\sum_{k\le K,\ k\text{ odd}}\sqrt{q_k}v_k\sin(k\theta).
$$

Then $a=S/\sin\theta$, $\partial_\alpha a=D/\sin\theta$, and $F_K=U_K/\sin\theta$. The full score mean vanishes by reflection. On $[0,\pi/2]$, constants cancel and

$$
\frac{H_{\rm eff}}{\beta^2}
=\frac n{\beta^2}
\frac{\int \widetilde W^2U_K D^2/S\,d\theta}
{\int\widetilde W^2U_K S\,d\theta}.
$$

The prefactor $n$ is the unit-horizontal metric conversion: a holonomy-angle increment distributed over $n$ aligned links has squared product-round length $(d\alpha)^2/n$.

The vacuum norm provides a separate quadrature check:

$$
\|\Omega_K\|^2
=\frac4{\pi\lambda_K}\int_0^{\pi/2}\widetilde W^2U_K^2\,d\theta=1.
$$

## 4. Bounded computation and verification

The bounded computation used $\beta=64$ and $\beta=128$ at two interior midpoint resolutions on the half interval, using mpmath. It constructed the Bessel Gram matrix directly and solved its positive Perron vector by normalized power iteration, checking the finite-matrix residual and the Collatz ratios. A second cutoff/precision solve at $\beta=128$ checked truncation and precision effects separately from the resolution comparison.

Kernel coefficients use sufficient extra precision for cancellation at $\alpha=\pi/2$. The spectral tail of $q_k$ decreases rapidly at these finite parameters. Because multiplication by $\widetilde W^2$ has operator norm at most one, the full matrix compression error has the crude analytic estimate

$$
\|B-P_KBP_K\|\le2\sqrt{q_{k_*}}+q_{k_*},
$$

where $k_*$ is the first omitted odd index. Numerical evaluation of this expression is a diagnostic unless enclosed with rigorous arithmetic. Finite residuals, resolution agreement and increased precision do not certify the continuum of values or a uniform $\beta$ limit.

The internally reviewed analytic theorem in the adjacent [README](README.md) gives the asymptotic lower bound $4\sin^2(\pi/9)$. This is a liminf statement, not a finite-beta acceptance criterion. All finite outputs are diagnostics. The present action is prescribed and gauge invariant but differs from the fundamental Wilson spatial action; this calculation does not establish or refute the Wilson mass-gap premises.

## 5. Executed runs and finite-parameter observations

Run from the repository root:

```bash
python -B yang-mills/joint-refinement/temporal-score-covariance/prescribed-spatial-weight/spectral.py
python -B yang-mills/joint-refinement/temporal-score-covariance/prescribed-spatial-weight/spectral-residual.py
```

Both completed successfully. The main record reports 1.809174 seconds total, including the higher precision/cutoff replay; the separate transfer-action check took 0.714814 seconds. Python was 3.12.14 and mpmath was 1.3.0. No Monte Carlo, additional parameter values, or Wilson-action data were used.

| $\beta$ | Decimal precision | Character cutoff $K$ | Odd-sector dimension | $H_{\rm eff}/\beta^2$, 256 half-interval nodes | Absolute change from 128 nodes | Finite-matrix relative residual |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | 80 | 88 | 44 | 0.492687134924854255320551528711 | 1.3987051e-30 | 1.5031943e-58 |
| 128 | 80 | 122 | 61 | 0.509410802355778320183710766437 | 3.1928445e-18 | 1.1257507e-58 |

The corresponding scaled transfer eigenvalues were 0.0135668100062067281364328326907 and 0.0133588126529028637872041477558. Both positive matrix iterations met their residual and Collatz-spread conditions after 24 iterations. The relative Collatz spreads were 2.89946e-56 and 2.22162e-56, respectively. At the finest quadrature resolutions the vacuum norm errors were 1.47591e-80 and 1.89760e-80. Sampled values of the kernel and recovered tail were positive at every evaluated node.

The $\beta=128$ replay used 110 decimal digits, cutoff $K=146$, 73 odd characters and 256 half-interval quadrature nodes. It took 36 positive iterations. Its $H_{\rm eff}/\beta^2$ differed from the base fine-resolution result by -2.9926647e-61; its finite-matrix relative residual was 1.05542e-88. This replay checks precision and truncation effects at a fixed quadrature resolution. It does not remove the separate quadrature uncertainty indicated by the 128-versus-256-node comparison. The displayed digits are floating output, not all certified correct digits.

The first omitted-band residual norms were 8.79295e-56 and 8.17258e-56 at $\beta=64$ and $\beta=128$. The compression-norm majorants from Section 4 evaluated to 1.41355e-48 and 9.78342e-49. Those latter values bound the operator compression analytically if their arithmetic is enclosed; here they were only evaluated in floating arithmetic and do not by themselves give a nonlinear score-moment error bound.

The full mean score is zero by the enforced reflection symmetry. It is explicitly marked as an identity, not reported as an independently passed numerical test.

## 6. A separate transfer-action representation check

[spectral-residual.py](spectral-residual.py) obtains the same $\beta=128$ finite Galerkin eigenpair, but then applies $\widetilde W A_K\widetilde W$ using the literal class-Haar weights and character kernel, instead of the Bessel Gram-matrix entries. At half-interval midpoint nodes $\theta_j$ it uses

$$
 w_j=\frac2N\sin^2\theta_j,\qquad
 m_k=\sum_j w_j\chi_k(\theta_j)\widetilde W_j\Omega_j,
$$

and evaluates

$$
 (\widetilde T_K\Omega)_i
 =\widetilde W_i\sum_{k\le K,\ k\text{ odd}}q_k\chi_k(\theta_i)m_k.
$$

At $\beta=128$, 80 decimal digits, $K=122$ and $N=256$ it found:

| Quantity | Observed value |
|---|---:|
| Relative weighted transfer-action residual | 6.3135689e-60 |
| Relative Rayleigh quotient difference | 1.6867517e-80 |
| Absolute vacuum norm error | 1.6867517e-80 |

All three met the 1e-25 practical threshold stated in the checker. That threshold was selected for this representation check after the preceding Galerkin exploration; it is a regression tolerance, not a rigorous error budget. This check catches a mismatch in action factors, Haar normalization or recovery of $\Omega$ from the Gram eigenvector. It uses the same fitted eigenpair, so it is a different representation check rather than a completely independent eigenvalue solver.

## 7. Cutoff rule, result scope and reproducibility

The character cutoff uses the positive Bessel recurrence estimate

$$
\frac{I_{j+1}(\beta)}{I_j(\beta)}<\frac{\beta}{2(j+1)}.
$$

For a first omitted index $m$ with $r=(\beta/[2(m+1)])^4<1$, $q_{m+\ell}\le q_mr^\ell$. The resulting geometric sum for $\sum_{k\ge m}k^2q_k$ is compared with $10^{-\mathrm{dps}-12}$. The $k^2$ factor controls the kernel and the $\alpha$ derivative at the specific frozen point $\alpha=\pi/2$ because $|\chi_k(\theta)|\le k$ and $|\chi'_k(\pi/2)|\le k$. The same derivative majorant is not asserted at arbitrary $\alpha$; a general-angle estimate needs a larger polynomial factor. This is an analytic cutoff design whose bound is evaluated in floating arithmetic, without interval certification.

The two finite values are compatible with the internally reviewed analytic theorem in the adjacent [README](README.md),

$$
\liminf_{\beta\to\infty}H_{\rm eff}/\beta^2
\ge4\sin^2(\pi/9)\simeq0.4679111137620439296.
$$

The script does not prove that bound, identify the exact limiting constant, or assert a finite-beta inequality. What it establishes computationally is that a prescribed, gauge-invariant $W$ produces these positive effective-score diagnostics when the tail is recovered from its own approximate Perron vacuum. The action $W=\exp(\beta\cos^2\theta)$ differs from the fundamental Wilson spatial weight, so these results do not settle the corresponding Wilson-vacuum predicate or any Yang--Mills mass-gap claim.

The final [spectral record](spectral-results.json) and [transfer-action record](spectral-residual-results.json) contain every reported residual, cutoff, precision, elapsed time, source digest and computation timestamp. After renaming the source files and updating metadata, both programs were run once. Their scientific outputs match the earlier scratch records exactly, excluding timings and provenance fields. Source and result SHA256 values are:

- [`spectral.py`](spectral.py): `c61aad563f1fb35118b5c8bdaf2d93474ee75116ffcbdc5a1d0940a16e3e4fce`.

- [`spectral-results.json`](spectral-results.json): `89e6da8ed338fb3bc0f5d50b51a5dd09a67583870dcac19d6b34896179d10f9a`.

- [`spectral-residual.py`](spectral-residual.py): `3f2c95b3ac79d882aa480a3c358b5fd8d61237f515496a93d3db05ce0d63f59b`.

- [`spectral-residual-results.json`](spectral-residual-results.json): `cc47a60f5bfb4087c59db9040857738e021826e2f7b2aab2d8b1506afd0fa670`.

Both programs accept `--output PATH` and refuse to overwrite an existing result. Their default output paths are adjacent to the source files. For an independent replay, choose fresh paths, for example:

```bash
python -B yang-mills/joint-refinement/temporal-score-covariance/prescribed-spatial-weight/spectral.py --output /tmp/prescribed-spectral-review.json
python -B yang-mills/joint-refinement/temporal-score-covariance/prescribed-spatial-weight/spectral-residual.py --output /tmp/prescribed-spectral-residual-review.json
```

The only nonstandard Python dependency is `mpmath`. The recorded calculations used the versions stated above. The source documents the difference between exact symmetry identities, analytic bounds evaluated in floating arithmetic, and empirical regression tolerances.
