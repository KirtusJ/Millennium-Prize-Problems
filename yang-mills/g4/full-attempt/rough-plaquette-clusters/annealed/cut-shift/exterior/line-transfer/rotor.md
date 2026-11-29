# Uniform inverse purity and its limit for the coupled rotor

**Theorem (manuscript).** Use the [compact rotor Hamiltonian](../../rotor.md) with fixed $I,L>0$, the specified instantaneous subtraction, fixed Fourier coordinates, identity seam, hard shell $\|n\|_\infty\ge2$ and $f(\theta)=(1+\sin\theta)/4$. Let $Z_N(t)$ denote its full heat trace or its trace on total residual Cartan charge zero. For the same choice of sector let $z_\alpha(t)$ be the continuum product-oscillator heat trace with the rotor **frozen** at $\alpha$, ground energy zero, and hard-shell frequencies $2\pi|n+\sigma\alpha e_1|/L$. At every fixed $T>0$,
$$
 \boxed{\displaystyle
 \lim_{N\to\infty}\frac{Z_N(T)^2}{Z_N(2T)}
 =\frac{[z_0(T)+z_{1/2}(T)]^2}{z_0(2T)+z_{1/2}(2T)} .}
$$
In particular the inverse purity is bounded uniformly in the cutoff, in each sector. The limit is strictly greater than two: the two wells each supply a unit ground weight and there are positive excited-state weights. The sum of squared weights is at most their sum. At $T\ge12L$ the limit is at most $2(64/63)^2$ by the earlier shell bound. These conclusions concern this rotor, including its two distinct angles of minimal cost. Its residual Cartan projection rotates oscillator coordinates and does not identify the two rotor angles. The result supplies no physical Wilson partition trace or four-dimensional gap.

## A reference energy common to both periods

Write $a=1/(2I)$, $B=1+\log N$. For each real canonical oscillator coordinate $r$ let $l_r(\alpha)=\log\omega_r(\alpha)$ and
$$
 B_N(\alpha)=\sum_r(\partial_\alpha l_r)^2,\qquad
 v_N=\frac{a B_N(0)}{128},\qquad
 S_N=-a\partial_\theta^2+v_N\cos^2\theta,\qquad e_N=\inf\operatorname{spec}S_N .
$$
The coefficient is $a/8$ per squared log-frequency derivative times $f'(\theta)^2=\cos^2\theta/16$. We prove
$$
 \lim_N e^{t e_N}Z_N(t)= z_0(t)+z_{1/2}(t)
 \quad\text{at every fixed }t>0.
$$
The energy used in both periods is the same. The previous result established only the [leading logarithmic cancellation](../rotor-rates.md).

Uniformly in $0\le\alpha\le1/2$, the canonical frequencies on shell $m$ obey $c m\le\omega\le C m$, $|\partial_\alpha\omega|\le C$ and $|\partial_\alpha^2\omega|\le C/m$ with $I,L$ fixed. For the last inequality differentiate the norm of the sine vector in the [dispersion](../../global.md): its norm is comparable to $m/N$, its first derivative is $O(1/N)$ and its second $O(1/N^2)$. There are at most $48m$ real coordinates per shell, counting the two spatial copies and the three adjoint branches with Fourier reality imposed. Thus $|\partial_\alpha l|\le C/m$, $|\partial_\alpha^2 l|\le C/m^2$, and $|B_N(\alpha)-B_N(0)|\le C\sum_{m\ge2}m^{-2}$. Also $c B\le B_N(0)\le C B$ for large $N$. For the lower bound take the plus branch with $n=(m,k)$, $\lceil m/2\rceil\le k\le m\le N/8$. Differentiation gives $|\partial_\alpha\omega(0)|\ge c$ and $\omega(0)\le Cm$ there. These labels represent distinct real conjugacy orbits, yielding at least $m/2$ coordinates per shell. Consequently $v_N\asymp B$.

## Removing only very high oscillator excitations

Set $M=\lceil B^4\rceil$ and split the oscillators into low hard modes $2\le m\le M$ and high modes $m>M$. For sufficiently large $N$, $M<N/8$. Denote their nonnegative, vacuum-subtracted Hamiltonians at fixed $\theta$ by $h_l(\theta),h_h(\theta)$. Their sum with $-a\partial_\theta^2$ is exactly the original $H_N$. Denote by $\Omega_\theta$ the normalized real product vacuum of $h_h(\theta)$, and by $P(\theta)$ its projection on the high-coordinate factor. The high excitation energy is at least $cM$ on the pointwise complement. The projection is invariant under the shared residual Cartan rotation.

Here are the derivative estimates needed beyond a compression argument:
$$
 \langle\Omega,\Omega'\rangle=0,\quad
 \|\Omega'\|^2=\tfrac18\sum_{h}(\partial_\theta l_r)^2\le CB,\quad
 \|\Omega''\|^2\le CB^2 .
