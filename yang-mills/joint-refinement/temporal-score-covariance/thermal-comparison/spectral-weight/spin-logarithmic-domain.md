# The logarithmic Fourier domain of the renormalized spin determinant

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Prepared for:** Director B4, by an internal same-model-family specialist.  
**Date:** 29 November 2026.  
**Status:** analytical continuation of the exactly specified spin factor in [A4 PR67](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1af8c10378dc024626e0dae6d8cfd2578dfae5cd/yang-mills/joint-refinement/physical-time-spectrum/GAUGE_GAUSSIAN_FREQUENCY.md). No scientific program, numerical control, formal build, or external model prompt was used.

This theorem concerns the extra vector-curvature spin determinant alone. It does not sum an infinite scalar contribution against an infinite spin contribution, and does not define the full renormalized gauge action on nonsmooth backgrounds. Its positive extended-real limit is not a physical transfer or Yang–Mills construction.

## 1. Definitions and theorem

Fix $L,T>0$, $e=2\pi/L$, and $a\in(0,1/2)$. Fix
$$
0<\varepsilon_0\le\frac12\min(a,1/2-a),
\qquad
0<\delta_0\le e/16.
$$
Let $\alpha$ be a real periodic $W^{1,\infty}$ function on the time circle of length $T$, using its Lipschitz representative, and assume
$$
\eta:=\|\alpha-a\|_\infty\le\varepsilon_0,
\qquad
d:=\|\alpha'\|_\infty\le\delta_0.
\tag{1}
$$
No condition on the mean of $\alpha-a$ is needed. Its weak derivative $f=\alpha'$ has zero mean. Put
$$
E=\int_0^T|f(t)|^2dt.
$$

For each displayed charged label $r=(n,\sigma)$, with $n\in\mathbb Z^3$, $m=\|n\|_\infty\ge2$, and $\sigma=\pm1$, define
$$
\omega_r(t)=e|n+\sigma\alpha(t)e_1|,
\quad
A_r=-\partial_t^2+\omega_r(t)^2,
\quad
v_r(t)=2\sigma e f(t),
$$
$$
\omega_{r,0}=e|n+\sigma a e_1|,
\quad
A_{r,0}=-\partial_t^2+\omega_{r,0}^2.
\tag{2}
$$
All operators have periodic $H^2$ domain. Their potentials are bounded at each fixed spatial label, even when $f$ is only essentially bounded. The sum below includes every displayed momentum and both charges, with no extra reality or field-copy factor.

Set
$$
X_r=A_r^{-1/2}v_rA_r^{-1/2},
\qquad
\Delta_r[\alpha]=\frac12\operatorname{Tr}\log(I-X_r^2),
$$
$$
\Delta_M[\alpha]=\sum_{\substack{2\le\|n\|_\infty\le M\\\sigma=\pm1}}\Delta_r[\alpha].
\tag{3}
$$
Section 2 verifies that these trace-class logarithms are real and well defined.

Use Fourier conventions
$$
\nu_j=\frac{2\pi j}{T},
\qquad
\widehat\alpha_j=\frac1T\int_0^T\alpha(t)e^{-i\nu_jt}\,dt,
\qquad
E_j=T\nu_j^2|\widehat\alpha_j|^2.
$$
Thus $E=\sum_{j\ne0}E_j$. Define the possibly infinite logarithmic energy
$$
\mathcal Q_L(\alpha)=
\sum_{j\ne0}E_j\log(1+L|\nu_j|)\in[0,+\infty].
\tag{4}
$$

**Theorem.** The limit
$$
\Delta_{\rm ren}[\alpha]
=\lim_{M\to\infty}\left[\Delta_M[\alpha]+2LE\log M\right]
\tag{5}
$$
exists in $\mathbb R\cup\{+\infty\}$ for every path satisfying (1). It is finite if and only if $\mathcal Q_L(\alpha)<\infty$.

