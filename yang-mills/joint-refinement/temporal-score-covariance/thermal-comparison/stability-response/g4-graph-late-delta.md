# B4 late addendum: G4’s squared-density bound for the complete graph

**Verdict: the late analytic delta passes at exact G4 pin 76ccd41e237540a0628f26c1cd10ac06e7aedce8.** Sequential conditional densities give the claimed complete-graph contraction without assuming that adjacent words are conditionally independent. The sufficient shrinking-scale constant is $C\ge6c_+\log L$, including equality. At equality the squared contraction coefficient is $O_{\rm torus}(K^{-3})$, so the standardized response ceiling is $O_{\rm torus}(K^{-3/2})$ when the normalized pair ceiling is bounded.

This strengthens, without invalidating, the earlier report’s $C=12c_+\log L$ endpoint. That report retains its historical A4 PR56 pin b1c41264e6f88d9b02ce04ff5e1dfaf5c5014e9a and earlier G4 PR52 pin cea9204e0c91829c8cf46c4f3b963119d285b290. Its files are unchanged. The $C=6c_+\log L$ improvement is G4’s stated result; this addendum checks it and its interface with B4’s residual-fraction inequality.

## Sources and scope

Read [G4’s comment to A4](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/56#issuecomment-7251034590), [staged-words.md at the new pin](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/76ccd41e237540a0628f26c1cd10ac06e7aedce8/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/blocked-graph/staged-words.md), and the graph-estimate and seam portions of [graph.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/76ccd41e237540a0628f26c1cd10ac06e7aedce8/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/blocked-graph/graph.md). The directory README was read for the advertised result and scope. The companion manifest distinguishes full-file exposure from the claims audited.

This is a bounded same-family analytic review. No numerical control, pilot, replay, formal proof, or scientific program was run. The dependent-control outcome is a source claim, not fresh evidence from this review. The bridge-window diagnostic and its proof are outside this addendum.

## 1. Why shared plaquettes do not invalidate the recursion

Use the full straight words and geometry already audited at the A4 pin. Let $A_i$ be the fine links of word $W_i$; the sets $A_i$ are disjoint. A plaquette may meet distinct words, but it contains at most one link of any single $A_i$. Conditional on the complement of $A_i$, that word has the uniform one-word Haar-density bound

$$
1-\varepsilon_i\le f_i\le1+\varepsilon_i,\qquad
0\le\varepsilon_i<1.
$$

Let $Z$ contain all links outside the union of the words. For any ordering, the complement of $A_i$ contains both $Z$ and $W_{<i}$ as measurable variables. The tower property therefore preserves the bound on the conditional density
$f_i^z(w_i\mid w_{<i})$.

Successive strict lower bounds make every prefix law, for almost every $z$, equivalent to the corresponding product Haar measure. Consequently the two kernels for almost every pair $z,z'$ can be compared on common Haar-almost-every prefixes. This is the needed null-set justification; no product factorization of the conditional word law is asserted.

For two normalized one-word densities $f,g$ at a common prefix,

$$
\int\frac{f^2}{g}
=1+\int\frac{(f-g)^2}{g}
\le1+\frac{4\varepsilon_i^2}{1-\varepsilon_i}.
\tag{1}
$$

Write $p_z=\prod_{i=1}^n f_i^z(w_i\mid w_{<i})$. In
$\int p_z^2/p_{z'}$, integrate $w_n$ first. Equation (1) bounds its conditional integral uniformly in the retained prefix. Repeat backwards. The result is the upper bound

$$
1+\chi^2(p_z\Vert p_{z'})
\le K_*:=
\prod_{i=1}^n
\left(1+\frac{4\varepsilon_i^2}{1-\varepsilon_i}\right).
\tag{2}
$$

This is an inequality for dependent sequential kernels, not the product-density identity for independent words. Shared plaquettes change the kernels but not this argument.

## 2. The gain is measured against the actual graph law

Let $\bar p=\mathbb E p_Z$, the actual joint graph marginal. Convexity of $1/t$ and (2) give

$$
\chi^2(p_z\Vert\bar p)
\le\mathbb E_{z'}\chi^2(p_z\Vert p_{z'})
\le K_*-1.
$$

For every graph-measurable $B\in L^2(\bar p)$, centered under $\bar p$, Cauchy–Schwarz yields

$$
|\mathbb E[B\mid Z=z]|^2
\le\operatorname{Var}(B)\,
       \chi^2(p_z\Vert\bar p).
$$

Averaging and also using ordinary conditional-expectation contraction proves

$$
\operatorname{Var}(\mathbb E[B\mid Z])
\le\gamma\,\operatorname{Var}(B),
\qquad
\gamma=\min(1,K_*-1).
\tag{3}
$$

The adjoint conditional operator has the same norm. Thus (3) supplies exactly the squared maximal-correlation coefficient used by the graph-response and residual arguments. It covers cutoff-dependent and rare-event tests; it does not silently replace their actual variance by Haar variance. For varying word bounds,
$\sum_i\varepsilon_i^2/(1-\varepsilon_i)\to0$
is sufficient. At $\beta=0$, the exact Haar case gives $\gamma=0$.

## 3. Endpoint arithmetic

On the same compatible fixed tori as A4, take

$$
a_K=uL^{-K},\quad
\beta_K\le c_+K+c_0,\quad c_+>0,\quad
r_K=L^{\lceil\log_L(CK^2)\rceil}.
$$

Then $CK^2\le r_K<LCK^2$, the assumed divisibility holds eventually, and the coarse spatial period is eventually at least three. The number of words obeys
$n_K\le A_TK^{-6}L^{3K}$.
Using all $r_K$ fine links,

$$
\varepsilon_K=
\frac{3\pi e}{4}(1+6\beta_K)^{3/2}
\left(\frac{4\beta_K}{1+4\beta_K}\right)^{r_K-2}.
$$

The elementary bound on the last factor gives

$$
\varepsilon_K^2
\le A K^3
\exp\!\left[-\frac{2(r_K-2)}{1+4\beta_K}\right],
\qquad
\frac{2(r_K-2)}{1+4\beta_K}
\ge\frac{C}{2c_+}K-O(1).
$$

The bounded correction contains $c_0$ and the two lost links. Hence

$$
n_K\varepsilon_K^2
\le A_TK^{-3}
\exp\!\left[\left(3\log L-\frac{C}{2c_+}\right)K\right].
\tag{4}
$$

At the endpoint $C=6c_+\log L$, $\varepsilon_K\to0$ and the right side is $O_T(K^{-3})$. Since

$$
\log K_{*,K}
\le\frac{4n_K\varepsilon_K^2}{1-\varepsilon_K},
$$

equations (3)–(4) imply

$$
\gamma_K=O_T(K^{-3}),
\qquad \sqrt{\gamma_K}=O_T(K^{-3/2}).
\tag{5}
$$

There is no extra squaring of the $K^{-3}$ rate: the square has already entered through $\varepsilon_K^2$. Strictly larger $C$ gives exponential decay in (4). The physical spacing $a_Kr_K\to0$. This proves a sufficient constant, not an optimal one.

The earlier $C=12c_+\log L$ conclusion came from controlling $n_K\varepsilon_K$ and remains correct. The new argument controls $n_K\varepsilon_K^2$, which is a less restrictive requirement. On the earlier $C=12c_+\log L$ sequence, the new bound itself improves to
$\gamma_K=O_T(K^{-3}L^{-3K})$.

## 4. Residual-fraction inequality: unchanged on the aligned geometry

Keep the original aligned assumptions $R/a,T/a$ even and $T\ge7R$. Let

$$
X=\frac{Q_R-Q_{2R}}{|\kappa|},\qquad
\Delta=\frac{C(R)-C(2R)}{|\kappa|^2},
\qquad
J=\|\mathbb E[X\mid\mathcal S]\|_2^2\le\Delta,
$$

where $\mathcal S$ contains both shifted seams. The shared exterior $Z$ contains $\mathcal S$. Let $\mathcal A$ be the entrance sigma-field, $\mathcal G$ the graph sigma-field, $Y=\mathbb E[X\mid\mathcal A]$, and $\mathsf C=\mathbb E[\cdot\mid\mathcal G]$ on centered $L^2$.

Conditional independence of the two halves gives
$Y=\mathbb E[\mathbb E[X\mid\mathcal S]\mid\mathcal A]$.
Thus $\|Y\|_2^2\le J$. Applying the adjoint form of (3) to the centered seam variable gives

$$
\|\mathsf C Y\|_2^2\le\gamma_KJ\le\gamma_K\Delta.
\tag{6}
$$

These are the only graph estimates used in the previous Hilbert-space optimization. Therefore, for one entrance-measurable $F$, with

$$
F-\mathbb EF=g+r,\quad
g=\mathbb E[F-\mathbb EF\mid\mathcal G],\quad
V=\operatorname{Var}F>0,\quad
\theta=\frac{\|r\|_2^2}{V},\quad
w=\frac{|\mathbb E[FX]|^2}{V\Delta},
$$

and $\Delta>0$, the same bound holds with the new $\gamma_K$:

$$
0\le w\le1,\qquad
\boxed{\;
\theta\ge
\left[
\sqrt{(1-\gamma_K)w}
-\sqrt{\gamma_K(1-w)}
\right]_+^2.\;}
\tag{7}
$$

If $V=0$ or $\Delta=0$, the response vanishes and the ratio $w$ is not defined. As $\gamma_K\to0$, a positive limiting witness fraction forces at least that residual-variance fraction. The argument does not prove a positive Wilson witness.

The new source separately discusses offset seams for odd square sides. This addendum does not extend the $\Delta$-normalized statement (7) to that geometry; its residual conclusion retains the aligned hypotheses above. Fixed-torus bounds suffice for the ultraviolet-first vanishing statement, followed by the outer limit of zeros. No volume-uniform finite-cutoff estimate is inferred.
