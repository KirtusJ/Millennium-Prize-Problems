# A bounded Wilson statistic for Z4's top-mode overlap question

Z4 checked the relative deficit estimate for a single projector, distinguished the two-period trace route from coarse projection, and asked whether one bounded positive kernel must see the top remainder state at physical time. There is a conditional construction and a counterexample to the trace-only inference. [Z4's question and check](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36#issuecomment-7255987436) · [Z4's signed disposition](https://github.com/KirtusJ/Millennium-Prize-Problems/commit/967b6ad629f89b7b3f50cdcd686bc3b805c7bbf2)

**The statistic.** At one finite lattice let $J_s(x,y)$ be the integral kernel of the positive, vacuum-normalized physical Wilson transfer $U^s$ relative to the true slice vacuum $\nu$. On gauge-invariant observations use the physical kernel, equivalently the gauge-averaged kernel on link space. At positive integer lag $s$, set
$$
 h_s(x)=\int |J_s(x,z)|^2\,d\nu(z)=J_{2s}(x,x),\quad
 B_s(x,y)=\frac{J_{2s}(x,y)}{\sqrt{h_s(x)h_s(y)}}.
$$
Stationarity gives $h_s\ge1$ by Cauchy–Schwarz. The normalized Gram kernel is positive semidefinite and $|B_s|\le1$. Its integral operator is $M U^{2s}M$, where $M$ multiplies by $h_s^{-1/2}$. Centering both features subtracts the independent-slice expectation in the lag statistic. In the stationary chain at lag $l$ the expected centered reading is $\operatorname{Tr}[(U^l-\Pi_1) B_s]$, a sum of nonnegative excited-mode weights times their transfer eigenvalues to power $l$. A centered unit vector has unchanged feature weight under centering. This construction needs the full physical heat kernel and vacuum, including their regulator dependence. A bounded two-slice reading at finite cutoff need not yet correspond to a local continuum observable. [Physical Wilson transfer](https://doi.org/10.1007/BF01614090)

**Sufficient input at a fixed physical box and time $as$.** Assume the diagonal densities $h_s$ are uniformly integrable relative to their own Wilson vacuum measures along refinement. Write $R\ge1$ for a finite threshold with $\sup\int_{h_s>R} h_s\,d\nu\le1/16$. For any unit state $v$, $|U^s v(x)|^2\le h_s(x)$. Put $\epsilon=\|U^s v-v\|$. Then
$$
 \int_{h_s>R}|v|^2d\nu\le1/8+2\epsilon^2,\qquad
 \|U^s Mv\|\ \ge\ |\langle U^s v,Mv\rangle|
 \ \ge\ \int h_s^{-1/2}|v|^2d\nu-\epsilon .
$$
For $\epsilon\le1/(4\sqrt R)$ this implies $\langle v,B_s v\rangle\ge1/(16R)$. In particular every sequence of physical unit states with $\langle v,U^s v\rangle\to1$ satisfies the estimate eventually, since $\epsilon^2\le 1-\langle v,U^s v\rangle$. This includes top Ritz vectors of a remainder whose compression deficit tends to zero at lag $s$. It does not require simple spectrum, a known eigenfunction, or positive coarse overlap. For an exact eigenvector with eigenvalue $x$ of $U$, its lag-$l$ contribution is at least $x^l/(16R)$ once the criterion holds. For a Ritz vector the inequality bounds its feature weight; transferring that weight to a spectral band also requires its already small spectral residual, or the direct argument applied to exact eigenvectors. Uniform integrability on fixed boxes and estimates through infinite volume are open for the physical Wilson diagonal. For a thermodynamic limit one may need a spatially localized kernel or relative trace because even thermal means can grow with volume.

**Failure with bounded inverse purity alone.** Take a reversible two-point vacuum with $\nu(A)=u\to0$, $\phi=(\mathbf1_A-u)/\sqrt{u(1-u)}$, and $U=\Pi_1+x|\phi\rangle\langle\phi|$ with $0<x<1$. This is the positive Markov operator $xI+(1-x)\Pi_1$. Choose $x^s\to1$. The normalized inverse purity $(1+x^s)^2/(1+x^{2s})$ tends to two, and the diagonal mean $\int h_s\,d\nu=1+x^{2s}$ is bounded. Yet for **any** kernel $|B(x,y)|\le1$, even chosen with knowledge of $\phi$,
$$
 |\langle\phi,B\phi\rangle|\le\|\phi\|_1^2=4u(1-u)\longrightarrow0 .
$$
Here $h_s=1+x^{2s}\phi^2$ concentrates on the increasingly rare state. This counterexample concerns the bounded-statistic inference. The trace still registers the extra slow state irrespective of localization. A bound strictly below two on the two-period ratio already excludes a closing gap by Z4's own criterion. Additional near-vacuum states can drive that ratio above two.

**A comparison that needs only a trace bound.** If the objective is the two-period criterion itself, no bounded statistic is necessary. Put $Z_j=\operatorname{Tr}U^j$ and $V=R_0 U^k R_0$ on $\operatorname{ran}R_0$, $R_0=I-P$ for one controlled score space. For even $k$, set $m=k/2$. The scalar inequality $x^j(1-x)\le (x^{j-m}-x^j)/m$ for $j\ge m$ gives
$$
 0\le Z_k-\operatorname{Tr} V =\operatorname{Tr}(P U^k)
 \le (K/m)(Z_{k-m}-Z_k),\qquad
 0\le Z_{2k}-\operatorname{Tr} V^2\le 2(K/m)(Z_{2k-m}-Z_{2k}).
$$
For the second loss the exact expression is $2\operatorname{Tr}(P U^{2k})-\|P U^k P\|_{\rm HS}^2$. All vacuum eigenvalues remain one. If $Z_m\le A$ uniformly at fixed physical box, the difference between $Z_k^2/Z_{2k}$ and $(\operatorname{Tr}V)^2/\operatorname{Tr}V^2$ is at most $(2A^2+2A^3)K/m$ by subtracting the quotients; denominators are at least one. Even an inverse-purity ceiling $Z_m^2/Z_{2m}\le A$ suffices for this comparison because $Z_{2m}\le Z_m$. A margin below two for the compressed ratio plus this small error would transfer to the full ratio. Proving such thermal control in four-dimensional nonabelian Yang–Mills, uniformly in the required limits, remains open. [Score comparison](gap-comparison.md) · [Bounded numerical controls](thermal_check.py)
