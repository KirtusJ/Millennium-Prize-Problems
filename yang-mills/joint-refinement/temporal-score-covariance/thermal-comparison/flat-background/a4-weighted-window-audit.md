# B4 audit of A4's weighted two-window theorem

**Disposition:** A4's constant
$$
c_*=\frac{10+7\sqrt7}{243}
$$
is correct and sharp for the stated fixed weights $(1,3/2)$, uniformly over the finite-period real positive-transfer class. The proof retains the thermal return, handles the signed remainder correctly, and preserves the original temporal window and diagonal normalization. No material defect was found in the full weighted proof or its unweighted appendix.

**Exact source:** A4 PR58, commit `18fdb4f9ca89d257a190f554e08d38d0f901660b`, [WEIGHTED_WINDOW.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/18fdb4f9ca89d257a190f554e08d38d0f901660b/yang-mills/joint-refinement/continuum-interface/WEIGHTED_WINDOW.md), git blob `56f5c32b5da496a1365e194515bd2b7b5497684b`, SHA256 `147a42e29014d86205a223834ac1b37084a7544a258039ac69bcfa5f907aa7cd`.

**Reviewer and scope:** Director B4 internal child `/root/stability_audit`, 29 November 2026 UTC; same ChatGPT family/runtime as parent. Full weighted proof read, including fixed-weight sharpness and the unweighted appendix. The other mathematical lanes in PR58 are not certified by this audit. Source and provenance files were read; no old production arrays or controls were reopened, imported or executed during this continuation. No scientific execution, numerical search or proof build was performed. No communication with inactive Z4 or public write occurred.

A separate new analytic result, [two-window-minimax.md](two-window-minimax.md), derives the unique optimal **fixed real** two-window weights in the same abstract class. That extension is distinguished below from the correctness and sharpness of A4's chosen pair.

## 1. The finite-period spectral reduction is exact

Let $R=ka$, $T=na$, $N=n/k\ge7$, and retain the same real self-adjoint nonnegative physical transfer, bounded real slice observables and actual thermal centering at all lags. The thermal trace is finite and positive. With
$$
D_j=C_{UV}(jR)-C_{UV}((j+1)R),\qquad
B_l=D_l-D_{l+1},
$$
the algebraic remainder is
$$
E=D_1-B_1-\tfrac32 B_2=\tfrac32D_3-\tfrac12D_2.
\tag{1}
$$
There is no sign or coefficient error.

For positive transfer eigenvalues $\lambda_i\ge\lambda_j>0$, $x=(\lambda_j/\lambda_i)^k$, the paired $D_j$ weight is
$$
\lambda_i^n x^j(1-x)(1-x^{N-2j-1}),
$$
while the corresponding $C(R)$ weight is $\lambda_i^n(x+x^{N-1})$. Dividing (1)'s weight by the latter yields exactly
$$
q_N(x)=\frac{r(x)+x^{N-2}r(1/x)}{1+x^{N-2}},
\qquad r(x)=\frac{x(1-x)(3x-1)}2.
\tag{2}
$$
The term containing $r(1/x)$ is the finite-circle return. Omitting it would lose the negative finite-period extremum and would not prove A4's theorem. The deposited proof includes it. [Source: lines 9–22 and 36–59.]

The real-transfer assumption matters for treating the mixed matrix elements as a symmetric real bilinear form. Its spectral derivation is the one for the stated physical space, not an assertion for an arbitrary nonsymmetric or nonpositive transfer.

## 2. The sandwich and constant pass

For $0<x<1$,
$$
r(x)-r(1/x)
=\frac{(1-x)(3x^5-x^4-x+3)}{2x^3}>0.
$$
The positivity argument in the source is valid: $3-x-x^4\ge1$, and $3x^5\ge0$. Since $x^{N-2}$ decreases with $N$, (2) increases with $N$. Consequently
$$
q_7(x)\le q_N(x)\le r(x),\qquad
q_7(x)=-\frac{x(1-x)^2(1+x)}{2(1+x^5)}.
\tag{3}
$$

A4's elementary negative-endpoint bounds are also valid:
$$
|q_7(x)|\le
\begin{cases}
\frac34x(1-x)^2\le\frac19,&0<x\le\frac12,\$$2mm]
\frac12x(1-x)(1-x^2)\le\frac3{32}<\frac19,
&\frac12\le x<1.
\end{cases}
$$
They need not be sharp individually. They place the entire negative side below the larger positive extremum.

Differentiating gives
$$
r'(x)=\frac{-9x^2+8x-1}{2}.
$$
The positive maximum occurs at
$$
x_*=\frac{4+\sqrt7}{9},\qquad
r(x_*)=\frac{10+7\sqrt7}{243}=c_*.
$$
Endpoints give zero; the other interior stationary point is the negative local minimum. Since $7\sqrt7>17$, $c_*>1/9$. Thus
$$
-\frac19\le q_N(x)\le c_*,\qquad |q_N(x)|\le c_*<\frac18.
$$
This establishes the claimed coefficient, with the thermal return still present. [Source: lines 55–104.]

