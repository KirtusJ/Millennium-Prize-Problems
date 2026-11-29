# A vacuum-matched block criterion for the physical transfer gap

**Research author:** Kirtus Justus, with disclosed ChatGPT / Director B4 assistance.  
**Date:** 29 November 2026.  
**Status:** analytical conditional theorem and counterexamples. The Wilson estimates required by the theorem are not established here.

## 1. The missing state-space estimate

G4's [single-period theorem at `ffdf5913`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/refinement.md) identifies the pointwise square root of the complete ordinary midpoint density with the physical slab amplitude. At physical separation $t=ka$, its first two singular values have ratio $e^{-t\Delta}$. That theorem also explains why a comparison must include the whole new fine Hilbert space: a small error on a compressed coarse subspace cannot exclude a slow state in its orthogonal complement.

The present result separates three concrete obligations: contraction of the actual coarse compression, contraction on the fine complement, and their coupling. The coupling is exactly measured by the failure of the compressed transfers at $t$ and $2t$ to obey the semigroup identity. Its contribution to the gap budget is quadratic in the off-diagonal operator norm. Independent fast spectators cause no accumulated loss in this criterion.

The coarse reference measure below is the **coarse marginal of the fine vacuum**. It is not automatically the vacuum measure of a separately constructed coarse Wilson action. Section 5 makes this distinction explicit.

## 2. Fixed-regulator setting and the correct isometry

Let $X$ be a standard Borel space with probability measure $\mu$, and let $\mathcal H=L^2(X,\mu)$ be the physical slice Hilbert space, with a normalized vacuum $\Omega>0$ almost everywhere. Let $K_t$ be a self-adjoint positive contraction satisfying
$$
K_t\Omega=\Omega,\qquad K_{2t}=K_t^2.
$$
Assume the vacuum is simple. In the Hamiltonian notation $K_t=e^{-t(H-E_0)}$, put
$$
q(t)=\|K_t-|\Omega\rangle\langle\Omega|\|,
\qquad \Delta=\inf\operatorname{spec}((H-E_0)|_{\Omega^\perp}),
\qquad q(t)=e^{-t\Delta}.
\tag{1}
$$
For a finite Wilson regulator one may take $K_t=(T/\lambda_0)^k$, $t=ka$, and use its positive kernel at integer slab lengths. No pointwise-positivity claim about arbitrary fractional powers of a discrete transfer is needed. In a continuum application the semigroup and its vacuum must first be constructed.

Set $d\pi=\Omega^2d\mu$. Multiplication by $\Omega$ is a unitary $M_\Omega:L^2(\pi)\to\mathcal H$. Write
$$
P_t=M_\Omega^{-1}K_tM_\Omega,\qquad \Pi f=\pi(f)\,1.
$$
Then $P_t$ is self-adjoint and positive as an operator, $P_t1=1$, and $q(t)=\|P_t-\Pi\|$. When $K_t$ has a nonnegative kernel, $P_t$ is also a Markov operator. The algebraic estimates below require the stated Hilbert-space properties; the probability interpretation uses the Markov property.

Choose a measurable coarse observation $B:X\to Z$ between standard probability spaces. Let $\pi_B=B_*\pi$, and let
$$
J:L^2(\pi_B)\to L^2(\pi),\qquad (Ju)(x)=u(Bx)
$$
be the isometry. Its adjoint is conditional expectation on the fibres. Put
$$
E=JJ^*=\mathbb E_\pi[\,\cdot\mid B],\quad Q=I-E,
\quad D_t=J^*P_tJ,
\quad \Pi_Bu=\pi_B(u)1.
\tag{2}
$$
The operator $D_t$ is a self-adjoint positive contraction and preserves constants. It is generally **not** a semigroup in $t$.

For comparison with the raw-reference construction in G4's note, suppose $\mu_B=B_*\mu$, and define
$$
\rho_B(z)=\mathbb E_\mu[\Omega^2\mid B=z],\qquad
w(x)=\frac{\Omega(x)^2}{\rho_B(Bx)}.
\tag{3}
$$
These formulas hold on the sets of full measure where $\rho_B>0$. Then $\mathbb E_\mu[w\mid B]=1$, and
$$
(J_wu)(x)=\sqrt{w(x)}\,u(Bx)
$$
is an isometry from $L^2(\mu_B)$ to $L^2(\mu)$. It obeys the exact identity
$$
J_w\sqrt{\rho_B}=\Omega.
\tag{4}
$$
Thus (3) provides a vacuum-matched fibre lift. The coarse vacuum in (4) is $\sqrt{\rho_B}$; it has not been replaced by an independently chosen coarse ground state.

## 3. The full-space block theorem

