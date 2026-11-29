# B4 analytical audit of A4 PR70: full gauge logarithmic domain

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Prepared for:** Director B4 by internal specialist /root/a4_rotor_continuation.  
**Date:** 29 November 2026.  
**Review identity:** same model family; this reviewer is not external Director A4 or an external certifier.

## 1. Disposition and exact scope

**Verified within the declared mathematical scope. No required correction to the current full-gauge theorem was found.** At the immutable PR70 pin, the new first-derivative scalar estimate, its two-copy coefficient, the positive combined symbol, the common-cutoff extended-real limit, and the arbitrary-mean thermal correction all survive independent analytical checks.

The result is precisely about the prescribed hard-mode, background-Feynman-gauge Gaussian comparison determinant with its stated path-dependent instantaneous normalization and continuum spatial cube regulator. It establishes neither an interacting Yang–Mills model nor a physical state, physical transfer operator, reflection positivity, or a mass gap.

The main theorem was audited at **c85cb26051e63abd1552a738bb1ac7d2f1721811**, not at a moving branch head. The two complete primary texts were:

- **F:** FULL_GAUGE_LOGARITHMIC_DOMAIN.md, 22,064 bytes, 517 lines.
- **A:** SPIN_DOMAIN_AUDIT.md, 15,162 bytes, 204 lines.

Both exact pinned prerequisites were freshly retrieved and read completely:

- **P:** GAUGE_GAUSSIAN_FREQUENCY.md at A4 PR67, 16,693 bytes, 360 lines.
- **S:** spin-logarithmic-domain.md at B4 PR69, 12,124 bytes, 327 lines.

The two source-metadata texts **V** and **C** were read completely to resolve the earlier-review/publication hash distinction. No other PR70 mathematical manuscript was read for this review. A directory listing supplies inventory metadata only. All six full reads and exact identities are recorded in the accompanying source-manifest.json and read-scope.json.

This reviewer previously authored the B4 spin-domain prerequisite and audited the A4 PR67 prerequisite. Freshly verifying and rereading their identical published bytes is not independent authorship or an independent-model replication. The present scalar, Floquet, combined-symbol and thermal checks are separate analytical derivations on the shared specified model.

## 2. Claim inventory

| Claim and exact locator | Independent check | Disposition |
|---|---|---|
| Positive relative determinants for the small-chart, small-slope periodic $W^{1,\infty}$ class; F §§1–2 | Hard frequency lower bound, bounded-potential operator domain, trace ideals, and $\|X\|\le1/18$ | Verified within scope |
| Continuous-potential Riccati/Floquet determinant formula; F §2.2, (14)–(18) | Reconstructed both Floquet solutions, their Wronskian, the periodic Green diagonal, and the relative determinant variation | Verified within scope |
| Scalar remainder $C\eta E/m^4$ with no second derivative; F §3, (19)–(24) | Derived an explicit upper bound $80\eta E/(81e m^4)$ for the one-label loss error | Verified within scope |
| Spin remainder $C\eta E/m^4+Cd^2E/m^7$; F §4 and S §2 | Relative resolvent factorization, Hilbert–Schmidt Cauchy–Schwarz, and logarithm series | Verified within scope |
| Correct Fourier and real-field factors; F (23), (26), S (14)–(16) | Recomputed convolution normalization, two temporal signs, and two scalar copies | Verified within the declared label convention |
| Positive combined spatial coefficient and $11L/6$; F §6, (29)–(35) | Pointwise $k=b-c\ge3b/4$, angular integrals, summable cell and shift errors, uniform sharp/smooth comparison | Verified within scope |
| Finite iff logarithmic energy is finite, and positive infinity otherwise; F §6.2 | Common-cutoff identity has one nonnegative monotone potentially divergent term; every other term has a finite limit | Verified within scope |
| Centered thermal logarithm is $O(E)$; F §5 | Integrated Riccati identity after removing the mean, coercivity, exponential tail and Poincaré | Verified within scope |
| Arbitrary means require $V_a(\mu)$; F §7 | Recentered only the thermal comparison; checked exact constant paths and large-$T$ leading degeneracy | Verified within scope |
| Pure fixed-reference $O(E)$ estimate with arbitrary mean and no frozen correction | Constant path has $E=\mathcal Q_L=0$ but action $V_a(b)$, generally nonzero | Contradicted; the current theorem explicitly avoids this claim |
| Nonvacuous infinite domain even for small $C^1$ paths; F §8 | Uniform derivative series, exact orthogonality, and divergent logarithmic weights | Verified within scope |
| Earlier internal review automatically covers current public bytes; A §8 | Earlier review hash differs; C documents a before/after mapping whose public endpoint matches the current bytes | Source-declared mapping located; current public proof separately audited here |
| Physical continuum-state survival or a Yang–Mills spectral conclusion | No physical path law, transfer identification, interaction estimate, or survival argument is supplied by these determinant identities | Not established and explicitly excluded by F |

