# Independent internal review of the spin determinant's logarithmic domain

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** B4 internal child `/root/a4_response_continuation`, distinct from the drafting child but in the same model family.  
**Date:** 29 November 2026.  
**Disposition:** Pass for the exact, spin-only, extended-real theorem under its stated small-amplitude and small-slope assumptions. No required mathematical correction was found. This review supplies no scalar-plus-spin action outside the common finite domain and no physical-transfer conclusion.

## 1. Exact artifact and source scope

The complete proposed proof was read at:

`research/b4-after68/a4-gauge/spin-logarithmic-domain.md`

- **12,124 bytes**.
- **SHA-256:** `06dad3867d7ae10ca56bfa31c4d7ed597eccb4dee1fa4fee6cf0e4647f4d5210`.
- **Git blob of these bytes:** `240d1a1425295a9e578bd3d84bf666a9b0cab672`.

The complete prerequisite [A4 GAUGE_GAUSSIAN_FREQUENCY.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1af8c10378dc024626e0dae6d8cfd2578dfae5cd/yang-mills/joint-refinement/physical-time-spectrum/GAUGE_GAUSSIAN_FREQUENCY.md) was read at commit `1af8c10378dc024626e0dae6d8cfd2578dfae5cd`: 16,693 bytes, Git blob `6632de261812679093540ee253b66b1f5b287591`, SHA-256 `9c6d88baccf5cd4f9c6b8a76d141c526cd0b84766922c06c1197479e7fd5b325`.

The bounded additional source was [B4 background-gauge.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c9c2023e6db6befcb9d37b1c495e32aa0ad30ab3/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/renormalized-paths/background-gauge.md), lines 1–125, at commit `c9c2023e6db6befcb9d37b1c495e32aa0ad30ab3`, full-source Git blob `7d3ce02811d84696a4c9f9053c57d3c71928450a`. This covers the operator convention, constant Lorentz diagonalization, determinant weights, charged-label counting, Green kernel and individual spin coefficient. The bounded snapshot is 7,121 bytes with SHA-256 `a92774c544c8acefb264c1e19de1cff0605d0ff797fc15cc3e32adf5151382b7`. A complete read of that B4 file is not claimed by this reviewer.

No new external primary-paper review was needed for this self-contained continuation of a declared operator. The external gauge-operator interpretation is not freshly certified here. No scientific programs, numerical controls, pilot/production arrays, formal builds, Qwen prompts, or peer-branch edits were used. Source retrieval, exact text copies and hashes were mechanical provenance operations. This is analytical review within one model family, not external or formal certification.

## 2. The nonsmooth operators and real logarithms are well defined

The assumptions keep the Lipschitz representative of $\alpha$ strictly inside the stated Cartan chart. For $m=\|n\|_\infty\ge2$,
$$
\omega_r(t)\ge e(m-1/2)\ge3em/4.
$$
The multiplication potential is bounded at every fixed spatial label. The weak derivative $f=\alpha'$ is an essentially bounded real multiplier. Consequently $A_r$ and $A_r\pm v_r$ have the common periodic $H^2$ domain even though no second derivative of $\alpha$ is assumed.

The operator bound is
$$
\|A_r^{-1/2}v_rA_r^{-1/2}\|
\le\frac{2ed}{e^2(m-1/2)^2}
\le\frac1{18}.
$$
The last constant is attained in this bound at the smallest shell and maximal allowed slope; no hidden temporal-frequency dependence enters it. Thus $A_r\pm v_r\ge(17/18)A_r>0$ in quadratic-form order.

On the one-dimensional compact time circle, $A_r^{-1/2}$ is Hilbert–Schmidt. Sandwiching the bounded real multiplier $v_r$ therefore gives a self-adjoint trace-class $X_r$. The convergent trace-log series for $I-X_r^2$ is real and trace class. The two relative determinant factors $I+X_r$ and $I-X_r$ commute with each other, so the exact spin identity does not assume that the time operator and its potential commute.

## 3. Uniform nonlinear remainder without an extra derivative

The multiplication difference $A_r-A_{r,0}$ and the lower bound for $A_{r,0}$ give
$$
\|G_0^{1/2}(A_r-A_{r,0})G_0^{1/2}\|\le3\eta/m<1/2.
$$
The stated numerical constant is safe throughout the small chart: $\eta\le1/8$, while $|n+\sigma ae_1|\ge m-1/2$. Resolvent inversion then gives a bounded positive $S$ with $\|S-I\|\le C\eta/m$.

For the constant-frequency Green function, the mass of its squared kernel is bounded by $C_{L,T}\omega^{-3}$ on the hard set. Young's convolution inequality gives
$$
0\le\operatorname{Tr}X_0^2\le CE/m^3.
$$
The pointwise integrand need not be nonnegative when the derivative changes sign. Its total nonnegativity instead follows from the self-adjoint Hilbert–Schmidt operator $X_0$, as the proof correctly states.

Write $S=I+Y$. Cyclicity gives
$$
\operatorname{Tr}(SX_0SX_0)-\operatorname{Tr}X_0^2
=2\operatorname{Tr}(YX_0^2)+\operatorname{Tr}(YX_0YX_0).
$$
The first term is bounded by $2\|Y\|\operatorname{Tr}X_0^2$, and Hilbert–Schmidt Cauchy–Schwarz bounds the second by $\|Y\|^2\operatorname{Tr}X_0^2$. This verifies the per-label $C\eta E/m^4$ error with no derivative of $f$.

The logarithm remainder starts with the fourth power of $X_r$. Bounding all higher even powers by its operator norm gives $C\|X_r\|^2\operatorname{Tr}X_r^2\le Cd^2E/m^7$. A shell has $48m^2+4$ displayed charged labels, so the two absolute error series are dominated by constant multiples of $\eta E\sum m^{-2}$ and $d^2E\sum m^{-5}$. This proves convergence of $R_M$ and the uniform bound in equation (13). It is stronger than merely bounding each cutoff error; the existence of its finite limit is supplied.