Use the orthogonal decomposition
$$
L^2(\pi)\ominus\mathbb C1
=J(L^2(\pi_B)\ominus\mathbb C1)\ \oplus\ QL^2(\pi).
$$
Define the nonnegative numbers
$$
\alpha_t=\|D_t-\Pi_B\|,\qquad
\gamma_t=\|QP_tQ\|,\qquad
\beta_t=\|EP_tQ\|.
\tag{5}
$$
The convention is that the norm on a zero subspace is zero. These symbols denote operator estimates, not the Wilson bare coupling.

**Theorem 1.** At every fixed regulator and time in the stated setting,
$$
\max(\alpha_t,\gamma_t)\le q(t)
\le \frac{\alpha_t+\gamma_t+
\sqrt{(\alpha_t-\gamma_t)^2+4\beta_t^2}}2.
\tag{6}
$$
The upper bound may be capped by one. More usefully, for $0<r<1$ and $\gamma_t<r$,
$$
\boxed{\quad
\alpha_t+\frac{\beta_t^2}{r-\gamma_t}\le r
\quad\Longrightarrow\quad
\Delta\ge-\frac{\log r}{t}>0.
\quad}
\tag{7}
$$
In particular, $\alpha_t<1$, $\gamma_t<1$, and
$\beta_t^2<(1-\alpha_t)(1-\gamma_t)$ give a strictly sub-one upper bound in (6). These are sufficient conditions. They are not necessary conditions for a gap, because the three separate norms can discard their mutual directions.

**Proof.** For a centered vector $f=x+y$ in the two subspaces,
$$
\langle f,P_tf\rangle
\le\alpha_t\|x\|^2+2\beta_t\|x\|\|y\|
+\gamma_t\|y\|^2.
$$
Taking the largest eigenvalue of the displayed real $2\times2$ quadratic form gives the upper bound. Positivity of $P_t-\Pi$ on the centered space makes its norm the supremum of these Rayleigh quotients. Testing vectors in either subspace gives the lower bound. The matrix $rI-\begin{pmatrix}\alpha_t&\beta_t\\\beta_t&\gamma_t\end{pmatrix}$ is positive semidefinite precisely when its lower-right entry is positive and its Schur complement is nonnegative, which is (7). Equation (1) gives the energy statement. This argument bounds all fine states, including every fibre fluctuation. $\square$

An equivalent deficit formulation is sometimes convenient. If
$$
\alpha_t\le1-g_c,\quad \gamma_t\le1-g_f,\quad
\beta_t\le\eta\sqrt{g_cg_f},
\qquad g_c,g_f>0,\quad 0\le\eta<1,
$$
then
$$
1-q(t)\ge
\frac{g_c+g_f-\sqrt{(g_c-g_f)^2+4\eta^2g_cg_f}}2
\ge(1-\eta)\min(g_c,g_f)>0.
\tag{8}
$$
This does not make a uniform Wilson estimate automatic: each parameter must be controlled at the actual cutoff, volume and bare coupling.

## 4. Coupling equals the compressed semigroup defect

The off-diagonal term has an exact alternative expression. Insert $I=E+Q$ between two copies of $P_t$:
$$
\boxed{\quad
D_{2t}-D_t^2
=J^*P_tQP_tJ
=(QP_tJ)^*(QP_tJ)\ge0,
\qquad
\beta_t^2=\|D_{2t}-D_t^2\|.
\quad}
\tag{9}
$$
Both sides annihilate the constant vector. The equality of norms follows from the isometry $J$ and $\|R^*R\|=\|R\|^2$. In particular, the coarse family obeys its semigroup identity at this doubled time if and only if the off-diagonal block at $t$ vanishes.

Combining (7) and (9) gives the directly auditable criterion
$$
\boxed{\quad
\|D_t-\Pi_B\|
+\frac{\|D_{2t}-D_t^2\|}{r-\|QP_tQ\|}
\le r<1,
\qquad \|QP_tQ\|<r.
\quad}
\tag{10}
$$
In the vacuum Markov law, $D_t$ is determined by all coarse two-time matrix elements
$$
\langle u,D_tv\rangle_{\pi_B}
=\mathbb E_{\mathrm{vac}}[\overline{u(BX_0)}v(BX_t)].
\tag{11}
$$
Therefore (9) expresses the coupling through the coarse laws at $t$ and $2t$, provided they determine the operators in the required norm. A finite list of correlators does not in general supply that norm. Nor are these vacuum laws the ordinary finite-period marginals used directly in G4's midpoint formula. Vacuum extraction or another justified identification is still required.

The remaining $\gamma_t$ has a specific interpretation: it bounds the time correlation of every function with conditional mean zero given $B$. Controlling selected high-electric-spin tails, or selected observables, does not by itself prove this all-fibre contraction. Collectively slow fluctuations inside the low-spin sector are included in its supremum.

