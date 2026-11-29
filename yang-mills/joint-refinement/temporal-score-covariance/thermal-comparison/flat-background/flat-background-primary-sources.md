# Flat SU(2) backgrounds: source grounding and comparison boundaries

**Director B4 literature child `/root/stability_literature`.** Prepared 29 November 2026 UTC for the active A4/G4 continuation. Bounded primary-source reading; no contact with inactive Z4, no scientific runs, and no public writes. This report supplies kinematics and comparison obligations, not a construction of the global holonomy heat trace.

## 1. Exact charged shifts, with conventions fixed

The formulas in this section are direct calculations. Let space be a rectangular $s$-torus with lengths $L_i$, particularly $s=2$. Work in the trivial magnetic-flux sector, with strictly periodic SU(2) gauge transformations. Absorb the coupling into the Hermitian connection and set

$$
T^a=\sigma^a/2,\qquad
\bar A_i=\frac{\theta_i}{L_i}T^3,\qquad
U_i=\exp(i\theta_iT^3),\qquad
D_i=\partial_i-i[\bar A_i,\cdot].
$$

If the coupling instead appears inside $D_i=\partial_i-ig[A_i,\cdot]$, replace the displayed background by $A_i=\theta_iT^3/(gL_i)$. For $E_\pm=T^1\pm iT^2$, one has $[T^3,E_\pm]=\pm E_\pm$. Acting on a periodic Fourier wave gives

$$
D_i\left(e^{2\pi i\sum_j n_jx_j/L_j}E_\pm\right)
=i\frac{2\pi n_i\mp\theta_i}{L_i}
e^{2\pi i\sum_j n_jx_j/L_j}E_\pm.
\tag{1}
$$

Thus the two charged momentum families are $q_i^\pm=(2\pi n_i\pm\theta_i)/L_i$, while the neutral family has $q_i^0=2\pi n_i/L_i$. The covariant scalar Laplacian has eigenvalues $\sum_i(q_i^\alpha)^2$. If instead $U_i=\operatorname{diag}(e^{i\phi_i},e^{-i\phi_i})$, then $\theta_i=2\phi_i$: the charged shifts are **$\pm2\phi_i$**.

For the corresponding constant-link background on a mesh $a$, with $N_i=L_i/a$, the nearest-neighbor adjoint covariant difference gives exactly

$$
\lambda_a^\pm(n,\theta)
=\frac4{a^2}\sum_i
\sin^2\!\left(\frac{2\pi n_i\pm\theta_i}{2N_i}\right).
\tag{2}
$$

This is an identity for that covariant difference operator. Identifying $\sqrt{\lambda_a}$ with frequencies requires specifying the quadratic Hamiltonian and its kinetic normalization; it is not an interacting transfer-spectrum assertion.

### Global identifications and enhanced stabilizers

Strictly periodic diagonal SU(2) transformations identify $\theta_i$ with $\theta_i+4\pi m_i$. A constant Weyl transformation reverses all components simultaneously. The flat moduli space is consequently $(\mathbb R/4\pi\mathbb Z)^s/\mathbb Z_2$, in this convention. Adjoint spectra also have a $2\pi$ periodicity by Fourier relabeling, but the corresponding center transformation is not automatically a gauge identification of the physical theory. Electric-center sectors must be specified.

There are neutral covariant constant modes at every background. A charged covariant zero mode exists exactly when **every** $\theta_i\in2\pi\mathbb Z$. Generically the common holonomy centralizer is U(1); when every holonomy is central it is SU(2). On the spatial two-torus, the enhanced points are

$$
(\theta_1,\theta_2)=(0,0),(2\pi,0),(0,2\pi),(2\pi,2\pi)
\quad\bmod 4\pi.
\tag{3}
$$

Making just one holonomy central does not produce the enhancement if the other remains noncentral. Formula (2) gives the same zero-mode condition, with momentum indices understood modulo $N_i$.

