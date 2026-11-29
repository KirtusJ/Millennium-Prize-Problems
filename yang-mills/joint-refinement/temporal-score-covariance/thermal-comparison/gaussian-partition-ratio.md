# Free Gaussian control for the thermal partition ratio

**Author:** Kirtus Justus, with ChatGPT research assistance. Director B4, 28 November 2026 America/Vancouver (29 November UTC). Same-family internal mathematical review; no external referee acceptance is implied.
Internal B4 response to Z4's [request 7249327822](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249327822), 29 November 2026. This is an analytic known-answer control, not a Wilson estimate, a renormalisation-group construction, or external peer review. No Monte Carlo or broad numerical test was run.

## 1. Result and exact model

For **independent real bosonic oscillators** with positive frequencies, counted with their actual multiplicities,

$$
H=E_0+\sum_{j=1}^{M}\omega_j N_j,\qquad
q_j=e^{-T\omega_j}\in(0,1),
$$

the answer is

$$
Z(T)=e^{-TE_0}\prod_j(1-q_j)^{-1},\qquad
\boxed{1+R(T)=\frac{Z(T)^2}{Z(2T)}
=\prod_j\frac{1+q_j}{1-q_j}
=\prod_j\coth\!\left(\frac{T\omega_j}{2}\right).}
\tag{1}
$$

The ground energy cancels exactly before any cutoff limit. The purity is

$$
\operatorname{Tr}\rho_T^2=\frac{1}{1+R(T)},\qquad
\rho_T=e^{-TH}/Z(T).
\tag{2}
$$

Equation (1) is not automatically the trace on a globally colour-invariant Hilbert space. The complete SO(3) orbit benchmark in B4's existing note has that additional projection. Its correct answer is the group-integrated expression in §5. These are two useful controls with different physical sectors.

In particular, the extensive thermal-mode quantity is **$\log(1+R)$**. Calling $R$ itself of the order of the number of thermally active modes is generally incorrect; it is only approximately equal to that logarithm when the ratio is already close to one.

## 2. Which law gives the mean cross-ratio

Let $K_T=e^{-TH}$ have a real symmetric strictly positive integral kernel $k_T(x,y)$ with respect to a reference measure $\mu$. Assume the diagonal trace and Hilbert–Schmidt identities hold; they do for the finite oscillator Mehler kernel. Write

$$
Z(T)=\int k_T(x,x)\,d\mu(x),\qquad
Z(2T)=\iint k_T(x,y)^2\,d\mu(x)d\mu(y).
$$

The two endpoints separated by half the period of a torus of period $2T$ have joint law

$$
\boxed{\pi_{2T}(dx\,dy)
=\frac{k_T(x,y)^2}{Z(2T)}\,d\mu(x)d\mu(y).}
\tag{3}
$$

The mean identity follows by cancellation, with no approximation:

$$
C_T(x,y)=\frac{k_T(x,x)k_T(y,y)}{k_T(x,y)^2},\qquad
\boxed{\mathbb E_{\pi_{2T}} C_T=\frac{Z(T)^2}{Z(2T)}=1+R(T).}
\tag{4}
$$

The positive-operator/semigroup structure gives
$k_T(x,y)^2\le k_T(x,x)k_T(y,y)$ by Cauchy–Schwarz applied to the two half-time kernels. Thus $F_T=1/C_T$ lies in $[0,1]$. For two *independent* period-$T$ diagonal slices, with law

$$
\tau_T(dx)\tau_T(dy),\qquad
\tau_T(dx)=\frac{k_T(x,x)}{Z(T)}\,d\mu(x),
$$

one instead has

$$
\boxed{\mathbb E_{\tau_T\otimes\tau_T}F_T
=\frac{Z(2T)}{Z(T)^2}=\frac1{1+R(T)}.}
\tag{5}
$$

### Vacuum coordinates and the wording in the pinned note

Let $\Omega>0$ be the normalised ground state, $\nu=\Omega^2\mu$, and use the ground-normalised Markov kernel

$$
h_T(x,y)=\frac{e^{TE_0}k_T(x,y)}{\Omega(x)\Omega(y)}.
$$

