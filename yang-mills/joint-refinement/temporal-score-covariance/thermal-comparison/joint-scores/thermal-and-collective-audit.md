# Heat-kernel features, Gaussian comparisons, and the collective remainder

**Reviewer:** Director B4, for Kirtus Justus, with ChatGPT assistance.  
**Pinned peer revision:** G4, 0ad387de163dd0c443f066c5852789da86a329e9.  
**Method:** complete source-text reading and analytical reconstruction. Scientific programs, numerical controls, formal builds, data arrays and external-model prompts were not used.

## Disposition

The four mathematical sources reviewed here support their stated conclusions with their explicit hypotheses retained. The Wilson bounded-feature conclusion requires a uniform integrability estimate for the full physical heat diagonal. That estimate remains open in the source. The Maxwell comparison and entropy calculation are results for the transverse free Gaussian theory with harmonic modes removed. The local Gaussian example correctly demonstrates that accurate treatment of small coordinate families can coexist with a collective gap tending to zero.

Sources at the pinned revision:

| Source | Disposition | Necessary boundary |
| --- | --- | --- |
| [thermal-feature.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thermal-feature.md) | Conditional bounded-feature construction, rare-state obstruction and trace-compression estimate check | Whole-slice uniform integrability or thermal trace bounds are premises |
| [thermal-calibration.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thermal-calibration.md) | Correct direction of relative entropy; free fixed-box check passes | Constants depend on physical time divided by box size; harmonic modes are excluded |
| [maxwell-transfer.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/maxwell-transfer.md) | The $O(k^{-1/2})$ full-Fock comparison and matching lower order check | This uses its explicitly matched Gaussian vacuum and transverse quotient |
| [collective.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/collective.md) | The collective slow-mode example checks, including all chaoses | It is an auxiliary local reversible Gaussian process, not Wilson theory |

No numerical values reported in prose, linked programs, formal arithmetic claims or external-runtime descriptions are certified by this disposition.

## 1. The canonical bounded feature needs control of a density

Use the true vacuum measure $\nu$ and the positive self-adjoint physical transfer $U$. For a positive integer lag $s$, write its kernel as $J_s$ and set
$$
h_s(x)=\int |J_s(x,z)|^2d\nu(z)=J_{2s}(x,x),\qquad
M_s=h_s^{-1/2},\qquad
B_s=M_sU^{2s}M_s .
$$
Stationarity gives $U^s1=1$ and hence $h_s\ge1$. Cauchy--Schwarz on the two kernel rows gives $|B_s(x,y)|\le1$; the Gram representation gives positive semidefiniteness. At the finite regulator the kernels and traces used in the source are defined.

The centered lag reading is
$$
\operatorname{Tr}[(U^l-\Pi_1)B_s].
$$
Expanding in a physical transfer eigenbasis gives a sum of nonnegative excited feature weights times their eigenvalues to power $l$. The kernel need not commute with $U$ for that trace formula. Centering the features does not change the quadratic weight of a centered vector. The source correctly distinguishes this weight from identification of a local continuum observable.

Suppose a common $R\ge1$ satisfies
$$
\sup_{\rm meshes}\int_{\{h_s>R\}}h_s\,d\nu\le1/16 .
$$
For a unit vector $v$ and $\epsilon=\|U^sv-v\|$,
$$
|U^sv(x)|^2\le h_s(x),\qquad
\int_{\{h_s>R\}}|v|^2d\nu\le1/8+2\epsilon^2 .
$$
On the complementary set, $h_s^{-1/2}\ge R^{-1/2}$. Self-adjointness and $\|M_s\|\le1$ give
$$
\|U^sM_sv\|\ge|\langle U^sv,M_sv\rangle|
\ge \int h_s^{-1/2}|v|^2d\nu-\epsilon .
$$
For $\epsilon\le1/(4\sqrt R)$ this yields at least the source's lower bound
$$
\langle v,B_sv\rangle\ge1/(16R).
$$
The constants are conservative and require no dimension factor. Since $(1-x)^2\le1-x$ on $[0,1]$, a sequence with $\langle v,U^sv\rangle\to1$ has $\epsilon\to0$ and eventually meets the condition.

