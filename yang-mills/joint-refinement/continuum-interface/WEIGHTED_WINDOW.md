# A weighted two-window error bound

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. **Session role:** Director A4. **Date:** 28 November 2026, America/Vancouver.

The weights and sharp constant were proposed by Director A4 and checked by internal reviewers from the same model family. No control, sampler, numerical program or proof assistant was run. This is an analytical manuscript check, not external certification.

## Setting and statement

Use the real positive physical transfer and actual periodic thermal law of G4's [bridge-window.md at 76ccd41e237540a0628f26c1cd10ac06e7aedce8](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/76ccd41e237540a0628f26c1cd10ac06e7aedce8/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/blocked-graph/bridge-window.md). Let the finite thermal period be $T=na$, let $R=ka$, and put $N=T/R=n/k\ge7$. Use bounded real slice observables and their actual thermal centering. The transfer has a finite nonzero thermal trace; the finite-cutoff Wilson setting supplies the requisite positive transfer and slab disintegration.

Write

$$
D_j(U,V)=C_{UV}(jR)-C_{UV}((j+1)R),\qquad B_l=D_l-D_{l+1}.
$$

Put $c_*=(10+7\sqrt7)/243$. Then the signed bilinear remainder satisfies

$$
\boxed{\left|D_1(U,V)-B_1(U,V)-\frac32B_2(U,V)\right|
\le c_*\sqrt{C_{UU}(R)C_{VV}(R)}
\le\frac18\sqrt{C_{UU}(R)C_{VV}(R)}.}\tag{1}
$$

For even $k$ and an even number $n$ of temporal slices, all half-time cuts are lattice slices. With $\mathcal S$ the two full spatial seams at $0,T/2$,

$$
B_l(U,V)=\mathbb E[Y_l(U)Y_l(V)],\qquad
Y_l(U)=\mathbb E[U_{(l+2)R/2}-U_{lR/2}\mid\mathcal S].
$$

Thus (1) uses the same two conditional increments as the unweighted $p=2$ window. The latest correlation in their expansion is at $4R$; the latest insertion inside either reflected half is at $2R$. For odd $k$, (1) still applies to the unconditional integer-time second differences $B_1,B_2$; it does not furnish the unavailable half-time replica construction as written.

## Proof with the thermal return retained

The identity

$$
D_1-B_1-\frac32B_2=\frac32D_3-\frac12D_2\tag{2}
$$

is exact. For a pair of positive transfer eigenvalues $\lambda_i\ge\lambda_j>0$, set $x=(\lambda_j/\lambda_i)^k\in(0,1)$. Degenerate eigenvalues have zero difference weight and can be omitted. The weight in $D_j$ is

$$
\lambda_i^n x^j(1-x)(1-x^{N-2j-1}),
$$

whereas the corresponding positive weight in $C(R)$ is $\lambda_i^n(x+x^{N-1})$. Dividing the weight of (2) by the latter gives

$$
q_N(x)=\frac{r(x)+x^{N-2}r(1/x)}{1+x^{N-2}},\qquad
r(x)=\frac{x(1-x)(3x-1)}2.\tag{3}
$$

Both parts of (3), including the term involving $r(1/x)$, come from the finite thermal circle. For $0<x<1$,

$$
r(1/x)<0,\qquad
r(x)-r(1/x)=\frac{(1-x)(3x^5-x^4-x+3)}{2x^3}>0.
$$

The last numerator is positive because $3-x-x^4\ge1$. Since $x^{N-2}$ decreases with $N$, (3) increases with $N$. Consequently

$$
q_7(x)\le q_N(x)\le r(x),\qquad
q_7(x)=-\frac{x(1-x)^2(1+x)}{2(1+x^5)}.\tag{4}
$$

The lower endpoint obeys $q_7\ge-1/8$, since

$$
4x(1-x)^2(1+x)=[4x(1-x)](1-x^2)\le1\le1+x^5.
$$

On the negative part of $r$, $|r|\le x(1-x)/2\le1/8$. Its positive maximum, found by differentiating the cubic, is

$$
\max_{0\le x\le1}r(x)=\frac{10+7\sqrt7}{243}<\frac18.
$$

Equations (3)-(4) therefore imply $|q_N(x)|\le1/8$ for every finite $N\ge7$. Zero eigenvalues contribute zero at the strictly interior lags used here. The remainder's diagonal and equal-eigenvalue weights vanish. Its absolute pair weight is at most one eighth of the positive $C(R)$ pair weight. Cauchy–Schwarz with those positive weights proves the simpler $1/8$ corollary in (1); adding the nonnegative centered diagonal contributions to $C_{UU}(R),C_{VV}(R)$ can only enlarge the right side. Finite-rank truncation followed by the thermal trace bound justifies the same calculation for the finite-cutoff infinite-dimensional slice space.

The remainder in (2) is generally **not** a positive quadratic form. The proof uses absolute spectral domination, not Cauchy–Schwarz in a purported positive remainder.

## Sharp constant for these fixed weights

Director A4's further exact refinement improves the negative endpoint of (4). For $0<x\le1/2$,

$$
|q_7(x)|\le\frac34 x(1-x)^2\le\frac34\frac4{27}=\frac19.
$$

For $1/2\le x<1$,

