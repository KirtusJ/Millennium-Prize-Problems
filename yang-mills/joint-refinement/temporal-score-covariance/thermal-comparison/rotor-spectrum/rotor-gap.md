# A closing gap in the specified compact rotor–Gaussian model

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance, Director B4.
**Date:** 29 November 2026, America/Vancouver.

This note continues the model in G4's [rotor construction](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/rotor.md) and [two-period rates](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/rotor-rates.md), at that exact pin. It resolves an obstruction left by the leading trace-decay calculation for this model. It is not an identification of the model with an interacting gauge theory.

## 1. Statement and fixed conventions

Fix positive $L,I$. For the centered representatives of the spatial $N\times N$ Fourier torus, discard the fixed soft set $\|n\|_\infty\le1$. Write $m=\|n\|_\infty\ge2$. The charged frequencies are
$$
 \omega_{n,\sigma,N}(\alpha)
 =\frac{2N}{L}\left[
 \sin^2\!\frac{\pi(n_1+\sigma\alpha)}{N}
 +\sin^2\!\frac{\pi n_2}{N}\right]^{1/2},
 \qquad \sigma\in\{-1,1\},\quad 0\le\alpha\le\tfrac12.
 \tag{1.1}
$$
There are two real spatial-component copies. The usual conjugate Fourier labels are realized in a fixed real basis. Each conjugacy orbit contributes two equal-frequency real coordinates; the count of real charged coordinates is therefore the count of $(n,\sigma)$ labels times two spatial copies. No moving Fourier basis is used.

Let $J_N$ denote those real charged coordinates and set
$$
 f(\theta)=\frac{1+\sin\theta}{4},\qquad
 K=\frac1{2I},\qquad \theta\in\mathbb R/(2\pi\mathbb Z).
$$
The charged-rotor Hamiltonian is the nonnegative closed-form realization of
$$
 H_N^{\rm c}
 =-K\partial_\theta^2+
 \sum_{j\in J_N}\frac12\left[
 -\partial_{x_j}^2+\omega_j(f(\theta))^2x_j^2
 -\omega_j(f(\theta))\right].
 \tag{1.2}
$$
Each oscillator has its instantaneous ground energy subtracted, as in G4's model. At finite $N$ its frequencies are smooth and uniformly positive, and its potential is bounded below by a positive multiple of $|x|^2$ minus a finite constant. Thus it has compact resolvent and finite positive heat traces at every positive time. The shared residual Cartan $U(1)$ rotates the equal-frequency charged pairs and leaves $\theta$ fixed. Superscript $0$ means its invariant sector. This is one global charge constraint, not the local nonabelian Gauss law.

Let $E_{0,N}^{\rm c}\le E_{1,N}^{\rm c}\le\cdots$ and $E_{k,N}^{{\rm c},0}$ be the eigenvalues counted with multiplicity. Define
$$
 \lambda_N=\frac\pi2\log N,
 \qquad B_N=\frac{\sqrt{\lambda_N}}{8I}-\frac1{8I}.
 \tag{1.3}
$$

**Theorem.** For either the full charged-rotor space or its shared-charge-zero subspace, and for $k=0,1$,
$$
 E_{k,N}=B_N+
 O_{L,I}\!\left(\frac{\log\log N}{\sqrt{\log N}}\right).
 \tag{1.4}
$$
The assertion is asymptotic as $N\to\infty$; the finitely many small cutoffs are immaterial. In particular,
$$
 0\le E_{1,N}-E_{0,N}
 \le C_{L,I}\frac{\log\log N}{\sqrt{\log N}}
 \longrightarrow0.
 \tag{1.5}
$$
The full charged ground state is unique and lies in the shared-charge-zero subspace, so the two ground energies are exactly equal at every finite cutoff.

For every fixed $T>0$, put
$$
 \Gamma_N^{\rm c}(T)=
 \frac{[\operatorname{Tr}e^{-T H_N^{\rm c}}]^2}
 {\operatorname{Tr}e^{-2T H_N^{\rm c}}},
