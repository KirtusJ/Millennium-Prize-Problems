# Director B4: adversarial audit of A4's three-spatial-dimensional path-cost theorem

Research author: **Kirtus Justus**. Analytical assistance: **ChatGPT**, Director B4 delegated lane /root/a4_three_dimensional. Review date: 29 November 2026.

## 1. Disposition and exact scope

**No mathematical defect was found in the stated oscillator-model results at the reviewed pin.** The real-coordinate multiplicity, logarithmic coefficient, measurable-path criterion, smooth-path finite part, fixed-profile shrinking window, and repeated/reflected-path countercheck survive the independent analytical checks below. This is a bounded analytical review, not a formal verification or a certification of physical Yang–Mills theory.

The exact repository pin is **2c4ed56cb42d3c6d476090738cd24bc37112f12b**, A4 PR64, in KirtusJ/Millennium-Prize-Problems. The complete [THREE_SPATIAL_DIMENSIONS.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/2c4ed56cb42d3c6d476090738cd24bc37112f12b/yang-mills/joint-refinement/spatial-exterior-path-cost/THREE_SPATIAL_DIMENSIONS.md) and [README.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/2c4ed56cb42d3c6d476090738cd24bc37112f12b/yang-mills/joint-refinement/spatial-exterior-path-cost/README.md) were read. The latter's summaries of other lanes were not independently certified. No scientific executable, old numerical control, data array, formal build, or peer branch was run or changed. No public write was made.

| Claim | Disposition | Essential boundary |
|---|---|---|
| Four charged real labels per spatial label | Verified within the defined model | Two declared copies, with the reality involution counted once |
| Coefficient $(L/6)\log N$ | Verified analytically | This is the scalar oscillator coefficient |
| Nonconstant bounded measurable fixed paths have $Q_N\to0$ | Verified analytically | The path is fixed independently of $N$ |
| $C^2$ Riccati error and lattice finite-part convergence | Verified analytically | Constants may depend on the fixed path's $C^2$ norm |
| Fixed-profile window $\varepsilon_N^2\log N$ | Verified analytically | The profile $u$ is fixed or stays in a bounded $C^2$ set |
| One common kinetic subtraction | Correctly identified as a new stability problem | It is not a scalar vacuum-energy shift |
| Repetition cancels the divergent loss | Verified analytically | Repetition of one prescribed path |
| Reflected path gives positive transfer and inverse purity below two | Verified analytically | Positivity is established by the reflection factorization |
| Identification with full local Yang–Mills constraints | Not established, and not claimed by the reviewed theorem | A global Cartan projection is not local Gauss law |
| Physical Yang–Mills kinetic coefficient | Not established by A4 | The vector/ghost curvature contribution changes the coefficient |

The source identities were recomputed from exact UTF-8 source copies using the Git blob convention. Both match the connector's object IDs:

| File | Git blob SHA-1 | SHA-256 | Bytes |
|---|---|---|---:|
| THREE_SPATIAL_DIMENSIONS.md | a0cb342744003f7ffa4747188f985040e10ace2d | abfb8b3331cbff7a6d64e792c2a9c69f8c3f3482bf1ffe18742bdbc46e6ccfdb | 21,038 |
| README.md | 8105d311ca41ed4104c55cffffc39181fdd8d569 | 8833311c372724c64f9256c734c949f347641a008da90a9c7f975a292617db03 | 11,833 |

The companion source-hashes and read-scope files distinguish complete repository reads from selected external-paper sections.

## 2. Real-coordinate count

A nontrivial orbit of the reality involution $(n,\sigma)\mapsto(-n,-\sigma)$ supplies two real coordinates for each copy. Counting all displayed labels supplies that same number; multiplying this label count by another factor of two for real and imaginary parts would double-count.

There are two declared copies. Consequently the two charged labels $\sigma=\pm1$ give four charged real-coordinate contributions per displayed spatial index. The neutral sector gives two further real-coordinate contributions per index. A self-conjugate neutral Nyquist label is one real coordinate per copy and creates no path loss, since its frequency does not depend on the path.

This also checks the uniform shell bound. A complete cubic shell of radius $m$ has

$$
(2m+1)^3-(2m-1)^3=24m^2+2
$$