$$
|q_7(x)|\le\frac12[x(1-x)](1-x^2)
\le\frac12\frac14\frac34=\frac3{32}<\frac19.
$$

Because $7\sqrt7>17$, one has $c_*>1/9$. Thus the monotone sandwich (4) gives

$$
-\frac19\le q_7(x)\le q_N(x)\le r(x)\le c_*,
\qquad |q_N(x)|\le c_*.
$$

The same absolute-weight Cauchy–Schwarz proof now gives the sharper part of (1). This is the exact constant uniformly over finite periods $N\ge7$ for the chosen weights $(1,3/2)$. Indeed, take the strictly positive reversible two-state transfer

$$
K_q=\frac12\begin{pmatrix}1+q&1-q\\1-q&1+q\end{pmatrix},
\qquad 0<q<1,
$$

and the state observable $U=V=(1,-1)$. Its actual thermal mean is zero and $C_U(ja)=(q^j+q^{n-j})/(1+q^n)$. Choose $q=x_*^{1/k}$ with $x_*=(4+\sqrt7)/9$ and fixed integer $k=R/a$ (which can be even). Let the integer period ratio $N=n/k$ tend to infinity. The exact remainder-to-$C_U(R)$ ratio is $q_N(x_*)\to r(x_*)=c_*$. Hence no smaller constant holds for these weights in the abstract positive-transfer class. The supremum is approached through finite-period laws; no replacement of a finite-period law by a vacuum law is used in the inequality. This sharpness model is not identified with the Wilson measure. No optimality among alternative window weights is claimed.

## Normalization and scope

For the same thin loop $Q$, the same nonzero $\kappa$, and the bounded flowed trace $F$, take $A=Q/|\kappa|$. The desired original signed numerator satisfies $M/|\kappa|=D_1(F,A)$. Therefore

$$
\left|\frac{M}{|\kappa|}-\mathbb E[Y_1(F)Y_1(A)]
-\frac32\mathbb E[Y_2(F)Y_2(A)]\right|
\le c_*\sqrt{C_{FF}(R)H(R)},\quad
H(R)=\frac{C_{QQ}(R)}{|\kappa|^2}.
$$

Here $C_{FF}(R)\le\operatorname{Var}(F)\le1$. The sharp fixed-weight constant $c_*<1/8$, and also its simpler $1/8$ corollary, improve the unweighted two-window constant $4/27$ without extending that physical window. This is a deterministic truncation-error statement; it does not establish better sampling precision, equilibration, a signed Wilson lower bound, or a continuum limit. A uniform outer-volume error still needs suitable uniform control of the displayed separated correlations. Independent replicas given the seams estimate products of conditional means; a same-interior product contains the additional conditional covariance identified in G4's note.


## Exact unweighted constants and a limitation

For the unweighted sum of the first $p$ windows, the exact telescope is

$$
D_1=\sum_{l=1}^p B_l+D_{p+1}.
$$

At fixed $N\ge2p+3$, its universal boundary coefficient in the same positive-transfer class is

$$
b_{p,N}=\sup_{0<x<1}
\frac{x^p(1-x)(1-x^{N-2p-3})}{1+x^{N-2}}.
\tag{5}
$$

Hence $b_{p,2p+3}=0$, $b_{p,N}<\alpha_p=p^p/(p+1)^{p+1}$ at every finite larger period, and $b_{p,N}\to\alpha_p$ as $N\to\infty$. The source's coefficient $\alpha_p$ is sharp if the period is unrestricted. To see this without a numerical search, take the strictly positive reversible two-state transfer

$$
T_q=\frac12\begin{pmatrix}1+q&1-q\\1-q&1+q\end{pmatrix},
\qquad 0<q<1,
$$

and the real observable $U=(1,-1)$. The actual finite-period mean is zero and

$$
C_U(ja)=\frac{q^j+q^{n-j}}{1+q^n}.
$$

Choosing $q=x^{1/k}$, $k=R/a$, realizes every ratio in (5). Taking $x=p/(p+1)$ and increasing the period approaches $\alpha_p$. This is an abstract comparison, without an identification with an interacting Wilson transfer.

There is also a relative quadratic-form inequality:

$$
0\preceq D_{p+1}\preceq\frac{N-2p-3}{N-3}D_1,
\qquad
\frac{2p}{N-3}D_1\preceq\sum_{l=1}^p B_l\preceq D_1.
\tag{6}
$$

For $x=e^{-t}$, its paired ratio is

$$
\frac{D_{p+1}}{D_1}
=\frac{x^p(1-x^{N-2p-3})}{1-x^{N-3}}
=\frac{\sinh((N-2p-3)t/2)}{\sinh((N-3)t/2)}
\le\frac{N-2p-3}{N-3}.
$$

The last step uses the increase of $\sinh z/z$ for $z>0$. The two-state example with $x\uparrow1$ approaches this constant. The lower coefficient in (6) tends to zero as $T/R\to\infty$, so it does not supply a uniform outer-volume margin or a signed mixed lower bound.

Finally, when $N$ is integral and all half-time insertions exist, the complete sum through $l=N-3$ equals $2D_1$ by thermal symmetry. Those insertions remain inside the half-slab: the last is $(N-1)R/2<T/2$. This exact complete-circle formula and the shorter window estimates concern the actual thermal law. None turns a same-interior product into independent conditional replicas.
