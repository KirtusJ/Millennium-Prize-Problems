# Positive periodic oscillator trace: independent analytic derivation

**Disposition:** the proposed exact trace is correct for a deterministic positive periodic frequency on one common Hilbert space. The left-evolution convention, endpoint weights and trace-class justification are explicit below. This supplies no average under a physical gauge-field path law.

**Reviewer:** B4 child /root/stability_literature; same ChatGPT model family and shared runtime as root. This is an internal independent derivation, not external validation. Target: root's communicated oscillator proposal and time-ordering refinement. The later root manuscript was not inspected for this receipt. No scientific program, numerical control, old array, public write or contact with inactive Z4 occurred.

## 1. What the primary sources supply

Pravda-Starov, *Generalized Mehler formula for time-dependent non-selfadjoint quadratic operators and propagation of singularities*, [arXiv:1703.02797v2](https://arxiv.org/pdf/1703.02797), PDF header 28 May 2017, §1.3, Definition 1.1 and Theorem 1.2, treats quadratic symbols with continuous coefficients and nonpositive real part. It establishes a contraction evolution on $L^2$ and uniqueness for the stated common $B$-valued solution class. Theorem 1.3 identifies the associated Gaussian-distribution kernels. Apply its existence statement to the symbol $-(\xi^2+\omega(t)^2x^2)/2$; restore the scalar normal-ordering term by multiplication by $\exp(\int\omega/2)$. This source is not being cited for the specific periodic trace formula below.

Suazo, Suslov and Vega-Guzmán, *The Riccati differential equation and a diffusion-type equation*, [New York J. Math. 17a (2011), 225–244](https://nyjm.albany.edu/j/2011/17a-14v.pdf), §2 equations (2.1)–(2.12), (2.16), derive Gaussian heat kernels from a Riccati coefficient equation for a diffusion equation with time-dependent quadratic coefficients. Their equation includes the unshifted oscillator upon taking $a=1/2,\ b=\omega^2/2,\ c=d=f=g=0$. Selected kernel and uniqueness passages were read; the full paper was not audited. The periodic trace and estimates here are direct derivations, not quotations of that paper.

## 2. Assumptions and positive periodic Riccati solution

Let $T>0$, and let $\omega$ be continuous, real and $T$-periodic with
$$
0<\omega_* \le \omega(t)\le\omega^*<\infty.
$$
The requested deterministic $H^1_{\rm per}$ class satisfies continuity through its continuous representative; strict positivity on the compact period gives such a lower bound.

Set $p=-i\partial_x$, on the common Hilbert space $L^2(\mathbb R,dx)$, and
$$
H(t)=\frac12[p^2+\omega(t)^2x^2-\omega(t)],\qquad
\partial_tU(t,s)=-H(t)U(t,s),\quad U(s,s)=I.
$$
This is left-ordered evolution. A full-period product generally need not be self-adjoint.

The ODE
$$
q'=\omega^2-q^2
$$
has a unique positive periodic solution. For existence, its period map sends the invariant interval $[\omega_*,\omega^*]$ to itself and has a fixed point. For uniqueness, two positive periodic solutions have difference satisfying
$$
(q_1-q_2)'=-(q_1+q_2)(q_1-q_2);
$$
its one-period multiplier is strictly below one. In particular,
$\omega_*\le q\le\omega^*$, and $q$ is $C^1$.

## 3. Direct kernel derivation and the ordering convention

For any $s<t$, write
$$
b(t,s)=\exp\left[-\int_s^tq(r)\,dr\right],\qquad
c(t,s)=\int_s^t b(r,s)^2\,dr,
$$
$$
a(t,s)=\exp\left[\frac12\int_s^t(\omega(r)-q(r))\,dr\right].
$$
The substitution
$$
u(t,x)=a(t,s)e^{-q(t)x^2/2}v(t,x)
$$
gives exactly
$$
v_t=\frac12v_{xx}-q(t)xv_x.
$$
Its solution operator has kernel
$$
k(t,s;x,y)=
\frac1{\sqrt{2\pi c(t,s)}}
\exp\left[-\frac{(y-b(t,s)x)^2}{2c(t,s)}\right].
$$
Indeed, $b_t=-qb$ and $c_t=b^2$; differentiating the Gaussian action verifies this PDE and its initial condition. Consequently
$$
K(t,s;x,y)=
a(t,s)e^{-q(t)x^2/2}
k(t,s;x,y)e^{q(s)y^2/2}
\tag{1}
$$
is the oscillator kernel.

The variance here is $c=\int b^2$. The often-used forward inhomogeneous Ornstein–Uhlenbeck variance obeys a different evolution, $S'=1-2qS$; substituting it into this left-evolution formula changes the ordering. Formula (1) can first be derived on smooth compactly supported initial data. The growing initial multiplication $e^{q(s)y^2/2}$ is not a bounded similarity transformation on all of $L^2$.

## 4. Direct trace-class justification

The following check uses the explicit Gaussian and does not assume that an unbounded similarity preserves trace.

Fix $s$, write $\tau=t-s>0$, $q_s=q(s)$, and suppress $s$ in $b,c$. Since $q'\ge-q^2$,
$$
q(t)\ge\frac{q_s}{1+q_s\tau},\qquad
b(t)\le\frac1{1+q_s\tau},\qquad
c(t)\le\frac{\tau}{1+q_s\tau}.
$$
Thus $d(t)=1-q_s c(t)>0$. Set
$$
R(t)=\frac{q_s b(t)^2}{d(t)},\qquad h(t)=q(t)-R(t).
$$
Direct differentiation gives $R'=-2qR+R^2$, hence
$$
h'=\omega^2-h^2,\quad h(s)=0.
$$
Therefore $h(t)>0$ for every $t>s$.

Apart from its positive scalar prefactor, (1) is the exponential of minus one-half the quadratic form with matrix
$$
M=
\begin{pmatrix}
q(t)+b^2/c & -b/c\\
-b/c & 1/c-q_s
\end{pmatrix}.
$$
Its lower-right entry is $d/c>0$, and
$$
\det M=\frac{d}{c}h>0.
$$
The form is positive definite. Thus every positive-time kernel (1) is a positive, square-integrable Gaussian in $(x,y)$, and its operator is Hilbert–Schmidt. On the standard quadratic solution class it agrees with the unique evolution in the cited primary theorem, after the scalar shift.

Split a full period at any interior time. The two factors are Hilbert–Schmidt, so their composition is trace class. The Hilbert–Schmidt product trace identity, kernel composition and nonnegativity justify
$$
\operatorname{Tr}U(T,0)=\int_{\mathbb R}K(T,0;x,x)\,dx.
$$
This applies although $U(T,0)$ need not be self-adjoint or a positive operator in the spectral sense. Its pointwise positive kernel gives a strictly positive trace.

## 5. Exact trace and elementary bounds

Define
$$
\gamma=\int_0^Tq(t)\,dt,\qquad \Omega=\int_0^T\omega(t)\,dt.
$$
Periodicity $q(T)=q(0)$ cancels the two endpoint weights on the kernel diagonal. As $b(T,0)=e^{-\gamma}<1$,
$$
\int_{\mathbb R}k(T,0;x,x)\,dx
=\frac1{1-e^{-\gamma}}.
$$
Hence
$$
\boxed{\operatorname{Tr}U(T,0)
=\frac{\exp[(\Omega-\gamma)/2]}{1-e^{-\gamma}}.}
\tag{2}
$$
For constant $\omega$, $q=\omega$, so (2) gives the usual normal-ordered result $1/(1-e^{-T\omega})$.

There is also the exact identity
$$
q+\frac{q'}{2q}-\omega=\frac{(q-\omega)^2}{2q}.
$$
Its periodic integral is
$$
\boxed{\gamma-\Omega
=\frac12\int_0^T\frac{(q-\omega)^2}{q}\,dt\ge0.}
\tag{3}
$$
Thus $\operatorname{Tr}U(T,0)\le (1-e^{-T\omega_*})^{-1}$.

If additionally $\omega\in H^1_{\rm per}$, put $w=q-\omega$. The equation
$w'+(q+\omega)w=-\omega'$, multiplied by $w$ and integrated periodically, gives
$$
\|w\|_2\le\frac{\|\omega'\|_2}{2\omega_*}.
$$
Combining this with (2)–(3) yields
$$
\boxed{\operatorname{Tr}U(T,0)
\ge \exp\left[-\frac{\|\omega'\|_2^2}{16\omega_*^3}\right].}
\tag{4}
$$
The $1/16$ constant agrees with the root proposal. This is uniform only over a class with common positive $\omega_*$ and a common derivative-energy bound. Arbitrarily rapid changes are not controlled by the pointwise frequency lower bound alone.

## 6. Separate finite-dimensional entropy-affinity check

This is an independent algebraic check of root's optional corollary. It makes no claim about the uninspected G4 path-law construction.

For normalized finite-dimensional density matrices $\rho,\sigma$, choose spectral bases with eigenvalues $p_i,q_j$, and set
$$
P_{ij}=p_i|\langle i|j\rangle|^2,\qquad
Q_{ij}=q_j|\langle i|j\rangle|^2.
$$
Both are probability laws. If $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, their relative entropy obeys
$$
D(P\Vert Q)=\operatorname{Tr}\rho(\log\rho-\log\sigma)
=D(\rho\Vert\sigma),
$$
and the affinity is
$$
A(\rho,\sigma)=\operatorname{Tr}\sqrt\rho\sqrt\sigma
=\sum_{ij}\sqrt{P_{ij}Q_{ij}}.
$$
Jensen under $P$ gives
$$
A=\mathbb E_P
e^{-\frac12\log(P/Q)}
\ge e^{-D(\rho\Vert\sigma)/2}.
\tag{5}
$$
Zero $P$ cells contribute zero. If support inclusion fails, $D=+\infty$ and the extended inequality is merely $A\ge0$.

For a specified probability law $\pi_T$ on such pairs, finite
$\mathbb E_{\pi_T}D\le W_T$ implies
$$
e^{-W_T/2}\le \bar A_T:=\mathbb E_{\pi_T}A\le1.
$$
If an independently justified exact identity represents the relevant trace as its reference trace times $\bar A_T$, then the associated two-period logarithmic defect obeys
$$
-W_T\le 2\log\bar A_T-\log\bar A_{2T}\le W_{2T}/2.
\tag{6}
$$
The hypothesis is an entropy budget under the actual specified tilted law. Finite-dimensional algebra alone does not supply that law or budget. Infinite-dimensional extensions require justified trace, support, entropy and averaging domains.

## 7. Explicit exclusions

The oscillator construction uses one canonical $L^2(\mathbb R)$, one deterministic frequency path and an explicit path-dependent scalar normal ordering. No gauge projection, changing retained-mode bundle, fermionic determinant, lattice Wilson measure or physical global-holonomy heat trace is identified. Finite tensor products can use (2) coordinatewise only when the claimed common-coordinate factorization has been established. Brownian physical paths are not asserted to lie in this $H^1$ class, and no averaged path lower bound follows without an additional measure argument.

The source/read-scope manifest accompanying this note records exactly the selected primary passages and retrieval failures. The broader A4 boundary/affinity audit is in the separate a4-boundary-affinity-review.md.