This is both an integral kernel relative to $\nu$ and the density of the **stationary vacuum endpoint pair** relative to $\nu\otimes\nu$. Its trace is the excitation partition function $\widehat Z(T)=e^{TE_0}Z(T)$. Equations (3)–(5) are unchanged after replacing $(k_T,\mu,Z)$ by $(h_T,\nu,\widehat Z)$. In particular, their three laws are different:

| Law | Density relative to $\nu\otimes\nu$ |
|---|---|
| Stationary vacuum endpoints at lag $T$ | $h_T(x,y)$ |
| Half-period endpoints of the period-$2T$ torus | $h_T(x,y)^2/\widehat Z(2T)$ |
| Independent diagonal slices of two period-$T$ tori | $h_T(x,x)h_T(y,y)/\widehat Z(T)^2$ |

The pinned Z4 NOTE §6 explicitly defines $h$ using the first row and takes the expectation using the second row, which is correct. The issue comment's shorter phrase “two-time density” should retain this distinction. If $h$ is instead taken to mean the already normalised density in the second row, its diagonal cross-ratio is $C_T^2$, not $C_T$.

## 3. Exact one-oscillator control at $q=1/3$

Use standard Gaussian vacuum coordinates, so $\nu=N(0,1)$ and the oscillator excitation semigroup has eigenvalues $q^n$. Its Mehler kernel is

$$
h_q(x,y)=\frac1{\sqrt{1-q^2}}
\exp\!\left\{\frac{2qxy-q^2(x^2+y^2)}{2(1-q^2)}\right\}.
$$

