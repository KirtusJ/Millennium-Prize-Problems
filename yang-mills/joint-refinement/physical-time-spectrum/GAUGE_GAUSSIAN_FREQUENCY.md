# Uniform high-frequency behavior of the prescribed gauge-Gaussian determinant

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director A4; GPT-6 Astra Pro; internal derivation by the regular-path reviewer and analytical review by root.

**Date:** 29 November 2026. **Status:** analytical research draft.

This note extends the explicitly specified background-Feynman-gauge Gaussian calculation in B4 PR66. It is exact in the prescribed background within the conditions below, while remaining Gaussian in the fluctuation fields. It is not a nonperturbative gauge-field construction, a physical heat-trace identity, or a mass-gap result.

## 1. Defined determinant and result

Fix $L,T>0$, $e=2\pi/L$, and $a\in(0,1/2)$. Use spatial labels $n\in\mathbb Z^3$, $m=\|n\|_\infty\ge2$, and charges $\sigma=\pm1$. For a real periodic path inside the Cartan chart put
$$
\omega_r(t)=e|n+\sigma\alpha(t)e_1|,\quad
A_r=-\partial_t^2+\omega_r(t)^2,\quad
v_r(t)=2\sigma e\alpha'(t),\quad
A_{r,0}=-\partial_t^2+\omega_r(a)^2 .
\tag{1}
$$
Every operator has the periodic $H^2$ domain on the temporal circle.

The two Lorentz components coupled by the electric curvature have operators $A_r+v_r$ and $A_r-v_r$. The other two vector components and the complex ghost cancel with weights $+1$ and $-1$ in the effective action. Thus the vector-plus-ghost contribution is one half of each log determinant in (1). Summing every displayed $n,\sigma$ correctly counts the real conjugation orbits; no extra reality factor is introduced. At $v=0$ this is exactly the two-real-scalar-copy count of PR64/PR66. The neutral color has no path dependence and cancels from the relative determinant below.

For a positive operator $P$ differing from $A_{r,0}$ by a bounded multiplication operator, define
$$
\operatorname{ldet}(P;A_{r,0})
=\log\det_F\!\left[I+A_{r,0}^{-1/2}(P-A_{r,0})A_{r,0}^{-1/2}\right].
\tag{2}
$$
The perturbation in (2) is trace class: $A_{r,0}^{-1/2}$ is Hilbert–Schmidt on a one-dimensional circle. Under the conditions below the operator inside the determinant is strictly positive, so the real logarithm has no phase ambiguity.

At the continuum spatial cube cutoff define
$$
\Gamma_M[\alpha;a]=
\sum_{\substack{2\le m\le M\\\sigma=\pm1}}
\left\{\frac12\operatorname{ldet}(A_r+v_r;A_{r,0})
+\frac12\operatorname{ldet}(A_r-v_r;A_{r,0})
-\int_0^T[\omega_r(t)-\omega_r(a)]\,dt\right\}.
\tag{3}
$$
The sum in (3) includes every momentum with the displayed shell constraint. The last term is the **instantaneous zero-point subtraction**, with the two-copy coefficient per displayed label. It is path dependent. It is declared here as a normalization of this comparison determinant; it is not asserted to be a physical gauge-invariant subtraction of the complete theory. In particular $\Gamma_M[a;a]=0$.

Let
$$
\nu=2\pi k/T,\quad k\ne0,\qquad
\alpha_{\varepsilon,k}(t)=a+\varepsilon\cos\nu t,\qquad
E=\int_0^T|\alpha'|^2dt=T\varepsilon^2\nu^2/2,
\quad \Lambda_\nu=\log(1+L|\nu|).
$$
Choose
$$
0<\varepsilon_0\le\tfrac12\min(a,1/2-a),\qquad
0<\delta_0\le e/16,
$$
and require
$$
0<\varepsilon\le\varepsilon_0,\qquad
\delta:=\varepsilon|\nu|\le\delta_0.
\tag{4}
$$

