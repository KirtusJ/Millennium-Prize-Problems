# The full prescribed gauge-Gaussian determinant on its logarithmic derivative domain

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director A4, GPT-6 Astra Pro; 29 November 2026.

**Status:** analytical manuscript, internally reviewed. The author and root reviews share one model family.

This note extends the declared hard-mode background-Feynman-gauge determinant of A4 PR67. It combines scalar and spin terms at each common spatial cutoff before taking any possibly infinite limit. It is exact in the prescribed background in the positive domain stated below, and Gaussian in the fluctuation fields. It is not a locally constrained gauge theory, physical heat trace, or continuum-state survival theorem.

The new ingredient is a uniformly summable scalar comparison using only the first derivative of the path. Together with B4 PR69's spin comparison, it gives a positive combined spatial symbol. The fixed reference background requires a mean condition for a pure `O(E)` conclusion; a finite frozen thermal correction gives the precise arbitrary-mean extension.

## 1. Fixed conventions and main theorem

Fix $L,T>0$, $e=2\pi/L$, and $a\in(0,1/2)$. Let
$$
0<\varepsilon_0\le\tfrac12\min(a,1/2-a),
\qquad 0<\delta_0\le e/16.
$$
Let $\alpha$ be a real periodic $W^{1,\infty}$ path, represented by its Lipschitz representative, such that
$$
\eta=\|\alpha-a\|_\infty\le\varepsilon_0,
\qquad d=\|\alpha'\|_\infty\le\delta_0.
\tag{1}
$$
For the principal theorem also require
$$
\frac1T\int_0^T\alpha(t)\,dt=a.
\tag{2}
$$
Write $f=\alpha'$ for the weak derivative and $E=\int_0^T|f|^2$.

For every displayed charged label $r=(n,\sigma)$, with $n\in\mathbb Z^3$, $m=\|n\|_\infty\ge2$, and $\sigma=\pm1$, define
$$
\omega_r(t)=e|n+\sigma\alpha(t)e_1|,
\quad A_r=-\partial_t^2+\omega_r(t)^2,
\quad v_r(t)=2\sigma e f(t),
$$
$$
\omega_{r,0}=e|n+\sigma a e_1|,
\qquad A_{r,0}=-\partial_t^2+\omega_{r,0}^2.
\tag{3}
$$
The domain of every operator is periodic $H^2$. For a positive $P$ with bounded potential difference from $A_{r,0}$, use the real relative determinant
$$
\operatorname{ldet}(P;A_{r,0})
=\log\det_F\bigl[I+A_{r,0}^{-1/2}(P-A_{r,0})A_{r,0}^{-1/2}\bigr].
\tag{4}
$$
At the common continuum spatial cube cutoff, retain the exact PR67 definition
$$
\Gamma_M[\alpha;a]
=\sum_{r:m\le M}\left\{
\tfrac12\operatorname{ldet}(A_r+v_r;A_{r,0})
+\tfrac12\operatorname{ldet}(A_r-v_r;A_{r,0})
-\int_0^T(\omega_r-\omega_{r,0})\,dt\right\}.
\tag{5}
$$
Every displayed momentum and both charges occur once. There is no additional reality or copy factor in (5). At zero spin, this is the two-real-scalar-copy determinant count. The other two Lorentz components cancel the complex ghost; neutral factors cancel in this relative expression. The last term is the specified, path-dependent instantaneous zero-point subtraction. It is not a scalar vacuum constant or an asserted subtraction for the full physical theory.

Use
$$
\nu_j=2\pi j/T,
\quad \widehat\alpha_j=T^{-1}\int_0^T\alpha(t)e^{-i\nu_jt}\,dt,
\quad E_j=T\nu_j^2|\widehat\alpha_j|^2,
\quad E=\sum_{j\ne0}E_j,
$$
and define
$$
\mathcal Q_L(\alpha)=\sum_{j\ne0}E_j\log(1+L|\nu_j|)
\in[0,+\infty],\qquad \kappa=\frac{11L}{6}.
\tag{6}
$$

