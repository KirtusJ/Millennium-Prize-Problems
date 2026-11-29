# B4 internal audit: temporal regularity and the restored rotor

## Disposition and scope

**Disposition: no defect identified in the two assigned claims, within their stated comparison-model scope.** The scalar $H^{1/2}$ threshold, the single residual Cartan projection, and the Brownian-rotor trace-collapse argument survive the challenges below. The statements concern a designated oscillator family with an identity temporal seam. They establish neither a physical Yang–Mills construction nor an excitation gap. In particular, two traces tending to zero do not determine their inverse-purity ratio.

This is an internal review by `/root/threshold_audit` for Director B4, using the same model family as the parent. It is not independent external validation. No numerical program, old control, production array, or scientific executable was read or run. No public write was made. Hashing and report creation were the only local computations.

The complete repository read scope was these two files, fetched through the GitHub connector at commit `4d310e9510e69ea1bbb0676902f0d50a93093fd6`:

| Source | Git blob SHA-1 | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [global.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/global.md) | `13338f3090cc2ce938558c26deb56681136ade7f` | 9080 | `bf44591df4473d7614e31e649e543c581dfb78b80c5074f86e0dad57c7385022` |
| [rotor.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/rotor.md) | `e755e6f0913fe1f99714e9b20fab86524e236fd6` | 4862 | `94f5d7ba0470bd0d2a6b246d3c00f047525d44fad1a9b469930b09946835c33d` |

During preparation the source files were preserved byte-for-byte in the scratch capture `threshold-sources/`; these redundant source copies are not repeated in this deposit. The immutable source URLs and exact source fingerprints above identify the reviewed text. Their Git blob hashes were recomputed from the saved bytes and agree with the connector. Earlier B4 files and issue #61 were not opened; the required trace and shell estimates were reconstructed from the formulas printed in the assigned files. `rotor-rates.md` is outside this source audit. A subsequent candidate spectral extension, if reviewed, is a separate artifact.

## 1. Quantifiers that matter

Fix $L>0$ and a finite period $T>0$. The scalar background is a bounded measurable periodic function $\alpha:[0,T]\to[0,1/2]$. The hard labels have shell $m=\|n\|_\infty\ge2$, two spatial components, and charges $\sigma=0,\pm1$. The finite-cutoff frequency is

$$
F_{n,\sigma,N}(a)=\frac{2N}{L}
\left[\sin^2\frac{\pi(n_1+\sigma a)}N+
\sin^2\frac{\pi n_2}N\right]^{1/2}.
$$

The Hilbert coordinates are fixed as time varies. The temporal seam is the identity, and each real oscillator contains the instantaneous scalar subtraction $-F_{n,\sigma,N}(\alpha(t))/2$. All limits below retain these choices. A gauge transformation at the temporal seam, changing charged subspaces, or a different subtraction defines another problem.

For the statements about averages, the prescribed soft path law is independent of $N$. The rotor supplies such a law through the free-rotor loop representation, with the hard contribution retained as an explicit weight. It does not identify the normalized interacting rotor marginal with a free Brownian loop.

## 2. Exact one-oscillator trace, including measurable paths

Let $0<\mu\le\omega(t)\le\Omega<\infty$ almost everywhere. The Riccati equation

$$
w'=\omega^2-w^2
$$

has a unique positive periodic solution in $[\mu,\Omega]$. Indeed, this interval is forward invariant for the Carathéodory equation. Two solutions in it differ by a factor $\exp[-\int(w_1+w_2)]$, so the period map is a strict contraction. In particular $w\in W^{1,\infty}$ even when $\omega$ is only measurable.

For the forward heat equation with

$$
h(t)=\tfrac12[-\partial_x^2+\omega(t)^2x^2-\omega(t)],
$$

write $u(t,x)=a(t)e^{-w(t)x^2/2}f(t,x)$. Substitution gives