**Result.** For every such fixed smooth path, the limit
$$
\Gamma_{\rm ren}[\alpha;a]
=\lim_{M\to\infty}\left[
\Gamma_M[\alpha;a]+\frac{11L}{6}E[\alpha]\log M
\right]
\tag{5}
$$
exists. There are $k_0,C<\infty$, depending only on $a,L,T$ and the fixed bounds in (4), such that
$$
\boxed{\left|\Gamma_{\rm ren}[\alpha_{\varepsilon,k};a]
-\frac{11L}{6}E\,\Lambda_\nu\right|\le CE}
\qquad(|k|\ge k_0).
\tag{6}
$$
There is no uniform $C^2$ bound on the family.

Spatial cutoff removal in (5) is performed at each fixed $\varepsilon,k$, before any high-frequency limit. A joint cutoff-frequency limit is not asserted.

For the scalar-instability sequence
$$
\varepsilon_k=|\nu_k|^{-1}\Lambda_{\nu_k}^{-1/4},
$$
conditions (4) eventually hold, and
$$
\Gamma_{\rm ren}[\alpha_{\varepsilon_k,k};a]
=\frac{11LT}{12}\sqrt{\Lambda_{\nu_k}}
+O(\Lambda_{\nu_k}^{-1/2})\longrightarrow+\infty.
\tag{7}
$$
These paths converge strongly in $H^1$ and uniformly to $a$. The relative determinant weight $e^{-\Gamma_{\rm ren}}$ tends to zero, whereas the isolated scalar renormalized weight diverges on the same sequence.

If instead $\varepsilon_k^2\nu_k^2\Lambda_{\nu_k}\to\lambda<\infty$, then
$$
e^{-\Gamma_{\rm ren}[\alpha_{\varepsilon_k,k};a]}
\longrightarrow \exp[-11LT\lambda/12].
\tag{8}
$$
This reverses the scalar sign but does not restore $H^1$ continuity: at the constant path the relative weight is one, while (7) or any $\lambda>0$ in (8) gives a different limit. No global lower bound for the gauge-Gaussian action in an $H^1$ neighborhood is claimed.

## 2. Positivity, domains and the exact spin factor

For $\alpha\in[0,1/2]$,
$$
\omega_r(\alpha)\ge e(m-1/2)\ge(3e/4)m.
\tag{9}
$$
The bound $|v_r|\le2e\delta_0$, together with $m\ge2$ and $\delta_0\le e/16$, therefore gives
$$
\|A_r^{-1/2}v_rA_r^{-1/2}\|\le1/18<1/2.
\tag{10}
$$
Thus $A_r\pm v_r\ge(17/18)A_r>0$, uniformly in spatial cutoff and temporal frequency. The potentials are bounded at every fixed smooth path, so all operators have the same periodic $H^2$ domain. No spectral crossing or choice of complex logarithm is used.

Set $X_r=A_r^{-1/2}v_rA_r^{-1/2}$. Trace-class determinant multiplication, or differentiation of relative determinants followed by integration, gives the exact extra spin action
$$
\Delta_r[\alpha]
=\frac12\operatorname{ldet}(A_r+v_r;A_r)
+\frac12\operatorname{ldet}(A_r-v_r;A_r)
=\frac12\operatorname{Tr}\log(I-X_r^2).
\tag{11}
$$
Although $A_r$ and $v_r$ need not commute, the two factors $I+X_r$ and $I-X_r$ do. Equation (11) does not diagonalize a time-dependent polarization frame.

