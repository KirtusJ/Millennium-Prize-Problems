# Independent review of Wilson plaquette spectral weight

**Reviewer:** /root/a4_rotor_continuation, Director B4 internal same-model-family specialist.  
**Research attribution:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Date:** 29 November 2026.  
**Disposition:** passes at the exact bytes identified below. No required correction found. This is an analytical review, not external, numerical, or formal certification.

## 1. Exact artifact and supporting scope

The complete root proof read was:

- Path: /workspace/scratch/eb2486a1f4c4/research/b4-after68/wilson-spectral-weight.md.
- Bytes: **16,664**.
- SHA256: **d1a20f45b2e1f794b9b65988d76ccd91e0a242accd2a2a50a1f6b0a83c013301**.

Three local G4 prerequisite snapshots were also read completely at commit **137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e**, under yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/:

| File | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| pressure.md | 9,102 | ec1f47795736a0482ba46674c0146ded0d836f4f | 3e7ea7e9db0675b7ba93a0bfe2c996d7a807797c3b1f65c30fc0159579740bb8 |
| susceptibility.md | 3,086 | 851ebfef5f00b3494dce11bddbc49f5f3a304535 | e5a78271229eff593d48cc51c2d3d5037eaae68c8058a6e3ccfd9571333958f6 |
| response-spectrum.md | 3,035 | 52fa43e8a6f7d574e8a608c16fc98a5c69ac7be6 | 3fb94f68ca930c0d2b61fffda5648ba927c476131f2db21e717afecba5a7ab1e |

The pressure source's sharp vacuum mean bound is an explicit input. This reviewer checked its use and the source's stated order of limits; a separate child has audited the pressure argument. This review does not claim fresh full readings of every linked reflection/pressure paper or the earlier closed-link proof.

The response-spectrum source contains prose describing a numerical control. That paragraph was seen as part of the complete text but its computation and output were not examined or used. None of the linked scientific programs, arrays, or formal files were opened or run.

## 2. Transfer positivity, injectivity, and physical space

The character-expansion argument supplies strict positivity of every temporal convolution eigenvalue for $\beta>0$: in the series of $\exp[(\beta/2)\chi_{1/2}]$, every tensor-power coefficient is nonnegative and each spin occurs in a finite tensor power with a strictly positive prefactor. Products of these link convolutions are strictly positive as quadratic forms.

At finite volume, the spatial half-weight is bounded and invertible, so its conjugation preserves strict quadratic-form positivity. Restricting to the physical gauge-invariant subspace also preserves it. This is the appropriate restriction; gauge projection itself has a kernel on the unreduced raw Hilbert space. The proof correctly asserts injectivity on the physical space.

Thus $H_s=-a^{-1}\log(T_s/\lambda_s)$ is a self-adjoint nonnegative operator with no artificial finite-energy assignment to zero transfer eigenvalues. Compactness and the simple positive vacuum give a strictly positive finite-regulator complement gap, without a bound uniform in cutoff.

The theorem permits continuous spectral times through functional calculus while restricting the Wilson joint-probability interpretation to integer lags. It does not infer pointwise positivity of arbitrary fractional transfer powers.

## 3. Conditional quaternion covariance

For an SU(2) conditional density proportional to $e^{b\cdot u}$ on $S^3$, rotating $b$ gives one longitudinal and three equal transverse covariance eigenvalues. The proof's uniform matrix floor includes the longitudinal direction; that is necessary because the tested staple need not be transverse to $b$.

For $|b|\le4$, the Haar density lower bound $e^{-8}$ and the infimum-over-centers formula for variance give a fixed multiple of the Haar covariance $I_4/4$.

For $r=|b|\ge4$, the variable $z=1-u_0$ has density proportional to $e^{-rz}\sqrt{z(2-z)}$. Its normalizer is at most $Cr^{-3/2}$. Both displayed intervals have probability bounded below independently of $r$ and are separated by at least $3/(2r)$. Two independent copies therefore give longitudinal variance at least $cr^{-2}$. On the lower interval, $2z-z^2\ge z\ge1/(4r)$, giving transverse variance at least $c/r$. Combining the two regimes proves
$$
\operatorname{Cov}(u)\succeq c(1+|b|)^{-2}I_4.
$$
No Bessel asymptotic or favorable alignment is needed.

