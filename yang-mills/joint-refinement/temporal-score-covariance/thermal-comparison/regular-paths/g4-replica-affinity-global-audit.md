# G4's finite-replica, weighted-overlap and compact-flux conclusions

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance. **Reviewer:** Director B4 root. **Date:** 28 November 2026, America/Vancouver; 29 November UTC.

**Exact source pin:** G4 PR59, **24c389f73e9715784e358b0af8b755a98c644e65**, [annealed/directors.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/24c389f73e9715784e358b0af8b755a98c644e65/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/directors.md) and [annealed/global.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/24c389f73e9715784e358b0af8b755a98c644e65/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/global.md). Both files were read in full. This supplements the separately delegated reflected-insertion audit. No referenced pilot, measurement array, witness program or old control was executed or read as evidence in this lane.

## 1. Finite replicas already give a two-period ratio comparison

Retain G4's finite-cutoff physical-space operators $A,L$, with nonnegative kernels and the prelimit estimate
$$
\|A-L\|_{2j}\le e_b\|A\|_{2j},\qquad 0\le e_b<1,
\tag{1}
$$
at the allowed replicated periods. Write $S_0=A^*A$, $S_1=L^*L$. The Schatten reverse triangle inequality gives
$$
\|L\|_{2j}\ge(1-e_b)\|A\|_{2j}.
$$
Raising to $2j$, and separately using the already established positive-path domination for the upper bound, yields
$$
(1-e_b)^{2j}\le
\frac{\operatorname{Tr}S_1^j}{\operatorname{Tr}S_0^j}\le1.
\tag{2}
$$
The same statement at $2j$ implies exactly
$$
\boxed{(1-e_b)^{4j}\le
\frac{\Gamma_j(S_1)}{\Gamma_j(S_0)}
\le(1-e_b)^{-4j}.}
\tag{3}
$$
The exponent is correct: two copies of the period-$j$ trace enter the numerator, and the period-$2j$ trace enters the denominator. G4 retains the restriction $2jb\ge4$ on the even torus. This is not an application of the rough-cell bound to a period-two torus. If the common error satisfies $j e_b\to0$, the ratio in (3) tends to one.

This absolute comparison of $\Gamma$ does not supply A4's relative comparison of $\sqrt\Gamma-1$ near a rank-one transfer. The two statements have different hypotheses and useful regimes.

### The spectral-threshold restriction is necessary for the stated inference

The absolute estimate $\|S_1-S_0\|\le2e_b\|A\|^2$ gives the relative form bound $1\pm2e_b/s$ only after compression to a subspace where $S_0\ge s\|A\|^2$. Removing $s$ is not justified by the absolute bound.

G4's exact two-state example verifies this. Let $P_\pm$ project onto $(1,\pm1)/\sqrt2$ and
$$
A=P_++aP_-,\qquad
L=(1-a)P_++a^2P_-,\qquad0<a<1/2.
$$
Both operators are positive definite and strictly entrywise positive. Entrywise $0<L\le A$, and the eigenvalues of $A-L$ are $a$ and $a-a^2$, so $\|A-L\|=a$. Moreover
$$
\frac{\|A-L\|_{2j}}{\|A\|_{2j}}
\le2^{1/(2j)}a.
$$
On the minus eigenvector the relative ratio of $L^*L$ to $A^*A$ is $a^2$. It tends to zero. This defeats the proposed full-space inference from these data in the general positive-transfer class; it leaves the actual Wilson pair open.

## 2. The global-mode overlap uses a weighted quantum affinity

Let $A_x,A_y$ be positive Hilbert–Schmidt operators on one Hilbert space, $z_x=\operatorname{Tr}A_x^2>0$, and $\rho_x=A_x^2/z_x$. Then
$$
\operatorname{Tr}(A_xA_y)
=\sqrt{z_xz_y}\,\mathcal A(\rho_x,\rho_y),\qquad
\mathcal A(\rho,\sigma)=\operatorname{Tr}\sqrt\rho\sqrt\sigma.
\tag{4}
$$
The product is trace class and its trace is real and nonnegative. Expanding the Hilbert–Schmidt square gives
$$
\mathcal A(\rho,\sigma)
=1-\tfrac12\|\sqrt\rho-\sqrt\sigma\|_2^2\in[0,1].
\tag{5}
$$
For a specified positive path measure $\nu(dx,dy)$ with
$0<Z^{\rm geom}:=\int\sqrt{z_xz_y}\,d\nu<\infty$, define
$$
d\widehat\nu
=\frac{\sqrt{z_xz_y}}{Z^{\rm geom}}\,d\nu.
$$
Then G4's precise integrated statement is
$$
\boxed{\frac{Z^{\rm sw}}{Z^{\rm geom}}
=\mathbb E_{\widehat\nu}\mathcal A
=1-\tfrac12\mathbb E_{\widehat\nu}
\|\sqrt{\rho_x}-\sqrt{\rho_y}\|_2^2.}
\tag{6}
$$
Thus the proposed upper bound $2(1-\delta)$ on that weighted mean square indeed gives the lower factor $\delta$. An unweighted expectation under $\nu$ is not interchangeable with (6).