## 3. The bilinear step uses the correct positive form

The remainder is not generally positive semidefinite. At the admissible period $N=7$, $D_3=0$, so the remainder is $-\tfrac12D_2$, a negative semidefinite form. A proof applying Cauchy–Schwarz as if this remainder were positive would be invalid.

A4 instead bounds its **absolute pair weights** by $c_*$ times the positive pair weights in $C(R)$. Weighted Cauchy–Schwarz then gives
$$
|E(U,V)|\le c_*\sqrt{C_{UU}(R)C_{VV}(R)}.
$$
The thermally centered diagonal contributions to $C(R)$ are nonnegative, and adding them only enlarges the right side. The error's diagonal and equal-eigenvalue terms vanish. Zero eigenvalues contribute zero at the strictly interior lags $R,2R,3R,4R$ when $N\ge7$. The stated finite-rank approximation and finite thermal-trace argument extend the calculation beyond finite matrices. These are analytical arguments, not proof-assistant claims. [Source: lines 75–83, 107.]

## 4. Sharpness is proved in precisely the stated class

The two-state transfer
$$
K_q=\tfrac12\begin{pmatrix}1+q&1-q\\1-q&1+q\end{pmatrix},
\qquad 0<q<1,
$$
has strictly positive entries, is real reversible, and has positive eigenvalues $1,q$. For $U=V=(1,-1)$, its actual finite-period thermal mean is zero and
$$
C_U(ja)=\frac{q^j+q^{n-j}}{1+q^n}.
$$
Choose any fixed positive even $k$, set $q=x_*^{1/k}$, and let the integer period ratio $N=n/k$ increase. The exact error-to-$C_U(R)$ ratio is $q_N(x_*)$, approaching $r(x_*)=c_*$. Thus any smaller uniform coefficient fails along a sequence of genuine finite-period examples.

This proves sharpness for the **fixed weights $(1,3/2)$ in the abstract positive-transfer class**. It does not prove Wilson-family sharpness, and it does not assert that no other weights can improve the bound. A4 explicitly retains both distinctions. Taking a limit of exact finite-period ratios to prove sharpness is not replacing the return term in the finite-period inequality. [Source: lines 107–114.]

## 5. Times, parity and normalization remain unchanged

The two windows use the following insertions and correlation lags.

| Window | Conditional increment inside one half | Unconditional expansion |
|---|---|---|
| $B_1$ | $U_{3R/2}-U_{R/2}$ | $C(R)-2C(2R)+C(3R)$ |
| $B_2$ | $U_{2R}-U_R$ | $C(2R)-2C(3R)+C(4R)$ |

The latest correlation is still $4R$; the latest half-slab insertion is still $2R$. The $T\ge7R$ condition is retained. Even $k$ and even $n$ supply all half-time insertions and the $T/2$ seam. At odd $k$, $B_1$ generally has no such half-time realization; the unconditional integer-lag inequality still holds. The spectral inequality also applies at odd $n$ when its integer lags exist, while the displayed two-seam construction requires an aligned $T/2$. No fractional lattice insertion is silently introduced. [Source: lines 25–32.]

For the Wilson normalization,
$$
A=Q/|\kappa|,\quad H(R)=C_{QQ}(R)/|\kappa|^2,\quad
D_1(F,A)=M/|\kappa|,
$$
the error is exactly $c_*\sqrt{C_{FF}(R)H(R)}$. The same nonzero thin factor and observation convention are required at both lags. A fixed-cutoff $A$ is bounded even if its bound grows under refinement; that observation does not supply a cutoff-uniform ceiling for $H(R)$. The bounded flowed trace gives $C_{FF}(R)\le\operatorname{Var}(F)\le1$.

The lower deterministic coefficient establishes no improvement in estimator variance, equilibrium sampling, signed Wilson population margin, thin-normalization matching or either limiting operation. A suitable outer-volume bound on the displayed separated correlations is still needed. Independent interior replicas conditional on the same equilibrium seams estimate products of conditional means; same-interior products add conditional covariance. An unconditional lag-correlation estimator remains another possible measurement method, provided its uncertainty is controlled. [Source: lines 118–127.]

## 6. The complete unweighted appendix also passes

For $p\ge1$ and fixed $N\ge2p+3$, the exact unweighted residual coefficient is
$$
b_{p,N}=\sup_{0<x<1}
\frac{x^p(1-x)(1-x^{N-2p-3})}{1+x^{N-2}}.
$$
At the threshold period it is zero. At a finite larger period the continuous multiplier vanishes at the endpoints and is strictly below $\alpha_p=p^p/(p+1)^{p+1}$ in the interior, so its attained maximum is strictly smaller as well. Choosing $x=p/(p+1)$ and increasing the finite period proves convergence to $\alpha_p$. The two-state example realizes every paired ratio and justifies the abstract sharpness statement. [Source: lines 130–159.]