Every estimate used here requires only bounded multiplication potentials, $f\in L^2\cap L^\infty$, and the stated resolvent identities. Extending to $W^{1,\infty}$ does not introduce an unproved passage through smooth approximations or a frequency-dependent $C^2$ bound.

## 4. Fourier normalization and the missing zero mode

The squared periodic Green kernel consists of two exponential terms and one constant cross term. For each nonzero temporal Fourier mode, direct integration gives
$$
\widehat{G_\omega^2}(\nu_j)
=\frac{\coth(\omega T/2)}{\omega(4\omega^2+\nu_j^2)}
$$
with the unnormalized Fourier integral used by the source. The exceptional constant cross term has zero coefficient at these modes. The weak derivative of a periodic Lipschitz function has zero mean, so the exceptional zero-frequency coefficient never occurs.

With $E_j=T\nu_j^2|\widehat\alpha_j|^2$, Parseval gives
$$
-\frac12\operatorname{Tr}(G_0v_rG_0v_r)
=-\sum_{j\ne0}E_j\frac{e^2}{2\omega_{r,0}^3}
\frac{4\omega_{r,0}^2}{4\omega_{r,0}^2+\nu_j^2}
\coth(\omega_{r,0}T/2).
$$
The factor $4e^2$ from $|\widehat v_j|^2$ and the overall factor $-1/2$ are both present. The two temporal signs of a real cosine are already contained in $E=\sum_{j\ne0}E_j$; no additional factor of two is needed. The charged spatial labels agree with A4 and the bounded B4 source, with no extra field-copy or reality factor.

This Parseval identity is valid for $f\in L^2$, not just for a finite Fourier polynomial. The convolution operator has an integrable kernel, and the sums at every fixed spatial cutoff are absolutely finite because $E<\infty$ and their coefficients are bounded.

## 5. Spatial finite part and a frequency-uniform symbol

For each displayed spatial label,
$$
b_{n,\sigma}=\frac{L}{4\pi}|n+\sigma ae_1|^{-3}.
$$
The angular integral of the homogeneous kernel is $4\pi$ and there are two charge labels, yielding $2L\log M$. Unit-cell comparison has an absolutely summable $O(m^{-4})$ error per label. The bounded shift changes only another summable tail. The cubic integral has the same logarithmic coefficient with a fixed geometry-dependent finite part. These observations justify the actual convergence of $B_M$, not merely an $O(1)$ bound.

For the symbol, put $q=L|\nu_j|$ and, when $q\ge2$, $R=\lceil q\rceil$. The unweighted shell mass is $O(m^{-1})$. Replacing $w_{j,r}$ by one below $R$ loses at most
$$
\frac{C}{q^2}\sum_{m\le R}m=O(1),
$$
and the weighted tail above $R$ is at most
$$
Cq^2\sum_{m>R}m^{-3}=O(1).
$$
The constants are independent of $j$. Hence $S_j=2L\log R+O(1)$, which is the stated $2L\log(1+q)+O(1)$ estimate. For $q<2$, the finite shell below $R=2$ is bounded by its total mass and the remaining tail by the same $q^2m^{-3}$ estimate. This explicitly keeps the bound uniform even at the small-frequency end.

The thermal correction has a uniformly summable majorant because $\chi_r=\coth(\omega_{r,0}T/2)-1$ decays exponentially in the spatial shell. Multiplying by the shell mass $O(m^{-1})$ still gives a finite sum. There is no dependence of this majorant on the temporal Fourier mode.

## 6. The extended-real limit and its exact domain

At every finite spatial cutoff, separating the counterterm produces equation (18) with no undefined terms. Its four pieces have the following limiting behavior:

- $-B_ME$ converges finitely because the spatial finite part converges and $E<\infty$.
- The nonlinear remainder $R_M$ converges absolutely by the shell estimates above.
- The thermal sum converges to a finite number by its uniform majorant times $\sum_jE_j=E$.
- The positive sum $\sum_jE_jS_{M,j}$ increases with $M$, so monotone convergence applies and permits the value $+\infty$.

The uniform estimate $|S_j-2L\log(1+L|\nu_j|)|\le C$ has a summable error after multiplication by $E_j$. It follows that the positive limiting sum is finite exactly when $\mathcal Q_L(\alpha)$ is finite. If it is infinite, all other terms have finite limits, so the whole sequence tends to $+\infty$. This proves the stated extended-real existence, rather than just a lower bound on a liminf.

In the finite case, the bounded spatial-symbol correction, the finite thermal term and the nonlinear remainder give precisely the claimed $C_0E+C_1(\eta+d^2)E$ estimate. No positive and negative infinite quantities are subtracted anywhere in this argument.

## 7. Limits of the conclusion

The uniformity is over the Fourier modes and the stated path class. It does not assert a uniform rate of spatial-cutoff convergence over arbitrary cutoff-dependent paths. The theorem takes the spatial limit of each specified path.

The finite-domain identification concerns only the additional spin determinant with its declared spatial finite part. The separate scalar finite part is not defined here on every such nonsmooth path, and its possible negative infinity cannot be combined with this positive infinity. The small derivative-supremum condition is essential to the positivity estimate and is not implied by strong $H^1$ convergence.

The result does not provide a local Gauss-law projection, a physical heat trace, a reflection-positive evolution, a rough-background path measure, an interacting Wilson estimate, or a Yang–Mills mass gap. Within the operator problem actually stated, the extension from one cosine to arbitrary frequency mixtures and the exact logarithmic domain are established by the displayed estimates.
