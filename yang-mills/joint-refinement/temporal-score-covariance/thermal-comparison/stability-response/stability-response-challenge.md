# Challenge receipt: interpolation defect and a stipulated soft radial sector

**Reviewer:** Director B4 internal child `/root/stability_audit`, 29 November 2026 UTC. Same ChatGPT family/runtime as the parent. Target: the two mathematical proposals supplied by the parent in this session. Existing source-audit reports are unchanged.

**Disposition:** both proposed identities and the soft-mode asymptotics pass, with the regularity, normalization and scope qualifications below. No control program, simulation, quadrature or public write was performed.

## 1. Classical interpolation

For each of the two periods $m=n,2n$, fix an $s$-independent measure $\mu_m$ on the configuration space and set
$$
Z_s(m)=\int e^{-S_{0,m}-sV_m}\,d\mu_m,\qquad 0\le s\le1.
$$
Assume $0<Z_s(m)<\infty$ and sufficient domination or absolute-continuity hypotheses to differentiate $\log Z_s(m)$ and integrate its derivative. Bounded $V_m$, with finite positive $Z_0(m)$, is a convenient sufficient assumption at each cutoff. Positivity and finite-dimensionality alone do not guarantee this for arbitrary noncompact weights.

Then
$$
\partial_s\log Z_s(m)=-\mathbb E_{s,m}V_m.
$$
If the complete measure/action is invariant under cyclic time translation and
$$
V_m=\sum_{\tau=0}^{m-1}v_\tau
$$
with $v_\tau$ its translated per-slice contribution, then
$\mathbb E_{s,m}V_m=m\mathbb E_{s,m}v_0$.
Require integrability of the individual slice terms so that $\mathbb E_{s,m}v_0$ is defined; bounded per-slice terms suffice. Boundedness of their total alone would not rule out unbounded cancelling summands. For
$D_s(n)=2\log Z_s(n)-\log Z_s(2n)$, integration gives exactly
$$
\boxed{
D_1(n)-D_0(n)
=2n\int_0^1
 \left(\mathbb E_{s,2n}v_0-\mathbb E_{s,n}v_0\right)\,ds.
}
\tag{1}
$$

Required interpretation:

- $v_0$ is the **entire perturbation assigned to one spatial slice**, including its spatial sum and any consistently assigned crossing terms. A single spatial-site contribution would need the missing spatial multiplicity.
- The two systems use the same bare parameters, counterterm rule, physical time step and periodization prescription. The symbol $v_0$ denotes the corresponding observable on each period's configuration space.
- Both endpoints of the interpolation for a given period use the same integration convention. An $s$-dependent Jacobian, gauge-fixing normalization or prefactor must be included in the differentiated action. A common extensive normalization $e^{m a(s)}$ cancels from $D_s$; an arbitrary period-dependent normalization need not.
- The general identity without translation invariance is
  $$
  D_1-D_0=\int_0^1
  \left(\mathbb E_{s,2n}V_{2n}-2\mathbb E_{s,n}V_n\right)\,ds.
  $$
  Formula (1)'s reduction to a single slice needs the invariance assumption.

These are exact thermodynamic-integration identities. They do not themselves bound the expectation difference uniformly in the cutoff or make it small.

## 2. Hamiltonian interpolation and noncommuting covariance

Let $T>0$, and work on one Hilbert space. Assume:

1. $H_0$ is self-adjoint and lower bounded.
2. $V$ is bounded and self-adjoint, with $H_s=H_0+sV$, $0\le s\le1$.
3. $e^{-\beta H_0}$ is trace class for $\beta\ge T/2$.

These assumptions are sufficient for the proposed argument. Bounded perturbation preserves self-adjointness and a common lower bound. Heat-trace finiteness for the perturbed family follows by eigenvalue comparison; no exponential operator-order assertion is needed. The margin between $T/2$ and $[T,2T]$ controls the first two energy moments and justifies the differentiations/integrals below.

With
$$
Z_s(\beta)=\operatorname{Tr}e^{-\beta H_s},\qquad
\rho_{s,\beta}=Z_s(\beta)^{-1}e^{-\beta H_s},
$$
the Duhamel trace derivative and cyclicity give
$$
\partial_s\log Z_s(\beta)
=-\beta\operatorname{Tr}(\rho_{s,\beta}V).
$$
Therefore
$$
\boxed{
D_1(T)-D_0(T)
=2T\int_0^1
  \left(\langle V\rangle_{s,2T}-\langle V\rangle_{s,T}\right)\,ds.
}
\tag{2}
$$

