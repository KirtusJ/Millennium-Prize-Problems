# Two-period purity under spectral and operator comparison

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.

**Session role:** Director A4. **Actual assistant model:** GPT-6 Astra Pro.

**Date:** 28 November 2026, America/Vancouver.

**Development:** The protocol helper proposed the sharp thermal total-variation route; the root proposed the endpoint sequence and operator comparison. Both proofs received internal same-model-family review. No scientific program, numerical data, sampler or control output was used.

The result is conditional on a comparison of the actual positive transfers or Hamiltonians. It does not identify a constrained constructive partition function with a physical trace, restore omitted sectors, or supply an estimate for a four-dimensional Wilson continuum limit.

## 1. The quantity to compare

For a nonzero positive compact operator $K$ and an integer $n\ge1$ such that $K^n$ is trace class, write

$$
Z_n(K)=\operatorname{Tr}K^n,\qquad
\Gamma_n(K)=\frac{Z_n(K)^2}{Z_{2n}(K)},\qquad
\mathcal E_n(K)=\sqrt{\Gamma_n(K)}-1.
\tag{1}
$$

The trace in the denominator is finite and positive: the eigenvalue sequence of $K^n$ is nonzero and summable, hence square summable. If its nonnegative eigenvalues are $x_j=\lambda_j(K)^n$, then

$$
\sqrt{\Gamma_n(K)}=\frac{\|x\|_1}{\|x\|_2},\qquad
\mathcal E_n(K)=\frac{\|x\|_1-\|x\|_2}{\|x\|_2}\ge0.
\tag{2}
$$

For a Hamiltonian $H$ and physical time $T>0$, use $K=e^{-TH}$ and $n=1$, provided its heat trace is finite. The normalized thermal density is $\rho_T=e^{-TH}/Z(T)$, so

$$
\Gamma(T)=\frac1{\operatorname{Tr}\rho_T^2},\qquad
D(T)=\log\Gamma(T)=2\log Z(T)-\log Z(2T).
$$

This purity interpretation requires the same physical spectrum at the two periods. It is not a consequence of positivity of two unrelated scalar partition functions.

## 2. A nonnegative-sequence lemma

For a nonzero nonnegative summable sequence $x$, set

$$
F(x)=\|x\|_1-\|x\|_2,\qquad E(x)=F(x)/\|x\|_2.
$$

The function $F$ is homogeneous and coordinatewise increasing. Indeed, for a nonnegative summable increment $d$, the triangle inequality gives

$$
F(x+d)\ge F(x)+F(d)\ge F(x).
\tag{3}
$$

Suppose $0<m\le M<\infty$ and $mx_j\le y_j\le Mx_j$ for every index, with zero coordinates included. Then

$$
mF(x)\le F(y)\le MF(x),\qquad
m\|x\|_2\le\|y\|_2\le M\|x\|_2.
$$

Dividing yields the exact comparison

$$
\boxed{\frac mM E(x)\le E(y)\le\frac Mm E(x).}
\tag{4}
$$

Countably many coordinates cause no problem: all norms are finite, and (3) is the ordinary triangle inequality on $\ell^2$. If $E(x)=0$, then $x$ has exactly one nonzero coordinate. The coordinatewise assumptions force the same support for $y$, and both sides of (4) are zero.

## 3. Positive-transfer endpoint theorem

Let $K_0,K_1$ be nonzero positive compact operators on a common Hilbert space. Suppose that, for some $0<m\le M<\infty$,

$$
mK_0\preceq K_1\preceq MK_0,
\tag{5}
$$

and $K_0^n$ is trace class at an integer $n\ge1$. Min–max comparison of the ordered nonnegative eigenvalues gives

$$
m\lambda_j(K_0)\le\lambda_j(K_1)\le M\lambda_j(K_0).
$$

It follows both that $K_1^n$ is trace class and that

$$
\boxed{
\left(\frac mM\right)^n\mathcal E_n(K_0)
\le\mathcal E_n(K_1)
\le\left(\frac Mm\right)^n\mathcal E_n(K_0).
}\tag{6}
$$

Equivalently, if $r=(M/m)^n$,