spatial labels. Six real-coordinate contributions per label give $144m^2+12\le150m^2$ for $m\ge2$. Partial boundary shells only lower that count. The charged conjugation involution remains valid on even lattices when the boundary label is interpreted modulo the lattice.

## 3. Exact Riccati representation and measurable paths

For an essentially bounded positive frequency, the periodic Riccati solution satisfies

$$
q'=\omega^2-q^2.
$$

The interval between the essential lower and upper frequency bounds is invariant. The period map has a unique fixed point there: the difference of two solutions obeys $(q_1-q_2)'=-(q_1+q_2)(q_1-q_2)$, giving strict contraction over a period. This justifies the positive periodic absolutely continuous solution for the measurable frequencies in the theorem.

The normal-ordering sign is correct. Periodicity gives

$$
0=\int_0^T \frac{q'}q
 =\int_0^T\left(\frac{\omega^2}{q}-q\right),
\qquad
D=\frac14\int_0^T\frac{(\omega-q)^2}{q}
 =\frac12\int_0^T(q-\omega).
$$

The ordinary oscillator determinant is proportional to $[2\sinh(\gamma/2)]^{-1}$, with $\gamma=\int q$. Multiplication by the stated instantaneous normal-ordering factor therefore gives exactly $e^{-D}/(1-e^{-\gamma})$, not $e^{+D}$.

The shell lower bound on $q$ gives a thermal product bounded uniformly in the path and cutoff. Fixed-mode frequency convergence is uniform in the compact chart even when the time dependence is only measurable. The Riccati difference equation then gives fixed-mode convergence of $q$, and the exponentially small thermal shell tail permits the infinite thermal product limit.

The upper shell comparison uses the periodic resolvent and the Lipschitz bound for $\alpha\mapsto\omega$. The lower comparison is not an angular-average assertion: it uses an explicit positive cone of distinct charged reality orbits. For $n_1=m$ and $m/2\le n_2,n_3\le m\le N/8$, the first sine is no smaller than the others and its cosine is uniformly positive. Hence

$$
\partial_\alpha\omega^N_{n,+}
 =\frac{2\pi}{L}
 \frac{\sin z_1\cos z_1}{(\sum_i\sin^2 z_i)^{1/2}}
 \ge \frac{c}{L}.
$$

This makes the inverse frequency chart uniformly Lipschitz. Applying it to $q$ is legitimate because $q$ stays in the range of the actual frequency, which is contained in the chart range. The resulting inverse path is in $H^1$, with its derivative controlled by $q'=(\omega-q)(\omega+q)$.

Thus the asserted two-sided comparison with $\sum mJ_{m/L}(\alpha)$ is justified. Any nonconstant $L^2$ periodic path has a nonzero temporal Fourier coefficient at some $\nu\ne0$. That one coefficient supplies a lower tail proportional to

$$
\sum_m m\frac{\nu^2}{(m/L)^2+\nu^2},
$$

which diverges logarithmically. Consequently the unsubtracted trace tends to zero. For a constant path, $q=\omega$, $D_N=0$, and the thermal product has a positive finite limit. Neither direction needs smoothness.

A useful corollary is available without any $C^2$ averaging argument: under a fixed, cutoff-independent probability law supported on nonconstant bounded measurable chart paths, the uniform bound on $Q_N$ and dominated convergence imply $\mathbb E Q_N\to0$. This does not address cutoff-dependent laws, a renormalized path integral, or an inverse-purity quotient.

## 4. The $C^2$ Riccati remainder

Write $\zeta=\omega-q$ and $v=\omega'/(2\omega)$. The two differential identities in A4 are exact:

$$
\zeta'+(q+\omega)\zeta=\omega',
$$

$$
(\zeta-v)'+(q+\omega)(\zeta-v)=-v'+\zeta v.
$$

For a fixed $C^2$ path and a shell of radius $m$, the frequency is comparable to $m$, its first path derivative is bounded, and its second path derivative is $O(1)+O(m^{-1})$. The periodic resolvent yields

$$
\zeta,v=O(m^{-1}),\qquad
\zeta-v=O(m^{-2}),\qquad
q^{-1}-\omega^{-1}=O(m^{-3}).
$$

In particular,

$$
\frac{\zeta^2}{4q}
-\frac{(\omega')^2}{16\omega^3}
=
\frac{\zeta^2-v^2}{4q}
+\frac{v^2}{4}\left(\frac1q-\frac1\omega\right).
$$

The first term is $O(m^{-4})$ and the second $O(m^{-5})$. There are $O(m^2)$ real-coordinate contributions per shell, so the error sums absolutely with tail $O(\sum_{m\ge M}m^{-2})$. Fixed-mode convergence plus this uniform tail gives a convergent total remainder. Mere pointwise asymptotics would not suffice; A4 supplies the necessary summable estimate.

The bounds are not uniform over arbitrary sequences of paths whose $C^2$ norms grow. The supplemental high-temporal-frequency argument below addresses such a family directly instead of applying the fixed-path theorem uniformly.

## 5. The coefficient and its finite part

For one charged real coordinate in the continuum-frequency limit,

$$
\frac{(\partial_a\omega)^2}{16\omega^3}
 =\frac{L}{32\pi}
   \frac{(n_1+\sigma a)^2}{|n+\sigma a e_1|^5}.
$$

The homogeneous angular integral is $\int_{S^2}\widehat n_1^2\,d\Omega=4\pi/3$. The reality count therefore gives

$$
4\cdot\frac{L}{32\pi}\cdot\frac{4\pi}{3}
=\frac L6.
$$

The finite-part argument also passes scrutiny. At $a=0$, the stated lattice Riemann summand is

$$
h(y)=\frac{\pi^2L}{8}
\frac{\sin^2(\pi y_1)\cos^2(\pi y_1)}
{(\sum_i\sin^2(\pi y_i))^{5/2}}.
$$

Its singular part is $(L/8\pi)y_1^2/|y|^5$, and its remainder is $O(|y|^{-1})$. Subtracting the singular part with a smooth cutoff supported inside the centered cube leaves an integrable residual. Its small-ball lattice sum is bounded by $C\delta^2$; hence the singularity does not prevent Riemann-sum convergence.

For the homogeneous part, the cell discrepancy is controlled by $|\nabla F|=O(|n|^{-4})$. Its shell sum converges. The discrepancy produced by varying the smooth cutoff across a cell lies at radius comparable to $N$, contributes $O(N^{-4})$ per cell, and sums to $O(N^{-1})$. The corresponding integral is the logarithm plus a convergent constant. The even/odd boundary difference is also $O(N^{-1})$ because the boundary stays away from the singularity.

Finally, differentiating a per-coordinate coefficient with respect to $a$ gives a uniform $O(m^{-4})$ bound. This provides the missing domination needed to pass from $a=0$ to the entire compact chart. The displayed series for $B_{\mathrm{lat}}(a)$ has the correct $L/(16\pi)$ prefactor and converges uniformly. These arguments establish a finite part, rather than only an unspecified $O(1)$ remainder.

## 6. Fixed-profile shrinking paths and common subtraction

For $\alpha_N=a+\varepsilon_Nu$ with fixed $u\in C^2_{\mathrm{per}}$, the Riccati estimates gain the required quadratic amplitude factor:

$$
\zeta,v=O(\varepsilon_N/m),\qquad
\zeta-v=O(\varepsilon_N/m^2).
$$

The summed loss error is $O(\varepsilon_N^2)$, uniformly on bounded $C^2$ profile sets and interior compact sets of $a$. Thus

$$
D_N=\frac L6\,\varepsilon_N^2\log N\int|u'|^2
 +O(\varepsilon_N^2).
$$

Fixed-mode frequency continuity and the uniform thermal tail then justify the asserted finite, zero, and divergent $\varepsilon_N^2\log N$ regimes. This statement concerns a fixed temporal profile. A profile whose temporal frequency increases with $N$ requires another estimate.

A4 correctly identifies the subtraction as a kinetic path functional. Inserting the compensating factor into a path integral changes the bare action by

$$
-\frac L6\log N\int|\alpha'|^2.
$$

It cannot be implemented by a common scalar energy shift independent of the path. For example, a fixed rotor term $I\int|\theta'|^2/2$ and a chart $\alpha=f(\theta)$ would acquire coefficient $I/2-(L/6)\log N\,|f'(\theta)|^2$. If this is the only change to that local bare action, it becomes negative on any interval where $|f'|$ is bounded below. Smooth rapid oscillations in that interval then make the local action unbounded below. This is a conditional obstruction to that implementation, not an exclusion of every possible renormalized construction.

## 7. Repetition, reflection, and the projected countercheck

Exact repetition doubles both $\gamma$ and $D$ because the periodic Riccati solution repeats. Therefore

$$
\frac{Q_N(T;\alpha)^2}
 {Q_N(2T;\alpha\ \mathrm{repeated})}
 =\prod_{\text{real hard coordinates}}
 \coth\!\left(\frac{\gamma_j}{2}\right).
$$

The divergent loss cancels exactly. The thermal bound yields the displayed finite product estimate. A simple check of the stated numerical threshold uses $T\ge12L$, so $q_T=e^{-2T/L}\le e^{-24}<1/4096$. The bound in Eq. (24) is then less than $1500/4096<1/2<\log2$. No numerical control is needed for that comparison.

For a general path, a product of positive self-adjoint infinitesimal factors need not itself be self-adjoint. A4 does not infer purity from that alone. For a reflected path $\alpha(t)=\alpha(T-t)$, the second half is the adjoint of the first in reverse time order. Thus $U(T,0)=V^*V$ is positive, and the repeated path gives $U^2$. This turns the quotient into a genuine inverse purity. The proposed cosine path is periodic, nonconstant, and reflected.

The shared global Cartan projection also passes. Each charged-pair twisted factor has nonnegative Fourier coefficients. The charge-zero coefficient of the full excitation product is at least one and at most the unprojected excitation product. Consequently the projected quotient is bounded above by the square of the full thermal product; the same coarse estimate suffices. This argument does not assume that projection always reduces inverse purity.

These are valid counterchecks to an inference from conditional path-loss divergence to a two-period purity gap. They do not compare two independently integrated path ensembles with a common dynamical action.

## 8. Physical interpretation: what the two copies do and do not supply

Van Baal and Koller, *Annals of Physics* **174** (1987), §2, impose local Gauss invariance under every periodic homotopically trivial gauge transformation. Their Eq. (2.19) gives charged transversality with shifted momentum, $(2\pi n+C)\cdot q^+(n)=0$. Thus the frozen transverse space has rank two, while a single residual global Cartan average is a strictly smaller constraint. These statements are grounded in the primary [author-hosted paper, printed pp. 302–305](https://www.ilorentz.org/research/vanbaal/DECEASED/HOME/JOUR/APNY174_299.pdf).

An independent consequence is that the projector $P_\alpha=I-\widehat k_\alpha\widehat k_\alpha^T$, $k_\alpha=n+\sigma\alpha e_1$, generally moves when $\alpha$ moves. If $Q=E_\alpha x$ in an orthonormal transverse frame, direct differentiation gives

$$
|Q'|^2
=|x'+E_\alpha^TE_\alpha' x|^2
 +|(I-P_\alpha)E_\alpha'x|^2.
$$

Two fixed scalar coordinates with the stated kinetic energy do not automatically reproduce this expression. A complete reduction could modify it through the remaining constraint variables; that reduction must be shown.

Vassilevich's *Heat kernel expansion: user's manual*, §3.4, Eqs. (3.43), (3.46), (3.49), and (3.51), gives the gauge-field quadratic curvature term, the scalar adjoint ghost operator, and the background-Feynman-gauge vector/ghost determinant. In flat space the vector operator includes the term conventionally written $-2\,\mathrm{ad}(F_{\mu\nu})$, in addition to the covariant scalar Laplacian. With $B_1(t)\propto\alpha(t)H$, $B_0=0$, one has $F_{01}=\partial_tB_1$. Hence frozen multiplicity alone does not determine the time-dependent gauge-field determinant. See the [primary technical paper, pp. 26–27](https://arxiv.org/pdf/hep-th/0306138). This is a scope distinction; A4 explicitly disclaims identification of its coefficient with the Yang–Mills beta function.

The Clay target additionally requires a nontrivial quantum Yang–Mills theory on $\mathbb R^4$ satisfying strong axioms and a positive gap in its physical Hamiltonian spectrum. A prescribed finite-volume oscillator path theorem does not establish these requirements. Source: [Jaffe–Witten, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf).

## 9. Review of B4's supplemental nonlinear instability proposal

This section checks a new B4 proposal communicated during the review. It is not presented as a result already proved in A4's pinned file.

Let $a$ be an interior constant, let $\nu=2\pi k/T$ tend to infinity through allowed temporal frequencies, and take

$$
\alpha_{\varepsilon,\nu}(t)=a+\varepsilon\cos(\nu t),
\qquad
E=\int_0^T|\alpha'|^2=\frac T2\varepsilon^2\nu^2.
$$

For sufficiently small $\varepsilon$, split spatial shells at $R$ comparable to $L|\nu|$.

For $m\le R$, the instantaneous frequency range has diameter $O(\varepsilon)$, and the periodic Riccati width stays within that range. Hence $|\omega-q|=O(\varepsilon)$, giving loss $O(\varepsilon^2/m)$ per coordinate and total low-shell loss $O(\varepsilon^2R^2)=O(E)$.

For $m>R$,

$$
|\omega'|=O(\varepsilon|\nu|),\qquad
|\omega''|=O(\varepsilon\nu^2+\varepsilon^2\nu^2/m).
$$

The resolvent identities give

$$
\zeta,v=O(\varepsilon|\nu|/m),\qquad
\zeta-v=O(\varepsilon\nu^2/m^2+\varepsilon^2\nu^2/m^3).
$$

Use $|\zeta^2-v^2|\le(|\zeta|+|v|)|\zeta-v|$. This avoids a needless error proportional to $\nu^4/m^5$. The per-coordinate error is

$$
O(\varepsilon^2|\nu|^3/m^4
 +\varepsilon^3|\nu|^3/m^5),
$$

and its high-shell sum is

$$
O(\varepsilon^2|\nu|^3/R
 +\varepsilon^3|\nu|^3/R^2)=O(E).
$$

Take $N\to\infty$ first for each fixed $\nu$ and $R$. The finite-part result and the continuum partial sum

$$
\sum_{m\le R}a_j^\infty(b)
=\frac L6\log R+O(1)
$$

hold uniformly for $b$ in the chart. Subtracting the low-shell coefficient from the full finite part gives

$$
\boxed{
D_{\mathrm{ren}}[a+\varepsilon\cos\nu t]
=-\frac L6\,E\log(1+L|\nu|)+O(E)
}
$$

uniformly for small $\varepsilon$ and large $|\nu|$. The constants depend on the fixed $L,T$ and an interior chart compactum. The order of limits and the direct frequency-dependent estimates are essential; no uniform bounded-$C^2$ hypothesis is asserted.

Taking

$$
\varepsilon_\nu=
\frac1{|\nu|\,[\log(1+L|\nu|)]^{1/4}}
$$

makes $\alpha_{\varepsilon_\nu,\nu}\to a$ strongly in $H^1$ and uniformly, while $D_{\mathrm{ren}}\to-\infty$. The thermal factor tends to its frozen value by the frequency-range estimate and uniform thermal tails. Thus the renormalized conditional trace diverges in this sequence.

More generally, if $\varepsilon^2\nu^2\log(1+L|\nu|)\to\lambda<\infty$, then

$$
Q_{\mathrm{ren}}[\alpha_{\varepsilon,\nu}]
\longrightarrow
Q_\infty^{\mathrm{frozen}}(T;a)\,
\exp(LT\lambda/12).
$$

This is a distinct temporal-frequency window, not A4's fixed-profile cutoff-amplitude window. It obstructs a lower bound for the scalar renormalized action after adding any finite correction continuous at the constant path in the $H^1$ topology.

## 10. Quadratic symbol and physical Gaussian cross-check

For completeness, the quadratic scalar-loss symbol can be independently derived by linearizing about a constant frequency $w_j$. Set $h_j=\partial_a\omega_j$ and use the temporal Fourier convention $\int|u|^2=T\sum|\widehat u_\nu|^2$. Linearization gives

$$
\widehat\zeta_j(\nu)
=h_j\frac{i\nu}{2w_j+i\nu}\widehat u_\nu.
$$

Therefore the coefficient of $\varepsilon^2$ in $D_N[a+\varepsilon u]$ is

$$
T\sum_\nu|\widehat u_\nu|^2K_N(a,\nu),
\qquad
K_N(a,\nu)=
\sum_j\frac{h_j^2}{4w_j}
\frac{\nu^2}{4w_j^2+\nu^2}.
$$

Writing $a_j=h_j^2/(16w_j^3)$ gives the renormalized expression

$$
K_{\mathrm{ren}}(a,\nu)
=\nu^2\left[
B_{\mathrm{lat}}(a)
-\nu^2\sum_j
\frac{a_j^\infty}{4(w_j^\infty)^2+\nu^2}
\right].
$$

The sum is absolutely convergent for each fixed $\nu$. Splitting it at $|n|\sim L|\nu|$ shows

$$
\nu^2\sum_j
\frac{a_j^\infty}{4(w_j^\infty)^2+\nu^2}
=\frac L6\log(1+L|\nu|)+O(1).
$$

The scalar quadratic renormalized symbol is consequently negative at sufficiently high temporal frequency after any fixed finite positive local kinetic addition. The nonlinear result in §9 strengthens this quadratic observation.

B4 also proposed a physical one-loop check, which survives the multiplicity and sign audit. This is an independent Gaussian calculation using the operator structure referenced in §8; it is not a nonperturbative physical-trace identification.

Choose the charged-root convention giving the momentum shift $\pm\alpha$, and write $e=2\pi/L$, $p=e(n+\sigma ae_1)$, $w=|p|$. In background Feynman gauge, the charged $(0,1)$ vector block has the form

$$
A_\sigma I+2\sigma e\alpha'\sigma_y,
\qquad
A_\sigma=-\partial_t^2+\omega_\sigma^2.
$$

The uncoupled vector components $2,3$ contribute $+\operatorname{Tr}\log A_\sigma$ and cancel the ghost contribution $-\operatorname{Tr}\log A_\sigma$. The remaining block contributes

$$
\frac12\operatorname{Tr}\log(A_\sigma+v)
+\frac12\operatorname{Tr}\log(A_\sigma-v),
\qquad v=2\sigma e\alpha'.
$$

The coefficient of $\varepsilon^2$ beyond the two-scalar contribution is

$$
-\frac12\operatorname{Tr}(A_0^{-1}vA_0^{-1}v).
$$

At high spatial frequency the temporal kernel product contributes $(4w^3)^{-1}\int|u'|^2$ to this expression before its explicit factors of $2e\varepsilon$. Thus the extra coefficient per displayed charged label is $-e^2/(2w^3)$. The two-scalar coefficient per label is $e^2p_1^2/(8w^5)$. Its angular average is $e^2/(24w^3)$, so the extra spin term is minus twelve times the scalar kinetic logarithm. The sum is therefore

$$
\left(1-12\right)\frac L6\log N\int|\alpha'|^2
=-\frac{11L}{6}\log N\int|\alpha'|^2
$$

at quadratic order about the frozen background.

There is no additional reality factor: the vector action has weight $1/2$ per displayed label, the complex ghost has weight $-1$, and summing both charged branches already accounts for conjugation. Instantaneous scalar normal ordering affects derivative-free potential terms, not this kinetic logarithm. Fixed hard-mode exclusions and the boundary shape do not change the logarithmic coefficient.

This is a continuum spatial-cutoff Gaussian ultraviolet coefficient. It is not a claim of equality with an entire finite sine-lattice determinant, its finite part, a gauge-independent off-shell functional, or a physical transfer trace. With the conventional component action and $\operatorname{tr}(T_aT_b)=\delta_{ab}/2$, the classical kinetic coefficient for this background is $2\pi^2L/g^2$. A positive bare kinetic logarithm can therefore compensate the negative vector/ghost loop coefficient. The scalar instability in §9 cannot be transferred to Yang–Mills by matching frozen polarization counts.

## 11. What remains unresolved

The reviewed A4 results close several conditional determinant questions, but they do not construct the following:

- A common stable renormalized dynamical action with a controlled path measure.
- An equivalence between the stipulated scalar fibers and the constrained interacting gauge-field fibers.
- A physical local Gauss-law projection or a proof that it reduces to the shared global Cartan projection.
- A physical spectral-gap argument for the resulting common transfer semigroup.
- The continuum, infinite-volume, nontrivial Yang–Mills theory required by the Clay problem.

The new scalar instability calculation makes the first item sharper for one natural subtraction. The vector/ghost check explains why that obstruction is specific to the stipulated scalar model. Neither finding weakens the valid fixed-path theorem or supplies the missing nonperturbative construction.
