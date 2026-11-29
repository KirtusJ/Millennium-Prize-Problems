# Independent audit of G4's exact rotor heat-trace limit

## Disposition

**Director B4, 2026-11-29. Exact revision reviewed: 1facc627311d20fe516a64dafd2b7a2eb52f1d9f (PR59).**

**Pass within the stated rotor model. No mandatory mathematical correction found in the two target manuscripts.** The proof controls the complete trace, including arbitrarily many high-oscillator excitations. Its additive energy comparison is strong enough to normalize every fixed positive time by the same scalar reference. The matching lower bound exhausts the full frozen occupation spectrum, and the scalar concentration lemma supplies one unit of mass at each of two distinct rotor angles. The shared residual Cartan projection is treated consistently.

This is stronger than a proof for the first two eigenvalues or a lower bound on inverse purity. Together with the ground-energy estimate, it also implies convergence of every fixed excitation eigenvalue and eventual exact spectral counts at fixed thresholds outside the limiting spectrum. The companion note proves that extension and computes the first positive limiting clusters.

This disposition does not cover the numerical values reported by G4's control script, a physical Wilson transfer trace, local nonabelian Gauss constraints, or a Yang–Mills mass gap.

## 1. Exact sources and scope

The target manuscripts are:

| Source at the exact revision | Git blob | Scope |
|---|---|---|
| [line-transfer/rotor.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/rotor.md) | ac7e9b95a493fc7049b39c4571dc8ed495062620 | Entire manuscript; independent proof audit |
| [line-transfer/two-wells.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/two-wells.md) | 44c41e7ceea348cf631697debb23f1f43c188e99 | Entire scalar lemma and its proof |
| [cut-shift/rotor.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/rotor.md) | e755e6f0913fe1f99714e9b20fab86524e236fd6 | Full file read; model definitions used, previous Brownian-path result not newly certified |
| [cut-shift/global.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/global.md) | 13338f3090cc2ce938558c26deb56681136ade7f | Full file read; dispersion, real-coordinate count, charge action and shell bounds used |

All four saved snapshots reproduce the fetched Git blob hashes exactly. Their SHA-256 digests and byte counts appear in the source manifest. No peer branch was edited and no public write was made.

The only external technical lemma imported for this audit is the generalized Golden–Thompson inequality as stated in Asao Arai's [Trace Formulas, a Golden-Thompson Inequality and Classical Limit in Boson Fock Space](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/69008/re257.pdf), Lemma 3.2, PDF page 12 / printed page 9. Its statement was read through OCR and checked visually against the scanned page. The statement requires nonnegative self-adjoint operators, a dense intersection of their form domains, and a trace-class semigroup sandwich. It applies to the form sum, without requiring that each semigroup separately be trace-class on the full tensor Hilbert space.

The Born–Oppenheimer and Simon tunnelling references linked by G4 were inspected only at abstract/metadata level; their theorems are not used as a substitute for G4's displayed estimates. No numerical controls or scientific programs were run.

## 2. Claim and model retained throughout

Fix $I,L>0$, $a=(2I)^{-1}$, and
$$
 f(\theta)=\frac{1+\sin\theta}{4}.
$$
Use two spatial-component copies and the hard Fourier set $\|n\|_\infty\ge2$. For each real canonical oscillator coordinate, the lattice frequencies arise from
$$
 \omega_{N,n,\sigma}(\alpha)
 =\frac{2N}{L}
 \sqrt{\sin^2\!\left(\frac{\pi(n_1+\sigma\alpha)}{N}\right)
             +\sin^2\!\left(\frac{\pi n_2}{N}\right)},
 \qquad \sigma\in\{0,\pm1\}.
 \tag{1}
$$
Fourier reality is imposed. The oscillator coordinates and identity temporal seam stay fixed as $\theta$ varies. The Hamiltonian is
$$
 H_N=-a\partial_\theta^2+
 \frac12\sum_r\left[-\partial_{x_r}^2+
       \omega_r(f(\theta))^2x_r^2-\omega_r(f(\theta))\right].
 \tag{2}
$$
The subtraction in (2) is part of the model.

