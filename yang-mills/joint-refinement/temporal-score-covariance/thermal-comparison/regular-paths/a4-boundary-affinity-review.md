# A4 pinned boundary audit and quantum-overlap definitions

**Director B4 literature child. 29 November 2026 UTC.** Same-model-family internal analytical review. No scientific program, old control, array, public write, or inactive-Z4 contact. Spectral purity and common-action theorems are outside this lane.

## Scope and disposition

The audited A4 revision is **ec34ecbbf1674f841855049080749f629af2233e**, PR60, directory [boundary-recoupling](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/ec34ecbbf1674f841855049080749f629af2233e/yang-mills/joint-refinement/boundary-recoupling). Filenames and Git blob identities were discovered through that fixed-pin directory endpoint before file retrieval.

**No required mathematical correction was found in the assigned claims.** The likelihood theorem and insertion comparison are valid conditional interfaces. The strip and three-atom examples defeat the stated generic inferences while retaining their disclosed scope. Actual-Wilson seam likelihoods, insertion covariances, weighted tails, and the original fixed-physical-lag response remain open. This conclusion does not certify inherited physical-law hypotheses or the excluded spectral/common-action lane.

| Claim and source locator | Review result | Disposition |
|---|---|---|
| [BOUNDARY_RECOUPLING.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ec34ecbbf1674f841855049080749f629af2233e/yang-mills/joint-refinement/boundary-recoupling/BOUNDARY_RECOUPLING.md), §§1–2, (1)–(4) | With the exact two-seam sigma-algebra, unchanged conditional halves, common original $\kappa$, and $\|a_\mu\|_2^2\le H$, Cauchy–Schwarz gives the claimed error. | Verified within scope; Wilson input (3) is retained as a hypothesis. |
| Same file, §3, (5) | Endpoint optimization gives $\chi^2\le\sinh^2(\omega/2)$, including the stated equality distribution. | Verified within scope; the likelihood constant is sharp. |
| Same file, §§4–5, (6)–(9) | Three-term decomposition, conditional-dependence correction, TV constants, and missing boundary partition factor are correct. | Verified within scope. |
| [AVERAGED_INSERTIONS.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ec34ecbbf1674f841855049080749f629af2233e/yang-mills/joint-refinement/boundary-recoupling/AVERAGED_INSERTIONS.md), §§1–3, (1)–(10) | The $AB$-weighted average, frame invariance, six-epsilon log comparison, and tilted-covariance identity use the correct order of normalization. | Verified within stated finiteness/admissibility hypotheses. |
| Same file, §§4–5, (11)–(13) | Exact eligibility conversion includes $1/p$. The three-atom asymptotic is $4e^kq^2$. | Verified within scope; a generic probability example. |
| [SCHUR_CANCELLATION.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ec34ecbbf1674f841855049080749f629af2233e/yang-mills/joint-refinement/boundary-recoupling/SCHUR_CANCELLATION.md), (S1)–(S12) | Local RP realization, Schur cancellation, positive conditional increment, zero integrated increment, and unchanged vanishing normalizer check analytically. | Verified within scope; fixed temporal lattice plus increasing onsite noise. |
| Promotion to the physical Wilson conclusion | The assigned files explicitly do not supply the needed actual-law estimates or physical-observable identification. | Open, rather than contradicted by the examples. |

## 1. Restricted seam likelihood and the sharp constant

Put $g(B)=f_\mu(B)a_\mu(B)$, where $|f_\mu|\le1$. A boundary-only change $\nu=h(B)\mu$ leaves these two functions unchanged, so

$$
m_\nu-m_\mu=\int(h-1)g\,d\mu_B,\qquad
|m_\nu-m_\mu|\le\sqrt H\,\|h-1\|_2.
$$

The normalized target projection has already absorbed the original $|\kappa|^{-1}$; this step introduces no additional inverse factor. It compares raw signed products. Separately recentering under each law would require additional mean comparisons. At $H=0$, absolute continuity alone preserves zero response.

For $h=W/\mathbb EW$, $u\le W\le v$, the endpoint inequality
$$
\operatorname{Var}W\le(v-\bar W)(\bar W-u)
$$
reduces the problem to maximizing
$$
-1+\frac{u+v}{\bar W}-\frac{uv}{\bar W^2}.
$$
The maximum occurs at $\bar W=2uv/(u+v)$, yielding $(v-u)^2/(4uv)$. It is attained when $P(W=v)=u/(u+v)$. Thus $\log(v/u)\le\omega$ gives exactly the displayed hyperbolic-sine bound. An arbitrary constant added to $\log W$ cancels; replacing a sum of oscillations by a square-root sum requires extra information.