**Theorem.** For every path satisfying (1)–(2), the common-cutoff limit
$$
\Gamma_{\rm ren}[\alpha;a]
=\lim_{M\to\infty}\bigl[\Gamma_M[\alpha;a]+\kappa E\log M\bigr]
\tag{7}
$$
exists in $\mathbb R\cup\{+\infty\}$. It is finite if and only if $\mathcal Q_L(\alpha)<\infty$. When finite,
$$
\boxed{\bigl|\Gamma_{\rm ren}[\alpha;a]-\kappa\mathcal Q_L(\alpha)\bigr|
\le CE,}
\tag{8}
$$
where $C$ depends only on $a,L,T,\varepsilon_0,\delta_0$. No constant depends on a second derivative, a temporal Fourier cutoff, or the distribution of energy among temporal frequencies. If $\mathcal Q_L=+\infty$, the sequence in (7) tends to $+\infty$.

There is also a finite-cutoff lower bound
$$
\Gamma_M+\kappa E\log M
\ge \sum_{j\ne0}E_j S_{M,j}-CE,
\tag{9}
$$
where $S_{M,j}\ge0$ increases with $M$ and is defined in (31) below. This proves the divergent case from the combined expression, without adding an infinite negative scalar limit to an infinite positive spin limit.

All limits remove the spatial cutoff at a fixed path. No claim of a joint path-cutoff limit, integrated path law, or physical state survival is made.

## 2. Positivity, Riccati width, and the exact scalar determinant identity

On the hard set,
$$
\omega_r(t)\ge e(m-1/2)\ge3em/4.
$$
Since $\|v_r\|_\infty\le2ed$, (1) gives
$$
\|A_r^{-1/2}v_rA_r^{-1/2}\|\le1/18,
\qquad A_r\pm v_r\ge(17/18)A_r>0.
\tag{10}
$$
Bounded measurable potentials preserve the common periodic $H^2$ domain. The reference inverse square root is Hilbert–Schmidt on the one-dimensional time circle, so the perturbation in (4) is trace class. These determinants have a real phase throughout the stated domain; no differentiability of $f$ is required.

### 2.1 Existence and elementary coercivity

For a positive continuous periodic frequency $\omega$, the scalar equation
$$
q'=\omega^2-q^2
\tag{11}
$$
has a unique positive periodic solution. The interval $[\min\omega,\max\omega]$ is forward invariant. Its continuous period map maps this compact interval into itself, hence has a fixed point. The difference of two positive solutions solves $z'=-(q_1+q_2)z$; periodicity then gives uniqueness. In particular
$$
\min\omega\le q(t)\le\max\omega.
\tag{12}
$$
For the present Lipschitz frequencies, $q$ is $C^1$, and $\omega-q$ belongs to $H^1$. All subsequent differential identities hold almost everywhere.

For a real periodic coefficient $b\ge b_*>0$, the periodic inverse of $\partial_t+b$ on $L^2$ exists and has norm at most $b_*^{-1}$. Indeed periodic integration gives
$$
\operatorname{Re}\langle z,(\partial_t+b)z\rangle
=\int_0^T b|z|^2\ge b_*\|z\|_2^2.
\tag{13}
$$
Existence follows directly from the first-order integrating factor and the nonzero period multiplier. Thus (13) applies with no derivative bound on $b$.

### 2.2 Determinant formula for continuous positive frequencies