**Ordinary Fourier zero is not covariant zero.** At $\theta=(2\pi,0)$, the $+\theta$ family has a zero at $n=(-1,0)$. Nearby it is arbitrarily soft. Removing only $n=0$ cannot give a uniform hard-mode gap over all holonomies. A retained low-mode space must track covariant momenta or use a sufficient finite Fourier envelope, with consistent transitions between charts.

## 2. What the primary sources actually establish

| Primary source and inspected passages | Relevant content and boundary |
|---|---|
| [Koller–van Baal, Nuclear Physics B302 (1988), 1–64](https://www.lorentz.leidenuniv.nl/research/vanbaal/DECEASED/HOME/JOUR/NPB302_1.pdf), §§1–4, selected equations | This pure SU(2) study has **three spatial dimensions**. Equations (1.6)–(1.10) distinguish periodic gauge transformations from center transformations carrying electric flux. Equation (2.25) has charged background labels $\pm C/(2\pi)$ and neutral zero. Equations (3.4)–(3.9) give a normalized, infinite-component valley description with derivative couplings. The discussion near (4.10) identifies modes becoming soft in other coordinate patches. No quantitative energies or full-theory error estimate are imported here. |
| [Smilga, arXiv:1202.6566v1](https://arxiv.org/pdf/1202.6566), introduction, §3 and Appendix D selected passages | This is **supersymmetric Yang–Mills–Chern–Simons theory in 2+1**, not pure Yang–Mills. Equation (1.11) lists the four singular corners. Near them the retained variables must include nonabelian modes. Equations (3.16)–(3.24) exhibit parameter-dependent fast-state normalization and effective derivative terms; Appendix D explains measure changes and corresponding operator transformations. Its index, Chern–Simons fluxes and energies are not transferred to the present problem. |
| [Witten, arXiv:hep-th/9903005v2](https://arxiv.org/pdf/hep-th/9903005), §3 through (3.4) | This original 2+1 supersymmetric study identifies commuting two-torus holonomies modulo simultaneous conjugation with $(T\times T)/W$, and distinguishes generic diagonal zero modes from off-diagonal modes. Only that geometric setup is used. |
| [García Pérez–González-Arroyo–Okawa, arXiv:1307.5254v1](https://arxiv.org/pdf/1307.5254), introduction, §2.3 and §3.1 selected passages | This **2+1 pure Yang–Mills** study uses nonzero magnetic twist and explicitly separates that case from periodic boundaries. Equations (2.51)–(2.64) impose Gauss law and electric-flux sectors, then construct the lowest-order transverse oscillator spectrum. Equations (3.1)–(3.12) show coupling-dependent Gauss-law corrections. Its twisted-sector gap is not a periodic commuting-holonomy gap. |
| [Tanizaki–Ünsal, arXiv:2201.06166v2](https://arxiv.org/pdf/2201.06166), §2.1 | For **four-dimensional** theory compactified on $\mathbb R^2\times T^2$, equations (2.3)–(2.6) describe commuting holonomies and a holonomy-dependent one-loop potential. This illustrates why integrating fluctuations can modify global dynamics; its coefficients are not a 2+1 result. |

No full paper proof was audited. These sources support the distinction between the generic-background Gaussian problem and global dynamics; they do not supply the requested uniform interacting comparison.

## 3. Frozen oscillator trace versus a physical global heat trace

At a fixed $\theta$, a canonically normalized nonzero covariant mode has the quadratic oscillator frequency $\omega=|q|$, with $s-1$ transverse polarizations after the linearized Gauss constraint. This polarization rule cannot simply be continued through $q=0$. Constant modes at the enhanced points have nonabelian constraints and quartic interactions in directions transverse to the commuting locus.

For a specified retained/excluded mode split and correctly counted real oscillators, the frozen hard-mode trace is

$$
Z_{\mathrm{hard}}(\beta;\theta)
=e^{-\beta E_{\mathrm{vac,hard}}(\theta)}
\prod_{j\in\mathrm{hard}(\theta)}
\bigl(1-e^{-\beta\omega_j(\theta)}\bigr)^{-1}.
\tag{4}
$$

The product alone is a vacuum-subtracted excitation trace. If $\theta$ is dynamical, removing $E_{\mathrm{vac,hard}}(\theta)$ changes a **function of the global coordinates**, not merely a scalar vacuum energy. A regulator and a consistent subtraction prescription are required; a holonomy-dependent effective potential cannot be silently dropped.

The global electric kinetic term differentiates in $\theta$. If $\chi_n(y;\theta)$ is an orthonormal fast basis, expanding $\Psi(\theta,y)=\sum_n\psi_n(\theta)\chi_n(y;\theta)$ produces connections of the form

$$
\mathcal A_{nm,i}(\theta)
=\langle\chi_n(\theta),\partial_{\theta_i}\chi_m(\theta)\rangle.
\tag{5}
$$

After a projection there may also be scalar derivative corrections and couplings to excluded levels. This elementary differentiation, reflected in the cited primary Hamiltonian analyses, prevents a general tensor-product factorization. A real bosonic ground state may have zero diagonal Berry connection locally; that does not remove its off-diagonal derivative couplings.

For example, the normalized real oscillator ground state $\chi_0(y;\theta)=(\omega/\pi)^{1/4}e^{-\omega y^2/2}$ satisfies

$$
\langle\chi_0,\partial_\theta\chi_0\rangle=0,
\qquad
\|\partial_\theta\chi_0\|^2
=\frac18\left(\frac{\partial_\theta\omega}{\omega}\right)^2.
\tag{6}
$$

This direct Gaussian calculation displays a derivative coupling even with vanishing diagonal phase. No numerical evaluation was used.

A static integral $\int d\mu(\theta)\,Z_{\mathrm{hard}}(\beta;\theta)$ generally omits quantum motion of $\theta$, including its paths in Euclidean time. It is not automatically $\operatorname{Tr}_{\mathrm{phys}}e^{-\beta H}$. A uniform frozen trace bound does give a conditional upper bound for time-sliced products on a specified common Hilbert space, as shown below. Identifying that product with the physical influence functional, and establishing a lower bound, remain separate requirements.

## 4. What a factorization claim must specify

An assertion

$$
Z_{\mathrm{phys}}(\beta)
=Z_{\mathrm{constr}}(\beta)Z_{\mathrm{global}}(\beta)
(\text{controlled remainder})
\tag{7}
$$

or its multiplicative version needs the following concrete data:

1. **Theory and sectors.** SU(2) versus SO(3); magnetic twist; electric-flux projection or sector sum; allowed center transformations; and Weyl/fiber transition conditions. A reduction to a smaller holonomy cell must retain the associated state transformation rules.
2. **Mode split.** Exact spectral projectors or chartwise low-mode spaces, including the enhanced loci; no lost or doubly counted modes. Retaining a finite number of soft coordinates is not the same as solving them.
3. **Measure and operators.** Gauge fixing, residual stabilizers, Jacobians, and the inner products and kinetic operators they define. Changes of measure require the accompanying unitary/operator transformation. Constant rescaling of an inner product alone does not change a correctly defined Hilbert-space trace; unmatched functional-integral prefactors can change the purported partition function.
4. **Couplings and vacuum terms.** The global kinetic term, induced potential, derivative couplings, nonabelian interactions and Gauss constraint, with the same bare action and subtraction prescription at both temporal lengths. State which terms enter $Z_{\mathrm{global}}$ and which are bounded as remainder.
5. **A physical trace identification.** Specify a self-adjoint physical Hamiltonian or positive transfer operator, its domain at singular strata, and the trace being compared. Frozen-background, constrained, and full traces must not share a label without this identification.
6. **A quantitative, uniform remainder.** Give its norm or trace meaning, its dependence on cutoff/coupling/geometry, and bounds at both $T$ and $2T$, at compatible fixed physical time. Defining $Z_{\mathrm{global}}$ as the unknown quotient makes (7) tautological and supplies no estimate.

The prior [Dimock reading](../stability-response/stability-primary-literature.md) remains relevant: his QED3 construction explicitly constrains global toron modes at the final integration. It is not a supplied comparison with the unrestricted global trace.

**Usable boundary for the next step:** a uniform thermal bound for a precisely defined hard Gaussian sector can control that sector's excitation factor. It leaves the retained global modes, their interactions, their measure, and their physical heat trace as separate obligations. No unverified toron energy or Yang–Mills mass gap is asserted here.

## 5. Analytic challenge of the parent's frozen Gaussian benchmark

The following verifies a supplied analytic candidate; no program was run. Set $L_1=L_2=L$, $a=L/N$, $\alpha_i=\theta_i/(2\pi)\in[-1,1]$, and use a fixed centered complete residue set for $n_i\bmod N$. The candidate frequencies are

$$
E_a(n,\sigma)=\frac2a\operatorname{arsinh}
\sqrt{\sum_{i=1}^2\sin^2\!\left(\frac{\pi(n_i+\sigma\alpha_i)}N\right)},
\qquad \sigma=0,+1,-1.
\tag{8}
$$

Two unconstrained spatial component copies give six real oscillator branches. The charged reality relation pairs $(n,+)$ with $(-n,-)$; it does not create an additional factor two. There are $6N^2$ real configuration coordinates in total and at most 54 in the retained region $\max_i|n_i|\le1$. For $N\le3$, the hard region is empty.

For a hard shell $m=\max_i|n_i|\ge2$, centered residues obey $m\le N/2$. Circular distance to $N\mathbb Z$ is 1-Lipschitz, so a maximal component after a shift of absolute value at most one has circular distance at least $m-1$. The sine chord bound and $\operatorname{arsinh}x\ge x/2$ for $0\le x\le\sqrt2$ yield

$$
E_a\ge\frac{2(m-1)}L\ge\frac mL.
$$

Every finite shell has at most $8m$ points, including an even-$N$ Nyquist shell. At $T=12L$, the time count is exactly $T/a=12N$. With $q=e^{-12}<1/4096$,

$$
\log P_{\mathrm{hard}}(T;\theta)
\le\frac{48q}{(1-q)^3}<\frac1{64},
\qquad
P_{\mathrm{hard}}<\frac{64}{63}.
\tag{9}
$$

For the last strict estimate, $(1-q)^3\ge1-3q>3/4$. The exponential estimate uses $e^u\le(1-u)^{-1}$ for $0\le u<1$. Since the doubled-time vacuum-normalized trace is at least one, its two-period ratio is below $(64/63)^2<2$. The same argument applies after an orthogonal projection commuting with this frozen Hamiltonian and retaining its unique normalized vacuum: bound the projected excitation sum first, without invoking monotonicity of purity.

No counting or constant defect was found under these definitions. This remains an unconstrained fixed-background Gaussian benchmark. A globally gauge-compatible retained bundle, dynamical low modes, and the potential and derivative terms discussed above are not supplied by it.

### A conditional pathwise upper factor from Schatten Hölder

Fix one Hilbert space $\mathcal H$, self-adjoint normal-ordered frozen Hamiltonians $H_\theta\ge0$ on it, and $M\ge1$ time slices with $T=Ma$. Suppose the frozen trace bound holds at this total time for every background. Set $A_j=e^{-aH_{\theta_j}}$. Since $A_j$ is positive and $\operatorname{Tr}A_j^M=\operatorname{Tr}e^{-TH_{\theta_j}}<\infty$, it belongs to Schatten class $\mathcal S_M$. Iterated Schatten Hölder and the trace-norm inequality give

$$
\left|\operatorname{Tr}_{\mathcal H}\prod_{j=1}^M e^{-aH_{\theta_j}}\right|
\le\left\|\prod_{j=1}^M A_j\right\|_1
\le\prod_{j=1}^M\|A_j\|_M
=\prod_{j=1}^M\left[\operatorname{Tr}_{\mathcal H}e^{-TH_{\theta_j}}\right]^{1/M}
<\frac{64}{63}.
\tag{10}
$$

No commutativity is required. An accessible primary-paper statement of the infinite-dimensional Schatten product inequality is [Herbst–Neeb, arXiv:1607.00181](https://arxiv.org/pdf/1607.00181), proof of Lemma 7.7, equation **(16)** in the retrieved PDF. The equality case $1/r=1/s+1/t$ suffices here. [Brailovskaya–van Handel, *Universality and sharp matrix concentration inequalities*](https://web.math.princeton.edu/~rvan/tuniv240625.pdf), Lemma 5.3, also states and proves the multifactor trace version for finite random matrices. Its deterministic specialization is enough for finite matrices; its normalized-trace factors cancel on passing to ordinary trace because $\sum_j1/p_j=1$. The infinite-dimensional step uses the former source, not an unproved extrapolation of the latter.

The absolute value in (10) is necessary without further structure. A common coordinate realization by nonnegative kernels, with a justified integral representation of the product trace, makes that trace nonnegative. Positive semidefiniteness of individual operators alone is insufficient for a product of three or more factors. A varying low-mode bundle does not automatically provide the required common Hilbert-space identification or interface maps.

Thus the frozen estimate can supply an **upper** fast factor once its operator interpretation is established. It supplies no positive lower factor for the doubled-time comparison. Moreover, using the normal-ordered Hamiltonians moves the background-dependent vacuum energy into the slow-coordinate weight; omitting that function would change the dynamics. These are deductions from the standard inequality, not an asserted interacting gauge-theory theorem.

### Strictly positive kernels still do not give a varying-background lower factor

The parent's strengthened finite-dimensional counterexample has nonorthogonal positive vacua and strictly entrywise-positive heat transfers. Define

$$
r=\frac1{16},\qquad
v_0=\frac{(4,1)^\mathsf T}{\sqrt{17}},\quad
v_1=\frac{(1,4)^\mathsf T}{\sqrt{17}},\qquad
K_i=rI+(1-r)v_iv_i^\mathsf T.
$$

Then

$$
K_0=\frac1{272}\begin{pmatrix}257&60\\60&32\end{pmatrix},\qquad
K_1=\frac1{272}\begin{pmatrix}32&60\\60&257\end{pmatrix}.
$$

Both matrices have eigenvalues $1,r$, are positive definite, and have all entries strictly positive. For any $a>0$, they are heat transfers $K_i=e^{-aH_i}$ of nonnegative Hamiltonians $H_i=-a^{-1}\log K_i$. At total time $2a$, exact algebra gives

$$
\operatorname{Tr}K_i^2=\frac{257}{256},\qquad
\operatorname{Tr}K_0K_1
=2r+(1-r)^2|v_0^\mathsf T v_1|^2
=\frac{739}{2312}<1.
\tag{11}
$$

More generally take $b>1$, $r=b^{-2}$, $v_0=(b,1)^\mathsf T/\sqrt{b^2+1}$ and $v_1=(1,b)^\mathsf T/\sqrt{b^2+1}$. Every finite $b$ still gives strictly positive kernels and nonorthogonal vacua, while

$$
\operatorname{Tr}K_i^2=1+b^{-4}\longrightarrow1,\qquad
\operatorname{Tr}K_0K_1
=2b^{-2}+(1-b^{-2})^2\frac{4b^2}{(b^2+1)^2}
\longrightarrow0.
\tag{12}
$$

Frozen near-one traces and positivity therefore give no background-uniform positive lower factor. This generic counterexample is not claimed to realize the SU(2) oscillator family. A common vacuum or a suitable bound on changing vacuum overlaps is additional information that it deliberately does not supply. All identities above were checked analytically; no matrix computation or scientific program was run.
