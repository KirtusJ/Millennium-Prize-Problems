# A source-cost obstruction at fixed physical time

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director A4, GPT-6 Astra Pro; analytical continuation, 29 November 2026.

**Status:** spectral and source consequences of the specifically pinned Wilson window theorem. This does not prove a Yang–Mills gap or disproof. The input, normalization and order of limits are part of the statement.

## 1. The probe and the input

Use G4's exactly isotropic SU(2) Wilson vacuum at the finite spatial regulator, with positive normalized transfer $U_n=e^{-a_nH_n}$, vacuum measure $\nu_n$, and zero vacuum energy. Let $L_n\to\infty$ obey the window in [G4's tangent theorem at 0ad387de](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/local-limit/tangent.md), and suppose

$$
\ell_n=a_nL_n\longrightarrow0.
$$

The logarithmic trajectory specified there has this property. For its fixed nonzero real smooth compact spatial profile, let $W_n=\sin|Y_{L_n}|/|Y_{L_n}|$ be the bounded, gauge-invariant, center-even readout in [response.md at the same pin](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/local-limit/response.md). Center and normalize in the actual vacuum:

$$
w_n=W_n-\nu_n W_n,\qquad \sigma_n^2=\nu_n(w_n^2),\qquad
v_n=w_n/\sigma_n\in L^2(\nu_n).
$$

The pinned covariance theorem implies $\sigma_n^2\to e^{-v}G(v)>0$, where $G(z)=\sinh(z)/z-1$ and $v>0$ is the one-colour variance. Its normalized covariance at every fixed scaled lag is

$$
\langle v_n,U_n^{\lfloor\tau L_n\rfloor}v_n\rangle
\longrightarrow g(\tau)=G(c_\tau)/G(v),\qquad \tau\ge0.
\tag{1}
$$

Here $c_\tau=\int e^{-\tau r}\,d\rho(r)$, with $\rho$ the positive radial pushforward of

$$
|\widehat\varphi(p)|^2\frac{p_x^2+p_y^2}{2|p|}
\frac{d^3p}{(2\pi)^3}.
$$

This finite measure has mass $v$, no atom at zero, and positive mass on positive frequencies. The resulting scaled spectral probability is

$$
\mu_* =\frac1{G(v)}\sum_{q\ge1}\frac{\rho^{*2q}}{(2q+1)!}.
\tag{2}
$$

In particular $\mu_*(\{0\})=0$. The [companion spectral-window proof](NEUTRAL_SOURCE_SPECTRAL_SURVIVAL.md) supplies the detailed derivation and the review of the Wilson input. The deductions below also apply to any family of positive self-adjoint transfers satisfying (1) with this non-atomic limit.

## 2. A moving physical lag needs no unproved uniform Gaussian approximation

Let $\mu_n$ be the probability spectral measure of $\ell_nH_n$ in $v_n$. Equation (1) determines $\mu_n\Rightarrow\mu_*$. Rounding does not alter its Laplace transforms: for positive $u,v$,

$$
\sup_{x\ge0}|e^{-ux}-e^{-vx}|
\le\frac{|u-v|}{e\min(u,v)}.
$$

Apply this at $u=\tau$, $v=\lfloor\tau L_n\rfloor/L_n$, for each fixed $\tau>0$. The limit has total mass one because (2) sums to $G(v)/G(v)$. Convergence may equivalently be proved first on the compactification using $y=e^{-x}$, polynomial approximation and the integer Laplace transforms; continuity of $g(\tau)$ at zero excludes mass at infinite energy.

For every fixed finite physical energy $\Lambda>0$, weak convergence and the absence of a zero atom give

$$
p_n(\Lambda):=\langle v_n,\mathbf1_{[0,\Lambda]}(H_n)v_n\rangle
=\mu_n([0,\ell_n\Lambda])\longrightarrow0.
\tag{3}
$$

Indeed fix any $r>0$; eventually $\ell_n\Lambda<r$, so Portmanteau bounds the upper limit by $\mu_*([0,r])$, which tends to zero as $r\downarrow0$. Each centered vector has zero vacuum weight already.

For $t>0$, put $C_n(t)=\langle v_n,e^{-tH_n}v_n\rangle$. Splitting at physical energy $\Lambda$ yields the elementary, regulator-exact bound

$$
0\le C_n(t)\le p_n(\Lambda)+e^{-t\Lambda}.
\tag{4}
$$

First use (3), then let $\Lambda\to\infty$. Thus $C_n(t)\to0$ at every fixed positive physical time. This proof does not substitute a diverging $\tau=t/\ell_n$ into the fixed-$\tau$ Gaussian approximation. That substitution would need a uniform error estimate that the pinned source does not provide.

## 3. Every source shape with bounded second moment loses the signal

At an integer Wilson lag $k_n$ with $a_nk_n\to t>0$, take any physical slice source density $f_n\ge0$ satisfying

$$
\nu_n f_n=1,\qquad M_n=\nu_n(f_n^2)<\infty.
$$

It may depend on the entire spatial slice, on the regulator, and on the readout. No locality, fixed source formula or Gaussian replacement is imposed. Define its actual variance-normalized shift by