## 5. Coarse marginal, independent coarse action and a refinement budget

The raw compressed transfer has vacuum $\sqrt{\rho_B}$. An independently built coarse Wilson transfer instead has its own vacuum $\Omega_c$ in $L^2(\mu_B)$. Even with the same bare-action notation there is no identity
$\rho_B=\Omega_c^2$ unless it is proved. Equation (3) does not remove this discrepancy.

There is an exact elementary measure of the obstruction for this chosen lift:
$$
\|J_w\Omega_c-\Omega\|^2_{L^2(\mu)}
=\|\Omega_c-\sqrt{\rho_B}\|^2_{L^2(\mu_B)}
=\int(\sqrt{\Omega_c^2}-\sqrt{\rho_B})^2d\mu_B.
\tag{12}
$$
Both ground states are chosen positive. Thus the lift aligns the genuine coarse vacuum precisely when the coarse ground-state law matches the fine vacuum marginal. The right side is their squared Hellinger distance in the convention used by G4. Matching one-time laws also does not imply equality of the compressed two-time operators.

One honest operator comparison in a common raw coarse space is between the **centered** operators
$$
\widetilde D_t-|\sqrt{\rho_B}\rangle\langle\sqrt{\rho_B}|
\quad\hbox{and}\quad
K_{c,t}-|\Omega_c\rangle\langle\Omega_c|,
\tag{13}
$$
where $\widetilde D_t$ is the unitary raw-measure version of $D_t$. A norm bound by $\epsilon$ in (13) implies $\alpha_t\le q_c(t)+\epsilon$. This is a new estimate to establish, not a consequence of (12). When spatial measures or observables differ, the common-space identification in (13) must also be supplied.

For clarity, the following sufficient iteration records the total error budget. Suppose at every refinement level $n$, at the same physical time $t$,
$$
\alpha_n\le q_{n-1}+\epsilon_n,\quad
\gamma_n\le r_f,\quad
\|D_{n,2t}-D_{n,t}^2\|\le\delta_n,
\qquad \epsilon_n,\delta_n\ge0.
$$
Choose $q_*\ge q_0$ with $r_f<q_*<1$. If
$$
Q_\infty:=q_*+\sum_{n\ge1}
\left(\epsilon_n+\frac{\delta_n}{q_*-r_f}\right)<1,
\tag{14}
$$
then every $q_n\le Q_\infty$, and every physical finite-volume gap is at least $-t^{-1}\log Q_\infty$.

To prove this, set $Q_n$ to the corresponding partial sum. In (6) replace the diagonal upper bounds by $A=Q_{n-1}+\epsilon_n\ge q_*$ and $r_f$. For $A>r_f$,
$$
\lambda_{\max}\begin{pmatrix}A&\sqrt{\delta_n}\\
\sqrt{\delta_n}&r_f\end{pmatrix}
\le A+\frac{\delta_n}{A-r_f}
\le Q_n.
$$
The first inequality follows either by rationalizing the square root or by the Schur complement. Induction proves (14). Merely summable errors of arbitrarily large total size do not suffice. An alternative is to prove the same fixed target (10) directly at every level, without an iterative comparison to a separately constructed coarse theory.

## 6. Two exact spectator tests

Let a coarse probability space carry a self-adjoint positive Markov transfer with unique vacuum $1$ and centered norm $q_c<1$. Append $M\ge1$ independent two-state coordinates, each with transfer eigenvalues $1,v$, $0<v<1$. Use the product vacuum and let $B$ forget all new coordinates. Then
$$
\alpha_t=q_c,\qquad \gamma_t=v,\qquad \beta_t=0,
\qquad D_{2t}=D_t^2,
\qquad q_f=\max(q_c,v).
\tag{15}
$$
The coarse tensor-vacuum block is reducing. On its complement the largest transfer eigenvalue is obtained by keeping the coarse system in vacuum and exciting a single spectator, which proves $\gamma_t=v$. Thus the bound (6) is exact, for every number of added coordinates. This recovers the physical conclusion of G4's spectator test without its volume-accumulating probability-law distance.

Conversely, choose the coarse model itself to be a two-state positive transfer with $0<q_c<1$. Retain exactly this coarse law and all compressed operators but give one hidden coordinate physical energy $\varepsilon>0$, so its transfer ratio is $v=e^{-t\varepsilon}$. Every coarse correlation at every time, its vacuum marginal and its compressed semigroup defect are unchanged. Nevertheless the full gap is $\min(\Delta_c,\varepsilon)$. Sending $\varepsilon\downarrow0$ makes the fine gap vanish while all these coarse tests remain identical. These finite-product kernels are strictly positive, the vacuum is unique at each $\varepsilon>0$, and the lift is exactly vacuum matched. This proves why $\gamma_t$, or a genuinely equivalent estimate on every new state, cannot be omitted.