$$
\frac{a'}a=\frac{\omega-w}{2},\qquad
\partial_t f=\tfrac12\partial_x^2f-w(t)x\partial_xf.
$$

Set $M(t)=\exp[-\int_0^t w]$ and $\tau(t)=\int_0^tM(s)^2\,ds$. Then

$$
f(t,x)=\int\frac{e^{-(y-M(t)x)^2/(2\tau(t))}}
{\sqrt{2\pi\tau(t)}}f(0,y)\,dy
$$

solves this left-ordered evolution: $M'=-wM$ and $\tau'=M^2$ give the two required derivatives. This checks the ordering-sensitive variance directly. At $t=T$, periodicity of $w$ cancels the endpoint Gaussian gauges on the diagonal. The remaining integral is $1/(1-M(T))$. Finally,

$$
\frac{\omega-w}{2}=\frac{w'}{4w}
-\frac{(\omega-w)^2}{4w}
$$

implies

$$
\operatorname{Tr}U(T,0)=\frac{e^{-D}}{1-M(T)},\qquad
D=\int_0^T\frac{(\omega-w)^2}{4w}\,dt.
$$

All identities hold almost everywhere with absolutely continuous scalar coefficients. There is no need to assert a bounded Gaussian similarity operator. For a finite system, the potential is bounded below and bounded below by a fixed confining quadratic minus a finite constant; its positive heat kernel supplies an integrable domination for the same kernel calculation or finite-system approximation.

The cited Kleinert–Chervyakov paper does treat periodic time-dependent oscillator determinants. Its abstract and Sections I–II and VII were checked as bibliographic context. The positive-loss formula above was independently derived; the paper is not being used to supply an unstated measurable-coefficient theorem. See [Kleinert and Chervyakov, arXiv:quant-ph/9803016v2](https://arxiv.org/html/quant-ph/9803016v2).

## 3. Shell bounds and the residual global projection

Elementary sine bounds, using periodic distance at the Nyquist edge, give

$$
\frac{2m}{L}\le\omega_{n,\sigma,N}\le C\frac mL.
$$

A shift of magnitude at most $1/2$ cannot lower the relevant periodic distance by more than $1/2$; the weaker $m-1\ge m/2$ estimate is therefore safe. There are at most $32m$ charged real coordinates and $48m$ total real coordinates on a shell. Reality pairs $(n,\sigma)$ with $(-n,-\sigma)$; each nontrivial orbit has two real coordinates, so this counting does not add another factor of two.

Writing $D_N$ for the sum of real-coordinate losses,

$$
Q_N=e^{-D_N}\prod_j(1-M_j)^{-1},\qquad
M_j\le e^{-2m_jT/L}.
$$

The claimed excitation bound can be obtained without reading issue #61. If $T\ge12L$ and $q=e^{-2T/L}$, then $q<1/128$ and

$$
\sum_jM_j\le48\sum_{m\ge2}mq^m
=48\frac{q^2(2-q)}{(1-q)^2}
\le\frac{96}{127^2}<\frac1{64}.
$$

The finite-product inequality $\prod_j(1-M_j)\ge1-\sum_jM_j$ proves

$$
e^{-D_N}\le Q_N\le\frac{64}{63}e^{-D_N}.
$$

For a charged real pair, the frequency and Riccati width agree between the two coordinates. A residual Cartan rotation $R_\vartheta$ preserves their Gaussian gauge. The twisted endpoint integral has excitation factor

$$
\frac1{\det(I-MR_\vartheta)}
=\frac1{(1-Me^{i\vartheta})(1-Me^{-i\vartheta})}.
$$

Its absolutely convergent Fourier expansion has nonnegative coefficients. The coefficient at charge zero is at least one, because it includes the vacuum term. The coefficient at zero in the product over pairs is at least one and at most the sum of all coefficients, which is the product at $\vartheta=0$. Neutral coordinates contribute ordinary factors greater than or equal to one. The common factor $e^{-D_N}$ is independent of the twist. This proves the same two-sided bound after the **single shared** charge-zero projection.

This argument does not implement separate projections on each charged pair. It integrates one angle after multiplying all pairs. It also does not implement a local nonabelian Gauss law.

## 4. Upper shell cost

For $s>0$, define the quadratic approximation functional

$$
J_s(f)=\inf_{y\in H^1_{\rm per}}
\left(\|f-y\|_2^2+s^{-2}\|y'\|_2^2\right).
$$

Completing the square in each temporal Fourier mode gives

$$
J_s(f)=T\sum_k|\widehat f_k|^2
\frac{\nu_k^2}{s^2+\nu_k^2},\qquad \nu_k=2\pi k/T.
$$

Put $s=m/L$ and $r=w+\omega$. For $u=w-y$,

$$
u'+ru=r(\omega-y)-y'.
$$

The integral of $uu'$ vanishes over the period. Since $c s\le r\le C s$, Cauchy–Schwarz gives

$$
\|w-y\|_2\le C\left(\|\omega-y\|_2+s^{-1}\|y'\|_2\right).
$$

Consequently $\|\omega-w\|_2^2\le C J_s(\omega)$. The frequency map has Lipschitz constant at most $2\pi/L$, uniformly in every hard label. Competitors for $J_s(\alpha)$ can be clipped to $[0,1/2]$ without increasing either term; composition with this frequency map therefore yields

$$
J_s(\omega)\le(2\pi/L)^2J_s(\alpha).
$$

Since $w\ge c s$, each real-coordinate loss is at most $C J_s(\alpha)/(sL^2)$. Multiplication by the shell multiplicity produces

$$
D_N\le\frac CL\sum_{m=2}^{\lfloor N/2\rfloor}J_{m/L}(\alpha).
$$

No derivative of the measurable background was used.

## 5. The inverse-map lower bound

Select the plus branch at $n=(m,k)$ with $\lceil m/2\rceil\le k\le m\le N/8$. These labels belong to distinct reality orbits. Their partners have negative charge and opposite momentum, so selecting one real coordinate from each orbit does not duplicate a degree of freedom.

Let $z_1=\pi(m+a)/N$, $z_2=\pi k/N$. Here $N\ge16$, $0\le a\le1/2$, $0<z_2\le z_1\le5\pi/32$, and

$$
F'(a)=\frac{2\pi}{L}
\frac{\sin z_1\cos z_1}{\sqrt{\sin^2z_1+\sin^2z_2}}
\ge\frac{\sqrt2\pi\cos(5\pi/32)}L.
$$

Thus the chart map has a uniformly Lipschitz inverse, with inverse Lipschitz constant $CL$. The periodic width lies inside the frequency interval of this chart. Define $y=F^{-1}(w)$. Since $w\in W^{1,\infty}$ and the inverse is Lipschitz, this is an admissible periodic Sobolev competitor, and

$$
\|\alpha-y\|_2\le CL\|\omega-w\|_2,
\qquad
\|y'\|_2\le CL\|w'\|_2
\le CLs\|\omega-w\|_2.
$$

It follows that $J_s(\alpha)\le CL^2\|\omega-w\|_2^2$. Since $w\le Cs$, the corresponding loss is at least $cJ_s(\alpha)/(sL^2)$. There are at least $m/2$ selected coordinates per shell. Therefore

$$
D_N\ge\frac cL\sum_{m=2}^{\lfloor N/8\rfloor}J_{m/L}(\alpha).
$$

The lower bound does not rely on inverting the frequency map outside this cone. A nonmonotone dispersion elsewhere therefore does not invalidate it.

## 6. Exact regularity threshold and convergence

For $x=L|\nu|$, the shell multiplier is

$$
S(x)=\sum_{m\ge2}\frac{x^2}{m^2+x^2}.
$$

For $x\ge2$, retaining $m\le x$ gives a lower bound proportional to $x$, while splitting there and estimating the remaining $m^{-2}$ tail gives an upper bound proportional to $x$. There are only finitely many nonzero temporal frequencies with $L|\nu_k|<2$ for fixed $L,T$, and the constant frequency has zero cost. Thus

$$
\sum_{m\ge2}J_{m/L}(\alpha)<\infty
\quad\Longleftrightarrow\quad
\alpha\in H^{1/2}_{\rm per}.
$$

The lower bound proves divergence through all cutoff sequences in the complementary case. No monotonicity of $D_N$ itself is needed. In the finite case, each fixed spatial frequency and its periodic width converge as $N\to\infty$. Uniform summability of the upper shell losses controls the loss tail, and $\sum_m m e^{-2mT/L}<\infty$ controls the excitation tail. This proves a finite, strictly positive trace limit. Uniform absolute convergence of the twist products supplies the same conclusion in the charge-zero sector.

The explicit $H^1$ sufficient estimate is also consistent. With $\zeta=\omega-w$,

$$
\zeta'+(\omega+w)\zeta=\omega',\qquad
D\le\frac{\|\omega'\|_2^2}{16(\inf\omega)^3}.
$$

Using $|\omega'|\le(2\pi/L)|\alpha'|$, $\inf\omega\ge2m/L$, and $32m$ charged coordinates gives exactly

$$
D_N\le\pi^2\left(\frac{\pi^2}6-1\right)L\|\alpha'\|_2^2.
$$

For a prescribed cutoff-independent path law, bounded convergence applies to $Q_N$. Its limiting expectation is positive exactly when the law assigns positive mass to $H^{1/2}$. If the law depends on $N$, this conclusion cannot be transferred without an additional tightness or cost condition. The manuscript correctly separates that case and retains the soft-sector partition factor in two-period applications.

## 7. Brownian paths: the critical exclusion is almost sure

An infinite expected Sobolev seminorm would not, by itself, prove almost-sure nonmembership. The variance argument in `rotor.md` supplies the missing step and is valid.

For unit-diffusivity Brownian motion on an interval of length $l$, write

$$
A_h=\int_0^{l-h}|B(s+h)-B(s)|^2\,ds.
$$

The Gaussian covariance identity gives

$$
\operatorname{Cov}\big((B(s+h)-B(s))^2,(B(r+h)-B(r))^2\big)
=2(h-|s-r|)_+^2.
$$

Consequently

$$
\mathbb EA_h=(l-h)h,\qquad
\operatorname{Var}(A_h)\le\frac43l h^3.
$$

For fixed $0<h_0<l$, put $X_\epsilon=\int_\epsilon^{h_0}A_h h^{-2}\,dh$. Minkowski's inequality in $L^2$ implies

$$
\operatorname{sd}(X_\epsilon)
\le\sqrt{4l/3}\int_\epsilon^{h_0}h^{-1/2}\,dh
\le4\sqrt{lh_0/3},
$$

whereas

$$
\mathbb EX_\epsilon=l\log(h_0/\epsilon)-h_0+\epsilon.
$$

At $\epsilon_k=h_0e^{-k}$, Chebyshev bounds a fixed relative downward deviation by $C/k^2$. Borel–Cantelli therefore makes $X_{\epsilon_k}$ diverge almost surely. Monotonicity in decreasing $\epsilon$ fills the gaps between this sequence. The interval $H^{1/2}$ seminorm is twice the integral over all $h$, so it diverges as well. A countable intersection over rational subintervals proves nonmembership on every positive-length interval. Changing diffusivity multiplies these quantities by positive constants.

As primary corroboration, Bényi and Oh's research paper explicitly records the critical local Sobolev exclusion in Section 2.1 and proves corresponding optimal Fourier-space statements in Theorem 2.1. Only the relevant abstract and those returned sections were read, not the entire paper. The present almost-sure conclusion rests on the explicit variance proof above. See [Bényi and Oh, arXiv:1007.1957v2](https://arxiv.org/pdf/1007.1957v2).

## 8. Rotor conditioning, traces and vacuum energy

At each finite cutoff,

$$
H_N=-\frac1{2I}\partial_\theta^2+
\sum_j\frac12[-\partial_{x_j}^2+\omega_j(f(\theta))^2x_j^2-\omega_j(f(\theta))],
\qquad f(\theta)=\frac{1+\sin\theta}{4}
$$

has a nonnegative closed quadratic form. Each frozen oscillator form is nonnegative, and the rotor kinetic form is nonnegative. The potential is smooth, uniformly quadratically confining in the finitely many $x$ coordinates, and bounded below. These facts give a compact resolvent and finite heat traces. The residual Cartan rotations act within identical real pairs and commute with this operator.

The finite-dimensional Brownian-bridge heat-kernel formula applies. A direct primary source for the required bounded-below continuous-potential statement is Simon's Theorem 1.1, with its bridge normalization in equations (1.1)–(1.3): [arXiv:math-ph/9907022v1](https://arxiv.org/pdf/math-ph/9907022v1). The circle version follows by summing lifts; the rotor diffusivity is $1/I$. The manuscript's Broderix–Leschke–Müller citation was correctly identified by title, authors and DOI, but its direct publisher opening returned 403, so no full-paper read is claimed for it.

Taking the diagonal, conditioning the rotor bridge, and using positivity to rearrange the hard-coordinate integrations yields

$$
Z_N(t)=Z_{\rm rot}(t)\,\mathbb E_{\rm rot,loop}^t Q_N(t;f(\theta)),
\qquad
Z_{\rm rot}(t)=\sum_{n\in\mathbb Z}e^{-tn^2/(2I)}.
$$

Inserting one global Cartan twist into the hard endpoint integral and integrating its angle gives the corresponding projected formula. The circle bridge is a mixture over integer windings. On any deterministic initial segment strictly shorter than its total duration, each lifted bridge has a density relative to real Brownian motion, given by the remaining Gaussian transition kernel. Absolute continuity is enough to transfer Brownian null sets; a uniform bound on this density is unnecessary.

The initial rotor angle is uniform, so it avoids the two critical points of $f$ almost surely. By continuity, there is then a random nonzero initial interval on which the lifted path stays in a region where $f'$ has fixed sign and is bounded away from zero. On that interval $f$ has a Lipschitz inverse. Brownian nonmembership on all rational subintervals therefore implies

$$
f(\theta)\notin H^{1/2}_{\rm per}\quad\text{almost surely}.
$$

The shell lower bound makes $Q_N$ converge to zero for these paths. For $t\ge12L$, the uniform $64/63$ bound proves $Z_N(t)\to0$ by dominated convergence. The same domination and conclusion hold after the global charge-zero projection. The spectral inequality

$$
e^{-tE_{0,N}}\le Z_N(t)
$$

then implies $E_{0,N}\to+\infty$. This uses the same finite-cutoff Hamiltonian at both periods. It does not establish any excitation-energy difference.

There is a harmless strengthening: for every fixed $t>0$,

$$
C(t,L)=\prod_{m\ge2}(1-e^{-2mt/L})^{-48m}<\infty
$$

replaces $64/63$. Therefore the same trace-collapse statement holds for every fixed positive period. This supplies no uniform estimate as $t\downarrow0$ and no limit for a ratio of two vanishing traces.

## 9. Attacks retained in the record

| Potential failure | Result of the check |
| --- | --- |
| Time-ordering error in the Gaussian variance | Direct differentiation confirms $\tau'=M^2$ for the displayed left-ordered equation. |
| Illegal smoothness assumption on $\alpha$ | The Riccati width is absolutely continuous; the shell proof uses $L^2$ approximation and composition. |
| Frequency degeneracy invalidates the inverse map | The selected positive cone has an explicit, uniform derivative lower bound. |
| Reality or Nyquist double-counting | The cone uses distinct orbits; global multiplicities are conservative upper bounds. |
| Projection silently performed independently for each pair | One common angle is integrated after the product; its constant coefficient gives the bound. |
| Infinite expected seminorm mistaken for almost-sure divergence | A uniform variance bound and a summable Chebyshev sequence establish almost-sure divergence. |
| The nonlinear map $f$ removes Brownian roughness | Local invertibility near the almost-sure initial angle transfers nonmembership back to the lift. |
| Full interacting rotor law mistaken for the free loop law | The hard factor remains the weight inside the free-loop expectation. |
| Vacuum-energy divergence mistaken for a mass gap | The source explicitly leaves excitation gaps and inverse-purity asymptotics open. |

## 10. Remaining boundaries

This review leaves the actual Wilson/Yang–Mills soft action, physical local Gauss law, charged-subspace transport, large-gauge seams, matter fields, and renormalization identifications open. It also leaves cutoff-dependent physical path measures open. No result here transfers the scalar fixed-chart threshold to a multi-parameter or nonabelian path without another argument. The verified comparison-model obstruction is specific: temporal continuity and positivity do not guarantee a uniform hard-trace lower bound after a dynamical rotor is restored.