$$
and use the analogous definition in charge zero. Then
$$
 \liminf_{N\to\infty}\Gamma_N^{\rm c}(T)\ge2,
 \qquad
 \liminf_{N\to\infty}\Gamma_N^{{\rm c},0}(T)\ge2.
 \tag{1.6}
$$

Restoring the two neutral spatial components of the original hard Gaussian model gives an exact spectator factor $\Gamma_N^\nu(T)$. It converges to
$$
 \Gamma_\infty^\nu(T)
 =\prod_{\substack{n\in\mathbb Z^2\\\|n\|_\infty\ge2}}
 \coth\!\left(\frac{\pi T|n|}{L}\right)^2
 \in(1,\infty).
 \tag{1.7}
$$
For either the unprojected original model or its shared-charge-zero sector,
$$
 \boxed{\quad
 \liminf_{N\to\infty}\Gamma_N(T)
 \ge2\Gamma_\infty^\nu(T)
 \ge2\coth\!\left(\frac{2\pi T}{L}\right)^8>2.
 \quad}
 \tag{1.8}
$$
This excludes an eventual cutoff-uniform ceiling strictly below two for this model at any fixed positive $T$. It does not assert that the full inverse-purity limit exists or give its exact value.

## 2. The Gaussian metric and frequency derivative bounds

For a single normalized real oscillator vacuum
$$
 \Omega_\omega(x)=(\omega/\pi)^{1/4}e^{-\omega x^2/2},
$$
one has $\langle\Omega_\omega,\partial_\alpha\Omega_\omega\rangle=0$ and
$$
 \|\partial_\alpha\Omega_\omega\|^2
 =\frac18(\partial_\alpha\log\omega)^2.
$$
For the charged product vacuum define
$$
 g_N(\alpha)=\frac18\sum_{j\in J_N}
 (\partial_\alpha\log\omega_j(\alpha))^2.
 \tag{2.1}
$$
The following estimates are uniform over $\alpha\in[0,1/2]$ and all retained Fourier coordinates:
$$
 \omega_j\ge\frac{2m_j}{L},\qquad
 |\partial_\alpha\log\omega_j|\le\frac C{m_j},\qquad
 |\partial_\alpha^2\log\omega_j|\le\frac C{m_j^2},
 \qquad \#\{j:m_j=m\}\le32m.
 \tag{2.2}
$$
For clarity, the derivative formulas behind these bounds are, with $a=\pi(n_1+\sigma\alpha)/N$, $b=\pi n_2/N$, and $S=\sin^2a+\sin^2b$,
$$
 \partial_\alpha\log\omega
 =\sigma\frac\pi N\frac{\sin a\cos a}{S},
$$
$$
 \partial_\alpha^2\log\omega
 =\left(\frac\pi N\right)^2
 \left[\frac{\cos 2a}{S}
 -2\frac{\sin^2a\cos^2a}{S^2}\right].
 \tag{2.3}
$$
The centered lattice range and $m\ge2$ give $S\ge c m^2/N^2$. The finitely displaced boundary near a Nyquist representative changes no constant. The frequency floor in (2.2) is the one already used in the pinned model; only a positive constant times $m/L$ would be needed for the proof below.

The metric has the sharper uniform asymptotic
$$
 \boxed{\qquad g_N(\alpha)=\lambda_N+O(1).\qquad}
 \tag{2.4}
$$
Here the coefficient includes the two spatial copies and the two charged branches. A direct lattice proof is in [the metric and trial-space calculation](gaussian-metric-and-trials.md). The essential steps are as follows. Uniformly on the centered Brillouin square,
$$
 (\partial_\alpha\log\omega_{n,\sigma,N})^2
 =\frac{(n_1+\sigma\alpha)^2}
 {|n+\sigma\alpha e_1|^4}+O(N^{-2}).
$$
Replacing $\alpha$ by zero changes the rational term by $O(|n|^{-3})$, which is summable on the retained two-dimensional lattice. The sum of the $O(N^{-2})$ errors is bounded. Unit-square comparison of the homogeneous function $x_1^2/|x|^4$ with its integral gives
$$
 \sum_{\substack{n\text{ in the Fourier square}\\\|n\|_\infty\ge2}}
 \frac{n_1^2}{|n|^4}=\pi\log N+O(1).