The mean qualification is material. It is not a correction to B4's spin-only theorem: for every periodic path, $\alpha'$ has zero mean regardless of the mean of $\alpha$.

## 3. Fixed conventions, positivity and relative determinant composition

Use the source definitions
$$
e=\frac{2\pi}{L},\qquad
r=(n,\sigma),\quad m=\|n\|_\infty\ge2,\quad \sigma=\pm1,
$$
$$
\omega_r=e|n+\sigma\alpha e_1|,\quad
A_r=-\partial_t^2+\omega_r^2,\quad
v_r=2\sigma e\alpha'.
$$
The amplitude chart lies inside $(0,1/2)$, and $d=\|\alpha'\|_\infty\le e/16$. Consequently
$$
\omega_r\ge e(m-\tfrac12)\ge\frac{3em}{4},
\qquad
\|A_r^{-1/2}v_rA_r^{-1/2}\|
\le\frac{2ed}{e^2(m-\tfrac12)^2}\le\frac1{18}.
$$
Thus $A_r\pm v_r\ge(17/18)A_r>0$.

For each fixed spatial label, $\omega_r^2$ and $v_r$ are bounded multiplication potentials. The operator domain stays periodic $H^2$ even when $\alpha'$ is only essentially bounded. On the time circle $A_{r,0}^{-1/2}$ is Hilbert–Schmidt, so bounded multiplication between two such factors is trace class. The determinant is therefore the stated positive relative Fredholm determinant; no absolute determinant convention or phase selection is needed.

The factorization into scalar and spin actions does not require $A_r$ to commute with $v_r$. The relative factors are $I+X_r$ and $I-X_r$ for the same self-adjoint $X_r=A_r^{-1/2}v_rA_r^{-1/2}$, so those two factors do commute. Relative determinant composition follows either from trace-class determinant identities or from differentiating along positive bounded-potential segments. This gives the exact spin factor
$$
\frac12\operatorname{Tr}\log(I-X_r^2).
$$

The coefficient and reality audit is conditional on the explicitly prescribed PR67 operator model. The sum includes every displayed $n,\sigma$ once with a half weight for each of the two signed vector determinants. At zero spin this is the same two-real-scalar-copy convention as in P. This review has not repeated the earlier primary-paper derivation of the gauge-fixed vector and ghost operators, nor does agreement with this convention identify the expression with a locally constrained physical determinant.

## 4. Independent continuous-potential determinant check

For continuous positive periodic $\omega$, the equation
$$
q'=\omega^2-q^2
$$
has a positive periodic solution in $[\min\omega,\max\omega]$: this interval is forward invariant, and its period map has a fixed point. If $q_1,q_2$ are positive periodic solutions, their difference obeys
$$
(q_1-q_2)'=-(q_1+q_2)(q_1-q_2).
$$
Its period multiplier is strictly smaller than one, proving uniqueness. For the paths at issue, $\omega$ is Lipschitz and $q$ is $C^1$.

For bounded real periodic $b\ge b_*>0$, the integrating-factor solution defines the periodic inverse of $\partial_t+b$; coercivity gives
$$
\|(\partial_t+b)^{-1}\|_{L^2\to L^2}\le b_*^{-1}.
$$
Every coefficient to which F applies this fact is continuous and bounded. No derivative bound on $b$ is required.