Put
$$
\gamma=\int_0^Tq(t)\,dt,
\qquad D=\int_0^T\frac{(\omega-q)^2}{4q}\,dt.
$$
Integrating (11) divided by $q$ yields $\int\omega^2/q=\int q$, so
$$
2D=\gamma-\int_0^T\omega.
\tag{14}
$$
The relative determinant satisfies
$$
\operatorname{ldet}(A;A_0)
=2\log\frac{\sinh(\gamma/2)}{\sinh(T\omega_0/2)}.
\tag{15}
$$
Here is a direct verification beyond smooth backgrounds. Extend the positive periodic potential to the line. Let
$$
y_+(t)=\exp\!\left(\int_0^tq\right),\qquad
y_-(t)=y_+(t)\int_t^\infty y_+(s)^{-2}\,ds.
$$
These solve $y''=\omega^2y$, have Floquet multipliers $e^{\gamma}$ and $e^{-\gamma}$, and satisfy $y_+'y_--y_+y_-'=1$. Write $p=y_+y_-$; then $p$ is positive periodic and
$$
-p'+2qp=1.
$$
The Green function on the line is $y_+(\min(t,s))y_-(\max(t,s))$. Periodizing it gives diagonal $p(t)\coth(\gamma/2)$. Under a bounded potential variation $\dot V$, differentiating (11) gives $(\partial_t+2q)\dot q=\dot V$. Pairing with $p$ proves $\dot\gamma=\int p\dot V$. The derivative of the relative Fredholm logarithm is therefore
$$
\operatorname{Tr}(A^{-1}\dot V)
=\coth(\gamma/2)\dot\gamma
=\frac{d}{ds}\,2\log\sinh(\gamma/2).
$$
Integrate along the positive bounded-potential segment from $\omega_0^2$ to $\omega^2$; at its start both relative expressions vanish. This proves (15). All line integrals and periodizations converge exponentially by the positive hard bound. No second path derivative is used.

Combining (14)–(15) gives the exact one-label formula
$$
\operatorname{ldet}(A;A_0)-\int_0^T(\omega-\omega_0)
=2D+2\log\frac{1-e^{-\gamma}}{1-e^{-T\omega_0}}.
\tag{16}
$$

Define the charged thermal product
$$
\mathscr R_M[\alpha]=\prod_{r:m\le M}(1-e^{-\gamma_r})^{-2}.
\tag{17}
$$
The exponent two is the scalar copy count. Neutral thermal factors could be included on both sides of any ratio and would cancel. With
$$
D_M^{\rm sc}=2\sum_{r:m\le M}D_r,
\qquad
\Delta_M=\frac12\sum_{r:m\le M}\operatorname{Tr}\log(I-X_r^2),
\quad X_r=A_r^{-1/2}v_rA_r^{-1/2},
$$
relative determinant composition and (16) give, at every finite spatial cutoff,
$$
\boxed{\Gamma_M=D_M^{\rm sc}+\Delta_M
-\log\frac{\mathscr R_M[\alpha]}{\mathscr R_M[a]}.}
\tag{18}
$$
This is the only scalar-plus-spin decomposition used; neither separate renormalized limit is taken in the proof.

## 3. New scalar comparison with only one weak derivative

Fix a displayed label and abbreviate $\omega_0=\omega_r(a)$, $h_0=\partial_a\omega_r(a)$. Uniformly on the chart,
$$
\omega,q,\omega_0\asymp m,
\quad |\partial_\alpha\omega|\le C,
\quad |\partial_\alpha^2\omega|\le C/m,
\quad |\omega-\omega_0|+|q-\omega_0|\le C\eta.
\tag{19}
$$
The last assertion uses (12), not a derivative of $q$.

Let
$$
\zeta=\omega-q,
\qquad z_0=(\partial_t+2\omega_0)^{-1}(h_0f).
$$
The chain rule for the Lipschitz frequency and (11) give
$$
(\partial_t+q+\omega)\zeta
=h(\alpha)f,
\qquad h(\alpha)=\partial_\alpha\omega(\alpha).
$$
Equation (13) therefore gives
$$
\|\zeta\|_2+\|z_0\|_2\le C\sqrt E/m.
\tag{20}
$$
Subtract the frozen equation in a form with a constant left side:
$$
(\partial_t+2\omega_0)(\zeta-z_0)
=[h(\alpha)-h_0]f-[q+\omega-2\omega_0]\zeta.
$$
The first coefficient is bounded by $C\eta/m$, the second by $C\eta$. Applying (13) and (20) gives
$$
\|\zeta-z_0\|_2\le C\eta\sqrt E/m^2.
\tag{21}
$$
Finally,
$$
D_r-\frac{\|z_0\|_2^2}{4\omega_0}
=\int\frac{\zeta^2-z_0^2}{4\omega_0}
+\int\frac{\zeta^2}{4}\left(\frac1q-\frac1{\omega_0}\right).
$$
Cauchy–Schwarz, (19)–(21) imply the exact nonlinear bound
$$
\boxed{\left|D_r-\frac{\|z_0\|_2^2}{4\omega_0}\right|
\le C\eta E/m^4.}
\tag{22}
$$
This is summable after the $O(m^2)$ shell count. The scalar argument actually needs only a small chart-contained $H^1$ path; the stronger $W^{1,\infty}$ assumption is retained for the spin-operator positivity.

