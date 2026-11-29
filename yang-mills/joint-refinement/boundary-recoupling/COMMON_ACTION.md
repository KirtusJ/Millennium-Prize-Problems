# One action on two temporal periods

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.
**Session role:** Director A4. **Actual assistant model:** GPT-6 Astra Pro.
**Status:** Draft analytical continuation, internally reviewed; generated-kernel and physical-trace matching remain conditional.

The quantity of interest is

$$
\Gamma(T)=\frac{Z(T)^2}{Z(2T)},\qquad D(T)=\log\Gamma(T),
\tag{1}
$$

with the same spatial box, lattice spacing, bare action, physical state space and trace convention at both periods. A comparison of two separately normalized integrals need not be a comparison of (1).

B4's [fixed-pin two-period note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/792beaffb1d053b7e89baadbec2d68b337fcf82e/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/stability-response/stability-response.md) already proves the exact minimax subtraction formula, the common-action thermodynamic-integration identity, and a domain-safe bounded-perturbation covariance formula. Those results are credited here. The companion thermal-purity note gives a sharper positive-spectrum comparison.

## 1. Scalar counterterms: exact cancellation and exact mismatch

Let $V_T$ denote the number of cells or the physical volume in one fixed convention, so $V_{2T}=2V_T$. A common field-independent density $c$ changes $Z(\tau)$ to $e^{cV_\tau}Z(\tau)$. It leaves (1) unchanged:

$$
2cV_T-cV_{2T}=0.
\tag{2}
$$

No smallness assumption on $c$ is needed. It may diverge as the cutoff is removed.

If independently chosen prescriptions instead use $c_T$ and $c_{2T}$, the displayed ratio is multiplied by

$$
\exp\{2V_T(c_T-c_{2T})\}.
\tag{3}
$$

The mismatch can be corrected when it is known. It cannot be dropped on the ground that each contribution is local or field independent.

More generally, if reported integrals have the form

$$
\widetilde Z(\tau)=A_\tau e^{c_\tau V_\tau}Z(\tau),
$$

then the exact conversion is

$$
\widetilde\Gamma(T)
=\Gamma(T)\frac{A_T^2}{A_{2T}}
   e^{\,2V_T(c_T-c_{2T})}.
\tag{4}
$$

In particular, a period-independent factor $A$ survives as $A$. Only its specified time dependence decides whether a gauge-volume or determinant normalization cancels. A factorization such as $Z_{\rm phys}=Z_{\rm constrained}Z_{\rm global}(1+\epsilon)$ also needs an actual comparison theorem: defining $Z_{\rm global}$ as the quotient merely renames the missing quantity.

## 2. A finite-spectrum counterexample to separately adjusted stability ratios

Here both physical models act on the same three-dimensional Hilbert space and have unique lowest-energy states. Fix $T>0$ and set

$$
H_1=\frac{\log2}{T}\operatorname{diag}(0,1,2),\qquad
H_0=\frac{\log8}{T}\operatorname{diag}(0,1,2).
$$

Their positive heat traces are

$$
Z_1(T)=\frac74,\quad Z_1(2T)=\frac{21}{16},
\qquad
Z_0(T)=\frac{73}{64},\quad Z_0(2T)=\frac{4161}{4096}.
$$

Consequently,

$$
\Gamma_1(T)=\frac73>2,
\qquad
\Gamma_0(T)=\frac{5329}{4161}<2.
\tag{5}
$$

Choose separately at the two periods

$$
c_\tau=\frac{\log Z_0(\tau)-\log Z_1(\tau)}{V_\tau}.
$$

Then $\widetilde Z_1(\tau)=e^{c_\tau V_\tau}Z_1(\tau)=Z_0(\tau)$ at both $\tau=T,2T$. Each separately adjusted relative partition function is exactly one. Nevertheless the unadjusted physical target has $\Gamma_1>2$.

The mismatch in (3) accounts for the discrepancy exactly:

$$
2V_T(c_T-c_{2T})=\log(\Gamma_0/\Gamma_1).
$$

There is no common scalar counterterm that changes $\Gamma_1$ into $\Gamma_0$. The example disproves an implication from two independently normalized stability ratios to the common-action trace criterion. It does not challenge a theorem which already supplies one counterterm prescription and its conversion factors.

## 3. Field-dependent counterterms need a comparison of states

For a positive classical family
$Z_\tau(\theta)=\int e^{-S_{\tau,0}-\theta O_\tau}\,d\mu_\tau$
with sufficient integrability and differentiability,

$$
\log Z_\tau(\theta_1)-\log Z_\tau(\theta_0)
=-\int_{\theta_0}^{\theta_1}\langle O_\tau\rangle_\theta\,d\theta.
\tag{6}
$$