When it is finite, there are constants $C_0,C_1<\infty$, depending only on $a,L,T,\varepsilon_0,\delta_0$, such that
$$
\boxed{\left|\Delta_{\rm ren}[\alpha]-2L\mathcal Q_L(\alpha)\right|
\le C_0E+C_1(\eta+d^2)E.}
\tag{6}
$$
The constants are uniform over every such path, over the spatial cutoff, and over all its temporal Fourier frequencies. In particular, the right side is bounded by $CE$ for a fixed $C$ depending only on those fixed parameters. If $\mathcal Q_L(\alpha)=+\infty$, the sequence in (5) tends to $+\infty$.

For a single cosine, (6) reduces to A4's spin-only result
$$
\Delta_{\rm ren}[a+\varepsilon\cos\nu t]
=2LE\log(1+L|\nu|)+O(E).
$$
The new statement treats arbitrary temporal frequency mixtures and identifies the exact extended-real domain of this spin finite part inside the specified small-slope class.

## 2. Positivity and a uniformly summable nonlinear remainder

The hard frequencies obey
$$
\omega_r(t)\ge e(m-1/2)\ge3em/4.
$$
Since $|v_r|\le2ed$ and $d\le e/16$,
$$
\|X_r\|\le\frac{2ed}{e^2(m-1/2)^2}\le\frac1{18}.
\tag{7}
$$
Thus $A_r\pm v_r\ge(17/18)A_r>0$. On the time circle, $A_r^{-1/2}$ is Hilbert–Schmidt, so $X_r$ is trace class. Equation (3) is the real logarithm of a strictly positive trace-class perturbation of the identity. It equals one half of the sum of the two relative log determinants for $A_r+v_r$ and $A_r-v_r$, each relative to $A_r$. No smoothness of $v_r$ is used.

Write
$$
G_0=A_{r,0}^{-1},
\quad
X_0=G_0^{1/2}v_rG_0^{1/2}.
$$
The bounded multiplication difference is
$$
A_r-A_{r,0}
=2e^2\sigma(n_1+\sigma a)(\alpha-a)
  +e^2(\alpha-a)^2.
$$
Consequently
$$
\|G_0^{1/2}(A_r-A_{r,0})G_0^{1/2}\|
\le3\eta/m<1/2.
$$
With $S=(I+G_0^{1/2}(A_r-A_{r,0})G_0^{1/2})^{-1}$,
$$
A_r^{-1}=G_0^{1/2}SG_0^{1/2},
\qquad
\|S\|\le C,\quad \|S-I\|\le C\eta/m.
\tag{8}
$$

The constant-frequency Green kernel is
$$
G_\omega(s)=
\frac{e^{-\omega s}+e^{-\omega(T-s)}}
     {2\omega(1-e^{-\omega T})},
\qquad 0\le s\le T.
\tag{9}
$$
Its squared-kernel mass is at most $C_{L,T}\omega^{-3}$ on the hard set. The convolution inequality gives
$$
0\le\operatorname{Tr}X_0^2
=\int_0^T\!\!\int_0^T v_r(t)v_r(s)G_{\omega_{r,0}}(t-s)^2\,dt\,ds
\le CE/m^3.
\tag{10}
$$
The double integral is absolutely defined for the bounded measurable $v_r$. Its nonnegativity follows from the self-adjoint Hilbert–Schmidt operator $X_0$.

Cyclicity of trace-class products gives
$$
\operatorname{Tr}X_r^2=\operatorname{Tr}(SX_0SX_0).
$$
Expanding $S=I+(S-I)$ and applying Hilbert–Schmidt Cauchy–Schwarz yields
$$
|\operatorname{Tr}X_r^2-\operatorname{Tr}X_0^2|
\le C\eta E/m^4.
\tag{11}
$$
The absolutely convergent logarithm series and (7) yield
$$
\left|\Delta_r+\frac12\operatorname{Tr}X_r^2\right|
\le C\|X_r\|^2\operatorname{Tr}X_r^2
\le Cd^2E/m^7.
\tag{12}
$$
Hence, with
$$
R_M=\Delta_M+\frac12\sum_{r:m\le M}\operatorname{Tr}X_{r,0}^2,
$$
the series defining $R_M$ converges absolutely as $M\to\infty$, and
$$
|R_\infty|\le C_1(\eta+d^2)E.
\tag{13}
$$
Indeed each shell has $O(m^2)$ displayed labels, while the two error bounds are $C\eta E/m^4$ and $Cd^2E/m^7$ per label.