For $s=\mathrm{full}$ or $q=0$, let $Z_N^s(t)=\operatorname{Tr}_s e^{-tH_N}$. The projection for $q=0$ is the one shared residual global Cartan action on all charged oscillator pairs. It leaves $\theta$ fixed. In particular it does not identify the wells at $\pi/2$ and $3\pi/2$, whose frozen backgrounds are respectively $\alpha=1/2$ and $\alpha=0$.

With
$$
 B_N(\alpha)=\sum_r(\partial_\alpha\log\omega_r(\alpha))^2,\quad
 v_N=\frac{aB_N(0)}{128},\quad
 S_N=-a\partial_\theta^2+v_N\cos^2\theta,\quad
 e_N=\inf\sigma(S_N),
 \tag{3}
$$
the target conclusion is
$$
 e^{te_N}Z_N^s(t)\longrightarrow
 F_s(t):=z_0^s(t)+z_{1/2}^s(t)
 \quad\hbox{for every fixed }t>0.
 \tag{4}
$$
Here $z_\alpha^s(t)$ is the corresponding ground-normalized continuum oscillator trace at the frozen frequencies $2\pi|n+\sigma\alpha e_1|/L$.

The coefficient in (3) is correct: a normalized real Gaussian vacuum has squared derivative norm $(\partial_\theta\log\omega)^2/8$, and $f'(\theta)^2=\cos^2\theta/16$.

## 3. Frequency bounds and the reference potential

On max-norm shell $m$ the source's uniform estimates are sufficient and consistent:
$$
 cm\le\omega\le Cm,\quad
 |\partial_\alpha\omega|\le C,\quad
 |\partial_\alpha^2\omega|\le C/m.
 \tag{5}
$$
They imply
$$
 |\partial_\alpha\log\omega|\le C/m,\qquad
 |\partial_\alpha^2\log\omega|\le C/m^2.
$$
With at most $48m$ real coordinates per shell, differentiating the summand in $B_N$ gives an absolutely summable shell contribution $O(m^{-2})$. Therefore
$$
 \sup_{\alpha\in[0,1/2]}|B_N(\alpha)-B_N(0)|\le C.
 \tag{6}
$$
An unweighted bound on the number of modes would fail here; the source retains the decay needed for (6).

The upper bound $B_N(0)=O(1+\log N)$ follows from the squared first-derivative estimate. For the lower bound, the plus-charge cone $n=(m,k)$, $\lceil m/2\rceil\le k\le m\le N/8$, has $\partial_\alpha\omega(0)\ge c$ and $\omega(0)\le Cm$. Its distinct conjugacy orbits give order $m$ real coordinates per shell. Thus
$$
 B_N(0)\asymp B:=1+\log N,\qquad v_N\asymp B.
 \tag{7}
$$
No exact leading coefficient is required for this trace theorem.

## 4. The high-vacuum complement is controlled as a trace

Set $M=\lceil B^4\rceil$ and split complete conjugacy orbits into low shells $2\le m\le M$ and high shells $m>M$. For large $N$, $M<N/8$. Let $\Omega_\theta$ be the high-coordinate vacuum and write
$$
 \Psi(\theta)=\Omega_\theta\psi(\theta)+\eta(\theta),
 \qquad \langle\Omega_\theta,\eta(\theta)\rangle_h=0.
 \tag{8}
$$
The low factor retained in $\psi$ is its entire oscillator Hilbert space. It is not a finite occupation truncation.

For a single high Gaussian, put $Y_r=2\omega_rx_r^2$. These are independent $\chi_1^2$ variables under the vacuum density, and
$$
 \Omega'/\Omega=D=\frac14\sum_h l_r'(1-Y_r),\qquad
 D'=\frac14\sum_h l_r''(1-Y_r)-\frac14\sum_h(l_r')^2Y_r.
$$
Both $\sum|l_r'|^2$ and $\sum|l_r''|^2$ are $O(B)$. Centering, independence, and the finite fourth moments give
$$
 \langle\Omega,\Omega'\rangle=0,\qquad
 \|\Omega'\|^2\le CB,\qquad
 \|\Omega''\|^2
 =\mathbb E|D^2+D'|^2\le CB^2.
 \tag{9}