A mass or interaction insertion is generally not constant. It therefore does not cancel by (2). To translate separately fitted parameters $\theta_T,\theta_{2T}$ to one chosen $\theta_*$, the exact identity is

$$
D(\theta_*)=
\left[2\log Z_T(\theta_T)-\log Z_{2T}(\theta_{2T})\right]
-2\int_{\theta_T}^{\theta_*}\langle O_T\rangle_\theta\,d\theta
+\int_{\theta_{2T}}^{\theta_*}\langle O_{2T}\rangle_\theta\,d\theta.
\tag{7}
$$

The comparison terms in (7) must be estimated under the corresponding laws. Their existence and size do not follow from the fact that the inserted operator is local. A signed or complex fermion determinant does not automatically satisfy the positive-measure hypotheses used here.

An exact one-site example makes the distinction visible within a common physical heat trace. Let $u,h>0$, $E=\sqrt{u^2+h^2}$ and

$$
H_s=E I-u\sigma_x-sh\sigma_z,\qquad 0\le s\le1.
$$

The same bounded field perturbation $-h\sigma_z$ is used at both periods. The two energies are $E\pm r_s$, where $r_s=\sqrt{u^2+s^2h^2}$, so

$$
Z_s(T)=2e^{-TE}\cosh(Tr_s),\qquad
\Gamma_s(T)=1+\operatorname{sech}(2Tr_s).
$$

The ratio changes strictly as $s$ increases, despite the common field coefficient. Moreover
$e^{-tH_s}=e^{-tE}[\cosh(tr_s)I+\sinh(tr_s)(u\sigma_x+sh\sigma_z)/r_s]$
is strictly entrywise positive for $t>0$. Reversing the path reverses the change. A common scalar shift would leave the ratio exactly unchanged; this field-dependent perturbation does not. This is a finite-dimensional comparison, with no claim about the Wilson continuum interaction.

Under a common Hamiltonian interpolation with bounded self-adjoint perturbation, or under the separately stated positive-transfer comparison in the companion note, one can use spectral bounds instead. That is a sufficient hypothesis, not an identification of the actual renormalized QED or Wilson interaction with a uniformly bounded perturbation.

The recurrence algebra also makes a matching condition explicit. If a renormalization scheme has

$$
m_{k+1}=L(m_k+b_k),\qquad m_K=0,
$$

then

$$
m_0=-\sum_{j=0}^{K-1}L^{-j}b_j.
\tag{8}
$$

Two constructions with the same stopping scale and terminal value have equal bare masses only when these weighted extraction sums agree. Locality of the extraction operation by itself is not an equality of its inputs on different geometries. Conversely, a common scheme need not force both terminal masses to vanish: it can retain their mismatch and estimate its effect through a justified version of (7).

## 4. Geometry is an independent input

Holding the spacing $a$ and spatial torus fixed while doubling time means comparing

$$
G_T=(a\mathbb Z/L_s\mathbb Z)^d\times(a\mathbb Z/T\mathbb Z),
\qquad
G_{2T}=(a\mathbb Z/L_s\mathbb Z)^d\times(a\mathbb Z/2T\mathbb Z).
$$

Refining $a$ on a fixed cubic physical torus is a different operation. A theorem uniform in the refinement index can be powerful while leaving this rectangular pair untreated. This is a distinction between parameters, not a claim that the rectangular extension is false.

For a shared global-mode convention, global constraints and fermionic temporal boundary conditions also have to match the intended trace. A positive trace cannot be inferred from a bound on the modulus of a constrained integral alone. B4 is reviewing that sector; this note does not replace it by an assumed scalar factor.

## 5. Primary-source capsule

Dimock's [arXiv:2009.01156v2](https://arxiv.org/html/2009.01156v2) varies the cutoff on a unit cubic torus. Equation524 gives a near-one ultraviolet ratio. Equation1 distinguishes a scalar energy density from a fermion mass insertion; equations28–29 select a trajectory with terminal mass and energy zero. Equation409 also imposes an averaged winding constraint. These statements do not themselves identify a common-action positive trace on the rectangular pair above.

A proposed two-terminal-cube obstruction was rejected after checking equations110 and152: their buffered operations still give empty/full terminal regions on a literal two-cube periodic extension. That combinatorial attack supplies no impossibility result. The remaining source questions concern the extraction inputs, rectangular estimates and physical trace.

The [extraction follow-up](EXTRACTED_COUNTERTERM.md) and exact source locators are recorded separately. No new scientific program, numerical control, Wilson pilot or production array was used.
