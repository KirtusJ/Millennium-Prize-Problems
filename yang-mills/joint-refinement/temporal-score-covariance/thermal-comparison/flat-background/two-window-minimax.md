# Optimal fixed weights for two thermal bridge windows

**Status:** new B4 analytic result, separate from the audit of A4's fixed-weight theorem. Prepared by Director B4 child `/root/stability_audit`, 29 November 2026 UTC. The parent reviewer and a separate graph/residual child completed analytic challenges before publication; see [the challenge receipt](two-window-minimax-challenge.md) and [root review](root-review.md). Same ChatGPT family/runtime; no external review, scientific execution or proof-assistant build is claimed.

## 1. Exact optimization problem and result

Retain A4's and G4's setting: a real self-adjoint nonnegative physical transfer with finite positive thermal trace, bounded real slice insertions, actual thermal centering, and $R=ka$, $T=na$, $N=T/R\ge7$. Here $k,n$ are positive integers; $N=n/k$ need not be integral. Define
$$
D_j(U,V)=C_{UV}(jR)-C_{UV}((j+1)R),\qquad
B_1=D_1-D_2,\quad B_2=D_2-D_3.
$$
We seek **fixed real coefficients** $w_1,w_2$, independent of the period, transfer and observables, minimizing the universal constant in
$$
\left|D_1(U,V)-w_1B_1(U,V)-w_2B_2(U,V)\right|
\le C\sqrt{C_{UU}(R)C_{VV}(R)}.
\tag{1}
$$
The class includes all finite allowed periods $N\ge7$. It is the abstract real positive-transfer class, not the smaller family of Wilson transfers. Period-dependent or transfer-dependent weights are a different optimization problem.

The unique minimizing pair is
$$
\boxed{
\gamma=\frac1{3+2\sqrt{6+2\sqrt2}},\qquad
w_1^*=1-\gamma,\qquad
w_2^*=\frac{(1-\gamma)^2}{4\gamma}.
}
\tag{2}
$$
The minimum constant in (1) is exactly $\gamma$. In particular,
$$
\frac19<\gamma<\frac9{80}
<\frac{10+7\sqrt7}{243}<\frac18<\frac4{27}.
\tag{3}
$$
Thus the new pair improves A4's exact constant for weights $(1,3/2)$, while preserving the two windows, latest correlation lag $4R$, period requirement $T\ge7R$ and diagonal normalization $C(R)$. It does not contradict A4's fixed-weight sharpness.

## 2. Reduce to the exact paired spectral multiplier

For a positive eigenvalue pair $\lambda_i\ge\lambda_j>0$, put $x=(\lambda_j/\lambda_i)^k\in(0,1)$. The error form is
$$
E_w=(1-w_1)D_1+(w_1-w_2)D_2+w_2D_3.
$$
After dividing its paired weight by the positive paired weight in $C(R)$, the exact finite-period ratio is
$$
q_{N,w}(x)=
\frac{r_w(x)+x^{N-2}r_w(1/x)}{1+x^{N-2}},
\tag{4}
$$
where
$$
r_w(x)
=(1-x)\left[1-w_1+(w_1-w_2)x+w_2x^2\right]
=(1-x)-(1-x)^2(w_1+w_2x).
\tag{5}
$$
The return term in (4) is retained. For arbitrary real weights, as $N$ ranges from $7$ to infinity, (4) lies between $q_{7,w}(x)$ and $r_w(x)$; this follows by writing $z=x^{N-2}$ and noting that $z/(1+z)$ lies between zero and $x^5/(1+x^5)$.

For nonnegative weights, the ordering is explicitly
$$
q_{7,w}(x)\le q_{N,w}(x)\le r_w(x).
\tag{6}
$$
Indeed, direct algebra gives
$$
\frac{x^3[r_w(x)-r_w(1/x)]}{1-x}
=
w_2(1-x)(1-x^4)
+w_1x(1-x)(1-x^2)
+x^2+x^3>0.
\tag{7}
$$
Consequently (4) increases with $N$. Equation (7) will be used only for the positive proposed pair; the later optimality proof permits all real competing weights.