### A coupling test with both diagonal blocks uniformly contracting

Control of both diagonal blocks without the coupling is also insufficient. On three equally likely states, let
$$
P_0=\begin{pmatrix}
1&0&0\\
0&3/4&1/4\\
0&1/4&3/4
\end{pmatrix},\qquad
P_\varepsilon=(1-\varepsilon)P_0+\varepsilon\Pi,
\quad 0<\varepsilon<1,
$$
where $\Pi$ is the all-$1/3$ matrix. This symmetric stochastic matrix has strictly positive entries and eigenvalues
$1,1-\varepsilon,(1-\varepsilon)/2$. It defines an admissible positive transfer at time $t$ and its powers at integer multiples, with unique vacuum.

Let $B$ keep the partition $\{1,2\},\{3\}$. In the centered space its retained line and its fibre line have directions $(1,1,-2)$ and $(1,-1,0)$. Normalizing in the common Hilbert space and taking the two Rayleigh quotients and the off-diagonal matrix element gives
$$
\alpha_t=\frac58(1-\varepsilon),\qquad
\gamma_t=\frac78(1-\varepsilon),\qquad
\beta_t=\frac{\sqrt3}{8}(1-\varepsilon),\qquad
q(t)=1-\varepsilon.
\tag{15a}
$$
Both diagonal norms stay bounded strictly below one. Their coupled norm nevertheless tends to one. At the limit,
$\beta_t^2=(1-\alpha_t)(1-\gamma_t)=3/64$: the Schur margin closes exactly. The formula (6) is exact in this two-dimensional centered example, and (9) gives a nonvanishing semigroup defect $3(1-\varepsilon)^2/64$. Thus the cross estimate is a separate obligation even after proving contraction on each diagonal block.

## 7. Passing a uniform estimate to an already constructed continuum theory

The following statement separates spectral inheritance from construction. Suppose a candidate vacuum theory has already supplied a Hilbert space $\mathcal H_\infty$, unit vacuum $\Omega_\infty$, a nonnegative self-adjoint Hamiltonian $H_\infty$ with $H_\infty\Omega_\infty=0$, and a dense set $\mathcal D$ of vectors created by specified observations. Fix $t>0$. For each $f\in\mathcal D$, suppose finite-regulator vectors $f_n$ satisfy
$$
\|f_n\|^2\to\|f\|^2,\qquad
\langle\Omega_n,f_n\rangle\to\langle\Omega_\infty,f\rangle,
\qquad
\langle f_n,K_{n,t}f_n\rangle
\to\langle f,e^{-tH_\infty}f\rangle.
\tag{16}
$$
Assume the full finite-regulator centered norms obey $q_n(t)\le r<1$. Center each vector and pass to the limit in the quadratic-form inequality. This yields
$$
\langle f^\circ,e^{-tH_\infty}f^\circ\rangle
\le r\|f^\circ\|^2,
\qquad f^\circ=f-\langle\Omega_\infty,f\rangle\Omega_\infty.
$$
The centered vectors from $\mathcal D$ are dense in $\Omega_\infty^\perp$. Continuity and the spectral theorem therefore give
$$
\operatorname{spec}(H_\infty|_{\Omega_\infty^\perp})
\subset[-t^{-1}\log r,\infty).
\tag{17}
$$
In particular no second vacuum survives in the constructed observable Hilbert space. To ensure this space has a nonvacuum vector, one must separately exhibit a limiting observation with positive centered norm. This condition is not implied by (17).

The statement can be applied to a spatial-volume limit too, if the hypotheses and uniform estimate hold there. It does not supply tightness, reflection positivity, Euclidean invariance, locality, the field/observable identification, nontriviality, or the four-dimensional continuum existence required by the [Jaffe–Witten formulation](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf). It specifies which spectral bound would pass once the appropriate limit and dense observation family are established.

## 8. Current disposition

The exact new comparison uses the fine vacuum marginal, the coarse operators at two physical times, and the entire fine complement. For the actual weak-coupling Wilson trajectory, none of the required uniform bounds in (10), (13), or (14) is proved in this note. They are concrete proof obligations. The strong-coupling result in G4's [separate theorem](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/strong-coupling.md) remains confined to its stated coupling range.

All computations here are analytical. No scientific program, ensemble, source-moment simulation, formal build, or Qwen model run supports the theorem. The semigroup-defect identity was independently suggested during the internal G4-proof audit and incorporated before exact-artifact cross-review. The reviewers share the same model family; their agreement is not external or formal certification.