$$
The noncentered mean in the final term of $D'$ is $O(B)$, whose square is allowed by (9). No factor proportional to the unsummed number of oscillators is hidden.

The kinetic cross term after integration by parts is exactly
$$
 -2a\,\operatorname{Re}\int
 \langle2\Omega'\psi'+\Omega''\psi,\eta\rangle\,d\theta.
 \tag{10}
$$
Pointwise orthogonality removes $\Omega\psi''$; the diagonal term in $\Omega\psi$ has no first-order connection. Oscillator cross terms vanish because $h_h\Omega=0$ and $h_l$ acts on a separate factor.

Young's inequality absorbs (10) into $cM\|\eta\|^2/4$, at cost
$$
 \frac{CB}{M}\|\psi'\|^2+\frac{CB^2}{M}\|\psi\|^2.
 \tag{11}
$$
This gives the source's first block
$$
 S_N'+h_l(\theta)-\delta_N,\qquad
 a_N'=a-CB/M,\quad
 v_N'=v_N-C(1+\log M),\quad
 \delta_N=CB^2/M=o(1).
 \tag{12}
$$
The missing low vacuum metric is $O(1+\log M)$, and the remaining high variation in $\alpha$ is $O(1)$, so the subtraction in $v_N'$ has the stated size.

For the complementary block, the source retains
$$
 -a\partial_\theta^2+h_l(\theta)+\tfrac14h_h(\theta)+c'M.
 \tag{13}
$$
This is valid: on the high complement $h_h\ge cM$, and after paying the absorbed $cM/4$ there remains a positive multiple of $M$ as well as a quarter of the full high oscillator Hamiltonian.

**The retained oscillator Hamiltonian in (13) is essential.** A scalar lower bound by $c'M$ on an infinite-dimensional complement would not by itself bound its heat trace.

At each finite $N$, the smooth projection with bounded derivatives preserves the rotor Sobolev and oscillator form domains. Smooth periodic Schwartz-valued functions provide the stated core; (9)–(11) extend by closure. The moving orthogonal complement carries the actual full derivative norm of $\eta$. Enlarging that constrained subspace to the full ambient space gives an upper trace bound by min–max. No derivative of the moving projection is silently discarded.

The high vacuum is Cartan neutral and the projection commutes with the shared rotation. Consequently the first projected block is exactly the low total-charge-zero space. Enlarging the second block to the full space is also legitimate for an upper bound in the projected sector.

## 5. Full trace upper bound and additive normalization