For $j\ne0$, set
$$
w_{j,r}=\frac{\nu_j^2}{4\omega_{r,0}^2+\nu_j^2},
\qquad
c_r=\frac{h_0^2}{8\omega_{r,0}^3}
=\frac{e^2p_{1,r}^2}{8\omega_{r,0}^5},
\qquad p_{1,r}=e(n_1+\sigma a).
\tag{23}
$$
Parseval applied to $z_0$ and the factor two in $D_M^{\rm sc}$ gives
$$
D_M^{\rm sc}
=\sum_{j\ne0}E_j\sum_{r:m\le M}c_r(1-w_{j,r})
+R_M^{\rm sc},
\qquad |R_M^{\rm sc}|\le C\eta E.
\tag{24}
$$
The remainder series converges absolutely as $M\to\infty$. No uniform bound on $\alpha''$, no expansion in a fixed profile, and no interchange of differentiation with an infinite spatial sum has entered.

## 4. Spin comparison on the same cutoff

B4 PR69 proves the corresponding spin estimate directly for the class (1). For completeness, the estimates needed here are retained explicitly. Put $G_0=A_{r,0}^{-1}$ and $X_0=G_0^{1/2}v_rG_0^{1/2}$. Since
$$
\|G_0^{1/2}(A_r-A_{r,0})G_0^{1/2}\|\le3\eta/m<1/2,
$$
write $A_r^{-1}=G_0^{1/2}S_rG_0^{1/2}$ with $\|S_r-I\|\le C\eta/m$ and $\|S_r\|\le C$. The squared constant-frequency Green kernel has mass $O(m^{-3})$. Consequently
$$
\operatorname{Tr}X_0^2\le CE/m^3,
\qquad
|\operatorname{Tr}X_r^2-\operatorname{Tr}X_0^2|
\le C\eta E/m^4.
$$
The logarithm series and (10) give
$$
\left|\tfrac12\operatorname{Tr}\log(I-X_r^2)
+\tfrac12\operatorname{Tr}X_r^2\right|
\le Cd^2E/m^7.
\tag{25}
$$
The identity underlying these bounds is trace cyclicity
$\operatorname{Tr}X_r^2=\operatorname{Tr}(S_rX_0S_rX_0)$, not a commutation of the potential with its resolvent.

For the periodic Green function
$$
G_\omega(s)=\frac{e^{-\omega s}+e^{-\omega(T-s)}}{2\omega(1-e^{-\omega T})},
$$
direct integration gives for every nonzero Fourier frequency
$$
\int_0^TG_\omega(s)^2e^{-i\nu_js}\,ds
=\frac{\coth(\omega T/2)}{\omega(4\omega^2+\nu_j^2)}.
$$
The zero-frequency cross term is irrelevant because $f$ has zero mean. Define
$$
b_r=\frac{e^2}{2\omega_{r,0}^3},
\qquad \chi_r=\coth(\omega_{r,0}T/2)-1\ge0.
$$
Parseval then yields the finite-cutoff identity
$$
\Delta_M
=-\sum_{j\ne0}E_j\sum_{r:m\le M}
b_r(1-w_{j,r})(1+\chi_r)+R_M^{\rm sp},
$$
$$
|R_M^{\rm sp}|\le C(\eta+d^2)E.
\tag{26}
$$
Its remainder is absolutely convergent by the one-label powers in (25). These arguments require bounded measurable $f$ and bounded multiplication potentials only.