For changed half-laws, the decomposition
$$
f_\nu a_\nu-f_\mu a_\mu
=(f_\nu-f_\mu)a_\mu+f_\nu(a_\nu-a_\mu)
$$
and the marginal-law change give precisely
$$
\sqrt{MH}\,\varepsilon_F+\varepsilon_A+\sqrt H\,\varepsilon_B.
$$
If conditional independence fails, the additional expected conditional covariance in (7) is necessary. The TV convention gives $2\delta_-$ and $4\delta_+/|\kappa|$, as stated.

The underlying information set is substantive: conditioning on a larger skeleton can increase a conditional $L^2$ projection. The A4 theorem does not license replacing its two seams by that larger sigma-algebra. Likewise, normalized kernels do not determine boundary marginals: multiplying an unnormalized kernel by a positive function of $B$ preserves every conditional kernel and changes its partition factor.

## 2. Eligible insertions and weighted tails

Writing $C=ABD$ gives
$$
\frac{\mathbb EC}{\mathbb EA\,\mathbb EB}
=\frac{\mathbb E[ABD]}{\mathbb E[AB]}
 \left(1+\frac{\operatorname{Cov}(A,B)}{\mathbb EA\,\mathbb EB}\right).
$$
Thus the relevant average of $D$ is weighted by $AB$. The uniform bound on $D$ permits the stated estimate; an ordinary average of $D$ alone does not.

The cited [G4 random-boundary source at d340d0ab](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/d340d0abd5039fe8f530a9790af9ba2938b46d73/yang-mills/g4/full-attempt/rough-plaquette-clusters/random-boundary.md) was checked directly. It specifies normalized product Haar on the entire open eligible frame set. Common left multiplication preserves that set and conjugates all logs. This validates A4's integrated one-face rotation invariance, and hence its equality of the two orientation operations. It does not validate replacing a rotated denominator at a fixed background. The source itself distinguishes averaging a conditional ratio from normalizing averaged insertions.

Under the common four-background error bound $|e(Y)|\le\epsilon$, each of $A,B,C$ differs from its Gaussian insertion by a factor in $[e^{-2\epsilon},e^{2\epsilon}]$. One numerator and two denominators therefore give the safe $6\epsilon$ logarithmic error **without replacing the actual eligible law**. This is not a relative error on a small connected excess. The mixed logarithmic moment equals the double integral of tilted covariance; one covariance at zero tilt is insufficient for a general non-Gaussian law.

For eligibility probability $p$, direct substitution of the three full expectations gives
$$
\mathcal R_{\rm full}=\frac{\mathcal R_{\rm good}}p
\frac{1+r_C}{(1+r_A)(1+r_B)}.
$$
The three-atom example has
$$
\mathbb EA=\mathbb EB=1-q+\frac1{2q}+\frac{q^3}2,\quad
\mathbb EC=(1-q)e^k+q,
$$
so $\mathcal R_{\rm full}\sim4e^kq^2\to0$, although $p=1-q\to1$ and $1\le D\le e^k$. Its normalized covariance tends to $-1$. All weights and finite-$q$ moments are positive/finite; no uniform insertion-moment bound is present. This is exactly the missing hypothesis, not a contradiction of a theorem that assumes such a bound.

## 3. Strip model and original normalization

With $u=x+z$, A4's action becomes the product of onsite standard $x$ and a massive nearest-neighbor $u$ field. The transformation has unit Jacobian and commutes with reflection. The $u$ transfer is a Gaussian convolution between positive half-potentials, hence a positive operator; the onsite factor is rank one and positive. This verifies the claimed reflection positivity for the finite construction.

Direct block elimination gives
$$
G=(I+K)^{-1},\quad m(z)=-GKz,\quad
Q_{\rm eff}=I+K-KK^{-1}K=I.
$$
Also
$$
\operatorname{Cov}(m(z))=GK(K^{-1}+I)KG=I-G.
$$
Its negative off-diagonal entries cancel the positive conditional covariances. Positive semidefiniteness of this covariance matrix does not require positive off-diagonal entries.