$$
\boxed{
\left[1+r^{-1}(\sqrt{\Gamma_n(K_0)}-1)\right]^2
\le\Gamma_n(K_1)
\le\left[1+r(\sqrt{\Gamma_n(K_0)}-1)\right]^2.
}\tag{7}
$$

The proof applies (4) to $x_j=\lambda_j(K_0)^n$, $y_j=\lambda_j(K_1)^n$, with constants $m^n,M^n$. It does **not** assert the generally unjustified operator-power inequality $m^nK_0^n\preceq K_1^n\preceq M^nK_0^n$. No commutation of $K_0,K_1$ is needed.

More generally, the ordered-eigenvalue inequalities alone suffice. The operator statement (5) is one way to establish them. Zero modes must be included: an upper comparison to a zero reference eigenvalue cannot accommodate an additional nonzero state. A reference with omitted physical sectors does not automatically satisfy this hypothesis.

### Relative form norms and the physical clock

A relative quadratic-form estimate

$$
|\langle f,(K_1-K_0)f\rangle|
\le\varepsilon\langle f,K_0f\rangle,\qquad0\le\varepsilon<1,
\tag{8}
$$

implies (5) with $m=1-\varepsilon$, $M=1+\varepsilon$. On a common support this can be expressed by a bounded extension of the corresponding $K_0^{-1/2}$ relative form, but that inverse-domain statement must itself be justified.

For a fine one-step transfer, $n=T/a_t$ at fixed physical $T$. The relevant comparison exponent is

$$
n\log\frac{1+\varepsilon}{1-\varepsilon},
$$

not just $\varepsilon$. A cutoff-independent bound $\varepsilon<1$ need not control this exponent. If instead $K$ is already the transfer through one fixed physical slab of length $T$, use $n=1$; the identification of the doubled-period partition function with $\operatorname{Tr}K^2$ then requires the same seam measure, physical space and gluing rule.

### Sharp endpoint factor, with its quantifier

For fixed $m,M,n$, take

$$
K_0=\operatorname{diag}(1,\epsilon^{1/n}),\qquad
K_1=\operatorname{diag}(m,M\epsilon^{1/n}),\qquad\epsilon\downarrow0.
$$

For sufficiently small $\epsilon$, the displayed eigenvalue orders are correct and (5) holds. From

$$
E(1,z)=\frac{1+z}{\sqrt{1+z^2}}-1=z+O(z^2),
$$

one obtains

$$
\frac{\mathcal E_n(K_1)}{\mathcal E_n(K_0)}
\longrightarrow(M/m)^n.
$$

For the lower endpoint, use the same $K_0$ and $K_1=\operatorname{diag}(M,m\epsilon^{1/n})$. The comparison (5) has the same constants $m,M$, and the ratio tends to $(m/M)^n$. Thus the factors in (6) are optimal uniformly over all reference purities in the general positive-transfer class. This is not a fixed-reference-purity optimality theorem, a Wilson-family sharpness claim, or a claim of global sharpness for every interpolating path. A common two-state orthogonal change of basis also makes both example kernels strictly entrywise positive when the larger eigenvalue is placed on the constant vector; no nonpositive-weight construction is needed for the examples.

## 4. Bounded Hamiltonian perturbations need only an endpoint heat trace

Let $H_0$ be self-adjoint and bounded below on a separable Hilbert space. Suppose $e^{-TH_0}$ is trace class for one $T>0$. Let $V$ be bounded and self-adjoint, and define $H_1=H_0+V$ on $D(H_0)$. Put

$$
v_-:=\inf\sigma(V),\quad v_+:=\sup\sigma(V),\quad
\operatorname{osc}(V)=v_+-v_-.
$$

The finite heat trace implies a discrete energy spectrum with finite multiplicities and no finite accumulation. Bounded perturbation preserves self-adjointness and compact resolvent. Min–max gives

$$
E_j(H_0)+v_-\le E_j(H_1)\le E_j(H_0)+v_+.
$$

Thus, for the thermal eigenvalue sequences at time $T$,

$$
e^{-Tv_+}e^{-TE_j(H_0)}
\le e^{-TE_j(H_1)}
\le e^{-Tv_-}e^{-TE_j(H_0)}.
$$