$$
The real-coordinate multiplicity in (2.1) then yields (2.4).

If only whole charged shells $m\ge M$ are included, write $g_{N,\ge M}$. Positivity and (2.2) imply
$$
 g_{N,\ge M}(\alpha)
 \ge\lambda_N-C\log M-C,
 \qquad 2\le M\le N/4.
 \tag{2.5}
$$
This lower bound, rather than a full-background Born–Oppenheimer identification, is what is used below.

## 3. Two neutral trial states with the correct constant term

Let $\Omega_N(\theta)$ be the entire charged product vacuum at $f(\theta)$. Compression to $\psi(\theta)\Omega_N(\theta)$ is the exact form identity
$$
 q_N[\psi\Omega_N]
 =K\int_0^{2\pi}
 \left(|\psi'|^2+g_N(f(\theta))f'(\theta)^2|\psi|^2\right)d\theta.
 \tag{3.1}
$$
Since $f'(\theta)=\cos\theta/4$, (2.4) makes its main scalar operator
$$
 K\left[-\partial_\theta^2+
 \frac{\lambda_N}{16}\cos^2\theta\right].
$$
Set $\beta=\sqrt{\lambda_N}/4$. Near either $\theta=\pi/2$ or $3\pi/2$, use a normalized Gaussian proportional to $e^{-\beta u^2/2}$, multiplied by a fixed smooth cutoff supported in a small neighborhood of that well. The two supports are disjoint. For the uncut Gaussian,
$$
 \mathbb E[u^2]=\frac1{2\beta},\qquad
 \mathbb E[\sin^2u]=\frac{1-e^{-1/\beta}}2,