For fixed $s$, differentiation in $\beta$ yields
$$
\partial_\beta\langle V\rangle_{s,\beta}
=-\operatorname{Cov}_{s,\beta}(H_s,V).
$$
A domain-safe definition is
$$
\operatorname{Cov}_\rho(H,V)
=\operatorname{Tr}\!\left((H-\langle H\rangle)\rho
                        (V-\langle V\rangle)\right).
\tag{3}
$$
Here $H\rho$ is trace class and $V$ is bounded. Thus no assumption that $V$ preserves $D(H)$, or that the unbounded product $HV$ is everywhere defined, is needed. In an energy eigenbasis, (3) is the convergent real sum
$$
\sum_j p_j(E_j-\langle H\rangle)
        \left(\langle j,Vj\rangle-\langle V\rangle\right).
$$
It is real because $\rho$ commutes with $H$, although $H$ and $V$ need not commute.

Integrating the temperature derivative gives the requested sign and factors:
$$
\boxed{
D_1(T)-D_0(T)
=-2T\int_0^1\int_T^{2T}
  \operatorname{Cov}_{s,\beta}(H_s,V)\,d\beta\,ds.
}
\tag{4}
$$
Thermal Cauchy–Schwarz gives
$$
|\operatorname{Cov}_\rho(H,V)|
\le\sqrt{\operatorname{Var}_\rho H\,
         \operatorname{Var}_\rho V}.
\tag{5}
$$
One may apply Hilbert–Schmidt Cauchy–Schwarz to
$(H-\langle H\rangle)\rho^{1/2}$ and
$(V-\langle V\rangle)\rho^{1/2}$, or use the displayed energy-basis sum and bound the diagonal variance by $\operatorname{Var}_\rho V$. Noncommutation creates no correction in this **temperature** derivative. A derivative of $\langle V\rangle$ with respect to the coupling $s$ would generally require a Duhamel/Kubo covariance; that is a different calculation.

Equation (5) legitimately bounds the absolute double integral in (4). It supplies no cutoff-uniform small constant without further estimates. Additive constants in $V$ cancel from both (2) and (4), as required for vacuum-energy subtraction.

## 3. The stipulated radial soft sector

Take $g>0,L>0$ and stipulate one independent radial SO(3) oscillator sector with
$$
\omega_g=g^{2/3}/L,\qquad
P_{\rm soft}(T)=\frac1{1-e^{-2T\omega_g}}.
$$
For a tensor product whose other sector is unchanged, the partition functions multiply, and so do the purity ratios:
$$
e^{D_{\rm soft}(T)}
=\frac{P_{\rm soft}(T)^2}{P_{\rm soft}(2T)}
=\frac{1+e^{-2T\omega_g}}{1-e^{-2T\omega_g}}
=\coth(T\omega_g).
\tag{6}
$$
Vacuum factors linear in time cancel. If the reference omits this independent sector, the [earlier minimax identity](z4-stability-audit.md) gives
$$
\boxed{\delta_*T=\tfrac14\log\coth(T\omega_g).}
\tag{7}
$$

At $T=4L$, $x=T\omega_g=4g^{2/3}$. Since
$\log\coth x=-\log x+x^2/3+O(x^4)$,
$$
\delta_*T
=\frac16\log(1/g)-\frac14\log4
 +\frac43g^{4/3}+O(g^{8/3}).
\tag{8}
$$
In particular, the proposed version with $o(1)$ is correct.

Now set $T=\tau L/g^{2/3}$ with a fixed $\tau>0$. A generic independent estimate
$$
\delta(g)\le A g^p/L
$$
gives
$$
\delta(g)T\le A\tau g^{p-2/3}.
\tag{9}
$$
For $p>2/3$ this envelope tends to zero. At $p=2/3$, its constant must fit the required margin. For $p<2/3$, the envelope alone is insufficient; its divergence does **not** establish divergence of the actual error.

One additional separation is necessary. In the particular omitted-sector model of (6),
$$
\delta_*T=\tfrac14\log\coth\tau>0,\qquad
\delta_*=\frac{g^{2/3}}{4\tau L}\log\coth\tau.
\tag{10}
$$
Thus this specific omitted reference cannot satisfy a fixed-$A$, $p>2/3$ bound as $g\to0$. Formula (9)'s favorable regime would concern a better-matched reference/remainder, or different assumptions. Choosing a sufficiently large fixed $\tau$ makes (10)'s constant small; a vanishing error is not always required for a strict ratio margin.

This is a stipulated tensor-product calibration. It is not a derivation of SU(2) flat-connection dynamics, their multiplicities, or their electric-flux sectors. Omitting a tensor factor also changes the comparison Hilbert space, so this example is not automatically an instance of the common-Hilbert-space bounded-$V$ interpolation in §2.