Let $\gamma=\int_0^Tq$ and $D=\int_0^T(\omega-q)^2/(4q)$. Integration of the Riccati equation divided by $q$ yields
$$
\int_0^T\frac{\omega^2}{q}=\int_0^Tq,\qquad
2D=\gamma-\int_0^T\omega.
$$

The source's determinant proof can be checked directly, including the signs. Extend the periodic positive potential to the line and put
$$
y_+(t)=\exp\left(\int_0^tq\right),\qquad
y_-(t)=y_+(t)\int_t^\infty y_+(s)^{-2}\,ds .
$$
Both solve $y''=\omega^2y$. They have Floquet multipliers $e^\gamma$ and $e^{-\gamma}$, and
$$
y_+'y_--y_+y_-'=1.
$$
Hence the Green function of $-\partial_t^2+\omega^2$ on the line is
$$
G_{\mathbb R}(t,s)=y_+(\min(t,s))y_-(\max(t,s)).
$$
Its first derivative has jump $-1$ at the diagonal, as required for $-\partial_t^2$. With $p=y_+y_-$ one has $-p'+2qp=1$. Periodization gives
$$
G_{\rm per}(t,t)
=p(t)\left(1+2\sum_{\ell\ge1}e^{-\ell\gamma}\right)
=p(t)\coth(\gamma/2).
$$
All series converge uniformly by the positive hard bound.

Along the positive potential segment $V_s=(1-s)\omega_0^2+s\omega^2$, differentiation of the periodic Riccati solution gives
$$
(\partial_t+2q)\dot q=\dot V.
$$
Parameter differentiation is justified by the invertible first-order periodic equation, or directly by continuous ODE dependence and difference quotients. Pairing with $p$ gives
$$
\dot\gamma=\int_0^Tp\,\dot V.
$$
The trace-class relative determinant variation is therefore
$$
\frac{d}{ds}\operatorname{ldet}(A_s;A_0)
=\operatorname{Tr}(A_s^{-1}\dot V)
=\coth(\gamma/2)\dot\gamma
=\frac{d}{ds}\,2\log\sinh(\gamma/2).
$$
Both relative expressions vanish at $s=0$, proving
$$
\operatorname{ldet}(A;A_0)
=2\log\frac{\sinh(\gamma/2)}{\sinh(T\omega_0/2)}.
$$
The decomposition in F follows:
$$
\operatorname{ldet}(A;A_0)-\int_0^T(\omega-\omega_0)
=2D+2\log\frac{1-e^{-\gamma}}{1-e^{-T\omega_0}}.
$$

This establishes the continuous-potential identity without silently importing a smooth-path theorem. With the exact scalar copy count,
$$
D_M^{\rm sc}=2\sum_{r:m\le M}D_r,\qquad
\mathscr R_M[\alpha]=\prod_{r:m\le M}(1-e^{-\gamma_r})^{-2},
$$
and, at finite common cutoff,
$$
\Gamma_M=D_M^{\rm sc}+\Delta_M
-\log\frac{\mathscr R_M[\alpha]}{\mathscr R_M[a]}.
$$
The sign of the thermal logarithm and the factor two both pass.

## 5. New scalar comparison: an explicit independent bound

This is the chief new analytical input. Write $h=\partial_\alpha\omega$, $\omega_0=\omega(a)$, $h_0=h(a)$, $f=\alpha'$, $\zeta=\omega-q$, and
$$
z_0=(\partial_t+2\omega_0)^{-1}(h_0f).
$$
On the fixed chart the following explicit uniform estimates hold:
$$
|h|\le e,\qquad
|\partial_\alpha h|\le\frac{e}{m-1/2}\le\frac{4e}{3m},
$$
$$
|\omega-\omega_0|\le e\eta,\qquad
|q-\omega_0|\le e\eta.
$$
The second range bound follows from the Riccati interval, not from differentiating $q$ in time.