## 4. Actual variance normalization

The selected-link geometry is correct for even $N\ge4$ and even temporal circumference $K\ge4$. At time zero, selecting $i$-links with both transverse spatial coordinates even gives exactly $V/4$ links. Each spatial plaquette involving $i$ has its two $i$-links on opposite relevant transverse parities, and each temporal plaquette has its second $i$-link at another time. Therefore no action plaquette contains two selected links.

Conditioning on the entire unselected spacetime exterior makes the selected links independent. Their action fields contain six unit staple vectors: two with coupling $s$ and four with coupling $\beta$, giving
$$
|b_e|\le2s+4\beta\le8\beta.
$$
The explicit Wilson action $1-\tfrac12\operatorname{Tr}U_p$ produces no extra factor of two in these quaternion linear coefficients.

Each selected link appears in exactly two plaquettes of the observed orientation, and the corresponding contribution is
$$
S_e=2-u_e\cdot(w_{e,1}+w_{e,2}).
$$
Every staple in this expression is fixed by the conditioned exterior. Conditional independence and total variance therefore give
$$
\operatorname{Var}S\ge c\beta^{-2}\sum_e\mathbb E|w_e|^2.
$$

Translation invariance gives
$$
\mathbb E(u_e\cdot w_e)=2-2m_{K,s}/V.
$$
Joint Cauchy–Schwarz, using $|u_e|=1$, yields
$$
\mathbb E|w_e|^2\ge[\mathbb E(u_e\cdot w_e)]^2.
$$
This remains valid even though $u_e$ and its exterior-dependent staple are correlated. No substitution of a conditional staple by an unconditional mean occurs.

For the same real centered slice observable, each integer-time covariance is nonnegative by the positive transfer eigenbasis expansion. Hence the orientation mean is decreasing in $s$. After taking the zero-temperature limit at each fixed regulator, $m_s\le m_\beta\le C_0V/\beta$. The selected staple norm therefore has a fixed positive lower bound at sufficiently large $\beta$. The count $V/4$ proves
$$
\sigma_s^2\ge cV/\beta^2
$$
pointwise on the full interval $s\in[\beta,2\beta]$.

The limiting argument uses bounded first and second moments of the fixed-volume slice variable. It does not condition a naively truncated one-slice vacuum action, and it does not interchange a temporal derivative with an unproved uniform zero-temperature limit.

## 5. Derivative normalization and susceptibility

The symmetric spatial half-weights give exactly
$$
T_s'=-\tfrac12(ST_s+T_sS).
$$
Differentiating $T_s\Omega_s=\lambda_s\Omega_s$ and using $\langle\Omega_s,\Omega_s'\rangle=0$ gives
$$
\lambda_s'/\lambda_s=-m_s,
\qquad
(I-U_s)\Omega_s'=-\tfrac12(I+U_s)(S-m_s)\Omega_s.
$$
Differentiating the bra and ket in $m_s=\langle\Omega_s,S\Omega_s\rangle$ cancels that one-half factor:
$$
-m_s'
=\langle (S-m_s)\Omega_s,
  (I+U_s)(I-U_s)^{-1}(S-m_s)\Omega_s\rangle
=\sigma_s^2\mathcal R_s.
$$
The centering is the actual vacuum mean and the normalization is the actual variance just bounded below. No variance proxy has been substituted.

At each fixed finite regulator, the complementary inverse is bounded. Its geometric expansion is $I+2\sum_{k\ge1}U_s^k$, which supplies the full two-sided integer-time covariance sum. A regulator-uniform gap is not used.

Integrating the derivative identity and applying the variance floor and the initial pressure mean bound gives
$$
\frac1{\epsilon\beta}\int_\beta^{(1+\epsilon)\beta}\mathcal R_s\,ds
\le C/\epsilon.
$$
The sharp pressure mean, rather than the preceding logarithmically weaker mean, is precisely what removes the extra $\log\beta$ factor. The proof identifies that dependence explicitly.