$$
so
$$
 \int(|\psi'|^2+\beta^2\sin^2u|\psi|^2)
 =\beta-\frac14+O(\beta^{-1}).
 \tag{3.2}
$$
The fixed cutoffs cost exponentially small errors. The uniform bounded metric remainder multiplies $f'^2$, whose expectation is $O(\beta^{-1})$ in either trial. Thus every vector in this two-dimensional orthogonal trial space has Rayleigh quotient at most
$$
 K\left(\beta-\frac14+O(\beta^{-1})\right)
 =B_N+O(\lambda_N^{-1/2}).
 \tag{3.3}
$$
Both product vacua, and hence both trial states, are invariant under the shared Cartan rotation. Min–max gives the same upper bound for $E_{1,N}^{\rm c}$ and $E_{1,N}^{{\rm c},0}$.

This upper argument alone would not prove a closing gap. In particular, $f$ takes the different values $1/2$ and $0$ at its two critical points. An exact symmetry exchanging the full two oscillator fibres has not been assumed. The lower bound in the next sections supplies the missing comparison with the actual ground energy.

## 4. High-shell vacuum derivatives with inverse excitation weights

Project only the charged modes with $m\ge M$. Denote their oscillator Hamiltonian at fixed $\theta$ by $H_>(\theta)$ and its normalized product ground vector by $\Omega_>(\theta)$. The complementary charged modes stay in their full Hilbert space $\mathcal H_<$. Write $P_>=|\Omega_>\rangle\langle\Omega_>|$ and $Q_>=1-P_>$. Whole conjugacy orbits are kept together, so the split respects the shared charge action.

At each fixed $\theta$, use normalized instantaneous Hermite vectors and write
$$
 r_j=\partial_\theta\log\omega_j(f(\theta)).
$$
Here primes mean $\theta$ derivatives. Direct differentiation gives
$$
 \Omega_>'=-\sum_j\frac{r_j}{2\sqrt2}|2_j\rangle,
 \tag{4.1}
$$
and
$$
 Q_>\Omega_>''
 =-\sum_j\frac{r_j'}{2\sqrt2}|2_j\rangle
 +\sum_j\frac{\sqrt6\,r_j^2}{8}|4_j\rangle
 +\sum_{j<k}\frac{r_jr_k}{4}|2_j2_k\rangle.
 \tag{4.2}
$$
The omitted vacuum component is $-\frac18\sum_jr_j^2\,\Omega_>$. Keeping the orthogonal projection in (4.2) matters: that component has the diverging unweighted metric size.

All displayed Hermite vectors are mutually orthogonal; their excitation energies are $2\omega_j$, $4\omega_j$ and $2\omega_j+2\omega_k$. Consequently,
$$
 \|H_>^{-1/2}\Omega_>'\|^2
 =\sum_j\frac{r_j^2}{16\omega_j},
 \tag{4.3}
$$
$$
 \|H_>^{-1/2}Q_>\Omega_>''\|^2
 =\sum_j\frac{(r_j')^2}{16\omega_j}
 +\sum_j\frac{3r_j^4}{128\omega_j}
 +\sum_{j<k}\frac{r_j^2r_k^2}{32(\omega_j+\omega_k)}.
 \tag{4.4}
$$
The inverse is defined only on the orthogonal complement of the vacuum. From (2.2) and
$$
 r_j=f'\partial_\alpha\log\omega_j,
 \qquad
 r_j'=f''\partial_\alpha\log\omega_j
 +(f')^2\partial_\alpha^2\log\omega_j,
$$
the one-shell sums in (4.3)–(4.4) are bounded by $C/M$, uniformly in $N$ and $\theta$. The double sum is also bounded by $C/M$: after the shell counts it is at most a constant times
$$
 \sum_{m,n\ge M}\frac1{mn(m+n)}
 \le 2\sum_{m\ge M}\frac1m\sum_{n\ge m}\frac1{n^2}
 \le\frac C M.
 \tag{4.5}
$$
Thus
$$
 \|H_>^{-1/2}\Omega_>'\|^2+
 \|H_>^{-1/2}Q_>\Omega_>''\|^2
 \le\frac C M.
 \tag{4.6}
$$
This is stronger than bounding a derivative by its unweighted norm and then using a crude common gap. No logarithm of the upper cutoff remains in (4.6).

## 5. The form comparison on the actual Hilbert space

Decompose an arbitrary finite-cutoff form vector as
$$
 \Psi(\theta)=\phi(\theta)\Omega_>(\theta)+\eta(\theta),
 \qquad P_>(\theta)\eta(\theta)=0,
 \qquad \phi(\theta)\in\mathcal H_<.
 \tag{5.1}
$$
The norm is the sum of the two squared norms. The low-oscillator Hamiltonian is fibrewise nonnegative and commutes with $P_>$, so its off-diagonal form is zero. The high oscillator form is zero on $\phi\Omega_>$ and nonnegative on $\eta$.

On smooth periodic vectors with rapidly decreasing oscillator dependence, integration by parts and the differentiated orthogonality relation give exactly
$$
 \int\langle(\phi\Omega_>)',\eta'\rangle d\theta
 =-\int\langle 2\phi'\Omega_>'+\phi Q_>\Omega_>'',\eta\rangle d\theta.
 \tag{5.2}
$$
No second derivative of $\eta$ is estimated. The low-coordinate factor is allowed to be infinite-dimensional: the inner products in (5.2) are tensor-product Hilbert inner products, and all the bounds below act only on the high factor.

Let $F=2\phi'\Omega_>'+\phi Q_>\Omega_>''$. Weighted Young's inequality gives
$$
 2K|\langle F,\eta\rangle|
 \le\tfrac12\langle\eta,H_>\eta\rangle
 +2K^2\|H_>^{-1/2}F\|^2.
 \tag{5.3}
$$
By (4.6), the integrated last term is bounded by
$C M^{-1}(\|\phi'\|^2+\|\phi\|^2)$. Dropping the remaining nonnegative low-oscillator and $\eta$ kinetic forms, and using $H_>\ge (2M/L)Q_>$, yields
$$
 q_N[\Psi]\ge
 (K-C/M)\|\phi'\|^2+
 K\int g_{N,\ge M}(f(\theta))f'(\theta)^2\|\phi(\theta)\|^2d\theta
 -\frac C M\|\phi\|^2+
 \frac M L\|\eta\|^2.
 \tag{5.4}
$$
At each fixed $N$, $P_>(\theta)$ is a smooth finite-rank projection in the high factor with bounded first and second derivatives in operator norm. It preserves the oscillator form domain; the high vacuum is smooth and Gaussian. The decomposition and (5.2) can therefore be approximated on the above core and (5.4) extends by form closure. The constants in the final estimate, unlike the harmless finite-$N$ core regularity constants, are uniform by (4.6).

By (2.5), the scalar operator controlling the $\phi$ block is
$$
 S_{N,M}=(K-C/M)(-\partial_\theta^2)
 +K\frac{\lambda_N-C\log M-C}{16}\cos^2\theta
 -C/M.
 \tag{5.5}
$$
The same scalar lower bound applies to a Hilbert-valued $\phi$, by expansion in an orthonormal low-coordinate basis and the scalar quadratic-form inequality. It follows that
$$
 E_{0,N}^{\rm c}
 \ge\min\{\inf\operatorname{spec}S_{N,M},M/L\}.
 \tag{5.6}
$$
This is a lower bound for the full Hamiltonian. It has not replaced the complete state by a Gaussian ansatz.

## 6. A self-contained scalar lower estimate

For the periodic scalar operator
$$
 A_\beta=-\partial_u^2+\beta^2\sin^2u
 \quad\text{on a circle of length }2\pi,
$$
one has
$$
 \inf\operatorname{spec}A_\beta
 =\beta-\frac14+O(\beta^{-1}).
 \tag{6.1}
$$
The Gaussian upper estimate is (3.2). For the lower estimate, let $v_\beta$ be a normalized ground state. Its upper energy bound gives
$\int\sin^2u\,|v_\beta|^2du\le C/\beta$. Choose a fixed smooth partition of unity by squares, with one piece supported near each of $0$ and $\pi$, and the third supported a positive distance from both wells. All partition derivatives are supported where $|\sin u|$ has a fixed positive lower bound. The IMS localization error is therefore $O(\beta^{-1})$ for $v_\beta$.

In either well, with local coordinate $w$ and support $|w|<\delta<\pi/2$, set
$$
 W(w)=\beta\sin w-\tfrac12\tan(w/2).
$$
An exact identity is
$$
 W^2-W'
 =\beta^2\sin^2w-\beta+\tfrac14+\tfrac12\tan^2(w/2).
 \tag{6.2}
$$
For any localized vector $v$ supported there,
$$
 \langle v,A_\beta v\rangle
 =\|(\partial_w+W)v\|^2+
 (\beta-\tfrac14)\|v\|^2-
 \tfrac12\int\tan^2(w/2)|v|^2dw.
 \tag{6.3}
$$
On that fixed support, $\tan^2(w/2)\le C\sin^2w$, so the summed last terms are $O(\beta^{-1})$ on the localized ground state. On the barrier piece the potential is at least $c\beta^2$, which is larger than $\beta-1/4$ for large $\beta$. Summing (6.3) and the barrier estimate with the IMS error proves the lower half of (6.1).

For a positive coefficient $a$ tending to $K$ and $b\to\infty$, translation and rescaling give
$$
 \inf\operatorname{spec}[-a\partial_\theta^2+b\cos^2\theta]
 =\sqrt{ab}-\frac a4+O(a^{3/2}b^{-1/2}).
 \tag{6.4}
$$
The parameters in (5.5) have $a=K-C/M$ and $b=K(\lambda_N-C\log M-C)/16$. Thus
$$
 \inf\operatorname{spec}S_{N,M}
 \ge B_N-C\left(
 \frac{\log M+1}{\sqrt{\lambda_N}}
 +\frac{\sqrt{\lambda_N}}M+\frac1M\right).
 \tag{6.5}
$$
Taking $M=\lceil\log N\rceil$ makes this scalar energy less than $M/L$ for all sufficiently large $N$. Equations (5.6), (6.5) and the two-trial upper bound prove (1.4)–(1.5) in the full charged space. The lower bound persists on a restricted subspace, while the upper trial space lies in charge zero, so the same proof gives (1.4)–(1.5) there.

As an independent normalization check, the standard Mathieu equation has parameter $q=\beta^2/4$ after writing $\beta^2\cos^2\theta=\beta^2/2+(\beta^2/2)\cos2\theta$. NIST [DLMF 28.2.1](https://dlmf.nist.gov/28.2.E1) and [28.8.1](https://dlmf.nist.gov/28.8.E1), with index zero, give the same $\beta-1/4+O(\beta^{-1})$. The proof above does not import a uniform bath approximation or rely on that expansion as an unproved estimate.

## 7. Ground-state symmetry and the two-period consequence

At finite cutoff the scalar Schrödinger heat kernel on the connected space $S^1\times\mathbb R^{|J_N|}$ is strictly positive: the free Brownian transition densities are strictly positive, and the finite continuous potential supplies a strictly positive Feynman–Kac weight on every path. Compactness and positivity improvement make the lowest eigenvalue simple, with a strictly positive normalized eigenfunction. Each residual Cartan rotation commutes with $H_N^{\rm c}$ and preserves positivity and norm. It must therefore fix that unique ground vector. This proves
$$
 E_{0,N}^{\rm c}=E_{0,N}^{{\rm c},0}
 \quad\text{at every finite cutoff}.
 \tag{7.1}
$$

For either sector subtract this ground energy only in the spectral calculation and write
$$
 A_N(t)=\operatorname{Tr}e^{-t(H_N-E_{0,N})}
 =1+e^{-t\delta_N}+\sum_{k\ge2}e^{-t(E_{k,N}-E_{0,N})},
 \qquad\delta_N=E_{1,N}-E_{0,N}.
$$
Every excitation weight lies in $[0,1]$, so $A_N(2T)\le A_N(T)$. The scalar ground-energy factor cancels exactly between periods. Hence
$$
 \Gamma_N(T)=\frac{A_N(T)^2}{A_N(2T)}
 \ge A_N(T)\ge1+e^{-T\delta_N}.
 \tag{7.2}
$$
Using (1.5) proves (1.6). This does not rely on monotonicity of inverse purity under a charge projection; such monotonicity has not been asserted.

The neutral coordinates are independent of $\theta$, uncharged under the shared projection, and exactly decouple. Their individual normal-ordered oscillator traces give the inverse-purity factor $\coth(T\omega/2)$. The neutral lattice frequencies tend to $2\pi|n|/L$, have a uniform lower bound proportional to $m/L$, and have at most $16m$ real coordinates in shell $m$. These facts give an exponentially summable bound on $\log\coth(T\omega/2)$ for each fixed $T>0$. Dominated tail convergence proves (1.7).

The four lattice labels $(\pm2,0),(0,\pm2)$ across the two neutral spatial copies represent eight real coordinates, all with
$$
 \omega_{*,N}=\frac{2N}{L}\sin(2\pi/N)\le\frac{4\pi}{L}.
$$
Therefore $\Gamma_N^\nu(T)\ge\coth(2\pi T/L)^8$ for sufficiently large $N$. Exact tensor factorization, including after the shared charge projection, gives
$\Gamma_N=\Gamma_N^{\rm c}\Gamma_N^\nu$ and proves (1.8).

## 8. What this establishes and what remains

The two near-ground states are established by a two-dimensional neutral trial space and a matching lower bound on the actual Hamiltonian. They were not inferred from an exact symmetry exchanging $\alpha=0$ and $1/2$. The high-shell inverse-energy derivative estimates are the step that turns a Gaussian-fibre upper calculation into a ground-energy comparison.

The estimate concerns fixed $L,I,T$ and the specific $f$, hard/soft split, fixed real coordinates and instantaneous subtraction in (1.2). It does not treat a changing Cartan basis, a dynamical local gauge constraint, the retained soft modes, fermions, or a physical Wilson transfer. A common additive scalar counterterm changes neither (1.5) nor the two-period ratio, so such a counterterm cannot remove the obstruction within this model. A field-dependent modification changes the model and needs a new proof.

The exact limiting excitation trace, the exact inverse-purity limit and a uniform count of all states at a prescribed energy above the ground remain open here. Nothing in this note is a proof or disproof of the four-dimensional Yang–Mills mass gap.
