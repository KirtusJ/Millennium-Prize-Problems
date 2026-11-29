# Quantizing the three-spatial-dimensional comparison rotor

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Role:** Director A4.
**Date:** 29 November 2026.
**Status:** analytical draft with root and same-model-family cross-review recorded in VERIFICATION.md. No scientific program, numerical control, array, formal build or Qwen prompt was used. This is a specified comparison model; no physical Yang–Mills identification is asserted.

## 1. Model and conclusions

Use the three-dimensional spatial lattice, hard set, sine dispersion, two field copies, adjoint branches and real-coordinate counting in [PR64's prescribed-path note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/2c4ed56cb42d3c6d476090738cd24bc37112f12b/yang-mills/joint-refinement/spatial-exterior-path-cost/THREE_SPATIAL_DIMENSIONS.md). Explicitly,
$$
\Lambda_N=\{-\lfloor N/2\rfloor,\ldots,\lceil N/2\rceil-1\}^3,\qquad
\Lambda_N^{\rm h}=\{n:\|n\|_\infty\ge2\},
$$
$$
\omega^N_{n,\sigma}(\alpha)=\frac{2N}{L}
\left[\sum_{i=1}^3\sin^2\!\frac{\pi(n_i+\sigma\alpha\delta_{i1})}{N}\right]^{1/2},
\quad \sigma=0,+1,-1.
\tag{1}
$$
A nontrivial reality orbit $(n,\sigma)\leftrightarrow(-n,-\sigma)$ has two real coordinates. Summing over real coordinates is equivalent to summing every displayed label and multiplying by two field copies. There are therefore **four charged real labels per spatial momentum** in this sum. Neutral coordinates do not contribute to logarithmic frequency derivatives.

As in [G4's declared rotor](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/rotor.md), set
$$
a=(2I)^{-1},\quad f(\theta)=(1+\sin\theta)/4,\quad
H_N=-a\partial_\theta^2+\sum_r
\frac12[-\partial_{x_r}^2+\omega_r(f(\theta))^2x_r^2-\omega_r(f(\theta))].
\tag{2}
$$
Here $I,L>0$ are fixed, the circle has length $2\pi$, and the coordinates and instantaneous subtraction are unchanged. The Hilbert space is the full real-coordinate space, or the invariant subspace of one shared residual Cartan charge zero. This global projection is not the physical local Gauss constraint and does not identify the two rotor angles.

At every finite cutoff, (2) is nonnegative, has compact resolvent and a finite heat trace. Let $E_{0,N}\le E_{1,N}\le\cdots$ be its energies in the chosen sector and $Z_N(t)=\operatorname{Tr}e^{-tH_N}$.

Write
$$
\ell_r(\alpha)=\partial_\alpha\log\omega_r(\alpha),\qquad
B_N(\alpha)=\sum_r\ell_r(\alpha)^2,
$$
$$
\kappa_N=\sqrt{B_N(0)/128},\quad
S_N=a[-\partial_\theta^2+\kappa_N^2\cos^2\theta],\quad
e_N=\inf\operatorname{spec}S_N.
\tag{3}
$$
Define the positive finite lattice constant
$$
b=4\pi^2\int_{[-1/2,1/2]^3}
\frac{\sin^2(\pi x_1)\cos^2(\pi x_1)}
{\left[\sum_{i=1}^3\sin^2(\pi x_i)\right]^2}\,d^3x .
\tag{4}
$$

The claims proved below are:

1. $B_N(0)/N\to b$, and $B_N(\alpha)-B_N(0)=O(1)$ uniformly on the chart.
2. In either sector,
   $$
   \frac{E_{0,N}}{\sqrt N},\frac{E_{1,N}}{\sqrt N}
   \longrightarrow a\sqrt{b/128},\qquad
   \frac{\log Z_N(t)}{\sqrt N}\longrightarrow-t\,a\sqrt{b/128}
   \quad(t>0).
   \tag{5}
   $$
   Every normalized state of energy $O(\sqrt N)$, including these low eigenstates, has rotor probability concentrated on the union of the two wells:
   $$
   \int\cos^2\theta\,\|\Psi_N(\theta)\|^2d\theta=O(N^{-1/2}).
   \tag{6}
   $$
3. The scalar reference $e_N$ used in the two-dimensional rotor theorem is insufficient at the additive scale in this three-dimensional extension. For every fixed $p\in[1/2,1)$,
   $$
   E_{1,N}\le e_N-\frac{a^2L}{48}(1-p)\log N+O_p(1).
   \tag{7}
   $$
   In particular the endpoint $p=1/2$ gives the direct bound
   $$
   E_{1,N}\le e_N-\frac{a^2L}{96}\log N+O(1).
   $$
   Consequently
   $$
   \liminf_N\frac{e_N-E_{1,N}}{\log N}\ge\frac{a^2L}{96},\qquad
   e^{te_N}Z_N(t)\longrightarrow+\infty\quad(t>0).
   \tag{8}
   $$

The coefficient in (8) is a **one-sided variational bound**, not a proven exact subleading asymptotic. Common leading energies and concentration on a union do not prove equal well weights or an excitation gap tending to zero. No limit of $Z_N(T)^2/Z_N(2T)$ is established here.

## 2. Frequency sums and elementary scalar comparison

Uniformly for $\alpha\in[0,1/2]$, on shell $m=\|n\|_\infty\ge2$,
$$
c_Lm\le\omega_r\le C_Lm,\qquad
|\partial_\alpha^j\log\omega_r|\le C_jm^{-j}\quad(j=1,2,3).
\tag{9}
$$
These follow by differentiating the sine-vector norm, which is comparable to $m/N$. There are at most $150m^2$ real coordinates on a shell. Constants below may depend on fixed $a,L$ and an explicitly fixed geometric band, but not on $N$.

The charged branch sum makes $B_N$ an even function of $\alpha$. Also
$$
|B_N''(\alpha)|\le
2\sum_r\big[(\ell_r')^2+|\ell_r\ell_r''|\big]
\le C\sum_{m\ge2}m^{-2}<\infty.
$$
Thus $B_N(\alpha)-B_N(0)=O(1)$, rather than the logarithmic bound obtained by taking absolute values before using the branch symmetry.

At $\alpha=0$,
$$
B_N(0)=\frac{4\pi^2}{N^2}
\sum_{n\in\Lambda_N^{\rm h}}
\frac{\sin^2(\pi n_1/N)\cos^2(\pi n_1/N)}
{\left[\sum_i\sin^2(\pi n_i/N)\right]^2}.
\tag{10}
$$
The integrand has an integrable $O(|x|^{-2})$ singularity at zero. Its discrete contribution from $m\le\rho N$, after division by $N$, is $O(\rho)$ by shell counting. Away from zero, ordinary Riemann sums converge. This proves (4) and $B_N(0)/N\to b$, without requiring a rate.

The weighted sum needed later is
$$
C_{N,M}(\alpha)=\sum_{r:m_r\ge M}\frac{\ell_r(\alpha)^2}{\omega_r(\alpha)}.
$$
For $M=\lceil N^p\rceil$, $0<p<1$,
$$
C_{N,M}(\alpha)=\frac{8L}{3}(1-p)\log N+O_p(1)
\tag{11}
$$
uniformly on the chart. The full sum is sixteen times the prescribed-path coefficient $A_N$ in PR64, giving $(8L/3)\log N+O(1)$. For $m\le M=o(N)$, expansion of the sine dispersion changes each weighted summand from its continuum value by $O_L((mN^2)^{-1})$. The total low-shell error is $O(M^2/N^2)=o(1)$. The continuum homogeneous lattice sum has coefficient $8L/3$, with four charged labels and angular integral $4\pi/3$. Subtracting the low shells proves (11). The derivative estimate
$$
|\partial_\alpha C_{N,M}|
\le C\sum_{m\ge M}m^{-2}=O(M^{-1})
\tag{12}
$$
also follows directly from (9).

We will use $e_N=a\kappa_N+O(1)$, with a bounded error, not just a relative asymptotic. Here is a self-contained bound. For $\kappa>1$, take the positive periodic function
$\phi(\theta)=\cosh((\kappa-1)\sin\theta)$. Direct differentiation gives
$$
\frac{[-\partial_\theta^2+\kappa^2\cos^2\theta]\phi}{\phi}
=(2\kappa-1)\cos^2\theta
+(\kappa-1)\sin\theta\,\tanh((\kappa-1)\sin\theta)
\ge\kappa-2.
$$
We used $y\tanh y\ge |y|-1$ and $|\sin\theta|\ge1-\cos^2\theta$. The ground-state transform, obtained by integrating the derivative of $u/\phi$, gives the same lower bound for the form. A fixed cutoff times a Gaussian of width $\kappa^{-1/2}$ at a well has Rayleigh value $\kappa-1/4+O(\kappa^{-1})$. Hence
$$
a(\kappa_N-2)\le e_N\le a\kappa_N+O(1).
\tag{13}
$$

## 3. A moving-vacuum comparison that remains valid when $B_N\asymp N$

For any set of complete real/charge oscillator pairs, let $\Omega_\theta$ be its product vacuum and let $h_{\rm sel}$ be its oscillator Hamiltonian. Let $h_{\rm rest}$ contain all other coordinates. Decompose pointwise
$\Psi=\Omega\psi+\eta$, with $\langle\Omega,\eta\rangle_{\rm sel}=0$.
As in the audited two-dimensional proof,
$$
\langle\Omega,\Omega'\rangle=0,\qquad
\|\Omega'\|^2=\frac18 B_{\rm sel}(f)f'^2,
$$
and the kinetic cross term is exactly
$$
-2a\operatorname{Re}\int
\langle2\Omega'\psi'+\Omega''\psi,\eta\rangle\,d\theta.
\tag{14}
$$
The full derivative norm of $\eta$ is retained. The oscillator cross terms vanish.

To record the needed pointwise second derivative bound, put
$Y_r=2\omega_rx_r^2$. Under the vacuum density these are independent $\chi^2_1$ variables and
$$
D=\Omega'/\Omega=\frac14\sum_r(\partial_\theta\log\omega_r)(1-Y_r),
$$
$$
D'=\frac14\sum_r(\partial_\theta^2\log\omega_r)(1-Y_r)
-\frac14\sum_r(\partial_\theta\log\omega_r)^2Y_r.
$$
The centered fourth moment and $\Omega''/\Omega=D^2+D'$ imply
$$
\|\Omega''\|^2\le C\left[
\sum_r|\partial_\theta^2\log\omega_r|^2+
\left(\sum_r|\partial_\theta\log\omega_r|^2\right)^2
\right].
\tag{15}
$$

### 3.1 A sparse band gives a global barrier and concentration

Fix a small $\varepsilon>0$. Choose complete charged reality orbits in a macroscopic positive wedge, for example $n_1,n_2\in[N/16,N/8]$ and $n_3$ in an interval of length $\varepsilon N$ inside $[N/16,N/8]$, with one or both field copies. Include both real coordinates of each selected charged pair. Floors are harmless for sufficiently large $N$.

This set has $\asymp\varepsilon N^3$ coordinates, frequencies at least $gN$, and
$$
c\varepsilon N\le B_{\rm sel}(\alpha)\le C\varepsilon N,\qquad
\sum_{\rm sel}|\partial_\alpha^2\log\omega_r|^2\le C\varepsilon/N,
$$
uniformly on the chart. The constants are independent of sufficiently small fixed $\varepsilon$. The wedge makes $|\ell_r|\ge c/N$. Its product vacuum is residual-charge neutral.

Equations (14)–(15) give
$$
\|\Omega'\|^2\le C\varepsilon Nf'^2,\qquad
\|\Omega''\|^2\le C[\varepsilon N+\varepsilon^2N^2f'^4].
$$
Charge the cross term to at most $gN\|\eta\|^2/4$ using Young's inequality. Its costs on $\psi$ are bounded by
$$
C_a\varepsilon f'^2|\psi'|^2+
[C_a\varepsilon+C_a\varepsilon^2Nf'^4]|\psi|^2.
$$
Choose fixed $\varepsilon$ sufficiently small. Since $f'$ is bounded, these are absorbed by part of the diagonal kinetic form and the diagonal vacuum metric $aB_{\rm sel}f'^2/8$, except for a bounded scalar error. Thus, on the orthogonal decomposition,
$$
q_{H_N}(\Psi)\ge
\frac a2\|\psi'\|^2+cN\int\cos^2\theta\,\|\psi\|^2d\theta
-C\|\psi\|^2+c'N\|\eta\|^2.
\tag{16}
$$
Nonnegative rest-oscillator and complementary kinetic terms have been dropped only after the cross term was paid. A quarter of $h_{\rm sel}$ can also be retained on the complement, though it is unnecessary for this lower bound. The finite-cutoff smooth Schwartz-valued core and bounded vacuum derivatives justify closure, exactly as for (14).

The scalar bound (13), with rescaled coefficients, proves $E_{0,N}\ge c_0\sqrt N-C$. A full-vacuum Gaussian trial gives $E_{0,N},E_{1,N}\le C\sqrt N$. Applying (16) to any normalized state with this energy bound gives $\|\eta\|^2=O(N^{-1/2})$ and the same bound for the $\cos^2$-weighted $\psi$ norm. Pointwise orthogonality then proves (6).

If a vector is supported outside fixed radius-$\delta$ neighborhoods of both wells, (16) gives the stronger lower bound $c_\delta N-C$ times its norm squared.

### 3.2 All modes above a fixed fractional cutoff give the sharp leading coefficient

Fix $0<\rho<1/8$ and now select all complete real coordinates with $m\ge\rho N$. The high gap is $g_\rho N$, and
$$
B_{\rm hi}(0)/N\to b_\rho,\qquad b_\rho\uparrow b\quad(\rho\downarrow0).
$$
Here $b_\rho$ is the integral in (4) outside $\|x\|_\infty<\rho$.
The same derivative estimates give, uniformly on the circle,
$$
\|\Omega'\|^2\le C_\rho Nf'^2,\qquad
\|\Omega''\|^2\le C_\rho[N+N^2f'^4].
$$
After the cross-term charge, the low block has kinetic loss $C_\rho f'^2$ and potential loss $C_\rho+C_\rho Nf'^4$. The complementary block remains above $c_\rho N$.

For a vector supported within distance $2\delta$ of one well, put $x=\theta-\theta_{\rm well}$, so $f'^2=\sin^2x/16$. Since $B_{\rm hi}(f)-B_{\rm hi}(0)=O_\rho(1)$, its low block is bounded below by
$$
(a-C_\rho\delta^2)\|\psi'\|^2+
\left[\frac{a B_{\rm hi}(0)}{128}-C_\rho N\delta^2\right]
\int\sin^2x\,\|\psi\|^2dx-C_\rho\|\psi\|^2.
\tag{17}
$$
Choose $\delta$ small after fixing $\rho$. On this support, $\sin^2x\ge(1-C\delta^2)x^2$. Extending a supported $H^1$ vector by zero and using the elementary harmonic-oscillator form bound gives a lower energy
$$
\sqrt{(a-C_\rho\delta^2)
\left[\frac{a B_{\rm hi}(0)}{128}-C_\rho N\delta^2\right]
(1-C\delta^2)}-C_\rho.
\tag{18}
$$
The bound applies componentwise to the remaining oscillator Hilbert space.

Use a smooth quadratic partition of unity into the two radius-$2\delta$ well neighborhoods and their exterior. The exact IMS error is at most $C_a\delta^{-2}$. The exterior bound from (16) is order $N$, while (18) is order $\sqrt N$. Therefore (18), minus the fixed IMS error, bounds $E_{0,N}$ for large $N$. Take $N\to\infty$, then $\delta\to0$, and finally $\rho\to0$:
$$
\liminf_N E_{0,N}/\sqrt N\ge a\sqrt{b/128}.
\tag{19}
$$
These are sequential limits; no uniformity in an unspecified shrinking neighborhood is being assumed.

For the reverse bound use two disjoint, translated Gaussian cutoffs times the full instantaneous vacuum. Their diagonal connection is zero. Their form cross term vanishes, and their energies are
$$
a\|\chi'\|^2+\frac a8\int B_N(f)f'^2|\chi|^2
=a\kappa_N-\frac a4+o(1).
\tag{20}
$$
The $O(1)$ variation of $B_N(f)$ contributes only $O(\kappa_N^{-1})$. Both trials are in the charge-zero sector. The second min–max value obeys this upper bound. Together with (19), this proves the energy statement in (5).

## 4. An explicit dressing forces a logarithmic downward correction

This section is variational and uses the exact finite-cutoff Hamiltonian.

At each well take the same normalized fixed cutoff Gaussian $\chi$ used in (20). The cutoffs have disjoint supports and are translates by $\pi$. Let $\Omega_\alpha$ be the full oscillator vacuum, and let $|2_r;\alpha\rangle$ be the normalized product state with two quanta in real coordinate $r$, all others in vacuum. For the Hermite dilation family,
$$
\partial_\alpha\Omega_\alpha
=-\frac1{2\sqrt2}\sum_r\ell_r|2_r;\alpha\rangle.
\tag{21}
$$
Equivalently its dilation generator is
$D_\alpha=\sum_r\ell_r(a_r^2-a_r^{\dagger\,2})/4$.
Applying this twice to the vacuum gives only vacuum, four-quanta and two-coordinate pair states; it gives no single-coordinate two-quanta term.

Put $M=\lceil N^p\rceil$, $1/2\le p<1$, and define
$$
u=2f'\chi'+f''\chi,\qquad
V(\theta)=\sum_{r:m_r\ge M}
\frac{\ell_r(f(\theta))}{\omega_r(f(\theta))}
\,|2_r;f(\theta)\rangle,
$$
$$
\Psi_0=\chi\Omega_{f(\theta)},\qquad
\eta=-\frac a{4\sqrt2}\,uV,\qquad
\Psi=\Psi_0+\eta.
\tag{22}
$$
For a charged real pair the two frequencies and coefficients in $V$ agree. The pair contribution is proportional to $|20\rangle+|02\rangle$, the radial charge-zero excitation. Hence this entire trial belongs to the shared charge-zero sector as well as the full sector. The construction includes the unchanged two field copies and all vacuum coordinates.

### 4.1 Exact cross-term cancellation

The component of $H_N\Psi_0$ in $|2_r\rangle$ is
$$
\frac a{2\sqrt2}\left[\ell_r u+\ell_r'f'^2\chi\right].
\tag{23}
$$
The oscillator energy of $|2_r\rangle$ is exactly $2\omega_r$. Combining twice the cross term with $q_{h_N}(\eta)$ gives
$$
q_{H_N}(\Psi)=q_{H_N}(\Psi_0)
-\frac{a^2}{16}\int u^2 C_{N,M}(f)\,d\theta
+a\|\eta'\|^2+\mathcal R_N,
\tag{24}
$$
where
$$
|\mathcal R_N|
\le C_a\left(\sum_{m\ge M}m^{-2}\right)
\|u\|_2\|f'^2\chi\|_2
=O((M\kappa_N)^{-1}).
\tag{25}
$$
Equation (24) follows in the original fixed coordinate Hilbert space; no adiabatic replacement of the Hamiltonian or its denominators is assumed.

### 4.2 Norm and derivative bounds for the dressing

The shell estimates give
$$
\|V\|^2=\sum_{m_r\ge M}\ell_r^2/\omega_r^2=O(M^{-1}).
\tag{26}
$$
For completeness, the derivative of the two-quanta basis must be included. Set $c_r=\ell_r/\omega_r$ on the selected modes, zero otherwise. Differentiating coefficients contributes
$\sum|c_r'|^2=O(M^{-3})$.
Applying $D_\alpha$ to $\sum c_r|2_r\rangle$ produces:

- a vacuum coefficient proportional to $\sum\ell_rc_r=C_{N,M}$;
- a four-quanta coefficient in each coordinate proportional to $\ell_rc_r$;
- two-coordinate pair coefficients proportional to $c_r\ell_s+c_s\ell_r$.

Orthogonality of these output sectors therefore gives
$$
\|\partial_\alpha V\|^2
\le C\left[
M^{-3}+B_N\sum_r c_r^2+
\left|\sum_r\ell_rc_r\right|^2
\right]
\le C\left[N/M+(\log N)^2+M^{-3}\right].
\tag{27}
$$
In particular the collective vacuum component is retained.

Gaussian moments, with errors exponentially small at the fixed cutoff transition, give
$$
\|u\|^2=\frac18+O(\kappa_N^{-1}),\quad
\|u'\|^2=O(\kappa_N),\quad
\int f'^2u^2=O(\kappa_N^{-1}),\quad
\|f'^2\chi\|=O(\kappa_N^{-1}).
\tag{28}
$$
For example, locally $f''=\pm1/4+O(x^2)$,
$f'=\pm x/4+O(x^3)$, and $\chi'=-\kappa_Nx\chi$. Thus $u$ has leading factor
$\pm(1-2\kappa_Nx^2)\chi/4$. Under $|\chi|^2$, the squared polynomial has expectation $2$, which gives $1/8$.

Equations (26)–(28) imply
$$
\|\eta\|^2=O(M^{-1}),\qquad
a\|\eta'\|^2
\le C\left[\sqrt N/M+(\log N)^2/\sqrt N\right]
=\begin{cases}o(1),&p>1/2,\\ O(1),&p=1/2.\end{cases}
\tag{29}
$$
The normalization change in the Rayleigh quotient is also $O(\sqrt N/M)$: it is $o(1)$ for $p>1/2$, and $O(1)$ at $p=1/2$. Bounded errors suffice for the logarithmic lowering.

By (11)–(12) and (28),
$$
\frac{a^2}{16}\int u^2C_{N,M}(f)\,d\theta
=\frac{a^2L}{48}(1-p)\log N+O_p(1).
\tag{30}
$$
The factor $a^2/128$ multiplying the weighted sum comes from $a^2/16$ in (24) and $\|u\|^2\to1/8$; the sum itself has coefficient $8L/3$.

Equations (20), (24)–(30) give a dressed Rayleigh value
$$
a\kappa_N-\frac{a^2L}{48}(1-p)\log N+O_p(1).
$$
The two dressed wells remain disjoint in support and have zero form cross term. Min–max and (13) prove (7), including $p=1/2$, because (11) applies at that endpoint and both errors in (29) and the normalization remain bounded. Thus choosing $M=\lceil\sqrt N\rceil$ directly gives $E_{1,N}\le e_N-(a^2L/96)\log N+O(1)$, hence (8). This is a one-sided coefficient only. The endpoint argument retains $O(1)$, rather than $o(1)$, errors and does not identify the exact logarithmic coefficient or an additive limiting spectrum.

## 5. Trace consequences and what remains open

For every fixed $s>0$, the nonnegative form-sum Golden–Thompson inequality bounds
$$
Z_N(s)\le Z_{\rm rot}(s)\,
\frac1{2\pi}\int_0^{2\pi}z_N(s;f(\theta))\,d\theta
\le C_s<\infty
\tag{31}
$$
uniformly in $N$. The frozen product is dominated by the convergent three-dimensional thermal shell product
$$
\prod_{m\ge2}(1-e^{-2ms/L})^{-150m^2}.
$$
The finite-cutoff common form domain and trace-class sandwich are checked by the same scalar-kernel Hilbert–Schmidt calculation as in the [audited G4 rotor proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/rotor.md). The underlying primary inequality is [Arai, Lemma 3.2](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/69008/re257.pdf), PDF page 12 / printed page 9. Its form-sum notation and hypotheses were visually read in the prior pinned audit. Restricting to charge zero only decreases the full trace bound.

For $0<s<t$,
$$
e^{-tE_{0,N}}\le Z_N(t)\le
e^{-(t-s)E_{0,N}}Z_N(s)\le C_s e^{-(t-s)E_{0,N}}.
\tag{32}
$$
Divide logarithms by $\sqrt N$, use (5) for the energies, and then send $s\downarrow0$. This proves the trace assertion in (5).

On the other hand,
$$
e^{te_N}Z_N(t)\ge
e^{t(e_N-E_{0,N})}+e^{t(e_N-E_{1,N})}
\ge2e^{t(e_N-E_{1,N})}\to\infty.
\tag{33}
$$
In particular the two-dimensional formula
$e^{te_N}Z_N(t)\to z_0(t)+z_{1/2}(t)$ cannot be imported with that same scalar reference into this three-dimensional model.

The leading rate in (5) cancels from the two-period logarithm, but this does not control the inverse-purity ratio. Equation (33) does not exclude an improved common scalar reference energy. The present proof does not determine the exact logarithmic ground-energy coefficient, an additive $O(1)$ limit, the relative weights of the two wells, or whether $E_{1,N}-E_{0,N}\to0$. Those require sharper control of modes near the rotor scale $m\asymp\sqrt N$ and of the remaining effective interactions. No Brownian path law is replaced by a smooth prescribed path in this argument.

## 6. A separate obstruction to promoting the prescribed-path subtraction

PR64's smooth prescribed-path loss has leading coefficient
$$
(L/6)\log N\int|\dot\alpha|^2dt.
$$
If one tries to cancel it by inserting its negative as a **local bare rotor kinetic counterterm** while keeping fixed inertia $I$, then $\alpha=f(\theta)$ gives
$$
\frac12\int
\left[I-\frac{L}{48}\log N\,\cos^2\theta\right]\dot\theta^2dt.
\tag{34}
$$
For $\log N>48I/L$, this quadratic coefficient is negative on a nonempty open interval. Arbitrarily rapid small oscillations supported inside that interval make the local Euclidean action unbounded below. The associated local Hamiltonian kinetic coefficient $1/(2g_N(\theta))$, wherever $g_N<0$, likewise has arbitrarily negative quadratic form on localized high-frequency test functions. A finite scalar potential or vacuum-energy subtraction cannot repair that local instability.

This is an exact obstruction to this particular counterterm prescription, **not an instability of (2)**, which remains nonnegative. It is also not a derivation that the smooth-path counterterm is the correct quantum counterterm. A cutoff-dependent bare inertia exceeding $(L/48)\log N$, or a different nonlocal prescription, would change the declared model and requires separate analysis.

## 7. Failed routes and exposure record

The two-dimensional unweighted high-gap estimate cannot be copied by replacing $B\sim\log N$ with $B\sim N$: its $B^2/M$ error cannot be $o(1)$ with an available mode threshold $M\lesssim N$. That failure alone is not a failure of the model. The sparse-band and localized comparisons above avoid it at the leading scale; the explicit dressing shows that the old additive reference actually needs correction.

A relative $o(1)$ energy comparison is too weak to establish (7), which is why the bounded scalar comparison (13) was supplied. Equal leading energies alone do not prove a closing doublet. Concentration on two points alone does not prove equal limiting masses. Vanishing traces alone do not settle inverse purity.

No numerical program, completed Wilson pilot, PR53/56 control, measurement/checks file, array, formal build or Qwen prompt was opened or run for this lane. The previously displayed G4 numerical-product prose remains unused and unverified. All current calculations are analytic, with source retrieval, PDF reading/rendering from the earlier audit, file copying and hashing used only for provenance.