## 6. Spectral bounds and a common selected coupling

On the positive complement spectrum,
$$
\coth(aE/2)\ge2/(aE),
\qquad
e^{-tE}\le\frac{a}{2et}\coth(aE/2).
$$
The second inequality follows from $\tanh(aE/2)\le aE/2$ and $\sup_{E>0}Ee^{-tE}=1/(et)$. Integrating against the spectral probability measure therefore gives the stated inverse-energy, low-energy-window, and autocorrelation bounds.

The sharper scalar factor is also correct. The logarithmic derivative of $e^{-tE}\tanh(aE/2)$ is $-t+a/\sinh(aE)$, with its unique zero at $\sinh(aE)=a/t$. Its value agrees with equation (23), and its small-$a/t$ asymptotic is $a/(2et)$.

Selection uses the single nonnegative scalar function $\mathcal R_s$. A point $s_*$ with $\mathcal R_{s_*}\le C/\epsilon$ therefore controls every $\Lambda$ and $t$ simultaneously through already established pointwise spectral inequalities. There is no need for an uncountable intersection of separate good-coupling sets, nor a new $s$ for each source or test. The quantitative exceptional-length bound follows directly from Markov's inequality.

Along $\epsilon_N\to0$ with $a_N/\epsilon_N\to0$, the selected normalized spectral measures lose mass from every fixed bounded positive-energy window. Their fixed-positive-time autocorrelations vanish as well. The conclusion is about these selected observable states in varying Hilbert spaces. The proof does not identify a common continuum vector or a limit theory at the selected couplings.

The relative anisotropy $s_N/\beta_N\to1$ does not itself establish equivalence to the exactly isotropic sequence. The theorem correctly leaves endpoint susceptibility peaks and continuum matching open.

## 7. All source shapes and the factor at twice the lag

At an integer lag, the ground-state transform gives the stationary vacuum probability law. A physical source density with $\mathbb E_{\nu_s}g=1$ has centered vector
$$
h=(g-1)\Omega_s,\qquad h\perp\Omega_s,\qquad
\|h\|^2=M_s(g)-1.
$$
The normalized response is exactly $\langle v_s,e^{-tH_s}h\rangle$. Consequently
$$
|d_s(g;t)|^2
\le (M_s(g)-1)\|e^{-tH_s}v_s\|^2
=(M_s(g)-1)\langle v_s,e^{-2tH_s}v_s\rangle.
$$
Applying the scalar bound at **twice** the lag gives the correct coefficient $a/(4et)$.

The supremum over all centered unit source vectors is the norm of $e^{-tH_s}v_s$. Positivity of $g$ is needed only for a probability-source interpretation, and the proof does not incorrectly claim that every maximizing centered vector is an admissible fixed-cost nonnegative density.

A uniform source second-moment ceiling passes through the coupling integral as stated. At the common good coupling, rearranging the bound gives the necessary cost proportional to $\epsilon t\,d_*^2/a$. The conclusion is a necessary lower bound, not an exact attainable optimizer. The distinct earlier finite-dimensional Gaussian source-cost theorem is not imported as a Wilson result.

## 8. What the proof does not imply

The controlled spectral measure belongs to one particular, cutoff-dependent normalized orientation-energy sum. Its loss of bounded-energy overlap does not rule out low-energy states to which it has vanishing overlap.

The argument supplies no upper bound on the full vacuum-complement transfer norm and no lower or upper conclusion on the physical mass gap. It also does not construct a surviving continuum observable. These limitations, the selected-coupling qualifier, and the integer-lag probability interpretation are explicit in the reviewed text.

## 9. Receipt

The root artifact's exact hash was checked before review and again when saving this receipt. The three local prerequisite Git blob hashes agree with their accompanying immutable source metadata. The review required no root-proof edit.

No scientific program, numerical control, lattice data array, formal build, external research model, or Qwen prompt was used. File parsing and hashing are provenance operations only.