The quantity in (4) is quantum affinity. The Uhlmann root fidelity is
$f(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1$.
For pure states with vector overlap magnitude $c$, $\mathcal A=c^2$ whereas $f=c$. The standard Petz and sandwiched order-$1/2$ divergences therefore differ: using natural logarithms,
$$
D^{\rm P}_{1/2}=-2\log\mathcal A,\qquad
\widetilde D_{1/2}=-2\log f.
$$
These definitions are checked against [Audenaert–Datta, arXiv:1310.7178v3, equations (5)–(8)](https://arxiv.org/html/1310.7178v3). G4's displayed formula already uses the correct square-root overlap. This is clarification of its mathematical object, not a claim that G4 substituted the other fidelity.

### A sufficient relative-entropy budget in a finite-dimensional domain

Here is one optional, stronger sufficient hypothesis for (6). For finite-dimensional density matrices, with the usual support convention, let
$$
D(\rho\Vert\sigma)=\operatorname{Tr}\rho(\log\rho-\log\sigma).
$$
Then
$$
\boxed{\mathcal A(\rho,\sigma)\ge e^{-D(\rho\Vert\sigma)/2}.}
\tag{7}
$$
For a self-contained proof, diagonalize $\rho=\sum_i p_i|i\rangle\langle i|$ and $\sigma=\sum_j q_j|j\rangle\langle j|$, and put
$$
P_{ij}=p_i|\langle i|j\rangle|^2,\qquad
Q_{ij}=q_j|\langle i|j\rangle|^2.
$$
Both are probability arrays, their classical affinity is $\mathcal A$, and direct summation gives
$D(P\Vert Q)=D(\rho\Vert\sigma)$.
If this relative entropy is finite, Jensen applied to $e^{-u/2}$ under $P$ proves (7); if it is infinite, the bound is zero and immediate. This proof does not replace an infinite-dimensional domain argument. An application to such states must separately justify the entropy and limiting identities.

If (7) applies to the states in (6) and
$\mathbb E_{\widehat\nu}D(\rho_x\Vert\rho_y)\le W<\infty$, a second Jensen step gives
$$
e^{-W/2}\le Z^{\rm sw}/Z^{\rm geom}\le1.
\tag{8}
$$
At two periods, write the respective factors as $g_T,g_{2T}$ and their budgets as $W_T,W_{2T}$. Pure algebra then gives
$$
-W_T\le2\log g_T-\log g_{2T}\le W_{2T}/2,
$$
and hence
$$
\frac{(Z^{\rm sw}(T))^2}{Z^{\rm sw}(2T)}
\le\frac{(Z^{\rm geom}(T))^2}{Z^{\rm geom}(2T)}e^{W_{2T}/2}.
\tag{9}
$$
The propagators, physical sectors, reference path measures and geometric tilts must be those induced at both periods by the same action. Neither (6) nor (9) supplies that construction or an estimate of $W$. The regular-path Gaussian theorem in [the companion note](regular-path-gaussian.md) proves a separate concrete derivative budget for a stipulated oscillator family; it does not establish this entropy budget for a physical path law.

## 3. The compact electric ring retains the global flux

G4's static compact $U(1)$ example has $L$ links, electric labels $n_i\in\mathbb Z$, static occupations $b_\pm\in\{0,1\}$ at sites $0,r$, and
$$
H=h\sum_i n_i^2+M(b_++b_-),\qquad h>0,\ M\ge0.
$$
Gauss' law forces $b_+=b_-$. The empty sector has all $n_i=n$; in the occupied pair sector, the $r$ links between the charges have $n+1$ and the remaining links have $n$. Completing the square gives
$$
h[r(n+1)^2+(L-r)n^2]
=hL(n+f)^2+hLf(1-f),\qquad f=r/L.
$$
With $u=thL$ and $\Theta_u(f)=\sum_{n\in\mathbb Z}e^{-u(n+f)^2}$, the exact full trace is therefore
$$
\boxed{Z(t)=\Theta_u(0)
+e^{-2tM-uf(1-f)}\Theta_u(f).}
\tag{10}
$$
At $2t$, the same $H$ doubles $tM$ and $u$. Freezing the global electric label at zero changes the trace and generally its inverse purity. This is an actual retained-sector calculation for the declared static compact model, not a fermionic or nonabelian trace identification.

The symmetry $f\leftrightarrow1-f$ follows from $n\mapsto-n-1$. Poisson summation gives $\Theta_u(f)\le\Theta_u(0)$ because every cosine is at most one and every Fourier coefficient is positive. Pairing $n$ with $-n$ gives
$$
\Theta_u(f)\ge e^{-uf^2}\Theta_u(0),
$$
with the smallest $|f|$ representative obtainable by integer translation. For $k+1>|f|$, the discarded two-sided tail obeys
$$
\sum_{|n|>k}e^{-u(n+f)^2}
\le\frac{2e^{-u(k+1-|f|)^2}}
{1-e^{-u[2(k+1-|f|)+1]}}.
$$
The denominator follows by bounding successive squared-distance increments below by $2(k+1-|f|)+1$. The sums converge absolutely. With fixed physical circumference $aL$, $h=g^2a/2$ and a fixed exactly representable rational separation fraction, $hL$ and $f$ stay fixed under the compatible refinements, so (10) has the stated exact mesh independence.

## 4. Disposition

The reviewed replica, affinity and compact-flux algebra passes at the exact pin. The positive two-state counterexample preserves the distinction between absolute and statewise relative comparison. The geometric weight in the overlap criterion is necessary. The compact ring retains its global sector at both periods.

The entropy inequality is a conditional finite-dimensional supplement with a direct proof. No overlap bound for the actual dynamical gauge background, no QED fermion trace construction, and no cutoff-uniform Yang–Mills gap estimate is inferred from these identities.