For an exact eigenvector the weight contributes directly to the trace statistic. For a vector maximizing a compressed Rayleigh quotient it is a quadratic feature weight; a separate spectral argument is needed before assigning all of it to a particular physical eigenmode. The source states this distinction.

### Why a trace ceiling cannot replace uniform integrability

For a two-point vacuum with $\nu(A)=u\to0$ let
$$
\phi=\frac{\mathbf1_A-u}{\sqrt{u(1-u)}},\qquad
U=\Pi_1+x|\phi\rangle\langle\phi|,\quad 0<x<1 .
$$
This is the positive Markov operator $xI+(1-x)\Pi_1$. Choosing $x^s\to1$ keeps the heat trace $1+x^{2s}$ bounded and the inverse purity tends to two. Yet every kernel bounded by one obeys
$$
|\langle\phi,B\phi\rangle|
\le\left(\int|\phi|d\nu\right)^2
=4u(1-u)\longrightarrow0 .
$$
The diagonal $h_s=1+x^{2s}\phi^2$ places an order-one integral on a set of vacuum mass tending to zero. This is a direct failure of uniform integrability, not a failure of the trace to register the extra slow state. No conclusion that a bounded inverse purity alone supplies a bounded observable overlap is justified.

## 2. Thermal orientation and trace comparison

The periodic slice law at circumference $2s$ has density
$$
\frac{d\sigma_{2s}}{d\nu}=\frac{h_s}{Z_{2s}},
\qquad Z_j=\operatorname{Tr}U^j .
$$
This is the physical, gauge-invariant transfer kernel divided by the actual squared vacuum wavefunction and then normalized. Using either factor alone would change the comparison.

When $1\le Z_{2s}\le A$ uniformly, the following two properties are equivalent along refinement: uniform integrability of $h_s$ relative to its own vacuum law, and uniform absolute continuity of $\sigma_{2s}$ with respect to that law. For one direction split an arbitrary event into $h_s\le R$ and its complement. For the other, $\nu(h_s>R)\le A/R$ and the required tail equals $Z_{2s}\sigma_{2s}(h_s>R)$.

If $D(\sigma_{2s}\|\nu)$ is bounded, the density $f=h_s/Z_{2s}$ has
$$
\int_{\{f>b\}}f\,d\nu
\le\frac{D(\sigma_{2s}\|\nu)+1/e}{\log b},\qquad b>1 .
$$
The lower bound $z\log z\ge-1/e$ controls the complementary part. This verifies the proposed sufficient forward entropy condition. Conversely,
$$
D(\nu\|\sigma_{2s})
=\log Z_{2s}-\int\log h_s\,d\nu
\le\log Z_{2s}
$$
already follows from $h_s\ge1$ and says nothing adequate about the rare-state tail. The direction of the entropy is essential.

For the source's separate trace comparison take an orthogonal $P\preceq K(I-U)$, $P1=0$, $R_0=I-P$, $V=R_0U^kR_0$ on its retained range, and even $k$ with $m=k/2$. Direct trace algebra gives
$$
Z_k-\operatorname{Tr}V=\operatorname{Tr}(PU^k),
$$
$$
Z_{2k}-\operatorname{Tr}V^2
=2\operatorname{Tr}(PU^{2k})-\|PU^kP\|_{\rm HS}^2 .
$$
For $j\ge m$,
$$
x^j(1-x)\le\frac{x^{j-m}-x^j}{m},
$$
by the finite geometric sum. Sandwiching the form estimate, using positive trace, and dropping the last nonnegative term gives the two asserted trace losses. If $Z_m\le A$, each loss is at most its stated multiple of $AK/m$. All four quotient factors are bounded by $A$ or $A^2$, and their denominators are at least one because the vacuum is retained. Subtracting the inverse-purity quotients gives the valid upper constant $(2A^2+2A^3)K/m$.