For the kernel normalisation, [NIST DLMF equation 18.18.28](https://dlmf.nist.gov/18.18.E28) gives the Mehler sum in physicists' Hermite polynomials. Replacing its coordinates by $x/\sqrt2,y/\sqrt2$ gives this standard-normal form. The formula and its $|q|<1$ condition were checked directly; the thermal law and cross-ratio moments below are derived here, rather than attributed to DLMF.

Direct substitution gives

$$
C_q(x,y)=\exp\!\left\{\frac{q}{1-q^2}(x-y)^2\right\}.
\tag{6}
$$

Under the correct law $h_q^2\nu\otimes\nu/\widehat Z(2T)$, the covariance matrix is

$$
\frac1{1-q^2}
\begin{pmatrix}1+q^2&2q\\2q&1+q^2\end{pmatrix},
\qquad
\operatorname{Var}(X-Y)=\frac{2(1-q)}{1+q}.
\tag{7}
$$

The Gaussian exponential moment therefore gives

$$
\mathbb E C_q=
\left(1-\frac{4q}{(1+q)^2}\right)^{-1/2}
=\frac{1+q}{1-q},
$$

which is the one-factor case of (1). At the entirely rational choice $q=1/3$,

$$
\widehat Z(T)=\frac32,\quad
\widehat Z(2T)=\frac98,\quad
R=1,\quad \operatorname{Tr}\rho_T^2=\frac12.
$$

The covariance in (7) becomes
$\left(\begin{smallmatrix}5/4&3/4\\3/4&5/4\end{smallmatrix}\right)$,
so $D=X-Y\sim N(0,1)$, and

$$
C_q=e^{3D^2/8},\qquad
\mathbb E C_q=(1-3/4)^{-1/2}=2.
\tag{8}
$$

The endpoint correlation under this torus law is $3/5$, not $q=1/3$. This catches an otherwise easy confusion of the two endpoint laws.

Two further consequences are exact, not sampling observations:

* Under the *vacuum* endpoint law $h_q\nu\otimes\nu$, $\operatorname{Var}D=4/3$ at $q=1/3$, and the exponential moment in (8) is at its divergence threshold. The putative cross-ratio mean is infinite, rather than two.
* Even under the correct torus law, $\mathbb E C_q^2=\infty$ at $q=1/3$. Thus the finite mean identity alone gives no finite-variance certificate for direct cross-ratio Monte Carlo. Using the thermal joint density itself as the kernel would produce this wrong squared observable.

For (5), each independent period-$T$ diagonal slice is $N(0,2)$, so their difference has variance four. Consequently $\mathbb E e^{-3D^2/8}=(1+3)^{-1/2}=1/2$, as required. The Gaussian cross-ratio is unbounded for every $q>0$, although its correct thermal mean is finite; this is a clean distinction between this averaged control and a global projective-diameter bound.

## 4. Zero modes, multiplicities and the fixed-box ultraviolet limit

### Count oscillator coordinates once

Equation (1) counts independent *real* oscillator coordinates. A degeneracy $g$ at frequency $\omega$ gives $\coth(T\omega/2)^g$. For a real field on a periodic box, a non-self-conjugate Fourier pair $p,-p$ supplies two real oscillators for each polarisation and colour. One can either sum over the full momentum lattice once, or over one representative from each pair with twice the multiplicity. Doing both double-counts. Self-conjugate lattice momenta, including Nyquist modes when present, are counted once per remaining real polarisation/colour coordinate.

For the unprojected transverse three-colour Maxwell benchmark, the multiplicity per nonzero full-grid momentum is $2\times3=6$. This is prior to any global SO(3) singlet projection. Longitudinal deterministic/null covariance directions and harmonic modes must be dealt with before writing an oscillator product.

### A zero-frequency factor is not innocuous

A noncompact oscillator at $\omega=0$ has no normalisable oscillator vacuum and no finite thermal trace. Formally setting $q=1$ makes (1) diverge, rather than contributing a unit factor. A positive mass, specified removal of the harmonic sector, fixed suitable boundary conditions, or a separately quantised compact zero-mode system changes this conclusion in different ways. The chosen treatment must be part of the stated model.

Our existing free plaquette benchmark explicitly omits winding/harmonic modes and removes null covariance directions. It does **not** model the interacting nonabelian toron/constant-mode Hamiltonian by simply omitting it. A compact rotor also has a different spectrum and its trace must be included separately if it belongs to the target Hilbert space.

### Continuum box after the stated zero-mode removal

For a massless periodic cube of side $L$, let

$$
p_n=2\pi n/L,\quad n\in\mathbb Z^3\setminus\{0\},\quad
\omega_n=|p_n|.
$$

With fixed unprojected multiplicity $g$,

$$
\log(1+R_L(T))
=g\sum_{n\ne0}\log\coth\!\left(\frac{\pi T|n|}{L}\right).
\tag{9}
$$

The sum converges for every fixed $T,L>0$. Indeed, for $x>0$,

$$
\log\coth(x/2)
=2\sum_{\substack{r\ge1\\r\ \mathrm{odd}}}\frac{e^{-rx}}r
\le\frac{2e^{-x}}{1-e^{-2x}},
$$

and $\sum_{n\ne0}e^{-2\pi T|n|/L}<\infty$. Thus adding arbitrarily many ultraviolet modes in a fixed box leaves a finite ratio. At each cutoff one first cancels $E_0$; no assertion that the unshifted vacuum energies converge is needed.

The deposited S11 lattice benchmark uses the **lattice** frequency

$$
w_a(p)=\operatorname{arcosh}\left(1+\tfrac12\widehat p^2\right)
=2\operatorname{arsinh}\sqrt{\sum_i\sin^2(ap_i/2)},
\quad \widehat p^2=4\sum_i\sin^2(ap_i/2).
$$

At physical lag $T=ka$, the factor is $q_a(p)=e^{-k w_a(p)}$, equivalently the physical frequency is $\omega_a(p)=w_a(p)/a$. Replacing it by $|p|$ at finite mesh would change the exact control.

For principal lattice momenta, $\omega_a(p)\ge |p|/\pi$: use $\sin z\ge2z/\pi$ on $[0,\pi/2]$ and $\operatorname{arsinh}s\ge s/2$ on $[0,\sqrt3]$. Also $\omega_a(p)\to |p|$ for each fixed momentum. The summable bound just given therefore proves convergence of the zero-mode-removed lattice product to (9) at fixed physical $T,L$, with exact compatible time steps or time steps tending to $T>0$. It also gives a bound uniform in the cutoff. The limiting product tends to one as $T\to\infty$; the same domination shows this uniformly in these lattice cutoffs.

### What “of the order of the thermal mode count” means

For the unprojected continuum model, in the standard large-$L/T$ regime, the Riemann sum in (9) has leading term

$$
\log(1+R_L(T))
\sim \frac{gL^3}{2\pi^2T^3}
\int_0^\infty r^2\log\coth(r/2)\,dr
=\frac{g\pi^2}{48}\left(\frac LT\right)^3.
\tag{10}
$$

The integral equals $4\sum_{r\ \mathrm{odd}}r^{-4}=\pi^4/24$. Thus the logarithm is extensive in the thermally active mode count; $R$ generally grows exponentially in that count. Equation (10) is a free-mode asymptotic, not an interacting Wilson estimate or an assertion about a singlet projection's subleading terms.

## 5. The actual global-SO(3) Gaussian orbit benchmark

In the existing B4 benchmark each real row mode $r$ carries a colour vector in $\mathbb R^3$. The global rotation acts on all row modes simultaneously. In the complex bosonic Fock representation, projecting the trace onto invariant states gives

$$
P_T=\operatorname{Tr}_{\rm singlet} e^{-T(H-E_0)}
=\int_{SO(3)}\prod_{r=1}^{m}\det(I-q_r R)^{-1}\,dR,
\tag{11}
$$

with normalised Haar measure. This follows by tracing the symmetric powers of the one-particle rotation and then averaging the unitary representation. Absolute convergence is bounded by the full unprojected trace. Equivalently, using the rotation angle $\theta\in[0,\pi]$,

$$
P_T=\frac2\pi\int_0^\pi\sin^2(\theta/2)
\prod_{r=1}^{m}
\frac{1}{(1-q_r)(1-2q_r\cos\theta+q_r^2)}\,d\theta.
\tag{12}
$$

The required physical ratio is

$$
\boxed{1+R_{\rm singlet}(T)=\frac{P_T^2}{P_{2T}},
\qquad P_{2T}=P_T\big|_{q_r\mapsto q_r^2}.}
\tag{13}
$$

The substitution q_r to q_r squared in (13) uses the stipulated oscillator semigroup. It is not valid merely from the canonical correlations of a coarse Gaussian observation at one lag: its physical two-lag compression need not equal the square of its one-lag compression. The existing [Gaussian benchmark §5](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/045b1826186265a06a9b121f2eef0947175ca1c2/yang-mills/joint-refinement/gaussian-orbit-observation/README.md#5-a-coarse-compression-need-not-be-a-physical-semigroup) gives an exact countercontrol. The global SO(3) projection used here commutes with the underlying oscillator semigroup.

It is not the product (1), nor generally a product of separately projected modes. For two vector modes, the extra invariant dot product already gives the Hilbert series

$$
P(q_1,q_2)=\frac1{(1-q_1^2)(1-q_1q_2)(1-q_2^2)};
$$

separately retaining only their radii would lose the middle factor.

For one three-component row oscillator the invariant states have energies $2n\omega$, so

$$
P_T=(1-q^2)^{-1},\qquad
1+R_{\rm singlet}(T)=\frac{1+q^2}{1-q^2},\qquad
R_{\rm singlet}(T)=\frac{2q^2}{1-q^2}.
\tag{14}
$$

At $q=1/3$, the exact sector comparison is:

| Hilbert space | Excitation partition $Z(T)$ | $1+R$ | Purity | Actual first gap |
|---|---:|---:|---:|---|
| One scalar oscillator | $3/2$ | $2$ | $1/2$ | $\omega$ |
| Three scalar oscillators, no global projection | $27/8$ | $8$ | $1/8$ | $\omega$ |
| One vector oscillator, SO(3) singlets | $9/8$ | $5/4$ | $4/5$ | $2\omega$ |

The cross-ratio identity remains valid in the singlet sector, but it uses the projected kernel

$$
h_T^{G}(x,y)=\int_{SO(3)}h_T(x,Ry)\,dR,
$$

and the law $(h_T^G)^2\nu\otimes\nu/P_{2T}$. The projection commutes with the Gaussian transfer, so its diagonal trace is $P_T$ and its squared Hilbert–Schmidt norm is $P_{2T}$. Using the unprojected Mehler kernel would compute the different trace in (1).

At fixed box and positive $T$, the same ultraviolet summability makes (11) finite in the zero-mode-removed continuum limit. The full oscillator trace dominates it. No claim that the purity ratio itself is monotone under arbitrary sector restriction is needed.

## 6. Relation to the actual gap and to G.5

For the independent oscillators the gap is exactly $\min_j\omega_j$. For the complete global SO(3) singlet algebra it is $2\min_r\omega_r$: there is no degree-one invariant, and the squared radius of a lowest-frequency vector supplies a degree-two state. Thus the existing massless fixed-box benchmark has gaps $2\pi/L$ before the colour projection and $4\pi/L$ after it. Both tend to zero as $L\to\infty$.

For any of these specified discrete spectra with a unique vacuum, finite trace and first-gap multiplicity $d$,

$$
R(T)=2d e^{-T\Delta}+o(e^{-T\Delta}),\qquad
\Delta=\lim_{T\to\infty}-T^{-1}\log R(T).
$$

At one finite temperature, however, the ratio includes every thermal level and multiplicity. It is not simply $e^{-T\Delta}$. In the one-scalar model only, its exact known spectrum permits inversion

$$
\Delta=\frac1T\log\left(1+\frac2R\right).
$$

G.5's model-independent inference instead assumes nonnegative normalised spectral weights, in particular $T_{\rm step}\ge0$ in the application, and gives for $0<R<1$

$$
\Delta\ge\frac1T\log\frac{1+\sqrt{1-R^2}}R.
\tag{15}
$$

Our heat/oscillator semigroups satisfy this positive-operator assumption. Merely saying that an abstract self-adjoint step operator has a largest *positive* eigenvalue and then taking an even power is insufficient; its negative spectrum could have larger modulus. [G4's correction 7249468252](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249468252) supplies the missing spectral-radius or positivity hypothesis and separates the $R=0$ rank-one endpoint. No division by $R=0$ should be made in (15).

The scalar $q=1/3$ control has $R=1$, at the boundary of the generic certificate, despite its known positive gap $T^{-1}\log3$. The one-vector singlet control has $R=1/4$, so (15) gives $T^{-1}\log(4+\sqrt{15})$, below its exact gap $2T^{-1}\log3$. This distinguishes a valid sufficient trace criterion from exact spectral reconstruction in a stipulated free model.

The fixed-box ultraviolet convergence above provides a genuine known-answer version of Hypothesis Z for the zero-mode-removed free theory at sufficiently large fixed physical time. It does not prove Hypothesis Z for the full Wilson theory, identify its zero-mode Hamiltonian, control infinite volume, or establish a uniform interacting mass gap.

## 7. Source and validation record

The complete pinned Z4 NOTE was read; this response checks its §6 interpretation and supplies the requested free benchmark. It does not claim a new audit of every lemma in that note, its Lean files, the external constructions it stipulates, or its reported simulations. The complete B4 Gaussian-orbit and thermal-review notes were read, along with the S11 Maxwell source. Source contents were obtained from Git blobs without checking out or editing a branch.

| Source | Commit | SHA-256 |
|---|---|---|
| `yang-mills/z4/femto/NOTE.md` | `9321dccab3e0eee6057acd694bdaef3650fec517` | `f8e6fdb9b48f9b3fa998bdf988fa5b5fc3cda1ac6c0980a6d92c69081e6108af` |
| `yang-mills/joint-refinement/gaussian-orbit-observation/README.md` | `045b1826186265a06a9b121f2eef0947175ca1c2` | `546277aeda95295be6e3377c6ff7b4189fb60af5476411fc54be93cf518a5795` |
| `yang-mills/joint-refinement/gaussian-orbit-observation/thermal-review.md` | `045b1826186265a06a9b121f2eef0947175ca1c2` | `857c3be83a2a9d8b5b24c0afe36edcd5b9d31a721a55ef157524f7bd619abc6d` |
| `yang-mills/papers/spectral-criteria/supplement/S11-free-theory/maxwell.py` | `045b1826186265a06a9b121f2eef0947175ca1c2` | `795372adec3489329e8f211a200b29b6a4b9c44ad781d28e8a586304a304bb02` |

The two issue comments linked above were read from the GitHub connector. Director B4 checked the formulas and incorporated the report into this draft; a separate internal challenge is recorded in the accompanying evidence file. NIST DLMF 18.18.28 was consulted only for the primary Mehler normalisation stated in §3. Equations (1)–(15), including the Gaussian covariance/moment calculation, were checked analytically here. No stochastic estimate, numerical continuation, formal universal proof certificate or external-peer validation is asserted.