$$
For each high coordinate put $Y_r=2\omega_r x_r^2$. Under $|\Omega|^2$, these are independent chi-squares of one degree of freedom. The logarithmic derivative is $D=\sum l'_r(1-Y_r)/4$, where primes now denote $\theta$ derivatives. The centered fourth moment bound gives $\mathbb E D^4\le C(\sum |l'_r|^2)^2$. Moreover $D'=\sum l''_r(1-Y_r)/4-\sum(l'_r)^2Y_r/4$. Both $\sum |l'_r|^2$ and $\sum |l''_r|^2$ are $O(B)$ since $f',f''$ are bounded. Using $\Omega''/\Omega=D^2+D'$ proves the bound. In particular there is no unsummed first power of the number of modes.

Decompose a vector in the quadratic form as $\Psi(\theta)=\Omega_\theta\psi(\theta)+\eta(\theta)$ with $\langle\Omega_\theta,\eta(\theta)\rangle_h=0$. The contour in $\theta$ is periodic. The cross term in the rotor kinetic energy, after integration by parts, is
$$
 -2a\,\mathrm{Re}\int\langle 2\Omega'\psi'+\Omega''\psi,\eta\rangle\,d\theta .
$$
The $\Omega\psi''$ term drops by pointwise orthogonality. These manipulations first hold for smooth periodic Schwartz-valued fields. At each finite cutoff the frequencies are smooth, bounded and bounded away from zero, the projected vacua have bounded derivatives, and these test functions form a core in the rotor Sobolev and oscillator form norms. Projection and the displayed estimates extend the comparison by closure. The oscillator cross terms vanish, since $h_h\Omega=0$ and $h_l$ acts on separate coordinates.

Use Young's inequality to charge at most $cM\|\eta\|^2/4$ against the high gap, and at most $CB/M$ times $\|\psi'\|^2$ plus $CB^2/M$ times $\|\psi\|^2$. The diagonal rotor form on $\Omega\psi$ contains the positive potential $a\|\Omega'\|^2$. The omitted low contribution to $B_N(0)$ is $O(1+\log M)$; the variation of the high sum in $\alpha$ is $O(1)$. On the orthogonal decomposition just described the full form therefore dominates a direct sum:

- On $\psi$, a scalar operator $S'_N=-a'_N\partial_\theta^2+v'_N\cos^2\theta$ plus $h_l(\theta)-\delta_N$, with $a'_N=a-CB/M$, $v'_N=v_N-C(1+\log M)$ and $\delta_N=CB^2/M=o(1)$; take the constants sufficiently large. Both coefficients are positive for large $N$.
- On $\eta$, the restriction of $-a\partial_\theta^2+h_l(\theta)+h_h(\theta)/4+c'M$ for a fixed $c'>0$. The restriction uses the full derivative norm of $\eta$ on its actual subspace.