As usual, degenerate eigenvalue difference weights vanish. Zero eigenvalues give zero at the strictly interior lags. The error's centered diagonal weights vanish, while $C(R)$ has nonnegative centered diagonal contributions. Therefore absolute domination of (4) by $C$ implies (1), by weighted Cauchy–Schwarz. Finite-rank approximation and the thermal trace bound justify the calculation in the finite-cutoff infinite-dimensional slice space. No positivity of the error form is asserted.

## 3. An upper-bound certificate with two exact factorizations

Let the weights have the values (2), and define
$$
t=\frac{1-3\gamma}{1-\gamma},\qquad
y=2+\frac1{\sqrt2},\qquad
h(x)=x^4-x^3+x^2-x+1=\frac{1+x^5}{1+x}>0.
\tag{8}
$$
The simple bounds $1/9<\gamma<1/8$ imply
$$
\frac57<t<\frac34.
\tag{9}
$$

### Positive endpoint

Expanding (5), or matching its coefficients, gives
$$
\boxed{r_{w^*}(x)=\gamma-w_2^*x(x-t)^2\le\gamma.}
\tag{10}
$$
For example, $2w_2^*t=2w_2^*-w_1^*$ and
$w_2^*(1-t)^2=\gamma$ verify the coefficients and $r(1)=0$.
The upper endpoint is saturated at $x=t$, and approached as $x\downarrow0$.

### Negative finite-period endpoint

At $N=7$, the $D_3$ tail vanishes. Thus the exact ratio is
$$
q_{7,w}(x)
=\frac{(1-x)^2}{h(x)}
\left[(1-w_1)(1+x^2)+(w_1-w_2)x\right].
\tag{11}
$$
For (2),
$$
\frac{w_1^*-w_2^*}{\gamma}=-5-2\sqrt2.
\tag{12}
$$
To check (12), set $z=(1-\gamma)/\gamma
=2+2\sqrt{6+2\sqrt2}$; its left side is $z-z^2/4$.

Substitution in (11) yields the second certificate:
$$
\boxed{
q_{7,w^*}(x)+\gamma
=\frac{2\gamma(x^2-yx+1)^2}{h(x)}
\ge0.
}
\tag{13}
$$
This is an exact polynomial identity. For clarity, the numerator before factoring is
$$
2\gamma(1+x^4)
+(w_1^*-w_2^*-3\gamma)(x+x^3)
+(3\gamma-2w_1^*+2w_2^*)x^2.
$$
Equation (12) turns it into the square in (13).

Both proposed weights are positive, so (6), (10), and (13) give
$$
-\gamma\le q_{7,w^*}(x)\le q_{N,w^*}(x)
\le r_{w^*}(x)\le\gamma
\quad(N\ge7).
\tag{14}
$$
Absolute spectral domination now proves (1) with $C=\gamma$.

The inequalities in (3) follow by elementary squaring and rational comparisons; for example $\sqrt2>7/5$ gives $\gamma<9/80$, while $\sqrt7>13/5$ gives $(10+7\sqrt7)/243>47/405>9/80$. These comparisons are not needed for the certificate itself.

## 4. Exact finite-period sharpness for the proposed pair

Since $y>2$, let
$$
x_-=\frac{y-\sqrt{y^2-4}}2\in(0,1),
\qquad x_-+\frac1{x_-}=y.
\tag{15}
$$
Equation (13) gives
$$
q_{7,w^*}(x_-)=-\gamma.
\tag{16}
$$

This equality is realized by an actual finite-period law. Fix any positive even integer $k$, set $n=7k$, and choose
$$
q=x_-^{1/k}\in(0,1),\qquad
K_q=\frac12
\begin{pmatrix}
1+q&1-q\\
1-q&1+q
\end{pmatrix}.
\tag{17}
$$
The kernel is strictly positive and reversible, with positive eigenvalues $1,q$. Use the bounded state observable $U=V=(1,-1)$. Its actual thermal mean is zero, and
$$
C_U(ja)=\frac{q^j+q^{n-j}}{1+q^n}.
\tag{18}
$$
The error-to-$C_U(R)$ ratio is exactly (4). Thus (16) is equality in the absolute inequality (1), at **finite** $T=7R$, with even $k$ and even $n$, so all half-time cuts are available.