## 5. The centered thermal ratio is uniformly O(E)

The products in (17) converge, because $\gamma_r\ge cTm$ and the number of labels on a shell is $O(m^2)$. A bound by the amplitude alone is insufficient for the desired theorem. The zero mean in (2) supplies the stronger estimate.

Put $u=\alpha-a$ and $s=q_r-\omega_{r,0}$. Subtraction of the frozen Riccati equation gives
$$
s'+(q_r+\omega_{r,0})s
=2e^2\sigma(n_1+\sigma a)u+e^2u^2.
$$
The right side has $L^2$ norm at most $Cm\|u\|_2$. Coercivity (13) implies
$$
\|s\|_2\le C\|u\|_2.
$$
Integration of the original Riccati equation and $\int u=0$ give exactly
$$
2\omega_{r,0}\int_0^Ts
=e^2\|u\|_2^2-\|s\|_2^2.
$$
Therefore
$$
|\gamma_r-T\omega_{r,0}|\le C\|u\|_2^2/m.
\tag{27}
$$
On the positive hard range, the derivative of $\log(1-e^{-\gamma})$ is at most $Ce^{-cmT}$. Summing the absolute logarithmic differences proves
$$
\left|\log\frac{\mathscr R_M[\alpha]}{\mathscr R_M[a]}\right|
\le C\|u\|_2^2\le C\left(\frac{T}{2\pi}\right)^2E,
\tag{28}
$$
uniformly in $M$, by the periodic mean-zero Poincaré inequality. The ratio converges with an absolutely summable tail. Equation (28) is distinct from both the instantaneous zero-point subtraction and the kinetic counterterm.

## 6. Positive combined symbol before cutoff removal

Define the combined coefficient per displayed label
$$
k_r=b_r-c_r
=b_r\left(1-\frac{p_{1,r}^2}{4\omega_{r,0}^2}\right).
$$
The decisive pointwise inequalities are
$$
\boxed{\tfrac34 b_r\le k_r\le b_r.}
\tag{29}
$$
In particular no positivity is obtained by subtracting two infinite expressions.

The homogeneous parts are
$$
b_r\sim\frac{L}{4\pi}|n|^{-3},
\qquad c_r\sim\frac{L}{16\pi}n_1^2|n|^{-5}.
$$
Summing the two charges and the angular integrals $4\pi$ and $4\pi/3$ gives
$$
\kappa=2L-L/6=11L/6,
\qquad
C_M:=\sum_{r:m\le M}k_r-\kappa\log M
\longrightarrow C_\infty(a)\in\mathbb R.
\tag{30}
$$
For clarity, existence of the finite part follows by comparing the homogeneous cell integrals with the cube sum. The derivative has order $m^{-4}$; after the shell count this error is summable. Bounded shifts also change only a summable tail. This establishes a bounded sequence $C_M$ for the declared continuum cube and hard exclusions.

Set
$$
S_{M,j}=\sum_{r:m\le M}k_rw_{j,r},
\qquad
H_{M,j}=\sum_{r:m\le M}b_r(1-w_{j,r})\chi_r.
\tag{31}
$$
Both are nonnegative. Moreover
$$
0\le H_{M,j}\le\sum_r b_r\chi_r=:C_{\rm th}<\infty
\tag{32}
$$
uniformly in $M,j$.

Combine (18), (24), and (26) now, while the common spatial cutoff is still finite. With $R_M=R_M^{\rm sc}+R_M^{\rm sp}$, obtain the exact identity
$$
\boxed{\begin{aligned}
\Gamma_M+\kappa E\log M
={}&-C_ME+\sum_{j\ne0}E_jS_{M,j}
-\sum_{j\ne0}E_jH_{M,j}+R_M\\
&-\log\frac{\mathscr R_M[\alpha]}{\mathscr R_M[a]}.
\end{aligned}}
\tag{33}
$$
All temporal sums in (33) are finite at a fixed spatial cutoff, since $\sum E_j=E<\infty$. The remainder converges absolutely and obeys
$$
|R_M|\le C(\eta+d^2)E.
\tag{34}
$$
Equations (28), (30), (32), and (34) prove (9).