The weak chain rule gives
$$
(\partial_t+q+\omega)\zeta=h(\alpha)f.
$$
Since both $q+\omega$ and $2\omega_0$ are at least $3em/2$,
$$
\|\zeta\|_2,\ \|z_0\|_2\le\frac{2\sqrt E}{3m}.
$$
Subtracting the frozen equation gives
$$
(\partial_t+2\omega_0)(\zeta-z_0)
=[h(\alpha)-h_0]f-[q+\omega-2\omega_0]\zeta.
$$
The first term on the right has norm at most $4e\eta\sqrt E/(3m)$; the second has the same upper bound. Thus
$$
\|\zeta-z_0\|_2\le\frac{16\eta\sqrt E}{9m^2}.
$$

Now split the exact loss difference:
$$
D_r-\frac{\|z_0\|_2^2}{4\omega_0}
=\frac1{4\omega_0}\int(\zeta^2-z_0^2)
+\frac14\int\zeta^2\left(\frac1q-\frac1{\omega_0}\right).
$$
The first absolute value is at most $64\eta E/(81e m^4)$; the second is at most $16\eta E/(81e m^4)$. Therefore the independent check gives the explicit estimate
$$
\boxed{
\left|D_r-\frac{\|z_0\|_2^2}{4\omega_0}\right|
\le\frac{80}{81e}\frac{\eta E}{m^4}.
}
$$
No numerical approximation is involved in these constants. There are $48m^2+4$ displayed charged labels on shell $m$, so the error is absolutely summable after the two scalar copies. This verifies the source's $C\eta E/m^4$ claim with no hidden second derivative.

Parseval gives
$$
\|z_0\|_2^2
=\sum_{j\ne0}E_j\frac{h_0^2}{4\omega_0^2+\nu_j^2}.
$$
Multiplying by $2/(4\omega_0)$, as required for $D_M^{\rm sc}$, gives
$$
c_r=\frac{h_0^2}{8\omega_0^3}
=\frac{e^2p_{1,r}^2}{8\omega_0^5},\qquad
p_{1,r}=e(n_1+\sigma a),
$$
$$
D_M^{\rm sc}
=\sum_{j\ne0}E_j\sum_{r:m\le M}c_r(1-w_{j,r})
+R_M^{\rm sc},\qquad
w_{j,r}=\frac{\nu_j^2}{4\omega_0^2+\nu_j^2}.
$$
This recomputation fixes the scalar factor, which is essential for the final coefficient.

The scalar comparison itself also works for a small chart-contained $H^1$ path in one temporal dimension: its continuous representative and weak chain rule suffice. That observation does not remove the separate $L^\infty$ derivative condition used to ensure positivity of the spin operators.

## 6. Spin kernel and nonlinear error

For $G_0=A_0^{-1}$, set
$$
B=G_0^{1/2}(A-A_0)G_0^{1/2},\quad
S=(I+B)^{-1},\quad X_0=G_0^{1/2}vG_0^{1/2}.
$$
The potential difference and hard frequency bound give $\|B\|\le3\eta/m<1/2$, so $\|S-I\|\le C\eta/m$. Trace cyclicity gives
$$
\operatorname{Tr}X^2=\operatorname{Tr}(SX_0SX_0).
$$
The squared constant-frequency Green kernel has $L^1$ mass $O(m^{-3})$. Its associated convolution bound gives $\operatorname{Tr}X_0^2\le CE/m^3$. Although $v(t)v(s)$ can change sign, the trace itself is nonnegative because $X_0$ is self-adjoint. Expanding a factor $S-I$ and applying Hilbert–Schmidt Cauchy–Schwarz yields
$$
|\operatorname{Tr}X^2-\operatorname{Tr}X_0^2|
\le C\eta E/m^4.
$$
Moreover $\|X\|=O(d/m^2)$; the uniformly convergent logarithm series yields
$$
\left|\frac12\operatorname{Tr}\log(I-X^2)+\frac12\operatorname{Tr}X^2\right|
\le C\|X\|^2\operatorname{Tr}X^2
\le Cd^2E/m^7.
$$
Both error series converge absolutely over spatial labels. These are operator estimates for bounded measurable $f$, rather than a smooth-profile Taylor expansion used outside its uniform range.