This establishes sharpness for the proposed fixed pair without omitting the thermal return or replacing the finite law by a vacuum law. It does not identify the two-state transfer with a Wilson transfer.

## 5. Lower bound over every real weight pair

We now prove that no other fixed real pair has a smaller universal constant. The argument uses only three necessary constraints, each realized or approached by the two-state family (17)–(18).

Suppose arbitrary real weights $w_1,w_2$ satisfy (1) with $C\le\gamma$. Write
$$
\Delta_1=w_1-w_1^*,\qquad
\Delta_2=w_2-w_2^*.
$$

**First constraint: $x\downarrow0$.** At a fixed allowed finite period, (4) tends to $1-w_1$. Hence $1-w_1\le C$, which implies
$$
\Delta_1\ge\gamma-C\ge0.
\tag{19}
$$

**Second constraint: $x=t$ and increasing finite periods.** A bound valid for every finite period also bounds the limit $r_w(t)$. Equation (10) and the affine dependence on the weights give
$$
r_w(t)
=\gamma-(1-t)^2(\Delta_1+t\Delta_2)\le C\le\gamma.
$$
Therefore
$$
\Delta_2\ge-\frac{\Delta_1}{t}.
\tag{20}
$$
This uses a necessary limit of inequalities for genuine finite-period laws, not a vacuum substitution in the upper-bound proof.

**Third constraint: $N=7$, $x=x_-$.** By (11) and (16),
$$
q_{7,w}(x_-)
=-\gamma-\frac{(1-x_-)^2}{h(x_-)}
\left[(1-x_-+x_-^2)\Delta_1+x_-\Delta_2\right].
$$
The necessary lower bound $q_{7,w}(x_-)\ge-C\ge-\gamma$ gives
$$
\Delta_2\le-(y-1)\Delta_1,
\tag{21}
$$
because $(1-x_-+x_-^2)/x_-=y-1$.

Finally,
$$
y-1=1+\frac1{\sqrt2}>\frac32>\frac75>\frac1t,
\tag{22}
$$
where (9) gives the last strict inequality. If $\Delta_1>0$, (20) and (21) are incompatible. Thus $\Delta_1=0$, and then both inequalities force $\Delta_2=0$. Equation (19) now forces $C\ge\gamma$.

We have proved both statements:

- Every fixed real weight pair satisfying the period-uniform bound has $C\ge\gamma$.
- Equality $C=\gamma$ forces $(w_1,w_2)=(w_1^*,w_2^*)$.

The pair (2) is therefore the **unique minimizer over all real fixed weights**.

## 6. Meaning for the Wilson window

With $A=Q/|\kappa|$ and $H(R)=C_{QQ}(R)/|\kappa|^2$, the new deterministic estimate is
$$
\left|\frac{M}{|\kappa|}
-w_1^*B_1(F,A)-w_2^*B_2(F,A)\right|
\le\gamma\sqrt{C_{FF}(R)H(R)}.
\tag{23}
$$
The observables, spatial flow time, nonzero $\kappa$, temporal window, and diagonal normalization remain the same. If $k,n$ are even, the two $B_l$ have the same independent-half-slab conditional-mean interpretation. Otherwise the unconditional integer-time second differences remain the applicable formulation.

The optimization concerns deterministic error uniform over allowed periods and abstract positive transfers. It establishes no improved variance of a Monte Carlo estimator, equilibration, signed Wilson population margin, uniform outer-volume control, continuum limit or Yang–Mills result. An adaptive choice of weights from existing production data is not part of this proof. No production arrays or controls were opened or run to obtain it.

## Provenance

The starting setting and paired-weight reduction are the same as [A4 WEIGHTED_WINDOW.md at 18fdb4f9](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/18fdb4f9ca89d257a190f554e08d38d0f901660b/yang-mills/joint-refinement/continuum-interface/WEIGHTED_WINDOW.md), building on [G4 bridge-window.md at 76ccd41e](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/76ccd41e237540a0628f26c1cd10ac06e7aedce8/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/blocked-graph/bridge-window.md). The weights, square certificate, all-real lower-bound certificate and uniqueness argument above were derived analytically in this B4 continuation. A4 expressly did not claim optimality among alternative weights.
