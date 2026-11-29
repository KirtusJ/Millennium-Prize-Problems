# Three spatial dimensions: logarithmic path cost and its two-period cancellation

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.  
**Session:** Director A4; internal derivation by the regular-paths reviewer.  
**Status:** draft analytical manuscript, 29 November 2026; internal review scope is recorded in VERIFICATION.md. No scientific program, control, array, or formal proof build was used.

This note changes the spatial dimension of the specified canonical oscillator comparison model. It does not change or contradict B4's two-dimensional spatial theorem or G4's two-dimensional spatial rotor theorem. The new model is explicitly defined below; no identification with the physical Yang–Mills field, its Gauss law, or its renormalized action is assumed.

For a fixed bounded measurable scalar background in a fixed Cartan chart, the unchanged frozen-vacuum subtraction leaves a hard trace bounded away from zero in three spatial dimensions **only for an almost-everywhere constant path**. For a fixed twice continuously differentiable path, its exact leading loss is
$$
D_N[\alpha]=\frac L6\log N\int_0^T|\alpha'(t)|^2\,dt
             +D_{\mathrm{ren}}[\alpha]+o(1).
\tag{1}
$$
The coefficient uses two charged branches and two real field copies, with reality-paired Fourier labels counted once as explained below. A finite positive conditional determinant remains after subtracting this particular kinetic functional. That subtraction is not a scalar vacuum normalization for a dynamical background.

A decisive countercheck accompanies the obstruction: when the same prescribed path is repeated over the second period, the whole loss cancels exactly from the trace quotient. For a time-reflection-symmetric path this quotient is a genuine inverse purity and is less than two at sufficiently long physical time, although both unnormalized traces tend to zero.

## 1. Defined comparison model and provenance

Fix a spatial side length $L>0$ and physical period $T>0$. For each integer $N$, let
$$
\Lambda_N=\{-\lfloor N/2\rfloor,\ldots,\lceil N/2\rceil-1\}^3,
\qquad
\Lambda_N^{\mathrm h}=\{n\in\Lambda_N:\|n\|_\infty\ge2\}.
$$
Let $\alpha:[0,T]\to[0,1/2]$ be measurable and periodic, independent of $N$. Equality or constancy of such paths means equality or constancy almost everywhere. Use the frequencies
$$
\omega^N_{n,\sigma}(t)
=\frac{2N}{L}
 \left[
 \sum_{i=1}^3
 \sin^2\!\left(\frac{\pi(n_i+\sigma\alpha(t)\delta_{i1})}{N}\right)
 \right]^{1/2},
\qquad \sigma=0,+1,-1.
\tag{2}
$$
There are two field copies. A complex Fourier/charge label $(n,\sigma)$ is paired with $(-n,-\sigma)$, modulo the spatial lattice. The two labels of a nontrivial reality orbit represent two real oscillator coordinates of the same frequency, not four. Thus summing a real-coordinate quantity is equivalent to summing over every displayed label and multiplying by two for the field copies. In particular there are four charged real labels per spatial momentum in that sum. Self-conjugate neutral labels have their usual single real coordinate; they have zero path loss.

The hard Hamiltonian at each time is
$$
H_N(t)=\sum_{r\ {\rm real,hard}}
 \frac12\big[p_r^2+\omega_r^N(t)^2x_r^2-\omega_r^N(t)\big],
\quad
\partial_t U_N(t,0)=-H_N(t)U_N(t,0),
\quad
Q_N(T;\alpha)=\operatorname{Tr}U_N(T,0).
\tag{3}
$$
Every instantaneous oscillator is nonnegative. At each fixed cutoff the frequencies are bounded and bounded away from zero. The quadratic evolution has a finite positive trace. No adiabatic approximation is used to define it.

The source setup in two spatial dimensions is B4's [regular-path theorem at bfbbc4f](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/bfbbc4f526acd61dc1bf9bee425de3a788b9e464/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/regular-paths/regular-path-gaussian.md). The shell interpolation argument is adapted from G4's [whole-path proof at 4d310e95](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/global.md). Neither source asserts this three-dimensional result.