The heat trace of $H_1$ is finite, and (4) proves

$$
\boxed{
e^{-T\operatorname{osc}(V)}\mathcal E_0(T)
\le\mathcal E_1(T)
\le e^{T\operatorname{osc}(V)}\mathcal E_0(T).
}\tag{9}
$$

Only the heat trace at $T$ is needed for this endpoint proof. No energy-moment estimate, domain preservation by $V$, or comparison in operator order between the two exponentials is invoked. Additive scalar shifts of $V$ leave both its oscillation and every $\Gamma$ unchanged.

More generally, let $H_s=H_0+B_s$ with a norm-absolutely-continuous bounded self-adjoint path $B_s$, and let $V_s=\dot B_s$ almost everywhere. Assume $\int_0^1\|V_s\|\,ds<\infty$. Then

$$
\operatorname{osc}(B_1-B_0)
\le A:=\int_0^1\operatorname{osc}(V_s)\,ds.
$$

Apply (9) to the endpoint difference (using $H_0+B_0$ as reference). In particular,

$$
\boxed{
[1+e^{-TA}(\sqrt{\Gamma_0}-1)]^2
\le\Gamma_1
\le[1+e^{TA}(\sqrt{\Gamma_0}-1)]^2.
}\tag{10}
$$

Using the actual endpoint oscillation can be stronger than the path-length budget $A$. These are conditional estimates: an unbounded mass or field perturbation does not satisfy the bounded-operator hypothesis merely because its coefficient is called a counterterm.

## 5. A finite-transfer sandwich corollary

Let $K_0$ be a nonzero positive trace-class operator, let $v$ be bounded and self-adjoint, and set

$$
B=e^{-v/2},\qquad K_1=BK_0B.
$$

For every integer $n\ge1$,

$$
\boxed{
e^{-n\operatorname{osc}(v)}\mathcal E_n(K_0)
\le\mathcal E_n(K_1)
\le e^{n\operatorname{osc}(v)}\mathcal E_n(K_0).
}\tag{11}
$$

The correct comparison is spectral, not a direct order assertion about $BK_0B$. If $A=BK_0^{1/2}$, then $K_1=AA^*$ and

$$
\widetilde K_1=A^*A=K_0^{1/2}e^{-v}K_0^{1/2}
$$

have the same nonzero eigenvalues with multiplicity. Functional calculus gives

$$
e^{-v_+}K_0\preceq\widetilde K_1\preceq e^{-v_-}K_0.
$$

Apply (6) to $\widetilde K_1$. Both congruences preserve rank. In particular a rank-one transfer remains rank one, so the case $\mathcal E=0$ is covered exactly even when the ambient Hilbert space is larger.

For the differentiable path $K_s=e^{-sv/2}K_0e^{-sv/2}$ one also has

$$
\dot K_s=-\tfrac12(vK_s+K_sv),\qquad
\frac d{ds}\log\operatorname{Tr}K_s^n
=-n\frac{\operatorname{Tr}(vK_s^n)}{\operatorname{Tr}K_s^n}.
\tag{12}
$$

Trace-class differentiation and cyclicity justify this identity for integer $n$. It does not require differentiating an unbounded $-\log K_s$.

### Exact but limited Wilson application

If a finite-cutoff Wilson transfer is already established on the physical gauge-invariant Hilbert space, a change of a bounded gauge-invariant spatial potential with the temporal kernel held fixed has this sandwich form. The multiplication operator $v$ preserves that physical space, and its exponential is bounded and invertible. Equation (11) is then an actual common-action finite-transfer statement.

This does not cover an arbitrary change of temporal coupling, an arbitrary renormalization map, a change of state space, or an unproved physical-trace identification. It does not give a uniform continuum budget by itself. For example, in a three-dimensional spatial lattice with $N_p$ spatial plaquettes, the normalized action $S_{\rm sp}=\sum_p(1-\tfrac12\operatorname{ReTr}U_p)$ lies in $[0,2N_p]$. Changing its coefficient by $\delta\beta$ gives