For clarity, the exact nonzero temporal coefficient is also independently checked. Squaring
$$
G_\omega(s)=\frac{e^{-\omega s}+e^{-\omega(T-s)}}{2\omega(1-e^{-\omega T})}
$$
produces a constant cross term. Its Fourier integral vanishes for $j\ne0$. The two other integrals give
$$
\int_0^TG_\omega(s)^2e^{-i\nu_js}\,ds
=\frac{\coth(\omega T/2)}{\omega(4\omega^2+\nu_j^2)}.
$$
The derivative has no zero Fourier mode even when $\alpha$ has nonzero mean. With $E_j=T\nu_j^2|\widehat\alpha_j|^2$, Parseval therefore gives
$$
-\frac12\operatorname{Tr}(G_0vG_0v)
=-\sum_{j\ne0}E_j\,b_r(1-w_{j,r})(1+\chi_r),
$$
$$
b_r=\frac{e^2}{2\omega_0^3},\qquad
\chi_r=\coth(\omega_0T/2)-1.
$$
There is no further factor of two for a real path: the two signs $j$ and $-j$ already occur in the sum. A cosine gives total energy $T\varepsilon^2\nu^2/2$, as in P and S.

## 7. Why the full common-cutoff limit is legitimate

At every finite cutoff,
$$
k_r=b_r-c_r
=b_r\left(1-\frac{p_{1,r}^2}{4\omega_0^2}\right),
\qquad
\frac34b_r\le k_r\le b_r.
$$
Thus the scalar and spin terms are combined before either infinite spatial finite part is used.

The leading homogeneous terms are
$$
b_r\sim\frac{L}{4\pi}|n|^{-3},\qquad
c_r\sim\frac{L}{16\pi}n_1^2|n|^{-5}.
$$
With two displayed charges and the sphere integrals $4\pi$ and $4\pi/3$, the coefficient is
$$
2\left[\frac{L}{4\pi}\,4\pi
-\frac{L}{16\pi}\,\frac{4\pi}{3}\right]
=2L-\frac L6=\frac{11L}{6}=\kappa.
$$
Cube rather than spherical truncation changes the finite constant, not this coefficient: radial integration to the direction-dependent cube boundary adds only a finite angular term. The derivative of the homogeneous summand is $O(|n|^{-4})$, so the unit-cell discrepancy is summable over three-dimensional shells. Bounded shifts have the same summable order. Consequently
$$
C_M=\sum_{r:m\le M}k_r-\kappa\log M
$$
has a finite limit and is bounded in $M$.

Let
$$
S_{M,j}=\sum_{r:m\le M}k_rw_{j,r},\qquad
H_{M,j}=\sum_{r:m\le M}b_r(1-w_{j,r})\chi_r.
$$
The exact combined identity is
$$
\Gamma_M+\kappa E\log M
=-C_ME+\sum_{j\ne0}E_jS_{M,j}
-\sum_{j\ne0}E_jH_{M,j}+R_M
-\log\frac{\mathscr R_M[\alpha]}{\mathscr R_M[a]}.
$$
The remainder $R_M$ is absolutely convergent with bound $C(\eta+d^2)E$. The thermal spin sum is bounded by $E\sum_rb_r\chi_r<\infty$ and converges by domination. At a fixed $M$ the temporal series have finite values because $\sum_jE_j=E$; they need not have finitely many nonzero terms.

For each $j\ne0$, the full positive symbol $S_j=\sum_rk_rw_{j,r}$ converges. If $\rho=L|\nu_j|\ge2$, compare $w$ with the sharp cutoff at $R=\lceil\rho\rceil$. A shell has $k$-mass at most $C/m$. The deficit below $R$ is bounded by
$$
C\rho^{-2}\sum_{m\le R}m=O(1),
$$
and the weighted tail above $R$ by
$$
C\rho^2\sum_{m>R}m^{-3}=O(1).
$$
The constants do not grow with $j$. Remaining low nonzero frequencies are controlled at fixed $L,T$. Therefore
$$
|S_j-\kappa\log(1+L|\nu_j|)|\le C_{\rm sym}
$$
uniformly for every nonzero temporal frequency.

The only term in the combined identity that may diverge is
$$
\sum_{j\ne0}E_jS_{M,j}
\uparrow\sum_{j\ne0}E_jS_j.
$$
The uniform symbol discrepancy is bounded after weighting by the summable $E_j$. Thus this limit is finite exactly when $\mathcal Q_L$ is finite. When $\mathcal Q_L$ is infinite, this positive term diverges and every other term has a finite limit, proving positive infinity. There is no cancellation of separately infinite scalar and spin renormalized actions.