$$
d_n(f_n;k_n)=\mathbb E_{\nu_n}[v_n(X_{k_n})f_n(X_0)]
=\langle U_n^{k_n}v_n,f_n-1\rangle_{\nu_n}.
$$

Cauchy–Schwarz gives

$$
\boxed{\quad |d_n(f_n;k_n)|^2
\le (M_n-1)C_n(2a_nk_n).\quad}
\tag{5}
$$

The corresponding supremum over all centered unit source vectors is exactly $\sqrt{C_n(2a_nk_n)}$. Positivity is needed only for the changed-probability interpretation of $f_n$; it is not used in the norm identity or inequality.

Equation (4), with $2a_nk_n\ge t$ eventually, proves the uniform conclusion

$$
\sup_{\substack{f\ge0,\,\nu_nf=1\\\nu_nf^2\le M}}
|d_n(f;k_n)|\longrightarrow0
\qquad\text{for every fixed }M<\infty.
\tag{6}
$$

For a prescribed nonzero target $|d_n|\ge d_*>0$, any such source must instead satisfy

$$
M_n-1\ge\frac{d_*^2}{C_n(2a_nk_n)}\longrightarrow\infty.
\tag{7}
$$

This is a necessary cost. No universal rate, attainable optimum or impossibility for all sources of diverging cost is asserted. In particular the positive source $(1+W_n)/(1+\nu_nW_n)$ from G4 has uniformly bounded second moment on the refining tail: $|W_n|\le1$ and its denominator tends to $1+e^{-v/2}>0$. Its signed shift at fixed physical separation therefore tends to zero in the same actual readout normalization, despite the positive limiting shift at $L_n$ and $2L_n$ lattice steps.

The Cauchy–Schwarz source inequality itself is the general Hilbert-space inequality already used in [B4's spectral-weight proof, §6](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/6bc87012532d7afe065329a016b6df60edce77ff/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/spectral-weight/wilson-spectral-weight.md); no separate priority is claimed. Here its input is the new scaled spectral limit for G4's growing bounded readout at the exactly isotropic coupling. B4's earlier target is the unfiltered spatial plaquette sum at averaged or selected near-isotropic couplings, with a quantitative rate. These are distinct target families and neither statement implies a full-state gap bound.

The new quantifier in (6) is over **all** source shapes at the fixed target readout. It is not a transfer-norm estimate over all target readouts. A different macroscopic Wilson observation or a different renormalized family remains outside this conclusion.

## 4. A normalized filter can retain weight only by paying a vanishing norm

The same obstruction can be expressed without positive sources. Let $A_n=F_n(H_n)$ be any spectral contraction, $|F_n(E)|\le1$, and assume $q_n=\|A_nv_n\|^2>0$. For the normalized filtered vector $u_n=A_nv_n/\sqrt{q_n}$,

$$
\langle u_n,\mathbf1_{[0,\Lambda]}(H_n)u_n\rangle
\le\frac{p_n(\Lambda)}{q_n}.
\tag{8}
$$

Consequently a fixed retained fraction $\theta>0$ below a fixed $\Lambda$ requires $q_n\le p_n(\Lambda)/\theta\to0$. This includes Euclidean time filters. Dividing by their norm is a meaningful change of state, and (8) records the normalization cost that would otherwise be hidden.

For filters at a fixed positive multiple of the observation window, $A_n=U_n^{\lfloor sL_n\rfloor}$ with $s>0$, the norm tends to $g(2s)>0$. Thus (8) immediately rules out bounded-energy survival for that entire family. The [companion proof](NEUTRAL_SOURCE_SPECTRAL_SURVIVAL.md) strengthens this to a positive limiting mean of the **scaled** energy $\ell_nH_n$, so the mean physical energy diverges like $1/\ell_n$.

For filters at a fixed physical time, the norm does vanish by (4). The spectral law of the subsequently normalized vector is not determined by (1); it could pick out much rarer physical states. Neither its existence with a controlled preparation cost nor its gapless character follows here.

## 5. Consequence for the requested disproof investigation

The bounded growing Wilson readout and its window-time filtered trial do not provide a surviving low-energy vector at the original physical scale. A finite-strength source adjustment, in the precise sense of a uniform second moment, cannot restore a nonzero fixed-time response of that same normalized readout. Any further doubling argument must change this conclusion by proving new estimates for a different macroscopic observable, or by explicitly controlling a diverging source or filtering cost and the resulting state.

These statements exclude one proposed inference; they do not exclude collective states elsewhere in the physical Hilbert space. The Clay formulation concerns a nontrivial continuum quantum Yang–Mills theory with a gap in the Hamiltonian spectrum, so a disproof through low energies still requires a physical continuum state and spectral weight there. See [Jaffe–Witten, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf). Finite Wilson transfer positivity and the Hamiltonian interpretation follow from the standard construction, not from a Gaussian fit; see [Lüscher, DESY 76/54, Proposition 1](https://bib-pubdb1.desy.de/record/396349/files/7611148.pdf?version=1).

All work in this note is analytical. No scientific program, numerical control, Wilson array, formal build or research-model prompt was used. Internal reviews share one model family and are not external certification.