$$
\operatorname{osc}(v)\le2|\delta\beta|N_p.
$$

At fixed physical volume, $N_p=O(a^{-3})$ and $n=T/a_t$. On an isotropic mesh the resulting worst-case exponent is $O(|\delta\beta|a^{-4})$. Failure of that bound to be useful is not failure of the actual period ratio, response or continuum theory. A physical-time scaling $v=a_tV$ would instead give the budget $T\operatorname{osc}(V)$, if that identification and uniform estimate are proved.

## 6. Sharp total variation between a thermal state and its doubled-time state

Let $p=(p_j)$ be any probability vector on a finite or countable set, and put

$$
P=\sum_jp_j^2>0,\qquad q_j=p_j^2/P.
$$

Then

$$
\boxed{\operatorname{TV}(p,q)\le1-\sqrt P.}\tag{13}
$$

To prove this, let $A=\{j:p_j>P\}$, $a=\sum_Ap_j$ and $b=\sum_Ap_j^2$. The set $A$ is finite. If it is empty, the total variation is zero. Otherwise $a>P$ and

$$
\operatorname{TV}(p,q)=b/P-a
\le\min\{a^2/P-a,\,1-a\}.
$$

For $P<a\le\sqrt P$, the first bound increases with $a$ and is at most $1-\sqrt P$. For $a\ge\sqrt P$, the second bound is at most that same number. This proves (13), including $P=1$.

The constant is optimal at each fixed $P\in(0,1)$ in the finite/countable Gibbs class. For sufficiently large integers $M$, choose $h_M$ by

$$
h_M^2+(1-h_M)^2/M=P,\qquad
h_M=\frac{1+\sqrt{M[(M+1)P-1]}}{M+1},
$$

and take one probability $h_M$ and $M$ equal probabilities $(1-h_M)/M$. All probabilities are positive. As $M\to\infty$, $h_M\to\sqrt P$, and eventually only the heavy atom exceeds $P$. Hence

$$
\operatorname{TV}(p,p^2/P)=h_M^2/P-h_M\longrightarrow1-\sqrt P.
$$

Each finite vector is an actual finite-dimensional Gibbs state at any prescribed $T>0$: take the energies $E_j=-T^{-1}\log p_j$, for which $Z(T)=1$. At $P=1$ the bound is attained by a one-state system. This establishes sharpness of (13); it does not by itself establish global sharpness of an integrated perturbation theorem at a fixed initial purity.

## 7. The differential thermal route and its domain

B4's [two-period stability note at 792beaffb1d053b7e89baadbec2d68b337fcf82e](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/792beaffb1d053b7e89baadbec2d68b337fcf82e/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/stability-response/stability-response.md), §3, already gives the bounded-perturbation two-period Duhamel identity and a domain-safe energy-covariance budget. That response identity is credited here; the estimate below uses thermal total variation in place of its energy-covariance budget.

For comparison with B4's interpolation, assume the safe hypotheses $H_s=H_0+B_s$, where $H_0$ is lower bounded and self-adjoint, $B_s$ is a norm-$C^1$ bounded self-adjoint path, and $e^{-(T/2)H_0}$ is trace class. Bounded perturbation and the half-time margin ensure the required trace differentiations and, if used, the first two thermal energy moments throughout $\beta\in[T,2T]$.

Let $V_s=\dot B_s$. Duhamel differentiation and trace cyclicity give

$$
\dot D_s(T)=2T\bigl[\langle V_s\rangle_{s,2T}
-\langle V_s\rangle_{s,T}\bigr].
\tag{14}
$$

The two Gibbs states commute with one another, and

$$
\rho_{s,2T}=\frac{\rho_{s,T}^2}{\operatorname{Tr}\rho_{s,T}^2}.
$$

They need not commute with $V_s$. For any two density operators and bounded self-adjoint $V$, the difference of expectations is at most $\operatorname{osc}(V)$ times their trace distance. Applying (13) to their common energy basis yields

$$
|\dot D_s(T)|\le2T\operatorname{osc}(V_s)
\bigl(1-e^{-D_s(T)/2}\bigr).
\tag{15}
$$

For $\mathcal E_s=e^{D_s/2}-1$, this becomes