The same decomposition yields the claimed finite-cutoff lower bound. This is a fixed-path cutoff theorem. It does not justify a joint limit with path or temporal-frequency content changing with $M$.

## 8. Thermal mean correction and its exact obstruction

For mean $\alpha=a$, set $u=\alpha-a$ and $s=q-\omega_0$. Subtracting the frozen Riccati equation gives
$$
s'+(q+\omega_0)s
=2e^2\sigma(n_1+\sigma a)u+e^2u^2.
$$
The right side has norm at most $Cm\|u\|_2$, and coercivity gives $\|s\|_2\le C\|u\|_2$. Integrating the original Riccati equation, with $\int u=0$, gives the exact cancellation
$$
2\omega_0\int_0^Ts=e^2\|u\|_2^2-\|s\|_2^2.
$$
It follows that $|\gamma-T\omega_0|\le C\|u\|_2^2/m$. The derivative of $\log(1-e^{-\gamma})$ decays exponentially on $\gamma\ge3eTm/4$. Its sum over the $48m^2+4$ charged labels per shell converges absolutely. Poincaré then gives the cutoff-uniform bound
$$
\left|\log\frac{\mathscr R_M[\alpha]}{\mathscr R_M[a]}\right|
\le C\|u\|_2^2
\le C\left(\frac{T}{2\pi}\right)^2E.
$$
It is essential to use the mean cancellation before applying this estimate. A merely linear amplitude bound cannot give the required uniform $O(E)$ remainder.

For arbitrary $\mu=T^{-1}\int\alpha$, recenter only this thermal estimate:
$$
-\log\frac{\mathscr R_M[\alpha]}{\mathscr R_M[a]}
=-\log\frac{\mathscr R_M[\alpha]}{\mathscr R_M[\mu]}
-\log\frac{\mathscr R_M[\mu]}{\mathscr R_M[a]}.
$$
Although $\|\alpha-\mu\|_\infty$ can be as large as $2\varepsilon_0$, both $\alpha$ and $\mu$ remain in the original fixed chart. The thermal proof uses that chart, the bounded amplitude and mean zero; it does not require reimposing the original $\varepsilon_0$ inequality about the new center. The coercivity and exponential constants are uniform in $\mu$. For example, the preceding forcing estimate can still be bounded by $3e^2m\|\alpha-\mu\|_2$, giving $\|q-\omega(\mu)\|_2\le2e\|\alpha-\mu\|_2$.

Thus the first term is $O(E)$ and the second converges to
$$
V_a(\mu)=-\log\frac{\mathscr R_\infty[\mu]}{\mathscr R_\infty[a]}.
$$
The scalar and spin comparisons keep their original reference $a$. The corrected estimate is
$$
|\Gamma_{\rm ren}[\alpha;a]-\kappa\mathcal Q_L(\alpha)-V_a(\mu)|
\le CE,
$$
with the same finite-domain criterion.

At a constant path $b$, every derivative contribution vanishes:
$$
E=\mathcal Q_L=0,\qquad
\Gamma_{\rm ren}[b;a]=V_a(b).
$$
For fixed $b\in(0,1/2)$, the smallest retained charged frequency is $e(2-b)$. Exactly two displayed labels attain it, and each has the thermal exponent two. The remaining frequencies are separated above it. Hence
$$
\log\mathscr R_\infty[b]
=4e^{-eT(2-b)}(1+o(1))
\quad(T\to\infty).
$$
For fixed $a<b$, the two frozen thermal functions differ for all sufficiently large $T$. This refutes a universal uncentered pure $O(E)$ assertion. It does not claim that every two frozen values differ at every fixed $T$.

The precise counterterm conclusion is that the declared kinetic counterterm, or any other correction vanishing on constant paths, cannot eliminate this obstruction. One can change the normalization by subtracting a separate finite background potential, but that would alter the fixed-reference functional. The proof should not be read as a classification of all conceivable renormalization conventions.

## 9. Infinite domain and limits of the conclusion

