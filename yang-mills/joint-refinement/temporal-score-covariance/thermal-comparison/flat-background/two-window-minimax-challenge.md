# B4 internal challenge: two-window minimax theorem

**Verdict: passes; no actual mathematical defect found.** This is a separate same-family analytic challenge by the graph/residual reviewer. The proof, both factorization certificates, finite-period realization and all-real-competitor argument were read and checked. No numerical search, test, control, production reading or proof assistant was used.

## Domain and endpoints

The upper bound does not require $N=n/k$ to be an integer. For each positive eigenvalue ratio $x\in(0,1)$, $x^{N-2}$ is well-defined for every real $N\ge7$. Its coefficient $x^{N-2}/(1+x^{N-2})$ lies between zero and its $N=7$ value, yielding the claimed endpoint interpolation. For the proposed positive weights the ordering identity gives $q_7\le q_N\le r$. No positivity assumption is used for competing weights.

The lattice interpretation requires positive integer $k,n$, while $n/k$ may be nonintegral. The source's unconditional second differences are available at integer lattice times for either parity. The conditional-half-slab representation requires the explicitly stated even $k,n$. Thus the certificate covers the broader unconditional domain and its half-slab subclass. An optional introductory sentence stating “$k,n$ are positive integers; $N=n/k$ need not be integral” would improve visibility, but its absence is not a mathematical defect.

The $x\downarrow0$ constraint is a limit through strictly positive two-state transfers. At $N\ge7$ the return polynomial vanishes in that limit, leaving $1-w_1$. It does not assign a nonzero contribution to a zero eigenvalue. The $x=t$, $N\to\infty$ constraint is a necessary limit of inequalities for finite thermal laws. A sequence of even $n$, with fixed even $k$, suffices. No vacuum substitution enters the uniform upper bound.

## Exact certificates and finite sharpness

Writing $g=\gamma$, $w_1=1-g$, $w_2=(1-g)^2/(4g)$, the coefficient identities

$$
t=1-\frac{w_1}{2w_2},
\qquad
w_2(1-t)^2=g
$$

give $r(x)=g-w_2x(x-t)^2$ exactly. Also
$(w_1-w_2)/g=-5-2\sqrt2$. Substitution in the exact $N=7$ ratio gives

$$
q_7(x)+g
=\frac{2g(x^2-yx+1)^2}{h(x)},
\quad y=2+1/\sqrt2,\quad
h(x)=(1+x^5)/(1+x)>0.
$$

At $x_-\in(0,1)$ satisfying $x_-+x_-^{-1}=y$, this is exactly $q_7(x_-)=-g$. The proposed kernel $K_q$ is strictly positive, reversible and positive definite for $q=x_-^{1/k}\in(0,1)$. Its eigenvalues are $1,q$, and the state observable $(1,-1)$ has zero actual thermal mean. Its covariance is $(q^j+q^{n-j})/(1+q^n)$, so the ratio is attained, not merely approached, at $n=7k$. Choosing even $k$ makes $n$ even and all required cuts available. The normalizing covariance at $R$ is positive.

## Finite trace, centering and zero normalizers

Finite positive thermal trace is sufficient for the spectral passage. For $0<\ell<n$, weighted AM-GM gives

$$
\lambda_i^{n-\ell}\lambda_j^\ell
\le(1-\ell/n)\lambda_i^n+(\ell/n)\lambda_j^n.
$$

For bounded self-adjoint $U$, summing against $|U_{ij}|^2$ yields

$$
\sum_{i,j}\lambda_i^{n-\ell}\lambda_j^\ell|U_{ij}|^2
\le\operatorname{Tr}(K^n)\|U\|^2.
$$

Cross sums are absolutely controlled by Cauchy–Schwarz. The finite-rank limit is therefore legitimate at all used lags, which lie strictly between zero and $n$. Zero eigenvalues contribute zero there. Positive equal-eigenvalue and centered diagonal contributions cancel in every temporal difference. They remain nonnegative in diagonal covariance normalizers and can be added after absolute-weight Cauchy–Schwarz. If such a normalizer is zero, the same domination makes the error zero; no division by a zero observable covariance is needed.

## All-real uniqueness

For any real competitor with constant $C\le g$, the three tested laws give

$$
\Delta_1\ge g-C\ge0,\qquad
\Delta_2\ge-\Delta_1/t,\qquad
\Delta_2\le-(y-1)\Delta_1.
$$

Since $y-1>1/t$, positive $\Delta_1$ is impossible. Then both bounds force $\Delta_2=0$, and the first constraint forces $C\ge g$. This proves the global lower bound and uniqueness among all fixed real weights. The argument does not assume a competitor has nonnegative weights or that the error form itself is positive.

## Source and scope record

The local proof was read in full at SHA256 c3b0d8d1261e22b0facb14c1a5e5db4b01d10f5f72d4c9af41f9412afaf3cb67 (9,741 bytes, 251 lines). The directly relevant exact-pin source [A4 WEIGHTED_WINDOW.md at 18fdb4f9ca89d257a190f554e08d38d0f901660b](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/18fdb4f9ca89d257a190f554e08d38d0f901660b/yang-mills/joint-refinement/continuum-interface/WEIGHTED_WINDOW.md) was read for the finite thermal setting, paired weights and conditional-cut interpretation; its Git blob is 56f5c32b5da496a1365e194515bd2b7b5497684b. Its fixed-weight theorem does not claim optimality over alternative weights.

The new theorem's sharpness is for the abstract real positive-transfer class, not the Wilson family. The challenge supplies no sampling, population-sign, volume-uniform or Yang–Mills conclusion. No external write or contact with inactive Z4 occurred.