This also explains why the smooth-path argument extends directly to (1): its estimates use bounded multiplication potentials, $f\in L^\infty\cap L^2$, and resolvent identities, but never $f'$ or a $C^2$ norm. An appeal to smooth approximation is unnecessary.

## 3. Exact Fourier representation

For every nonzero temporal frequency,
$$
\int_0^T G_\omega(s)^2e^{-i\nu_js}\,ds
=\frac{\coth(\omega T/2)}
       {\omega(4\omega^2+\nu_j^2)}.
\tag{14}
$$
Squaring (9) gives two decaying exponential terms and a constant cross term. The cross term has zero coefficient for $j\ne0$; integrating the other terms gives (14). The derivative $f$ has zero mean, so the exceptional zero-frequency coefficient never enters.

Parseval for the bounded convolution operator with kernel $G_\omega^2$ gives
$$
-\frac12\operatorname{Tr}(G_0v_rG_0v_r)
=-\sum_{j\ne0}E_j b_r(1-w_{j,r})(1+\chi_r),
\tag{15}
$$
where
$$
b_r=\frac{e^2}{2\omega_{r,0}^3}
=\frac{L}{4\pi}|n+\sigma a e_1|^{-3},
\quad
w_{j,r}=\frac{\nu_j^2}{4\omega_{r,0}^2+\nu_j^2},
\quad
\chi_r=\coth(\omega_{r,0}T/2)-1.
\tag{16}
$$
There is no extra factor for the two Fourier signs of a real path: both are already present in $E=\sum_{j\ne0}E_j$. In particular a real cosine has $E_{k}+E_{-k}=T\varepsilon^2\nu_k^2/2$.

The homogeneous spatial sum satisfies
$$
B_M:=\sum_{r:m\le M}b_r-2L\log M
\longrightarrow B_{\rm spin}(a)\in\mathbb R.
\tag{17}
$$
The coefficient is two charge labels times $L/(4\pi)$ times angular integral $4\pi$. Cell-comparison errors and changes caused by the bounded shift are absolutely summable, with per-label order $m^{-4}$. Thus $B_M$ is uniformly bounded.

Define
$$
S_{M,j}=\sum_{r:m\le M}b_rw_{j,r},
\qquad
H_{M,j}=\sum_{r:m\le M}b_r(1-w_{j,r})\chi_r.
$$
Substituting (15) and separating the counterterm gives the exact identity
$$
\Delta_M+2LE\log M
=-B_ME+\sum_{j\ne0}E_jS_{M,j}
 -\sum_{j\ne0}E_jH_{M,j}+R_M.
\tag{18}
$$
All series in (18) are finite at fixed spatial cutoff. Every summand defining $S_{M,j}$ and $H_{M,j}$ is nonnegative.

The thermal part is harmless:
$$
0\le H_{M,j}\le\sum_r b_r\chi_r=:C_{\rm th}<\infty,
\tag{19}
$$
uniformly in $M,j$. The exponential decay of $\chi_r$ dominates the three-dimensional shell count.

## 4. Uniform spatial symbol bound

For each $j\ne0$,
$$
S_j:=\sum_r b_rw_{j,r}<\infty.
$$
At large spatial shell, $w_{j,r}\le C(L|\nu_j|/m)^2$, so the tail converges.

There is a constant $C_{\rm sym}$ depending only on $a,L,T$ such that
$$
\boxed{|S_j-2L\log(1+L|\nu_j|)|\le C_{\rm sym}}
\qquad(j\ne0).
\tag{20}
$$
For $L|\nu_j|\ge2$, put $R=\lceil L|\nu_j|\rceil$. Below $R$,
$$
1-w_{j,r}\le C(m/(L|\nu_j|))^2,
$$
and a shell has total $b$-mass at most $C/m$. The resulting deficit from replacing $w$ by one is at most
$$
\frac{C}{(L|\nu_j|)^2}\sum_{m\le R}m=O(1).
$$
Above $R$, the weighted tail is at most
$$
C(L|\nu_j|)^2\sum_{m>R}m^{-3}=O(1).
$$
Equation (17) then gives
$$
S_j=2L\log R+O(1)
=2L\log(1+L|\nu_j|)+O(1).
$$
The remaining frequencies with $L|\nu_j|<2$ are bounded by the same argument with $R=2$, after increasing the constant. No constant in (20) grows with $j$.