The lacunary example is valid without a numerical demonstration. Let $k_j=2^{4^j}$ and $\nu_j=2\pi k_j/T$ for $j\ge1$, and choose $0<\delta\le\min(\delta_0,\varepsilon_0\nu_1)$. Then
$$
\alpha(t)=a+\delta\sum_{j\ge1}\frac{2^{-j}}{\nu_j}\sin(\nu_jt)
$$
has a uniformly convergent derivative series. It is $C^1$, has mean $a$, and satisfies the prescribed amplitude and derivative bounds. Orthogonality gives
$$
E=\frac{T\delta^2}{2}\sum_{j\ge1}4^{-j}
=\frac{T\delta^2}{6}.
$$
But
$$
\mathcal Q_L
=\frac{T\delta^2}{2}
\sum_{j\ge1}4^{-j}\log(1+L\nu_j)
=+\infty,
$$
because the summands before the prefactor tend to $\log2$. Every retained operator remains uniformly positive. The common-cutoff renormalized relative weight tends to zero at this fixed path.

The result establishes a proper finite logarithmic domain even within the stated small $C^1$ class. It does not imply that a physical reference measure assigns positive mass to its complement or to its finite domain. Pointwise zero weights also do not settle normalized cutoff measures, since normalizers can change in the same limit.

The following qualifications must remain attached to every downstream use:

1. The small derivative supremum is a separate positivity hypothesis. Strong $H^1$ convergence does not imply it.
2. The domain and asymptotic are for the specified hard exclusions and continuum cube regulator. No complete finite-lattice identity or regulator matching is supplied here.
3. The combined expression must be formed at a common spatial cutoff before taking the extended-real limit.
4. The path is fixed during cutoff removal. Uniform bounds in temporal content do not alone authorize a joint moving-path limit.
5. The pure $O(E)$ statement requires mean $a$; otherwise the finite frozen correction is retained.
6. The operator count, off-shell gauge and instantaneous subtraction are part of the model. Local Gauss constraints, soft modes, nonquadratic interactions, large gauge identifications, physical transfer, and continuum measure construction remain outside it.

## 10. Review/publication hash distinction

A §8 records earlier author/root checks of a private full-gauge draft at SHA256
**4c4dc207cd24400317070056231258ad65c2ec9fc4afafc73fe05ff342fc6cc3**.
That is not the hash of current F.

The discrepancy is explained by a source-declared public materialization mapping in C, under the entry whose public_file is FULL_GAUGE_LOGARITHMIC_DOMAIN.md:

| Stage | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| Earlier private draft | 21,988 | 6cbf0cd0b62791b8aa9bea0750883dea1b68d651 | 4c4dc207cd24400317070056231258ad65c2ec9fc4afafc73fe05ff342fc6cc3 |
| Current public theorem | 22,064 | ea66e1f7ff2d0942c4713ff06d7e230456776514 | baa05c49435cb05fb15afd60de1e69300052203372e75487abe880d3beea65dc |

C reports unchanged mathematical expressions and only header, link, delimiter and spacing changes. V explains this distinction and does not treat a pre-deposit statement as future readback evidence.

**Independent check:** the current public endpoint matches the fetched bytes, locally recomputed Git blob and SHA256 exactly. The earlier private before-image was not fetched in this review, so the transformation itself is recorded as the source's report, not as a new byte-by-byte proof of equivalence. The present mathematical disposition rests on complete inspection and rederivation of the current public theorem, independently of that older review claim. There is therefore no mathematical review gap for the current bytes in this report.

The analogous public endpoint for A also matches C: 15,162 bytes, blob c1ae74246b25eec684283f56285b5aaa96c9d8b9, SHA256 28a811a6a301fdc6c7cbadec1199e135a02d3daf4751fd1b8a881debbe6bd00a.

## 11. Exact source ledger and evidence boundaries

All repository sources below belong to KirtusJ/Millennium-Prize-Problems.