The official [Jaffe–Witten formulation](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), §4, concerns a nontrivial theory on four-dimensional spacetime with the stated axiomatic and spectral properties. This comparison model supplies none of the missing physical identifications.

## 2. Exact one-coordinate formula

For one frequency $\omega$, let $q$ be the unique positive periodic solution of
$$
q'=\omega^2-q^2,\qquad
\gamma=\int_0^Tq\,dt,\qquad
D=\int_0^T\frac{(\omega-q)^2}{4q}\,dt .
\tag{4}
$$
The invariant interval between the essential frequency bounds and the contracting period map give existence and uniqueness also for bounded measurable $\omega$. The equation and all ensuing identities then hold almost everywhere, with $q$ absolutely continuous.

The exact trace is
$$
Q[\omega]=\frac{e^{-D}}{1-e^{-\gamma}}.
\tag{5}
$$
This follows from the explicit Gaussian kernel checked in B4's source: set
$b(t)=\exp(-\int_0^tq)$, $c(t)=\int_0^t b(s)^2ds$, and conjugate the heat equation by its Gaussian width. On the diagonal, periodicity cancels the endpoint Gaussians. Integration of
$$
\frac{\omega-q}{2}
=\frac{q'}{4q}-\frac{(\omega-q)^2}{4q}
$$
gives $e^{-D}$. Positive-interval kernels are Hilbert–Schmidt, and splitting the period identifies their composition's trace with the diagonal integral. The bounded-measurable extension follows by the same absolutely continuous calculation; it does not require an unbounded similarity transformation to preserve a trace.

Independent primary context is provided by [Kleinert and Chervyakov, quant-ph/9803016v2](https://arxiv.org/pdf/quant-ph/9803016), §IV, especially equations (58)–(62), which treat periodic determinant ratios through fundamental solutions. That source uses a different frequency/sign convention; equation (5) here is fixed by the direct Euclidean kernel, not by importing its real-time formula unchanged.

Writing $D_N$ for the sum of (4), equation (5) gives
$$
Q_N=e^{-D_N}R_N,\qquad
R_N=\prod_{r}(1-e^{-\gamma_r})^{-1}.
\tag{6}
$$
On shell $m=\|n\|_\infty\ge2$, elementary sine and circular-distance bounds give
$$
\frac{2m}{L}\le\omega^N_{n,\sigma}(t)\le\frac{C m}{L}.
\tag{7}
$$
At most $24m^2+2$ spatial labels lie on a full cubic shell. Including three branches and two copies gives at most $150m^2$ real coordinates for $m\ge2$. Thus, for every fixed $T>0$,
$$
1\le R_N\le
C_{T,L}:=
\exp\!\left[
150\sum_{m=2}^{\infty}m^2
       \{-\log(1-e^{-2mT/L})\}
\right]<\infty .
\tag{8}
$$
No restriction $T\ge12L$ is needed for finiteness.

## 3. Shell comparison: only constant paths retain an unsubtracted trace

For a periodic scalar function define
$$
J_s(f)=\inf_{y\in H^1_{\rm per}}
 \left(\|f-y\|_2^2+s^{-2}\|y'\|_2^2\right)
=T\sum_{k\in\mathbb Z}|\widehat f_k|^2
 \frac{\nu_k^2}{s^2+\nu_k^2},
\qquad \nu_k=\frac{2\pi k}{T}.
\tag{9}
$$
Fourier coefficients use $1/T$, and time integrals are unnormalized.

The source's one-coordinate estimates are dimension independent. For clarity, put $s=m/L$ and $r=q+\omega$, so $cs\le r\le Cs$. For any periodic competitor $y$, $u=q-y$ satisfies
$$
u'+ru=r(\omega-y)-y'.
$$
Testing against $u$ and using the lower bound on $r$ gives
$$
\|\omega-q\|_2^2\le C J_s(\omega).
\tag{10}
$$
The frequency map $\alpha\mapsto\omega^N_{n,\sigma}$ is $2\pi/L$-Lipschitz. Clip competitors for $\alpha$ into the chart before composing; its interval projection does not increase either term in (9). Therefore
$$
D_{n,\sigma}^N\le \frac{C}{mL}J_{m/L}(\alpha).
\tag{11}
$$

For the reverse inequality, use plus-branch momenta
$$
n_1=m,\qquad
\lceil m/2\rceil\le n_2,n_3\le m,\qquad
2\le m\le\lfloor N/8\rfloor.
$$
There are at least $m^2/4$ distinct such reality orbits. Choose one real coordinate in each; multiplicities beyond this are unnecessary. On the chart the first sine is at least each of the other two, and its cosine stays uniformly positive. Hence
$$
\frac cL\le\partial_\alpha\omega^N_{n,+}\le\frac CL.
$$
The inverse frequency map on the chart is $CL$-Lipschitz. Its range contains $q(t)$, since the Riccati width lies between the actual frequency extrema. The competitor $y=\omega_{\rm chart}^{-1}(q)$ obeys
$$
\|\alpha-y\|_2\le CL\|\omega-q\|_2,\qquad
\|y'\|_2\le CLs\|\omega-q\|_2.
$$
Consequently $J_s(\alpha)\le CL^2\|\omega-q\|_2^2$. Using $q\le Cs$ in (4), then counting the selected orbits, proves
$$
\boxed{
\frac cL\sum_{m=2}^{\lfloor N/8\rfloor}mJ_{m/L}(\alpha)
\le D_N[\alpha]\le
\frac CL\sum_{m=2}^{\lfloor N/2\rfloor}mJ_{m/L}(\alpha).
}
\tag{12}
$$
Constants can depend on the fixed chart and copy convention but not on $N$ or the chosen path.

If $\alpha$ is not constant as an $L^2$ class, some coefficient
$\widehat\alpha_k$, $k\ne0$, is nonzero. For $m\ge L|\nu_k|$,
$$
m\frac{\nu_k^2}{(m/L)^2+\nu_k^2}
\ge\frac{L^2\nu_k^2}{2m}.
$$
The lower bound in (12) thus grows at least as a positive path-dependent constant times $\log N$. Equations (6)–(8) imply $Q_N\to0$ through all cutoffs. In fact this one Fourier mode already gives $Q_N\le C N^{-\eta}$ eventually for some $\eta>0$.

For a constant path, $q=\omega$, so $D_N=0$; fixed modes converge to their continuum frequencies and the thermal tail is uniformly summable by (8). Therefore $Q_N$ has a finite limit at least one.

This proves the exact dichotomy
$$
\boxed{
\liminf_{N\to\infty}Q_N(T;\alpha)>0
\quad\Longleftrightarrow\quad
\alpha\text{ is constant almost everywhere}.
}
\tag{13}
$$
The extra factor $m$ in (12), coming from the third spatial direction, is the change from the two-dimensional spatial $H^{1/2}$ criterion.

The same conclusion holds after the single residual global Cartan charge-zero projection. Each charged reality orbit has two equal widths. Its twist factor is $(1-2M\cos\phi+M^2)^{-1}$, with $M=e^{-\gamma}$; its Fourier series has nonnegative coefficients and constant coefficient at least one. The product's constant coefficient lies between one and its untwisted value. The loss $D_N$ is unaffected. This concerns one global $U(1)$ projection only.

## 4. Smooth-path coefficient and finite renormalized determinant

Assume now $\alpha\in C^2_{\rm per}([0,T];[0,1/2])$. All constants in this section may depend on its fixed $C^2$ norm, $L$, and $T$.

### 4.1 A summable one-coordinate remainder

Set $\zeta=\omega-q$ and $v=\omega'/(2\omega)$. Then
$$
\zeta'+(q+\omega)\zeta=\omega',\qquad
(\zeta-v)'+(q+\omega)(\zeta-v)=-v'+\zeta v.
\tag{14}
$$
The periodic solution estimate for $z'+rz=g$, with $r\ge cm/L$, is
$\|z\|_\infty\le C_Lm^{-1}\|g\|_\infty$.

Uniform dispersion derivatives on the hard set satisfy
$$
|\partial_\alpha\omega|\le C_L,\qquad
|\partial_\alpha^2\omega|\le C_L/m.
$$
Equations (7) and (14) consequently give
$$
\|\zeta\|_\infty+\|v\|_\infty\le C/m,\qquad
\|\zeta-v\|_\infty\le C/m^2.
$$
Since $1/q-1/\omega=O(m^{-3})$,
$$
\boxed{
D_{n,\sigma}^N
=\int_0^T\frac{|\omega_{n,\sigma}^{N\,\prime}|^2}
                   {16(\omega_{n,\sigma}^N)^3}\,dt
 +\mathcal R_{n,\sigma}^N,
\qquad
|\mathcal R_{n,\sigma}^N|\le C m^{-4}.
}
\tag{15}
$$
The shell multiplicity is $O(m^2)$, so the total remainder is absolutely summable uniformly in $N$. For any fixed mode the dispersion, periodic width, and integrand converge. The sum of remainders therefore has a finite limit. This is an estimate of the actual Riccati solution, not an unbounded adiabatic remainder.

### 4.2 The coefficient and the lattice finite part

Put
$$
A_N(a)=2\sum_{n\in\Lambda_N^{\mathrm h}}\sum_{\sigma=\pm1}
 \frac{(\partial_a\omega^N_{n,\sigma}(a))^2}
      {16(\omega^N_{n,\sigma}(a))^3}.
\tag{16}
$$
The leading term in (15), summed over real coordinates, is
$\int A_N(\alpha)|\alpha'|^2dt$.

For fixed $n$, the continuum one-coordinate coefficient is
$$
a_{n,\sigma}^\infty(a)=
\frac{L}{32\pi}
\frac{(n_1+\sigma a)^2}{|n+\sigma a e_1|^5}.
\tag{17}
$$
Let $F(x)=x_1^2/|x|^5$. The homogeneous lattice sum satisfies
$$
\sum_{2\le\|n\|_\infty\le M}F(n)
=\frac{4\pi}{3}\log M+O(1).
\tag{18}
$$
One direct proof compares the value on each unit cell with its integral. The cell error is bounded by $C|n|^{-4}$, summable in three dimensions. The integral over homothetic cubic annuli has logarithmic radial integral and angular integral
$\int_{\mathbb S^2}u_1^2d\Omega=4\pi/3$.

The four charged labels per momentum give
$$
4\,\frac{L}{32\pi}\,\frac{4\pi}{3}
=\frac L6.
\tag{19}
$$
This records the multiplicity explicitly.

There is a finite part, not merely an $O(1)$ bound:
$$
A_N(a)-\frac L6\log N\longrightarrow B_{\rm lat}(a)
\quad\text{uniformly on }[0,1/2].
\tag{20}
$$
Here is a construction that also specifies the regulator dependence.

At $a=0$, write $A_N(0)=N^{-3}\sum h(n/N)$, omitting the same hard-complement labels, where
$$
h(y)=\frac{\pi^2L}{8}
 \frac{\sin^2(\pi y_1)\cos^2(\pi y_1)}
      {[\sum_{i=1}^3\sin^2(\pi y_i)]^{5/2}}.
$$
Near zero,
$h(y)=\frac{L}{8\pi}F(y)+O(|y|^{-1})$.
Choose a smooth radial cutoff supported strictly inside the centered unit cube and equal to one near zero. Subtract the cutoff times $\frac L{8\pi}F$. The remainder's Riemann sums converge: its $O(|y|^{-1})$ singularity contributes at most $C\delta^2$ uniformly from a ball of radius $\delta$. For the subtracted homogeneous part, the cell-error argument used in (18) is absolutely summable. The cutoff-derivative contribution tends to zero, while the radial integral has exactly the coefficient $L/6$ of $\log N$. Thus
$$
C_{\rm lat}:=\lim_N[A_N(0)-(L/6)\log N]
$$
exists. Changes at the centered cutoff's boundary, including even/odd representatives, contribute $O(N^{-1})$.

For any chart value, differentiation of the coefficient in (16) bounds its change from $a=0$, per real coordinate, by $C_Lm^{-4}$. Dominated convergence therefore yields the explicit uniformly convergent series
$$
B_{\rm lat}(a)=C_{\rm lat}
+\frac{L}{16\pi}
\sum_{\substack{n\in\mathbb Z^3\\\|n\|_\infty\ge2}}
 \big[F(n+a e_1)+F(n-a e_1)-2F(n)\big].
\tag{21}
$$
The finite constant depends on the stipulated lattice regulator and omitted low set. No numerical value for it is asserted.

Combining (15) and (20) proves (1), with a finite real $D_{\rm ren}[\alpha]$. Equivalently one may define it as the convergent sum of the continuum remainders in (15), plus
$\int B_{\rm lat}(\alpha)|\alpha'|^2dt$.

Fixed widths converge, and the thermal tail (8) is uniform, so
$R_N\to R_\infty\in[1,C_{T,L}]$. Consequently
$$
\boxed{
\exp\!\left[\frac L6\log N\int_0^T|\alpha'|^2dt\right]
Q_N(T;\alpha)
\longrightarrow
e^{-D_{\rm ren}[\alpha]}R_\infty
\in(0,\infty).
}
\tag{22}
$$
For the residual charge projection, the twist products converge uniformly in the angle by the same exponential tail bound. Their constant coefficients remain at least one. Thus (22) also has a finite positive projected version.

### 4.3 What the subtraction would mean

The divergent hard contribution to an effective background action is
$$
+\frac L6\log N\int|\alpha'|^2dt.
$$
Removing it multiplies the conditional trace by the factor in (22), or formally adds the negative of this functional to the bare background action. It distinguishes a constant path from any nonconstant smooth one, so it cannot be replaced by one path-independent scalar vacuum counterterm.

This calculation does not prove that such a bare subtraction admits a stable positive common Hamiltonian. Nor does it construct a measure on rough paths for which the renormalized conditional factors converge in expectation. The pointwise $C^2$ result cannot be inserted into a Brownian-path average by asserting almost-sure $C^2$ regularity. The coefficient is for this declared oscillator model and is not asserted to be a Yang–Mills beta-function coefficient.

### 4.4 A cutoff-dependent amplitude window

The proof also identifies a precise way a cutoff-dependent path family can avoid (13), which concerns a fixed path. Let $a\in(0,1/2)$, $u\in C^2_{\rm per}([0,T];\mathbb R)$, and
$$
\alpha_N(t)=a+\varepsilon_Nu(t),\qquad
\varepsilon_N\to0,
$$
with the path inside the chart for all sufficiently large $N$. Let
$Q_\infty^{\rm frozen}(T;a)$ denote the finite positive limiting hard thermal trace of the constant path $a$.

In (14), $\omega'=O(\varepsilon_N)$ and
$\omega''=O(\varepsilon_N)+O(\varepsilon_N^2/m)$.
Therefore $\zeta,v=O(\varepsilon_N/m)$ and
$\zeta-v=O(\varepsilon_N/m^2)$; the remainder in (15) improves to
$O(\varepsilon_N^2m^{-4})$. Its full sum is
$O(\varepsilon_N^2)$. The uniform finite-part bound in (20) now gives
$$
D_N[\alpha_N]
=\frac L6\,\varepsilon_N^2\log N
       \int_0^T|u'|^2dt+O(\varepsilon_N^2).
\tag{22a}
$$
Every fixed-mode frequency and width tends to the frozen value at $a$, and the thermal tail in (8) stays uniform. Thus, whenever
$\varepsilon_N^2\log N\to\lambda<\infty$,
$$
\boxed{
Q_N(T;\alpha_N)\longrightarrow
Q_\infty^{\rm frozen}(T;a)
 \exp\!\left[-\frac{L\lambda}{6}\int_0^T|u'|^2dt\right].
}
\tag{22b}
$$
The proof is uniform for $u$ in a fixed bounded $C^2$ set and $a$ in a compact subinterval of the chart. In particular
$\varepsilon_N=(\log N)^{-1/2}$ gives $\lambda=1$.
If $\varepsilon_N^2\log N\to0$, the frozen trace is recovered. If that product diverges and $u$ is nonconstant, the trace tends to zero.

This is a statement about specified shrinking path families. It does not show that the actual soft or global-mode law has this amplitude scale or $C^2$ support. A limiting average requires a separate tightness/integrability statement for that law. The same argument works for the residual charge projection with its own frozen thermal factor.

## 5. Exact repeated-path cancellation and a positive transfer countercheck

Let $\alpha^{[2]}$ be the exact repetition of a prescribed $T$-periodic path on $[0,2T]$. The positive periodic Riccati solution also repeats, by uniqueness. For every real coordinate,
$$
\gamma_r(2T;\alpha^{[2]})=2\gamma_r(T;\alpha),
\qquad
D_r(2T;\alpha^{[2]})=2D_r(T;\alpha).
$$
Therefore, at every cutoff,
$$
\boxed{
\frac{Q_N(T;\alpha)^2}{Q_N(2T;\alpha^{[2]})}
=\prod_r\frac{1+e^{-\gamma_r}}{1-e^{-\gamma_r}}
=\prod_r\coth(\gamma_r/2).
}
\tag{23}
$$
It converges to a finite positive limit by the thermal shell tail, irrespective of whether the individual hard traces vanish. For $q_T=e^{-2T/L}$,
$$
\log\frac{Q_N(T;\alpha)^2}{Q_N(2T;\alpha^{[2]})}
\le
300\,\frac{q_T(1+q_T)}{(1-q_T)^4}.
\tag{24}
$$
Here $\log[(1+x)/(1-x)]\le2x/(1-x)$, and
$\sum_{m\ge1}m^2q^m=q(1+q)/(1-q)^3$.
At $T\ge12L$, one may use $q_T<1/4096$. Then $1+q_T<5/4$ and $(1-q_T)^{-4}<4$, making the right side less than $1500/4096<1/2<\log2$. Hence the ratio is strictly below two uniformly in $N$.

For a general time-ordered product this is a trace quotient, not automatically the purity of a positive density operator. Impose the additional symmetry
$\alpha(t)=\alpha(T-t)$ almost everywhere. Writing $V_N=U_N(T/2,0)$, the reversed ordering in the second half gives
$$
U_N(T,0)=V_N^*V_N.
$$
It is a positive trace-class transfer, and exact repetition gives $U_N(2T,0)=U_N(T,0)^2$. Thus (23) is genuinely its inverse purity. A nonconstant smooth example is $\alpha(t)=(1+\cos(2\pi t/T))/4$.

The same loss cancellation survives the residual charge-zero projection. Its excitation trace is a positive sum over charge-zero occupation numbers; the denominator at $2T$ is at least one after the loss is removed. Bounding the numerator by the square of the full thermal factor gives the right side of (24) again. Under the time-reflection condition the projected transfer remains positive, so the projected inverse purity also lies below two at $T\ge12L$.

This countercheck is why (13) and (22) do not establish a two-period obstruction by themselves. Repetition of a prescribed path is also different from independently integrating all background paths at two periods under a physical common action. That latter problem remains open.

## 6. Disposition and next decisive questions

The original two-dimensional spatial B4/G4 claims are not refuted by this dimension extension. The defined three-dimensional comparison gives a new exact obstruction to carrying their unchanged frozen-vacuum-subtracted hard trace into an arbitrary smooth dynamical background with a cutoff-uniform lower factor.

For a physical application, the next inputs are the actual field content and multiplicities, the full gauge/constraint measure and changing mode basis, a permitted common renormalized action, control on its actual rough path measure, and a fixed-physical-clock transfer or observable identification. A4's spatial-exterior and original-Wilson-normalization obligations are unaffected.

**Verification boundary:** all calculations here are analytical. Source acquisition, text writing and hashing are bookkeeping only. No numerical data, control replay, mathematical program, proof build, or model-generated scientific sample is part of the evidence. The note is an internal same-model-family derivation; it is not independent external certification.