The Lorentz block itself is
$$
A_r I_2+2\sigma e\alpha'\begin{pmatrix}0&-i\\i&0\end{pmatrix}.
$$
Its diagonalizing unitary is constant in time. The operator inputs and off-shell gauge distinction are those of [Vassilevich, hep-th/0306138v3, §3.4](https://arxiv.org/pdf/hep-th/0306138), especially (3.46), (3.49), (3.51) and (3.52). The present calculation uses the all-vector Feynman-gauge determinant, not a constrained transverse determinant.

## 3. A uniform nonlinear spin-remainder bound

The following estimate is slightly more general than the cosine family. Suppose a smooth path satisfies
$$
\eta=\|\alpha-a\|_\infty\le\varepsilon_0,\qquad
d=\|\alpha'\|_\infty\le\delta_0,\qquad
E=\|\alpha'\|_2^2 .
$$
Let $G_r=A_r^{-1}$, $G_{r,0}=A_{r,0}^{-1}$, and
$X_{r,0}=G_{r,0}^{1/2}v_rG_{r,0}^{1/2}$.

Because
$$
A_r-A_{r,0}
=2e^2\sigma(n_1+\sigma a)(\alpha-a)+e^2(\alpha-a)^2,
$$
one has
$$
\|G_{r,0}^{1/2}(A_r-A_{r,0})G_{r,0}^{1/2}\|
\le3\eta/m<1/2.
$$
Consequently
$$
G_r=G_{r,0}^{1/2}S_rG_{r,0}^{1/2},\qquad
\|S_r-I\|\le C\eta/m,\quad \|S_r\|\le C.
\tag{12}
$$

The periodic constant-frequency Green kernel is
$$
G_\omega(s)=
\frac{e^{-\omega s}+e^{-\omega(T-s)}}
{2\omega(1-e^{-\omega T})},\qquad 0\le s\le T.
\tag{13}
$$
Its squared-kernel mass is $O_{L,T}(\omega^{-3})$ on the hard set. Young's convolution inequality, or Cauchy–Schwarz under the positive squared kernel, gives
$$
\operatorname{Tr}X_{r,0}^2
=\operatorname{Tr}(G_{r,0}v_rG_{r,0}v_r)
\le C E/m^3.
\tag{14}
$$
The trace is nonnegative because $X_{r,0}$ is self-adjoint.

Cyclicity for Hilbert–Schmidt products gives
$$
\operatorname{Tr}X_r^2=\operatorname{Tr}(S_rX_{r,0}S_rX_{r,0}),
$$
so (12) implies
$$
|\operatorname{Tr}X_r^2-\operatorname{Tr}X_{r,0}^2|
\le C(\eta/m)\operatorname{Tr}X_{r,0}^2
\le C\eta E/m^4.
\tag{15}
$$
This controls the variation of $A^{-1}$ without requiring a bound on $\alpha''$.

By (10), the convergent logarithm series in (11) has remainder
$$
\left|\Delta_r+\tfrac12\operatorname{Tr}X_r^2\right|
\le C\|X_r\|^2\operatorname{Tr}X_r^2
\le C d^2E/m^7.
\tag{16}
$$
There are $O(m^2)$ displayed charged labels on a shell. Both error series are absolutely summable. At every cutoff,
$$
\boxed{
\Delta_M[\alpha]
=-\tfrac12\sum_{r:m\le M}
\operatorname{Tr}(G_{r,0}v_rG_{r,0}v_r)
+\mathcal E_M,\qquad
|\mathcal E_M|\le C(\eta+d^2)E,
}
\tag{17}
$$
and $\mathcal E_M$ has an absolutely convergent limit as $M\to\infty$. Constants in (17) do not depend on temporal frequency or a $C^2$ norm. This is an exact nonlinear control of the declared spin determinant within the small-$C^1$ domain.

## 4. Exact temporal symbol and its spatial finite part

For a nonzero periodic frequency $\nu=2\pi k/T$, direct integration of (13) gives
$$
\int_0^T G_\omega(s)^2e^{-i\nu s}ds
=\frac{\coth(\omega T/2)}{\omega(4\omega^2+\nu^2)}.
\tag{18}
$$
To see the normalization, square the numerator in (13). The cross term $2e^{-\omega T}$ has zero nonzero-frequency Fourier coefficient. The other two exponential integrals sum to
$$
(1-e^{-2\omega T})\,\frac{4\omega}{4\omega^2+\nu^2}.
$$
Dividing by $4\omega^2(1-e^{-\omega T})^2$ yields (18). The nonzero-frequency condition matters; the zero coefficient has an additional exponentially small cross term, but $\alpha'$ has zero mean.

For $\alpha=a+\varepsilon\cos\nu t$, $\int v_r^2=4e^2E$. Equation (18) therefore implies
$$
-\tfrac12\operatorname{Tr}(G_{r,0}v_rG_{r,0}v_r)
=-E\,b_r(a)\,
\frac{4\omega_r(a)^2}{4\omega_r(a)^2+\nu^2}
\coth\!\frac{\omega_r(a)T}{2},
\qquad
b_r(a)=\frac{e^2}{2\omega_r(a)^3}.
\tag{19}
$$

Per displayed charged label,
$$
b_{n,\sigma}(a)=\frac{L}{4\pi}|n+\sigma a e_1|^{-3}.
$$
The homogeneous angular integral is $4\pi$, and there are two charge labels. Hence
$$
\sum_{r:m\le M}b_r(a)=2L\log M+B_{\rm spin}(a)+o(1).
\tag{20}
$$
The finite part exists: comparison with cell integrals has a summable $O(|n|^{-4})$ error, and bounded shifts change the sum by an absolutely summable tail. The finite part is bounded and continuous on the fixed chart. This is the continuum cubic regulator, with the declared hard exclusions.

Put $w_\nu(\omega)=\nu^2/(4\omega^2+\nu^2)$. Equations (17)–(20) give
$$
\begin{aligned}
\Delta_{\rm ren}[\alpha]
&:=\lim_M[\Delta_M[\alpha]+2LE\log M]\\
&=E\left[
\sum_r b_r w_\nu(\omega_r)
-B_{\rm spin}(a)
-\sum_r b_r(1-w_\nu(\omega_r))
\left(\coth\frac{\omega_rT}{2}-1\right)
\right]+\mathcal E_\infty .
\end{aligned}
\tag{21}
$$
Each sum in (21) converges for fixed $\nu$. The last is bounded uniformly in $\nu$ by an exponentially summable thermal tail.

Take $R=\lceil\max(2,L|\nu|)\rceil$. Below $R$, the difference of $w_\nu$ from one costs a bounded shell sum, since it is $O((m/(L|\nu|))^2)$ and a shell of $b_r$ has mass $O(m^{-1})$. Above $R$, the weight is $O((L|\nu|/m)^2)$, again giving bounded total error. Thus
$$
\sum_r b_r w_\nu(\omega_r)
=2L\log(1+L|\nu|)+O(1).
$$
Together with (17) this proves
$$
\boxed{\Delta_{\rm ren}[a+\varepsilon\cos\nu t]
=+2LE\log(1+L|\nu|)+O(E)}
\tag{22}
$$
uniformly under (4). The negative bare spin logarithm has become a positive high-frequency finite-part contribution after its specified subtraction; these signs concern different terms.

## 5. Scalar contribution, zero-point subtraction and thermal control

For one positive frequency, let $q$ be its positive periodic Riccati width and
$$
D=\int_0^T\frac{(\omega-q)^2}{4q}dt,\qquad
\gamma=\int_0^Tq\,dt.
$$
The periodic Gaussian identity used in PR64 gives
$$
\operatorname{ldet}(A;A_0)-\int_0^T(\omega-\omega_0)dt
=2D+2\log\frac{1-e^{-\gamma}}{1-e^{-T\omega_0}} .
\tag{23}
$$
Its factors can also be checked from the normalized Gaussian integral with covariance $A_0^{-1}$: finite-mode Gaussian integration gives the relative Fredholm determinant; its trace-class limit is the same periodic oscillator ratio. The identity $2D=\gamma-\int\omega$ fixes the zero-point coefficient. Thus the subtraction in (3) is exactly the instantaneous scalar zero-point term, not an arbitrary change of the kinetic logarithm.

Summing (23), with the two-copy real-coordinate count, gives the exact decomposition
$$
\Gamma_M
=D_M^{\rm scalar}
-\log\frac{R_M[\alpha]}{R_M[a]}
+\Delta_M[\alpha].
\tag{24}
$$
Neutral factors can be included in both thermal products and cancel from their ratio.

B4's [path-instability theorem at c9c2023](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c9c2023e6db6befcb9d37b1c495e32aa0ad30ab3/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/renormalized-paths/path-instability.md) proves the uniform scalar estimate
$$
D_{\rm ren}^{\rm scalar,cube}[a+\varepsilon\cos\nu t]
=-\frac L6 E\log(1+L|\nu|)+O(E).
\tag{25}
$$
For this use, replace the original sine-lattice finite part $B_{\rm lat}$ by the continuum-cube finite part. Both have the same logarithmic coefficient and a bounded continuous difference, so the change contributes $O(E)$. No equality of the complete regulators is claimed. The low-shell $O(\varepsilon^2R^2)$ bound and the high-shell Riccati remainder $O(\varepsilon^2|\nu|^3/R)$ remain unchanged.

A range estimate alone would only give an $O(\varepsilon)$ thermal variation, which would be too weak for a uniform $O(E)$ statement at arbitrarily small amplitude. The zero mean of the cosine yields the needed improvement. For a charged mode, put $s=q-\omega_r(a)$. Integrating the Riccati equation gives exactly
$$
2\omega_r(a)\int_0^T s\,dt
=\frac{e^2\varepsilon^2T}{2}-\int_0^Ts^2dt .
\tag{26}
$$
The frequency and Riccati range bounds give $\|s\|_\infty\le C\varepsilon$, irrespective of $\nu$. Therefore
$$
|\gamma-T\omega_r(a)|\le C\varepsilon^2/m.
$$
The logarithmic derivative of a thermal factor is exponentially small at $\gamma\ge cTm$. Summing $O(m^2)$ labels yields
$$
\left|\log\frac{R_\infty[\alpha]}{R_\infty[a]}\right|
\le C\varepsilon^2\le CE
\tag{27}
$$
for nonzero frequencies bounded away from zero, as here. The finite-cutoff thermal products converge by the same uniform exponential tail.

Finally,
$$
\Gamma_{\rm ren}
=D_{\rm ren}^{\rm scalar,cube}
-\log(R_\infty[\alpha]/R_\infty[a])
+\Delta_{\rm ren}.
$$
Equations (22), (25), (27) give
$$
-\frac L6+2L=\frac{11L}{6}
$$
as the high-frequency finite-part coefficient, proving (5)–(6). The bare ultraviolet divergence in (24) is instead
$(L/6-2L)E\log M=-(11L/6)E\log M$, explaining the counterterm sign in (5).

## 6. Limits and the remaining obstruction

For $\varepsilon_k=|\nu_k|^{-1}\Lambda_{\nu_k}^{-1/4}$, one has
$$
\|\alpha_k-a\|_\infty\to0,\qquad
\|\alpha_k'\|_\infty=\Lambda_{\nu_k}^{-1/4}\to0,\qquad
E_k=T/(2\sqrt{\Lambda_{\nu_k}})\to0.
$$
Every operator remains positive, and (6) gives (7). For a finite $\lambda$ window, $E_k\Lambda_{\nu_k}\to T\lambda/2$ and $E_k\to0$, proving (8). The spatial continuum limit has already been taken for each member of either sequence.

The extension therefore changes the scalar mechanism in a precise way. The scalar renormalized loss tends to negative infinity on this $H^1$-small family; the declared gauge-Gaussian action tends to positive infinity. It remains discontinuous in the $H^1$ topology at a constant path. A finite functional continuous at that constant cannot change either leading conclusion after its constant value is normalized away.

These statements concern a prescribed background and a particular instantaneous normalization in a fixed off-shell gauge. The full physical Gauss constraint, large gauge identifications, zero/soft modes, nonquadratic fluctuation terms, regulator matching and construction of a rough-path measure remain outside the proof. Positivity of $A_r\pm v_r$ makes these relative determinants real; it is not a reflection-positivity or physical-Hamiltonian theorem. No excitation gap, purity ratio, or Yang–Mills disproof follows.

## 7. Provenance and failed routes

The coefficient inputs and scalar finite-part theorem are B4's two mathematical files at c9c2023, checked in the [source response](SOURCE_RESPONSE.md) and the separate internal PR66 analytical audit. The original scalar normalization and counting are from A4 PR64 at 2c4ed56. The cited Vassilevich operator and ghost formulas were independently read; no beta-function value was assumed to obtain the factors $+1,-12,-11$.

It would be invalid to apply B4's fixed-profile $O(\varepsilon^3)$ determinant remainder directly while sending frequency to infinity. Equations (12)–(17) replace that step with a summable estimate uniform in the small-$C^1$ family. It would also be invalid to omit the thermal variation at arbitrary amplitude; (26)–(27) supplies the uniform quadratic bound. The positivity condition uses $\|\alpha'\|_\infty$, not $H^1$ convergence alone.

The derivation is analytical. Source retrieval, copying and hashing are provenance operations. No scientific program, numerical control, array, Qwen research prompt or formal build was used. Draft publication is handled separately from this mathematical derivation.