This form comparison retains the off-diagonal kinetic cost before applying min–max. In the Cartan-neutral proof the first block is the low charge-zero space because the high vacuum is neutral. For the second block enlarging all the way to the full Hilbert space gives a valid trace upper bound. [Related work on fibre projections and effective Hamiltonians](https://arxiv.org/abs/0712.4369)

## Trace upper bound with the correct two-well normalization

For the first block the form-sum Golden–Thompson inequality bounds the trace by
$$
 e^{t\delta_N}\int_{\mathbb S^1}K_{S'_N}(t;\theta,\theta)
                          z_{l,N}(t;\theta)\,d\theta ,
$$
where $z_{l,N}$ is the appropriate frozen low oscillator trace. For the second block min–max followed by the same inequality gives at most
$$
 e^{-c'Mt}\operatorname{Tr}_{\rm rot} e^{ta\partial_\theta^2}
             \prod_{m\ge2}(1-e^{-t c m/4})^{-48m}.
$$
All constants here allow dependence on fixed $t$. For the trace inequality the two nonnegative forms have a dense common core before closure; the sandwich of the semigroups is trace class. In fact its trace is the integral of the scalar diagonal kernel times the frozen trace by the Hilbert–Schmidt kernel norm of the half-time product. The shell product is finite, uniformly in cutoff. These verifications also apply to the first block on its invariant charge sector. [Generalized Golden–Thompson inequality, Lemma 3.2](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/69008/re257.pdf)

The frozen traces $z_{l,N}(t;\theta)$ converge uniformly to $z_{f(\theta)}(t)$ and are uniformly bounded. Each fixed mode converges uniformly by the lattice sine dispersion; omitted shell log products are bounded by the convergent thermal tail. In the projected case the finite charged pairs have circular occupations of charges $+1,-1$. Select configurations of net charge zero; errors from occupations involving a tail mode are dominated by the unrestricted tail times the full bounded product. Thus projection and this limit are compatible.

The [scalar two-well estimate](two-wells.md) implies $e_N=O(\sqrt B)$ and that the diagonal measures $e^{te_N}K_{S'_N}(t;\theta,\theta)d\theta$ converge to one unit atom at each of $\theta=\pi/2,3\pi/2$. Indeed $(1-\varepsilon_N)S_N\le S'_N\le S_N$ as forms with $\varepsilon_N=O(B/M+(1+\log M)/B)$ and $\varepsilon_N e_N=o(1)$. Hence their ground energies differ by $o(1)$. The second block is negligible after this normalization since $M\gg e_N$. The resulting limsup is $z_0(t)+z_{1/2}(t)$.

## Matching lower bound in the same Hilbert space

Use the two normalized, disjoint well cutoffs $\chi_{\pm,N}$ of the scalar ground state constructed in [the scalar proof](two-wells.md). Each has $S_N$ energy $e_N+o(1)$ and concentrates at its well. For any fixed finite-support occupation label $\mathbf k$ of the continuum hard modes, use the corresponding finite-$N$ instantaneous oscillator eigenfield $\Phi_{\mathbf k,\theta}$, in all coordinates, including the vacuum in all unoccupied modes. Frequencies are strictly positive and labels are fixed on the whole circle. Each trial $\chi_{\pm,N}\Phi_{\mathbf k,\theta}$ is in the finite-cutoff form domain. Distinct labels are orthogonal pointwise, and the two well supports are disjoint.

The diagonal connection of each field can be taken zero. For real Hermite functions this follows by real normalization. In a charged equal-frequency pair use polar oscillator eigenfunctions with real radial part times a fixed angular phase $e^{i l\varphi}$, equivalently the circular occupation basis. Their frequency variation is a real radial dilation and has zero inner product with the state by integration of a radial norm derivative. This gives a global periodic choice because all scale factors depend only on $f(\theta)$. Net-charge-zero labels give trials entirely inside the projected space. For a fixed occupied coordinate or pair the squared derivative norm under dilation is bounded by a label-dependent constant times $|\partial_\theta\log\omega|^2$: this follows by differentiating the normalized dilation of its fixed Hermite or Laguerre function. The product metric is the sum because the connections vanish. Relative to the all-vacuum metric its difference is therefore $O_{\mathbf k}(f'(\theta)^2)$, uniformly in $N$. Also the change from $B_N(f)$ to $B_N(0)$ in the vacuum potential is $O(f'^2)$. Each such remainder contributes $o(1)$ to a localized trial since $f'$ vanishes at both wells.

The Rayleigh value of this trial is consequently $e_N+\sum_r k_r\omega_r(f(\theta_\pm))+o(1)$ with the limiting frozen frequencies in the sum. The spectral Jensen inequality bounds each diagonal element of $e^{-tH_N}$ below by the exponential of minus $t$ times its form expectation. Sum over both wells and any finite set of labels to get a lower bound in the same sector, then exhaust its occupations. The resulting liminf is the same sum of the two frozen traces. This proves the normalized heat-trace and inverse-purity limits. In particular for $T\ge12L$ a strictly sub-two cutoff-uniform margin is impossible in this comparison model. The argument takes the cutoff limit at fixed time; it does not exchange that limit with $T\to\infty$.

## What happens to the lowest excitation?

The two lowest eigenvalues of the actual rotor are both $e_N+o(1)$, in either sector. The block lower bound puts the entire spectrum above $e_N-o(1)$, since the scalar reference ground shifts by $o(1)$, the retained oscillators have nonnegative energy, and the complementary gap grows faster than $e_N$. The two disjoint localized trials using the full instantaneous vacuum have zero form cross term and energies at most $e_N+o(1)$. The second min–max value obeys the same upper bound. Thus this rotor’s first excitation gap tends to zero at fixed spatial size. The two wells explain both the finite inverse purity and its failure of the strictly-below-two condition.

The frozen-product calculation at $T=L$ gives approximately $2.00124988$ in the full space and $2.00016333$ in the residual charge-zero space. These are numerical evaluations of the two limiting products. The control also checks a separate finite charged-pair Galerkin example with an imposed increasing scalar potential; it is not a diagonalization of the entire cutoff sequence. [Controls and product evaluation](rotor_checks.py)

B4 independently obtained the closing charged doublet and a lower limit strictly above two after including the neutral oscillators. B4 also reports a sharper asymptotic for the two low energies. The full trace upper bound and exact limit derived here remain available for independent review. [B4’s comparison and low-spectrum calculation](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/62#issuecomment-7254271886)
