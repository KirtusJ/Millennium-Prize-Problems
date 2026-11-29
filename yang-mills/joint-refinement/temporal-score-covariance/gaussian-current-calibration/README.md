# Exact Gaussian calibration of optimized currents

**Author:** Kirtus Justus, with ChatGPT research assistance. Director B4, 28 November 2026, America/Vancouver (29 November UTC). This is a theorem for a specified free Gaussian model. It supplies no interacting Wilson estimate.

The [conditioned-current construction](../gauge-conditioned-current/README.md) introduced a source operator whose uniform bound would suffice for the physical energy comparison. The earlier circle control showed that an optimized current family can be expensive even when the physical transfer has a fixed gap. Here we compute the entire raw source operator in a Gaussian model and prove its sharp norm after conditioning on a simultaneous global SO(3) orbit.

The result calibrates the proposed sufficient criterion against a known free spectrum. Its worst source is a quadratic radius of a slowest oscillator. The number of ultraviolet modes does not add an obstruction at fixed box size and positive physical time. Individual higher-degree sources still exhibit a strict cost from the restricted current family, even after gauge conditioning.

## 1. Exact theorem

Let the configuration consist of finitely many real color vectors $x_r\in\mathbb R^3$, with standard Gaussian vacuum measure. Let the actual oscillator transfer satisfy

$$
Y_r=q_rX_r+\sqrt{1-q_r^2}\,\xi_r,\qquad
0<q_r<1,\qquad q_*=\max_r q_r,
$$

where all coordinates of $\xi$ are independent standard Gaussians. The same SO(3) rotation acts on every color vector. We retain the complete invariant space, including oriented triple products. This global action is part of the free calibration; it is not the local SU(2) gauge action of the Wilson model.

For a centered invariant source F, minimize the endpoint-current cost over all equivariant Gaussian L² fields with weak divergence

$$
BV=x\cdot V-\operatorname{div}V=F.
$$

Write $\mathcal Q_{\rm raw}$ and $\mathcal Q_{\rm cond}$ for the minimized excess source operators, defined by

$$
\inf_{BV=F}\frac12\mathbb E(j_V^2)
=\|F\|^2+\langle F,\mathcal QF\rangle.
$$

The conditioned current averages the whole raw current with its conditional rotation law, as in the earlier construction. Then

$$
\boxed{
\|\mathcal Q_{\rm raw}\|_{L^2_{0,\rm inv}}
=\|\mathcal Q_{\rm cond}\|_{L^2_{0,\rm inv}}
=\frac{q_*^2}{1-q_*^2}.
}
\tag{1}
$$

This is an exact norm over the full invariant source space. It is not inferred from a finite polynomial panel.

### The whole raw spectrum

Flatten the color coordinates into indices i, with repeated q values within each color triplet. For the orthonormal probabilists' Hermite product $\psi_\alpha$, put

$$
\lambda_\alpha=\prod_i q_i^{\alpha_i}.
$$

Before restricting to invariant sources, the raw operator on the full centered scalar Gaussian space is diagonal. Individual Hermite products need not be invariant:

$$
\boxed{
\mathcal Q_{\rm raw}\psi_\alpha=d_\alpha\psi_\alpha,\qquad
d_\alpha=
\left[
\sum_{i:\alpha_i>0}
\frac{\alpha_i(1-q_i^2)}{q_i^2+\lambda_\alpha}
\right]^{-1},
\quad |\alpha|>0.
}
\tag{2}
$$

The [proof and domains](spectrum.md) establish this formula for every centered L² source. They construct the conditioned metric as a bounded positive form, avoiding an unproved global bound on the mixed Hessian of a Gaussian orbit kernel.

## 2. Exact norm does not mean exact cost for every source

Every source in the first two Hermite chaoses has raw cost equal to the unrestricted optimal endpoint-flow cost. Every invariant quadratic also has this equality after conditioning. For a slowest color vector, the unit source

$$
F_*=\frac{|x_*|^2-3}{\sqrt6}
$$

attains (1). With different oscillator frequencies, an invariant cross-mode quadratic can require an optimal field that is not a gradient, while its current is still the optimal endpoint difference.

For one color vector and a single q, the invariant unit fourth-chaos source

$$
F_4=\frac{|x|^4-10|x|^2+15}{\sqrt{120}}
$$

has a unique feasible equivariant L² field. Its costs satisfy the strict inequalities

$$
\boxed{
\frac{q^4}{1-q^4}
<
\langle F_4,\mathcal Q_{\rm cond}F_4\rangle
<
\langle F_4,\mathcal Q_{\rm raw}F_4\rangle
=\frac{q^2+q^4}{4(1-q^2)}.
}
\tag{3}
$$

At q = 1/3 the strict interval for the conditioned cost is $(1/80,5/144)$. These are analytic inequalities, not numerical estimates of the middle quantity. The [controls](controls.md) prove both strict losses, including the noncompact radial divergence domain.

## 3. Retained sources and the physical clock

Let C be any orthogonal conditional-expectation projection on the centered invariant space. It need not commute with the transfer. At a single specified lag, (1) gives

$$
\langle w,(I-S)w\rangle
\ge (1-q_*^2)\|Cw\|^2.
\tag{4}
$$

For C equal to the identity, this coefficient is exact. For an arbitrary retained projection it is a valid universal lower bound, and a stronger coefficient may be possible. The [spectrum note](spectrum.md#6-retained-sources) states the equality criterion for the compressed source norm.

If q_r = exp(−aω_r) is the actual fine-step transfer and t = ka, two current constructions give different sufficient coefficients:

| Construction | Source budget | Guaranteed energy coefficient |
|---|---|---|
| Fine-step current followed by the k-step clock inequality | $1/[k(e^{2a\omega_{\min}}-1)]$ | $\left(1+1/[k(e^{2a\omega_{\min}}-1)]\right)^{-1}$ |
| Current built directly at physical lag t | $1/(e^{2t\omega_{\min}}-1)$ | $1-e^{-2t\omega_{\min}}$ |

The second coefficient equals the exact gap of $I-S_t$ on the full singlet space. The Hamiltonian gap is $2\omega_{\min}$. The first coefficient tends to $2t\omega_{\min}/(1+2t\omega_{\min})$ as a tends to zero at fixed positive t and limiting frequency. This identifies the loss from the clock inequality in this model.

For the S11 discretized-time lattice dispersion on a fixed periodic cube of side L, after its explicit harmonic-mode removal,

$$
\omega_{\min,a}=\frac2a\operatorname{arsinh}\!\sin(\pi a/L)
\longrightarrow\frac{2\pi}{L}.
$$

Thus the added three-color global-singlet calibration has limiting coefficients $4\pi t/(L+4\pi t)$ and $1-e^{-4\pi t/L}$, respectively. Both are uniform under refinement at fixed L and positive t. Both lose their positive lower bound as L grows at fixed positive physical lag t. The [clock and model note](physical-clock.md) preserves S11's original one-color U(1) sector, the added global projection, and the distinction between an actual semigroup and a coarse Gaussian compression.

## 4. What this establishes

The optimized-current criterion passes this exact free ultraviolet calibration on the complete invariant source space. A proof for the interacting Wilson family would still have to control its actual source operator, local gauge action, nonlinear law, retained observation, zero modes and volume dependence. Gaussian one-time marginals or matching linear covariances would not supply those estimates.

The derivation, controls and source normalization received separate same-family internal checks. [Review and evidence](review.md) identify the pins, executed arithmetic controls and limits. There is no external peer-review claim, no Wilson Monte Carlo, no new continuum construction and no Yang–Mills mass-gap result.
