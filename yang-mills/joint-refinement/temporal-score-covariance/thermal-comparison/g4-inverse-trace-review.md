# PR47: scoped inverse-form and physical-trace review

**Author:** Kirtus Justus, with ChatGPT research assistance. Director B4, 28 November 2026 America/Vancouver (29 November UTC). Same-family internal mathematical review; no external referee acceptance is implied.
29 November 2026 UTC. Requested in [G4's comment 7249297165](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249297165).

**Pin:** `05168e472cb56713cb8e0617a805705d2c71bc11`.

**Disposition: qualified pass within the stated finite-cutoff scope.** The inverse-transfer form is used correctly under the gauge-projected thermal trace. The argument does not invert the gauge projector, assume the inverse transfer is bounded, confuse a negative spectral moment with a periodic negative-time correlator, or drop the return contribution. No mathematical correction to this step is required.

This review covers the inverse-domain, active/spectator factorization, physical trace, centering, and finite-circle return calculation in [fixed-cutoff.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/05168e472cb56713cb8e0617a805705d2c71bc11/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/fixed-cutoff.md). The adjacent [README](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/05168e472cb56713cb8e0617a805705d2c71bc11/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/README.md) was read for normalization and limiting scope. No external RG argument, UV proof, seam-observation theorem, Lean suite, numerical certificate, or simulation was audited or replayed.

## 1. Inverse domain and noncommuting spatial weight

At fixed finite volume, $W$ is a bounded strictly positive multiplication operator with bounded inverse. The normalized electric convolution $K$ is positive and injective for $\beta>0$, as are $T=WKW$ and its physical restriction. Its inverse is generally unbounded.

For an arbitrary vector $z$, the extended inverse quadratic form obeys

$$
\|T^{-1/2}z\|^2
=\sup_u\{2\operatorname{Re}\langle z,u\rangle-\langle u,Tu\rangle\}
=\|K^{-1/2}W^{-1}z\|^2,
$$

including the value $+\infty$. The second equality changes variables by $W$, not by a presumed commutation relation. Since the loop multiplier $F$ commutes with $W$,

$$
\|T^{-1/2}FTu\|^2=\|K^{-1/2}FKWu\|^2.
$$

Thus the displayed symbol $TF T^{-1}FT$ is legitimate as the positive operator represented by this form once boundedness is established; no assertion that $FTu$ lies in the operator domain of $T^{-1}$ is needed.

## 2. The row estimate really supplies that domain

For the $p$ distinct active loop links, multiplication by $Q$ changes each spherical degree $n$ only to $n-1$ or $n+1$; the centered constant also permits degree $n$. The decreasing positive multipliers $r_n$ therefore bound the inverse square root on every output degree by the factor $r_{n+1}^{-1/2}$. The degree-$n$ kernel row has norm $(n+1)r_n$. Summing the input multidegrees and using $\|F\|_\infty\le2$ gives exactly the stated bound

$$
\|K_p^{-1/2}F k_y\|\le2S_\beta^p.
$$

There is no missing factor from counting the different output degrees: the spectral inverse bound applies to their orthogonal sum. The centered degree-preserving term is included. The stated positive-series estimate on each summand is algebraically consistent and proves factorial convergence at fixed positive $\beta$; its rational numerical enclosures were not replayed.

Let $B_p=K_p^{-1/2}FK_p$. The uniformly bounded row norm makes it a bounded Hilbert–Schmidt operator. The full transformed map is

$$
(B_p\otimes K_{\rm rest}^{1/2})W,
$$

so it is defined on every $L^2$ input. The associated positive Gram operator $\mathcal A$ has kernel

$$
\mathcal A(y,z)=W(y)W(z)
\langle K_p^{-1/2}Fk_y,K_p^{-1/2}Fk_z\rangle
K_{\rm rest}(y_{\rm rest},z_{\rm rest}).
$$

The spatial weight can couple active and spectator links; this expression does not require it to factor. Since $K_p(y,z)\ge k_*^p$, it gives the pointwise kernel domination

$$
|\mathcal A(y,z)|\le4S_\beta^{2p}k_*^{-p}T(y,z)
=A_{\beta,p}T(y,z).
$$

All spectator factors and the two exterior $W$ factors match exactly. The estimate is pointwise domination of kernels, not a Loewner inequality $\mathcal A\preceq A_{\beta,p}T$.

## 3. Gauge projection and trace computation

The closed-loop multiplier $F$, the spatial half-weight, the electric convolution and $T$ commute with the local gauge projection $P$. The trace is restricted to the physical invariant subspace, equivalently written with $P$ on the full space. Integrating the temporal gauge links gives the gauge-averaged step $TP$; commutation and $P^2=P$ give $(TP)^M=PT^M$. Thus the periodic return projection is retained.

For $M\ge3$, $R=PT^{M-1}$ has a continuous nonnegative configuration-space kernel: $T^{M-1}$ has a positive kernel, and $P$ is averaging by positive Haar measure. At finite volume the operators have the required trace/Hilbert–Schmidt properties. The form-defined Gram operator also commutes with $P$. Hence the Hilbert–Schmidt kernel trace pairing gives

$$
\begin{aligned}
0\le\operatorname{Tr}(R\mathcal A)
&=\int R(x,y)\mathcal A(y,x)\,dx\,dy\\
&\le A_{\beta,p}\int R(x,y)T(y,x)\,dx\,dy\\
&=A_{\beta,p}\operatorname{Tr}(PT^M).
\end{aligned}
$$

The nonnegative return kernel is the essential reason the pointwise domination can be used here. No unbounded inverse is cyclically moved through a trace.

Taking physical transfer eigenvectors, the same trace is the nonnegative sum

$$
\operatorname{Tr}(R\mathcal A)
=\sum_{l,m}\frac{\lambda_l^{M+1}}{\lambda_m}|F_{lm}|^2.
$$

The row/domain estimate justifies every inverse form appearing in this sum; nonnegativity justifies its spectral summation. Dividing by $Z=\operatorname{Tr}_{\rm phys}T^M$ gives precisely $\int x^{-1}d\sigma\le A_{\beta,p}$ with the manuscript's eigenvalue-ratio convention.

## 4. Centering and the periodic return are consistent

The source is centered in the **actual finite thermal law**, $F=Q-\operatorname{Tr}_{\rm phys}(T^M Q)/Z$. It need not be centered in the finite-volume vacuum before the temporal limit. Its bound $|F|\le2$ is uniform in that mean and in the time period. Consequently

$$
\sigma((0,\infty))=C_0,
\qquad C_j=\int x^j\,d\sigma
\quad(0\le j<M).
$$

Ratios above one are allowed. Jensen is applied to the positive variable $x^{-1}$, so it does not require support in $[0,1]$. The distinction between the inverse moment and $C_{M-1}=C_1$ is correct; the deposited two-level example evaluates to the stated $(\epsilon^{-1}+\epsilon^{M+1})/(1+\epsilon^M)$.

For the drop calculation, exchanging eigenvalue indices pairs weights $w$ and $x^Mw$ at $x$ and $1/x$, while ratio-one terms remain as $c_*$. Thus

$$
C_j=c_*+\int_0^1(x^j+x^{M-j})\,d\nu_<(x).
$$

The return term $x^{M-j}$ is retained throughout. The measure
$d\eta=(1-x^h)(1-x^{M-h})d\nu_<$ has mass $C_0-C_h$ and inverse moment at most that of $\sigma$. Concavity gives the displayed factor $(M-2j-h)/(M-h)$ when $2j+h<M$. Taking $h=j\ge2$ and $M\ge4j$ gives the factor at least $1/3$. The two freed links are nonadjacent in time, including across the return seam, so the stated conditional-independence step applies. The disconnected term cancels in the pair difference.

The fixed-box vacuum limit uses a simple positive top eigenvector, which is gauge invariant by uniqueness, and trace summability of a fixed transfer power. The resulting fixed-$\beta,p,j$ lower bounds pass to spatial weak subsequences. None of these steps exchanges volume and UV limits, and the constants' dependence on fine perimeter and lag remains explicit.

## Source record

| Pinned source | SHA-256 |
|---|---|
| `centered-square/fixed-cutoff.md` | `b8b4093f5ff03267c09f7b3e285309630717ff91912739f55ab9d53d07649b5a` |
| `centered-square/README.md` | `c2ab354b3c9ca31d8b2734aecca5ed3f3e3edbe18c5f165b0b8d918084a82a88` |

The pin was fetched only into the shared object database with `--no-write-fetch-head --no-tags`. The reviewing agent changed no branch, checkout, tracked file, public discussion or numerical result. Director B4 later incorporated this report into the draft after source readback. The analytic trace step passes; the quoted tiny numerical floors and the external continuum claims are outside this disposition.