The independent noise contributes $e^{-v_n/2}$ to each single cosine. With the **fully integrated original**
$$
\kappa_n=e^{-(v_n+1)/2},
$$
the zero-lateral increment is exactly
$$
e^{[1-(1+\gamma^2)q]/2}
\bigl[\cosh(\gamma G_r)-\cosh(\gamma G_{2r})\bigr]>0.
$$
The full response is zero because the relevant $x$'s are independent. The circular Green function retains its return term; $M\ge7r$ ensures $G_r>G_{2r}>0$. Formula (S11) likewise divides by the original $\kappa_n^2$, not a conditional mean.

Formula (S12) follows from the Gaussian cosine-product identity, including its positive sine–sinh term. Continuity gives a positive-probability neighborhood with positive response, uniformly in the noise index; invertibility of $-GK$ supplies the explicit negative-response configurations. The example does not rely only on the measure-zero boundary value $z=0$. It does rely on a fixed lattice and artificial increasing local noise, exactly as disclosed. Fixing the full lateral field changes half-laws and does not satisfy the restricted seam-reweighting theorem.

## 4. Primary definitions: affinity is not Uhlmann root fidelity

Use normalized positive density operators on a specified common Hilbert space and fix the notation

| Quantity | Definition |
|---|---|
| Quantum affinity $A(\rho,\sigma)$ | $\operatorname{Tr}\sqrt\rho\sqrt\sigma$ |
| Uhlmann root fidelity $f(\rho,\sigma)$ | $\|\sqrt\rho\sqrt\sigma\|_1$ |
| Squared Uhlmann fidelity $F(\rho,\sigma)$ | $f(\rho,\sigma)^2$ |
| Petz Rényi divergence at $1/2$ | $D_{1/2}^{\rm P}=-2\log A$ |
| Sandwiched Rényi divergence at $1/2$ | $\widetilde D_{1/2}=-2\log f=-\log F$ |

The first Rényi formula follows by substitution into [Audenaert–Datta, arXiv:1310.7178v3](https://arxiv.org/pdf/1310.7178), equation (5); its equations (6)–(8) distinguish the sandwiched family. [Müller-Lennert et al., arXiv:1306.3142v4](https://arxiv.org/pdf/1306.3142), printed page 9 and Table I, explicitly distinguish the two order-$1/2$ divergences. Those papers use conventions for the logarithm that must be carried through; this report uses natural logarithms.

[Uhlmann, arXiv:1106.0979v2](https://arxiv.org/pdf/1106.0979), §§2–3, defines root fidelity as the square root of transition probability, gives the purification maximum in (3), the square-root formula in (12), and distinguishes general amplitudes from parallel amplitudes in (17)–(20). Thus a fixed square-root overlap is not automatically the optimized purification overlap. These are state-space identities, not a physical gauge-theory transport construction.

For reference,
$$
f^2\le A\le f.
$$
The first inequality also follows from Uhlmann's (10) at $s=1/2$. An independent finite-matrix check takes an optimizing unitary $U$: two Hilbert–Schmidt Cauchy–Schwarz applications give
$$
|\operatorname{Tr}U\sqrt\rho\sqrt\sigma|^2
\le
\|\rho^{1/4}\sigma^{1/4}\|_2^2
\|\sigma^{1/4}U\rho^{1/4}\|_2^2
\le A.
$$
The other inequality is $|\operatorname{Tr}X|\le\|X\|_1$. For pure states with overlap magnitude $c$, $A=F=c^2$ while $f=c$. For commuting states, $A=f$. Stating the formula is safer than using an unspecified “fidelity.”

### Direct two-step and path consequences

For trace-class Gibbs operators on one common Hilbert space, set $\rho_i=e^{-T H_i}/Z_i(T)$. The exact identity is
$$
\operatorname{Tr}\!\left(e^{-TH_0/2}e^{-TH_1/2}\right)
=\sqrt{Z_0(T)Z_1(T)}\,A(\rho_0,\rho_1).
$$
It contains affinity, not the Uhlmann root fidelity, unless additional conditions identify them. This is direct algebra, not an averaged physical trace theorem.

Pairwise optimized overlaps also do not define a many-slice product automatically. For pure projectors the cyclic trace retains the cyclic product of vector overlaps, including its phase. For example, the unit vectors $(1,0)$, $(1,1)/\sqrt2$, and $(1,-2)/\sqrt5$ have strictly positive pairwise affinities, but the trace of their ordered three-projector product is $-1/10$. This illustration does not have a common nonnegative-kernel representation. Where such kernels are established, that representation resolves this sign issue; it still does not supply an averaged lower bound or identify the physical path measure.

The parent's G4 annealed/global.md review is a separate lane. This child supplies definitions and conditional algebra, not a claim that the uninspected G4 manuscript confuses them.