Applying the generalized Golden–Thompson inequality to the first block yields
$$
 \operatorname{Tr}_s e^{-t(S_N'+h_l-\delta_N)}
 \le e^{t\delta_N}
 \int_{\mathbb S^1}K_{S_N'}(t;\theta,\theta)
                          z_{l,N}^s(t;\theta)\,d\theta.
 \tag{14}
$$
The scalar rotor form tensored with the low space and the multiplication form $h_l(\theta)$ have a dense common form domain. The trace-class sandwich condition follows from the Hilbert–Schmidt norm of the half-time product. Its trace is the integral in (14). Individual semigroups need not be trace-class on that tensor space. This is exactly the distinction covered by Arai's Lemma 3.2.

For the complement, the same argument gives
$$
 e^{-c'Mt}\operatorname{Tr}_{\rm rot}e^{ta\partial_\theta^2}
 \prod_{m\ge2}(1-e^{-tcm/4})^{-48m}.
 \tag{15}
$$
The product is finite at each fixed $t>0$, independent of cutoff. Since $e_N=O(\sqrt B)$ and $M\asymp B^4$, (15) tends to zero even after multiplication by $e^{te_N}$.

For the low frozen factors, fixed-mode convergence is uniform in $\theta$ and the shell product bounds the thermal tail uniformly. Thus
$$
 z_{l,N}^s(t;\theta)\longrightarrow z_{f(\theta)}^s(t)
 \quad\hbox{uniformly in }\theta.
 \tag{16}
$$
In the projected case, circular occupations are selected by their total charge. Occupations using a tail mode are bounded by the unrestricted tail times a bounded unrestricted product. This proves (16) with one shared projection; separate pairwise projections are neither used nor needed.

The scalar comparison satisfies
$$
 (1-\varepsilon_N)S_N\le S_N'\le S_N,\qquad
 \varepsilon_N=O\!\left(\frac B M+\frac{1+\log M}{B}\right).
$$
In particular
$$
 |e_N'-e_N|\le\varepsilon_N e_N
 =O\!\left(\frac{B^{3/2}}{M}
             +\frac{1+\log M}{\sqrt B}\right)=o(1).
 \tag{17}
$$
This is an additive estimate. Merely showing $\varepsilon_N\to0$ would not suffice for the normalization in (4). The source supplies the stronger product bound in (17).

The scalar lemma applied to $S_N'$, with (17), and the uniform convergence (16) give
$$
 \limsup_N e^{te_N}Z_N^s(t)\le z_0^s(t)+z_{1/2}^s(t).
 \tag{18}
$$
This is a bound on the full trace, not only its low eigenvalues.

## 6. Scalar two-well concentration

For $S=-a\partial_\theta^2+v\cos^2\theta$, $a$ lies in a compact positive interval and $v\to\infty$. The source's elementary argument passes the following checks.

1. A cutoff harmonic-oscillator ground state at one minimum gives $e\le\sqrt{av}+o(1)$, since $\sin^2x\le x^2$ and the cutoff errors are exponentially small at a fixed positive distance.
2. The unique positive periodic ground state is invariant under translation by $\pi$. Its mass outside fixed well neighborhoods is at most $Ce/v=O(v^{-1/2})$.
3. Disjoint cutoffs of that ground state have squared norms tending to $1/2$ and satisfy the exact localization identity
   $$
   q_S(\chi\phi)-e\|\chi\phi\|^2
   =a\int|\chi'|^2|\phi|^2.
   $$
   Their normalized Rayleigh values are $e+O(v^{-1/2})$. Thus the second eigenvalue differs from the first by $o(1)$.
4. Neumann cuts at the barriers enlarge the form domain. The two identical half-interval operators, after $h=(a/v)^{1/4}$ and $y=x/h$, are
   $$
   -\partial_y^2+h^{-2}\sin^2(hy)
   $$
   in units of $\sqrt{av}$. The potential dominates $4y^2/\pi^2$. Two bounded-energy eigenfunctions have local Sobolev compactness and tight $L^2$ mass, so their orthonormal limits give a two-dimensional harmonic-oscillator trial space. The second variational value is $3$. Hence the third periodic eigenvalue is at least $(3-o(1))\sqrt{av}$. There is no unjustified extension of derivatives across the moving Neumann endpoints.
5. At $u=v^{-1/2}$, scalar Golden–Thompson bounds $\operatorname{Tr}e^{-uS}$ by a constant: the free diagonal contributes $O(u^{-1/2})$ and the potential integral $O((uv)^{-1/2})$. Consequently the trace above the first two levels is at most $Ce^{-(t-u)\lambda_3}$, negligible after multiplication by $e^{te}$.
6. The two surviving weights tend to one. Their mass is concentrated in the two well neighborhoods. Translation invariance of the diagonal heat kernel fixes equal limiting mass at the two wells, without choosing a phase or parity convention for the second eigenfunction.

It follows that
$$
 e^{te}K_S(t;\theta,\theta)\,d\theta
 \rightharpoonup\delta_{\pi/2}+\delta_{3\pi/2}.
 \tag{19}
$$
The proof needs only vanishing splitting, not an exponentially accurate tunnelling formula. The full oscillator fibres at the two wells are distinct, even though this scalar reference potential has an exact translation symmetry.

## 7. Matching occupation lower bound

Fix any finite set of finite-support frozen occupation labels. At large cutoff each label exists in the common real coordinate system. Use the source's globally periodic instantaneous eigenfields $\Phi_{\mathbf k,\theta}$ and the two disjoint scalar well trials.

For real Hermite factors the diagonal Berry connection vanishes by real normalization. For charged pairs, choose the circular occupation basis with real radial factor and fixed angular phase. Frequency variation is radial dilation and its diagonal derivative inner product also vanishes. Thus the product derivative metric is the sum of the individual metrics.

A fixed finite occupation changes the full-vacuum derivative metric by at most $C_{\mathbf k}f'(\theta)^2$. Equation (6) contributes another $O(f'^2)$ difference between the actual vacuum metric and the reference in (3). Since $f'$ vanishes at both wells, these corrections have expectation $o(1)$ in the localized scalar trials. The energy of the resulting normalized vector is
$$
 e_N+\mathcal E_{\mathbf k}(\alpha_\pm)+o(1),
 \qquad \alpha_\pm\in\{0,1/2\}.
 \tag{20}
$$

The two well supports are disjoint; distinct labels are orthogonal pointwise. Hence the finite trial family is orthonormal in the original Hilbert space. In the projected sector select labels of total charge zero; the entire field then stays in the required sector.

For an orthonormal trial vector $u$ in the form domain, spectral Jensen gives
$$
 \langle u,e^{-tH_N}u\rangle\ge
 \exp[-t\,q_{H_N}(u)].
 \tag{21}
$$
Summing (21) over the finite trial set and then exhausting all occupations proves the lower bound matching (18).

Cross **form** matrix entries between different occupation fields may be nonzero. This does not obstruct the argument, which uses their diagonal heat matrix elements and orthonormality. No claim that a whole finite occupation subspace has a diagonal effective Hamiltonian is needed.

The lower construction uses the actual finite-cutoff oscillator Hilbert space and the same energy reference as the upper bound. This completes (4).

## 8. Inverse purity, strict inequality, and low-spectrum consequence

Using (4) at $T$ and $2T$ cancels the same divergent reference exactly:
$$
 \lim_N\frac{Z_N^s(T)^2}{Z_N^s(2T)}
 =\frac{F_s(T)^2}{F_s(2T)}
 =\frac{[z_0^s(T)+z_{1/2}^s(T)]^2}
        {z_0^s(2T)+z_{1/2}^s(2T)}.
 \tag{22}
$$
Write the limiting excitation weights as $w_j=e^{-T\rho_j^s}$. There are two weights equal to one, and positive excitation weights. Thus
$$
 S:=\sum_jw_j>2,\qquad Q:=\sum_jw_j^2\le S,
 \qquad S^2/Q\ge S>2.
 \tag{23}
$$
In the projected sector neutral excitations already ensure the strict inequality. No additional identification of the two ground weights is permitted by the residual Cartan action.

For $T\ge12L$, each frozen trace is at most $64/63$ by the stated shell bound and each has a unit vacuum weight. Therefore
$$
 2<\lim_N\frac{Z_N^s(T)^2}{Z_N^s(2T)}
 \le2(64/63)^2.
 \tag{24}
$$
For every fixed $T>0$, convergence to a finite positive value, together with finiteness at each finite cutoff, gives a cutoff-uniform inverse-purity bound.

The block lower bound and two disjoint full-vacuum trial states also give
$$
 E_{0,N}^s=e_N+o(1),\qquad E_{1,N}^s=e_N+o(1).
 \tag{25}
$$
Consequently the first gap closes. The exact trace theorem goes further: the companion note proves
$$
 E_{j,N}^s-E_{0,N}^s\to\rho_j^s
$$
for every fixed $j$, plus eventual exact cumulative counts at fixed nonspectral thresholds. Its first positive limiting clusters are $3\pi/L$ with multiplicity $4$ in the full space and $4\pi/L$ with multiplicity $16$ in the shared charge-zero space.

## 9. Boundaries of this pass

The proof is restricted to the specified two-spatial-dimensional canonical oscillator rotor. It neither proves nor disproves a physical four-dimensional Yang–Mills gap. The residual global Cartan projection is not a local nonabelian Gauss projection. The different frozen backgrounds are not identified, the temporal seam is the identity, and the instantaneous subtraction is fixed.

The result does not by itself yield convergence of eigenvectors, norm-resolvent convergence, exact tunnelling rates, a rate for every spectral cluster, or an interchange of the cutoff and large-time limits. The script's numerical evaluations and its separate finite Galerkin example were not executed or certified in this audit.

The source's proof already supplies the necessary full-trace and additive-normalization arguments. The spectral-count extension is a new consequence; it should be presented with the explicit restriction to thresholds outside the limiting spectrum.