### 6.1 Uniform spatial symbol

For each nonzero $j$, the full positive sum
$$
S_j=\sum_r k_rw_{j,r}
$$
converges; its large-$m$ tail is bounded by $C(L|\nu_j|)^2m^{-3}$ per shell. Uniformly over all nonzero $j$,
$$
\boxed{|S_j-\kappa\log(1+L|\nu_j|)|\le C_{\rm sym}.}
\tag{35}
$$
Indeed a shell of $k_r$ has mass at most $C/m$ by (29). For $L|\nu_j|\ge2$, compare $w$ with the sharp cutoff at $R=\lceil L|\nu_j|\rceil$. Below $R$, the deficit is bounded by
$$
\frac C{(L|\nu_j|)^2}\sum_{m\le R}m=O(1).
$$
Above $R$, the weighted tail is bounded by
$$
C(L|\nu_j|)^2\sum_{m>R}m^{-3}=O(1).
$$
Apply (30) at $R$. The remaining nonzero temporal frequencies with $L|\nu_j|<2$ are covered by enlarging the constant; there are only finitely many for fixed $L,T$.

### 6.2 Extended-real limit without cancellation

The terms $-C_ME$, $R_M$, and the thermal logarithmic ratio in (33) converge finitely. The spin thermal term converges finitely by (32), dominated convergence, and $\sum E_j=E$.

The only potentially infinite term has nonnegative summands. Monotone convergence gives
$$
\sum_{j\ne0}E_jS_{M,j}
\uparrow\sum_{j\ne0}E_jS_j\in[0,+\infty].
\tag{36}
$$
The uniform bounded difference (35) implies
$$
\sum_{j\ne0}E_jS_j<\infty
\quad\Longleftrightarrow\quad\mathcal Q_L(\alpha)<\infty.
$$
When finite, the difference between these two weighted sums is at most $C_{\rm sym}E$; all other terms are bounded by $CE$. This proves (7)–(8). When $\mathcal Q_L=+\infty$, (36) diverges and every other term in (33) has a finite limit, proving the asserted $+\infty$ behavior.

Thus the renormalized relative weight, defined by the same common cutoff,
$$
\lim_M\exp[-\Gamma_M-\kappa E\log M],
$$
is positive and finite exactly when $\mathcal Q_L$ is finite, and is zero when $\mathcal Q_L=+\infty$. This is a pointwise statement about the declared comparison determinant, not a normalized physical state or path probability.

## 7. Arbitrary means: the finite frozen term is necessary

Drop (2), retaining (1), and put $\mu=T^{-1}\int\alpha$. Define
$$
V_a(\mu)=-\log\frac{\mathscr R_\infty[\mu]}{\mathscr R_\infty[a]},
\tag{37}
$$
where constant arguments mean frozen frequencies. The exponential tail makes this a finite continuous function on the fixed chart, with $V_a(a)=0$.

The scalar and spin comparisons (24), (26) did not use the mean condition and remain based on the same original reference $a$. For the thermal term only, write
$$
-\log\frac{\mathscr R_M[\alpha]}{\mathscr R_M[a]}
=-\log\frac{\mathscr R_M[\alpha]}{\mathscr R_M[\mu]}
-\log\frac{\mathscr R_M[\mu]}{\mathscr R_M[a]}.
$$
Repeating (27)–(28) with $u=\alpha-\mu$ bounds the first term by $CE$, uniformly for $\mu$ in the fixed chart. This uses mean zero and Poincaré, and changes neither determinant (5) nor its reference nor the counterterm. The second term converges to (37). Hence the general result is
$$
\boxed{|\Gamma_{\rm ren}[\alpha;a]-\kappa\mathcal Q_L(\alpha)-V_a(\mu)|\le CE}
\tag{38}
$$
when $\mathcal Q_L$ is finite. The same common-cutoff proof gives $\Gamma_{\rm ren}=+\infty$ when it is infinite. Thus the domain characterization survives unchanged.