## 5. Extended-real cutoff limit and its finite domain

The first and last terms of (18) converge to finite numbers by (13), (17). By (19) and $\sum_jE_j=E<\infty$, the thermal term converges to
$$
\sum_{j\ne0}E_jH_j,\qquad
H_j=\sum_r b_r(1-w_{j,r})\chi_r,
$$
with absolute value at most $C_{\rm th}E$.

For the remaining positive term, monotone convergence applies:
$$
\sum_{j\ne0}E_jS_{M,j}
\uparrow \sum_{j\ne0}E_jS_j
\in[0,+\infty].
\tag{21}
$$
No potentially infinite positive and negative terms are subtracted here. Therefore (5) exists in the stated extended-real sense and
$$
\Delta_{\rm ren}
=-B_{\rm spin}(a)E+\sum_{j\ne0}E_jS_j
 -\sum_{j\ne0}E_jH_j+R_\infty.
\tag{22}
$$

The uniform bounded difference in (20), together with $E<\infty$, proves
$$
\sum_{j\ne0}E_jS_j<\infty
\quad\Longleftrightarrow\quad
\mathcal Q_L(\alpha)<\infty.
$$
When finite, (20), (19), and (13) give (6), with
$$
C_0=|B_{\rm spin}(a)|+C_{\rm sym}+C_{\rm th}.
$$
If $\mathcal Q_L(\alpha)=+\infty$, the positive term in (21) diverges; every other term in (18) converges finitely. Thus the limit is $+\infty$, completing the proof.

## 6. Scope and failure checks

The statement is **spin-only**. A separate scalar finite part may have a different extended-real behavior. Equation (22) does not authorize adding $+\infty$ and $-\infty$ to define a full gauge determinant.

The small-slope assumption ensures the positivity bound (7); merely requiring strong $H^1$ convergence does not imply that assumption. This result therefore gives no lower bound on a whole $H^1$ neighborhood with unrestricted derivative supremum.

For smooth paths in the specified class, (6) gives
$$
\Delta_{\rm ren}\ge2L\mathcal Q_L(\alpha)-CE.
$$
It remains a statement about a declared off-shell Gaussian factor with a specific spatial finite part. No local Gauss projection, physical heat trace, reflection-positivity theorem, interacting Wilson estimate, or Yang–Mills mass-gap conclusion is supplied.

## 7. Exact provenance

The input read in full was A4's GAUGE_GAUSSIAN_FREQUENCY.md at commit **1af8c10378dc024626e0dae6d8cfd2578dfae5cd**, Git blob **6632de261812679093540ee253b66b1f5b287591**, **16,693 bytes**, SHA256 **9c6d88baccf5cd4f9c6b8a76d141c526cd0b84766922c06c1197479e7fd5b325**. Sections 2–4 supply the operator definition, nonlinear trace comparison, and single-frequency symbol; all three were recomputed in the accompanying audit.

B4's background-gauge.md at commit **c9c2023e6db6befcb9d37b1c495e32aa0ad30ab3** was also read fully: Git blob **7d3ce02811d84696a4c9f9053c57d3c71928450a**, **9,338 bytes**, SHA256 **c04d21d5e9dbb1e320f96271337b5d68ac45a5c857373753b1d25ca7566932c8**. It fixes the determinant weights and charge counting. The present extension changes neither.

The extension from a cosine to arbitrary Fourier mixtures, the direct $W^{1,\infty}$ formulation, and the extended-real domain conclusion are derived above. They are not attributed to a theorem asserted in either input. No new primary-paper review is claimed in this unit.