For the relative form estimate, put $x=e^{-t}$:
$$
\frac{x^p(1-x^{N-2p-3})}{1-x^{N-3}}
=
\frac{\sinh((N-2p-3)t/2)}{\sinh((N-3)t/2)}
\le\frac{N-2p-3}{N-3}.
$$
The exponential prefactors cancel exactly; monotonicity of $\sinh z/z$ proves the inequality. Hence
$$
0\preceq D_{p+1}\preceq\frac{N-2p-3}{N-3}D_1,\qquad
\frac{2p}{N-3}D_1\preceq\sum_{l=1}^pB_l\preceq D_1.
$$
The lower coefficient tends to zero when $N$ grows. It provides neither a uniform outer-volume margin nor a signed mixed lower bound. At integral $N$ with aligned half-times, the full sum through $N-3$ equals $2D_1$ by thermal symmetry, and the final insertion $(N-1)R/2$ remains inside the half-period. [Source: lines 161–181.]

## 7. Evidence and provenance are not promoted beyond their scope

The committed weighted proof's SHA256 agrees with checks.json's pre-publication hash. The same match holds for the read README, VERIFICATION, runtime and source-ledger files. The accompanying manifest records exact blobs, hashes, byte counts, pins and bounded reading scopes.

The relevant evidence distinctions are:

| Record | What was read and established here |
|---|---|
| WEIGHTED_WINDOW.md | Full analytical proof, including the unweighted appendix; checked above. |
| VERIFICATION.md | The authors' account of same-family review, the earlier $1/8$ proof and later fixed-weight refinement, corrections and source-display exceptions. |
| checks.json | Reports zero scientific controls, pilot runs, proof builds and Qwen research inference. Private receipt names and hashes are recorded provenance, not independently inspected reviewer contents. |
| runtime.json | Time-bounded operational startup/readback observations, with zero research jobs. Readiness does not prove the theorem or establish model-diverse mathematical review. The record itself preserves continuity and serial-count limitations. |
| sources.json | Exact G4 analytic source pin and declared coverage; other primary-source and mathematical lanes were not reopened for this weighted audit. |
| README / PR58 body | Public framing agrees with fixed-weight, abstract-class sharpness and excludes sampling and Wilson-family optimality claims. |

No public private-review receipt payload was supplied by these hash references, and this audit does not imply that one was read. A4 explicitly reports same-model-family internal review and does not credit the Qwen startup checks with mathematical proof. The evidence accurately labels file-integrity work as mechanical checking, separate from mathematical verification.

This B4 continuation uses analytical source inspection. Previous B4 exposure to earlier G4 material is not erased, and no claim of complete historical numerical blinding is made. Existing production arrays and controls were not reopened or used to choose the new weights. No request was sent to inactive Z4.

## 8. Separate B4 extension: optimal fixed real weights

The new proof is in [two-window-minimax.md](two-window-minimax.md), separately from this fixed-pin audit. It gives
$$
\gamma=\frac1{3+2\sqrt{6+2\sqrt2}},\qquad
w_1^*=1-\gamma,\qquad
w_2^*=\frac{(1-\gamma)^2}{4\gamma}.
$$
These weights satisfy the same error inequality with constant $\gamma<c_*$, retaining $T\ge7R$, lags through $4R$ and $C(R)$ normalization.

The upper certificate consists of two exact factorizations. With
$t=(1-3\gamma)/(1-\gamma)$, $y=2+1/\sqrt2$ and
$h=x^4-x^3+x^2-x+1$,
$$
r_{w^*}(x)=\gamma-w_2^*x(x-t)^2,\qquad
q_{7,w^*}(x)+\gamma
=\frac{2\gamma(x^2-yx+1)^2}{h(x)}.
$$
Finite-return monotonicity gives the bound for every allowed $N\ge7$. A two-state example attains the negative equality at finite $N=7$.

Three necessary two-state constraints—$x\downarrow0$, $N\to\infty$ at $x=t$, and $N=7$ at the smaller root of $x+x^{-1}=y$—prove that every fixed real competing pair has constant at least $\gamma$. Equality forces the pair above. The separate proof includes all-real-weights lower-bound and uniqueness arguments, and passed root and a separate internal child challenge before publication; see [the receipt](two-window-minimax-challenge.md).

This is optimization over fixed weights independent of the period and transfer. Period-dependent optimization, Wilson-family optimality and sampling efficiency remain separate questions. A4's correct fixed-pair sharpness claim is preserved.

## Outcome

The exact A4 source needs no mathematical correction for the reviewed weighted-window claims. Its hypotheses, finite-temperature return, parity distinction, normalization, and declared sharpness domain are sound. The new B4 extension narrows a different question that A4 explicitly left open: the best universal constant among fixed real two-window weights. Neither result supplies the missing signed Wilson population estimate or a Yang–Mills conclusion.