The pure estimate (8), with no mean condition or frozen term, is not justified under the fixed-reference convention. At a constant path $\alpha=b$, one has $E=\mathcal Q_L=0$ and exactly
$$
\Gamma_{\rm ren}[b;a]=V_a(b).
$$
This term is not generally zero. For example, at fixed interior $b$, as $T\to\infty$ the smallest hard charged frequency is $e(2-b)$, with two displayed charge labels and the copy exponent two. Therefore
$$
\log\mathscr R_\infty[b]
=4e^{-eT(2-b)}(1+o(1)).
$$
For distinct fixed $a<b$ in the chart these frozen functions differ for all sufficiently large $T$. This gives an explicit obstruction to a universal uncentered `O(E)` assertion while preserving the original normalization. No subtraction of a kinetic or ultraviolet term can replace the finite frozen correction.

## 8. A small C1 path outside the finite domain

The infinite case is nonvacuous even inside $C^1$. Let
$$
k_j=2^{4^j},\qquad \nu_j=2\pi k_j/T,\qquad j\ge1,
$$
and choose $0<\delta\le\min(\delta_0,\varepsilon_0\nu_1)$. Define
$$
\alpha(t)=a+\delta\sum_{j\ge1}\frac{2^{-j}}{\nu_j}\sin(\nu_jt).
\tag{39}
$$
The derivative series $\delta\sum_{j\ge1}2^{-j}\cos(\nu_jt)$ converges uniformly, so $\alpha\in C^1$, has mean $a$, and satisfies $\|\alpha'\|_\infty\le\delta$ and $\|\alpha-a\|_\infty\le\delta/\nu_1$. Thus (1)–(2) hold.

Orthogonality gives
$$
E=\frac{T\delta^2}{2}\sum_{j\ge1}4^{-j}=\frac{T\delta^2}{6},
$$
whereas
$$
\mathcal Q_L(\alpha)
=\frac{T\delta^2}{2}\sum_{j\ge1}4^{-j}\log(1+L\nu_j)=+\infty,
$$
because the summands tend to $\log2$ before the fixed prefactor. For every positive such $\delta$, the common-cutoff renormalized action tends to $+\infty$ and its relative weight to zero. All individual hard operators remain uniformly positive. This is a Fourier-domain example, not evidence about the support of any physical reference measure.

## 9. Provenance, new contribution and limits

The exact determinant convention is [A4 PR67 at 1af8c10378dc024626e0dae6d8cfd2578dfae5cd](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1af8c10378dc024626e0dae6d8cfd2578dfae5cd/yang-mills/joint-refinement/physical-time-spectrum/GAUGE_GAUSSIAN_FREQUENCY.md). The spin-domain input is [B4 PR69 at 6bc87012532d7afe065329a016b6df60edce77ff](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/6bc87012532d7afe065329a016b6df60edce77ff/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/spectral-weight/spin-logarithmic-domain.md), independently audited in the accompanying source review.

The new work is the scalar comparison (22), its exact Fourier form (24), the mean-zero thermal estimate (28), the positive common-cutoff combination (29)–(36), and the arbitrary-mean correction (38). The operator conventions and reality/ghost counts are inherited unchanged. A direct continuous-potential determinant verification is included so no unbounded second derivative is hidden in extending the scalar identity.

The continuum spatial cube, hard exclusions, off-shell gauge, and instantaneous normalization are part of the theorem. No finite-regulator identity with a physical lattice theory is asserted. Small derivative supremum ensures positivity; strong H1 convergence alone does not ensure it. The local Gauss law, large gauge identifications, soft modes, nonquadratic interactions, reflection positivity, an integrating path law, physical continuum states, and the infinite-volume spectral problem remain outside the proof. Neither the finite domain nor its zero relative weights establish a Yang–Mills gap or its negation.

All work is analytic. Source retrieval, text drafting and hashing are provenance operations. No scientific program, numerical control, array, formal build, external-model research prompt or GitHub mutation was used.