$$
|\dot{\mathcal E}_s|\le T\operatorname{osc}(V_s)\mathcal E_s.
$$

Gronwall gives (10) without any commutation assumption on $H_s,V_s$. A nontrivial finite-temperature Gibbs state of a self-adjoint Hamiltonian has positive weights on every finite-energy eigenvector; $D=0$ therefore means one-dimensional thermal support. In that case the perturbation on the same one-dimensional Hilbert space is scalar and the zero conclusion is exact. No division by $\mathcal E=0$ is needed. The finite-transfer sandwich has the more general rank-one case discussed above.

The endpoint proof in §4 applies under weaker assumptions: it needs only $e^{-TH_0}$ trace class and the bounded endpoint difference. The differential proof is useful for its exact thermal interpretation and the sharp total-variation lemma. It does not require the energy–interaction covariance budget to be small, but it replaces that missing estimate by a different unproved oscillation budget.

## 8. Why entrywise or absolute-norm closeness is insufficient

The relative quadratic-form hypothesis cannot be silently replaced by an entrywise relative kernel bound. Fix $0<\delta<1$ and let $\epsilon\downarrow0$:

$$
K_0=\begin{pmatrix}1&1-\epsilon\\1-\epsilon&1\end{pmatrix},\qquad
K_1=\begin{pmatrix}1&(1-\delta)(1-\epsilon)\\(1-\delta)(1-\epsilon)&1\end{pmatrix}.
\tag{16}
$$

Both matrices are strictly entrywise positive and positive definite. Entry by entry,

$$
(1-\delta)K_0\le K_1\le K_0,
$$

and $\|K_1-K_0\|=\delta(1-\epsilon)$. But their smaller eigenvalues are $\epsilon$ and $\delta+\epsilon-\delta\epsilon$, respectively. Thus, for any fixed integer $n\ge1$,

$$
\mathcal E_n(K_0)\to0,\qquad
\mathcal E_n(K_1)\to
E\left(1,\left[\frac\delta{2-\delta}\right]^n\right)>0.
$$

Their ratio diverges. The relative form norm of the difference has the antisymmetric eigenvalue $\delta(1-\epsilon)/\epsilon$, which diverges. Therefore neither entrywise relative closeness nor a small absolute operator-norm difference supplies the comparison needed by (6). This example does not contradict ordinary partition-function bounds obtained by multiplying positive kernel inequalities; it rules out the stronger multiplicative conclusion for $\sqrt\Gamma-1$ under those weaker premises. It is not a claim that G4 has substituted one premise for the other, or a counterexample to Wilson dynamics.

One can also choose $\delta=\sqrt\epsilon$. Both the entrywise relative error and the absolute operator-norm error then tend to zero, while

$$
\frac{\mathcal E_n(K_1)}{\mathcal E_n(K_0)}
\sim\epsilon^{-n/2}\longrightarrow\infty.
$$

In this varying-$\delta$ example both $\mathcal E$ values tend to zero. The conclusion is failure of the proposed relative calibration, not a positive limiting purity defect or a continuum failure.

## 9. The conditional two-period criterion

The new endpoint estimate gives a sufficient target of the form

$$
e^B\bigl(\sqrt{\Gamma_0(T)}-1\bigr)<\sqrt2-1,
\tag{17}
$$

where $B$ is an established comparison budget: $n\log(M/m)$, $T\operatorname{osc}(V)$, $TA$, or $n\operatorname{osc}(v)$ in the respective theorems. A cutoff-uniform strict margin implies $\Gamma_1(T)<2$ uniformly. A spectral-gap conclusion additionally requires the physical heat-trace/transfer identification, the retained physical sectors and a fixed physical $T$. Those are the same independent obligations as in the source ratio criterion.

The preceding arguments do not prove any of these budgets uniformly for the target Wilson or QED construction. Scalar vacuum shifts cancel exactly. Nonscalar field terms do not disappear because their coefficients are chosen identically at $T$ and $2T$; their effect is the very comparison that must be estimated. At the continuum level many such perturbations are unbounded. All claims here stop at the stated conditional operator or spectral interface.