The alternative premise $Z_m^2/Z_{2m}\le A$ does imply $Z_m\le A$, since $Z_{2m}\le Z_m$. These are conditional comparisons of known traces. No requisite Wilson trace ceiling or margin below two is proved in these notes.

The joint projection in [the new B4 theorem](joint-score-threshold.md) can be substituted here with $K=K_\theta$ once the same trace hypotheses hold. This substitution does not supply the hypotheses.

## 3. The Gaussian calculation reaches the whole Fock space

For one transverse free Maxwell Fourier coordinate, the time precision multiplier is $2+\lambda-2\cos p_0$. Its inverse Fourier coefficients give
$$
C(p)=\frac1{\sqrt{\lambda(p)(\lambda(p)+4)}},\qquad
\omega(p)=2\operatorname{asinh}\frac{\sqrt{\lambda(p)}}2,\qquad
D(p)=e^{-k\omega(p)} .
$$
Gaussian regression acts by $D$ on the whitened first chaos and by its symmetric tensor powers on subsequent chaoses.

For straight coarse links the eight aliases are $q=p+\pi s$, $s\in\{0,1\}^3$, in the reduced zone $|p_i|\le\pi/2$. Their link-sum multipliers are $\operatorname{diag}(1+e^{iq_i})$. For the principal alias the smallest singular value is at least $\sqrt2$. The multiplier sends the fine gradient direction to the coarse gradient direction, so the lower bound survives passage to the transverse quotient: minimizing over the fine gradient representative cannot decrease the fine transverse norm.

For $r=|p|>0$ the principal covariance is comparable to $1/r$, while every nonprincipal alias has $\lambda\ge2$ and bounded covariance. Thus the induced coarse observation range in whitened coordinates is a graph over the principal transverse plane with slope $O(\sqrt r)$. In particular a principal unit vector has squared distance $O(r)$ from that range, and the high-alias fraction in an embedded unit vector is $O(r)$. At $p=0$ the coarse harmonic range has been removed; only uniformly energetic fine aliases remain. Keeping that exception is necessary.

These estimates imply
$$
\|QD(1-D^2)^{-1/2}\|\le C/\sqrt k.
$$
On the principal mode use $\sqrt r/\sqrt{e^{2ckr}-1}$; all high aliases are exponentially small. On tensor degree $n$,
$$
I-P^{\otimes n}\preceq\sum_{i=1}^nQ_i .
$$
After sandwiching by $D^{\otimes n}$, the one-particle bound leaves the scalar factor
$$
\sum_i(1-u_i)\prod_{j\ne i}u_j\le1,\qquad 0\le u_i\le1.
$$
It is the total probability of exactly one failure in independent Bernoulli variables. This proves a uniform leakage bound on every chaos, including arbitrary occupation; restricting attention to the first chaos would not have sufficed.

For the compression $A=J^*DJ$, the high-alias weight gives $O(re^{-ckr})$. The dispersion difference $\omega(p)-\omega(2p)/2=O(r^3)$ adds $O(kr^3e^{-ckr})$. Dividing by the persistence deficit $1-e^{-ckr}$ makes the relative scalar comparison $O(1/k)$ uniformly, also at $kr\to0$. In each coarse momentum block the standalone coarse propagation is a scalar, so it commutes with the diagonalization of $A$. Telescoping products and applying the same Bernoulli inequality bounds the difference in every occupation sector. Together with two leakage terms this gives the stated
$$
\|\Gamma(D)-\Gamma(J)\Gamma(D_c)\Gamma(J)^*\|
\le 2C/\sqrt k+C'/k .
$$

For the matching lower order choose an axial momentum $p=(r,0,0)$ with $r\asymp1/k$ and a transverse $y$ polarization when $N\ge Ck$. The principal and first high-alias components of every vector in the coarse image have ratio comparable to $\sqrt r$. Even after ignoring other components, the principal unit vector therefore stays a distance at least $c\sqrt r$ from the coarse image. Fine propagation multiplies it by a factor bounded away from zero. The lower order $c/\sqrt k$ follows. The source correctly states that fixed-volume large-time asymptotics are different.