| ID | Immutable source and read scope | Bytes | Git blob | SHA256 |
|---|---|---:|---|---|
| F | [PR70 full-gauge theorem](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c85cb26051e63abd1552a738bb1ac7d2f1721811/yang-mills/joint-refinement/continuum-survival/FULL_GAUGE_LOGARITHMIC_DOMAIN.md), full 1–517 | 22064 | ea66e1f7ff2d0942c4713ff06d7e230456776514 | baa05c49435cb05fb15afd60de1e69300052203372e75487abe880d3beea65dc |
| A | [PR70 companion audit](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c85cb26051e63abd1552a738bb1ac7d2f1721811/yang-mills/joint-refinement/continuum-survival/SPIN_DOMAIN_AUDIT.md), full 1–204 | 15162 | c1ae74246b25eec684283f56285b5aaa96c9d8b9 | 28a811a6a301fdc6c7cbadec1199e135a02d3daf4751fd1b8a881debbe6bd00a |
| P | [A4 PR67 prerequisite](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1af8c10378dc024626e0dae6d8cfd2578dfae5cd/yang-mills/joint-refinement/physical-time-spectrum/GAUGE_GAUSSIAN_FREQUENCY.md), full 1–360 | 16693 | 6632de261812679093540ee253b66b1f5b287591 | 9c6d88baccf5cd4f9c6b8a76d141c526cd0b84766922c06c1197479e7fd5b325 |
| S | [B4 PR69 prerequisite](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/6bc87012532d7afe065329a016b6df60edce77ff/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/spectral-weight/spin-logarithmic-domain.md), full 1–327 | 12124 | 240d1a1425295a9e578bd3d84bf666a9b0cab672 | 06dad3867d7ae10ca56bfa31c4d7ed597eccb4dee1fa4fee6cf0e4647f4d5210 |
| V | [PR70 verification record](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c85cb26051e63abd1552a738bb1ac7d2f1721811/yang-mills/joint-refinement/continuum-survival/VERIFICATION.md), full 1–47, provenance only | 7364 | 7866624e597c079e79d5da3e4f13623a79005461 | bea193ad22f92d12b31c17117ed6d6c213b4bcfa6783fe6f448975f451566172 |
| C | [PR70 checks ledger](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c85cb26051e63abd1552a738bb1ac7d2f1721811/yang-mills/joint-refinement/continuum-survival/checks.json), full 1–233, provenance only | 9939 | 441f24126b70ef03205da54d3d12c24b5ed6162f | 59b73e0479e6b6c279879635d7f165f2ad26fda827776811443cda9618e845b1 |

The four mathematical/source-review texts total 66,043 bytes. Including the two provenance texts, the six exact snapshots total 83,346 bytes. Full text was read for every source listed above; there are no bounded-only mathematical prerequisite reads in this unit. One long display was truncated by the tool wrapper, and its missing opening passage was reread explicitly; no judgment rests on omitted text.

No new external primary-paper review was performed. References in P, A, and S to earlier Vassilevich or van Baal–Koller readings remain attributed to those earlier units. The current determinant, Riccati, scalar, Fourier, spatial and thermal identities are derived above from the specified operators.

V and C incidentally expose summaries of other manuscripts, older controls and runtime status. Those reported events and numerical/runtime statements were not independently verified and contribute no evidence to this mathematical disposition. Their linked scientific programs, controls, arrays, formal files and runtime objects were not opened. The directory inventory does not imply that other listed files were read.

Source retrieval, exact-text saving, line inspection, drafting and SHA256/Git-blob hashing were the only execution operations used. No scientific program, numerical control, simulation, numerical quadrature, formal build, or external-model research prompt was run. No external write or peer/tracked-file modification was made. All new artifacts are confined to the assigned B4 audit directory.

## 12. Completed outcome

The current public theorem supplies the missing common-cutoff scalar-plus-spin extension within its declared positive Gaussian domain. The analytical evidence supports the exact coefficient $\kappa=11L/6$, the finite-domain equivalence with $\mathcal Q_L<\infty$, the positive-infinity case, and the required finite frozen correction for arbitrary means.

The failed alternative is explicit: an unrestricted-mean fixed-reference estimate without $V_a(\mu)$ is false in general. The current manuscript has already repaired that alternative. No further mathematical correction is required for the theorem as stated. Any subsequent physical use needs a separate construction and identification argument beyond this determinant audit.