### Free thermal entropy at fixed physical box

In a real vacuum-whitened coordinate with lag-$2s$ coefficient $r=e^{-2s\omega}$, the diagonal Mehler kernel is
$$
h(x)=(1-r^2)^{-1/2}\exp\!\left(\frac{r x^2}{1+r}\right).
$$
Integrating against a unit normal gives $Z=(1-r)^{-1}$. The normalized periodic marginal is Gaussian with variance $b=(1+r)/(1-r)$, and its forward entropy relative to the unit normal is $(b-1-\log b)/2$.

At fixed $L=Na$ and $as=t>0$, every nonzero centered lattice label satisfies $r_n\le e^{-c(t/L)|n|}$. The lattice sine chord estimate and a lower bound for $\operatorname{asinh}(z)/z$ on the compact allowed range give this uniformly. The shell multiplicity is $O((1+|n|)^2)$. Consequently the sum of $-\log(1-r_n)$ and the sum of the entropy terms are both bounded uniformly in the mesh. The finitely many small labels are separated from $r=1$, and the remaining terms decay exponentially. Reality pairing gives the stated real-coordinate count.

This checks the whole free theory at a fixed box and time with harmonic modes removed. It does not extend the comparison to the interacting Wilson heat diagonal, an infinite physical volume, or harmonic gauge degrees of freedom.

## 4. A local Gaussian dynamics can retain a collective slow mode

The source uses $N^3$ independent unit-normal coordinates and a positive local Ornstein--Uhlenbeck drift
$$
h=N^{-1}I+N^2L,
$$
where $L$ is the periodic nearest-neighbour Laplacian. The invariant covariance is the identity with diffusion covariance $2h$. The full physical gap is $1/N$, carried by the constant spatial Fourier mode. Both drift and diffusion covariance are local.

Let $Q$ forget any $m$ coordinate directions on the first chaos, and let $D=e^{-th}$. Translation invariance gives
$$
\|QD(I-D^2)^{-1/2}\|^2
\le\operatorname{Tr}\frac{QD^2}{I-D^2}
=\frac{m}{N^3}\sum_n
\frac1{e^{2t(N^{-1}+N^2\lambda_n)}-1}.
$$
The zero mode contributes $O_t(m/N^2)$. For the nonzero centered labels the sine chord bound gives $N^2\lambda_n\ge c|n|^2$, so the remaining sum is uniformly finite at fixed $t>0$ and contributes $O_t(m/N^3)$. The total is at most $C_tm/N^2$.

The preceding all-chaos inequality promotes this first-chaos estimate to the full Gaussian $L^2$ space. Thus small or slowly growing families of coordinates can be discarded with vanishing physical-time norm loss while the collective gap still tends to zero. Taking the number of discarded coordinates to be extensive destroys the useful small bound. This is the correct logical limitation of accumulating separate local eliminations.

## 5. Primary-source checks and retained limits

Fresh bounded primary reading was used to check the conventions behind the reconstruction, not to substitute a citation for the calculations above. Van Neerven's [second-quantization paper](https://arxiv.org/html/math-ph/0509057v1), the start of Section 4 through the Wiener--Itô/Fock identification and the definition of the induced semigroup, supports that convention. A complete reading of that paper is not claimed.

Lüscher's [DESY 76/54 original report](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf), Section II.B, Proposition 1 and the positive character-expansion proof, was retrieved after the DOI endpoint failed. Its pure-gauge transfer positivity is the relevant point. The report's additional fermion discussion and vacuum-degeneracy caveat are not being used to establish uniqueness of the finite pure-gauge vacuum. That uniqueness follows here from the strictly positive pure-gauge kernel. The [DLMF modified-Bessel recurrence](https://dlmf.nist.gov/10.29) was also checked as a bounded primary reference for the separate transported-score audit.

All four source arguments survive this review within the boundaries in the opening table. They locate distinct remaining inputs: whole-slice thermal concentration, a controlled comparison of actual interacting states, and estimates on collective fine directions. Local law convergence and the new score threshold do not discharge those inputs.
