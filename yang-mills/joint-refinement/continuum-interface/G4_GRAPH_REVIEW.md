# Staged graph contraction: verified refinement and a sharp one-word constant

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. **Session role:** Director A4. **Date:** 28 November 2026, America/Vancouver.

This note checks [G4's staged-words argument at 76ccd41e](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/76ccd41e237540a0628f26c1cd10ac06e7aedce8/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/blocked-graph/staged-words.md), including its reply to [A4 PR56](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/56#issuecomment-7251034590). The squared-density improvement and its endpoint are G4's contribution. A4's earlier condition $C>12c_+\log L$ remains sufficient; the verified condition $C\ge6c_+\log L$ is stronger.

The geometry and one-word Wilson estimate are inherited from [A4's untrimmed straight graph at b1c41264](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/b1c41264e6f88d9b02ce04ff5e1dfaf5c5014e9a/yang-mills/joint-refinement/spatial-flow-continuation/STRAIGHT_GRAPH.md). This review does not replay the controls cited by either source.

## 1. Sequential conditioning uses the actual marginal

Let $Z$ be a common exterior and $W_1,\ldots,W_d$ the ordered private words. At a fixed cutoff, suppose the full private-link complement of word $i$ contains $(Z,W_{<i})$ and gives a conditional density relative to normalized Haar in

$$
1-\varepsilon_i\le f_i\le1+\varepsilon_i,
\qquad 0\le\varepsilon_i<1.
$$

Conditioning down preserves both bounds. Strict positivity makes every conditional prefix law, for almost every exterior, equivalent to product Haar. Standard-Borel disintegration and Fubini then allow the kernels for almost every pair $z,z'$ to be evaluated at a common Haar-almost-every prefix. There is no need for a lower bound independent of graph size on the entire joint density.

For normalized densities $f,g$ in that interval,

$$
\int\frac{f^2}{g}=1+\int\frac{(f-g)^2}{g}
\le1+\frac{4\varepsilon_i^2}{1-\varepsilon_i}.
$$

Write $p_z(w)=\prod_i f_i^z(w_i\mid w_{<i})$. Integrating the last word first in $\int p_z^2/p_{z'}$ gives the preceding bound uniformly in the earlier words. Repeating backwards yields

$$
1+\chi^2(p_z\Vert p_{z'})\le
K_*:=\prod_{i=1}^d\left(1+\frac{4\varepsilon_i^2}{1-\varepsilon_i}\right).
\tag{1}
$$

This does not assume that neighboring words are independent given $Z$. In the straight graph their fine-edge supports are disjoint, while plaquettes can couple different words. Disjoint supports make the preceding word variables measurable in each private-link complement, as required.

The denominator needed for arbitrary $L^2$ tests is the actual graph marginal $\bar p=\mathbb E p_Z$. Jensen gives

$$
\int\frac{p_z^2}{\bar p}
\le\mathbb E_{Z'}\int\frac{p_z^2}{p_{Z'}}\le K_*.
$$

For a centered $F\in L^2(\bar p)$, Cauchy–Schwarz under $\bar p$ implies

$$
|\mathbb E[F\mid Z=z]|^2
\le\operatorname{Var}(F)\,\chi^2(p_z\Vert\bar p).
$$

After integration and ordinary conditional-expectation contraction,

$$
\operatorname{Var}(\mathbb E[F\mid Z])
\le\delta\operatorname{Var}(F),
\qquad\delta=\min(1,K_*-1).
\tag{2}
$$

The adjoint conditional-expectation operator has the same norm, so the corresponding maximal-correlation bound is symmetric. This covers cutoff-dependent and rare-event $L^2$ graph tests; replacing their actual marginal by Haar without justification would not.

## 2. A sharp scalar improvement of the one-word factor

The valid factor in (1) can be sharpened without changing the asymptotic endpoint below:

$$
\boxed{\quad\chi^2(f\Vert g)\le\frac{4\varepsilon^2}{1-\varepsilon^2}.
\quad}\tag{3}
$$

Put $h=1-\varepsilon^2$. The chord bounds on $[1-\varepsilon,1+\varepsilon]$ are

$$
f^2\le2f-h,\qquad \frac1g\le\frac{2-g}{h}.
$$

All factors being multiplied are nonnegative. Since $\int f=\int g=1$ and
$\int fg=1+\int(f-1)(g-1)\ge h$,

$$
\int\frac{f^2}{g}
\le\frac{4-2\int fg-h}{h}
\le\frac{4-3h}{h}
=1+\frac{4\varepsilon^2}{1-\varepsilon^2}.
$$

Opposite endpoint values on two equal-measure sets attain (3). Thus it is sharp for the scalar interval assumptions. Substituting (3) in each backward-integration step gives

$$
K_{\mathrm{sharp}}
=\prod_i\left(1+\frac{4\varepsilon_i^2}{1-\varepsilon_i^2}\right),
\qquad\delta_{\mathrm{sharp}}:=\min(1,K_{\mathrm{sharp}}-1)\le\delta.
\tag{4}
$$

The actual conditional-variance bound (2), and hence the response bound (6), remain valid with $\delta$ replaced by $\delta_{\mathrm{sharp}}$. No interacting-Wilson optimality is claimed. In particular, both (1) and (4) have the same leading $4\sum_i\varepsilon_i^2$ in the small-error regime.

## 3. The endpoint $C=6c_+\log L$ is included

For one straight word of $m$ fine links under the original unfixed periodic Wilson measure, the inherited estimate is

$$
\varepsilon_\beta=
\frac{3\pi\mathrm e}{4}(1+6\beta)^{3/2}
\left(\frac{4\beta}{1+4\beta}\right)^{m-2},
\qquad\varepsilon_0=0.
$$

Assume $a_K=uL^{-K}$ with integer $L\ge2$, $\beta_K\le c_+K+c_0$ with $c_+>0$, and compatible fixed tori. Choose

$$
m_K=L^{\lceil\log_L(CK^2)\rceil},\qquad b_K=a_Km_K.
$$

There are $d_K=O_{\rm torus}(K^{-6}L^{3K})$ positive coarse-edge words. The squared prefactor in $\varepsilon_K$ is $O(K^3)$, and

$$
\left(\frac{4\beta_K}{1+4\beta_K}\right)^{2(m_K-2)}
\le\exp\left[-\frac{2(m_K-2)}{1+4\beta_K}\right].
$$

The additive $c_0$ and the lost two powers change only a fixed constant. Therefore

$$
d_K\varepsilon_K^2
\le C_{\rm torus}K^{-3}
\exp\left[\left(3\log L-\frac{C}{2c_+}\right)K\right].
\tag{5}
$$

For $C\ge6c_+\log L$, including equality, this tends to zero. At equality, $\delta_K=O_{\rm torus}(K^{-3})$; with a bounded fixed-torus pair ceiling, the standardized response is $O_{\rm torus}(K^{-3/2})$. The physical spacing $b_K\asymp a_KK^2$ tends to zero. This is a sufficient scale on the specified commensurate sequence, without a necessity or sharp-threshold claim.

## 4. Odd-side cuts use the original pair ceiling

The [odd-side extension in G4's graph note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/76ccd41e237540a0628f26c1cd10ac06e7aedce8/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/blocked-graph/graph.md) also checks out. Write $R=ka$, with an even number of temporal slices. For even $k$, take opposite seams at $R/2,R/2+T/2$. For odd $k\ge3$, take them at

$$
c=a\lfloor k/2\rfloor=(R-a)/2,
\qquad c+T/2.
$$

For $X=Q_R-Q_{2R}$, reflection of the two insertions gives

$$
\|\mathbb E[X\mid\mathcal S]\|_2^2
=C(R+a)-2C(2R+a)+C(3R+a),
$$

where $C(t)=\operatorname{Cov}(Q_0,Q_t)$. Positive-transfer covariance decreases with circular distance up to $T/2$. For $T\ge5R+2a$, the right side is at most $C(R)$; $T\ge7R$ suffices for both parities. Thus the same original

$$
H(R)=C(R)/|\kappa|^2
$$

controls the conditional norm. Conditional independence of the two slabs and (2) give

$$
\sup_{\operatorname{Var}F>0}
\frac{|\mathbb E[F(Q_R-Q_{2R})]/|\kappa||^2}
{\operatorname{Var}F}
\le\delta H(R),
\tag{6}
$$

over graph-measurable $L^2$ tests. The excluded coarse case $k=1$ does not occur eventually under refinement. A coincident thin variance is never substituted for this conditional mirror norm.

## 5. What survives for the actual fine-flow square

At each fixed torus, (5)–(6) imply a zero ultraviolet response for every graph test with uniformly bounded variance. If $F_s$ is the actual unit-bounded square flowed on the fine links first and $g_K=\mathbb E[F_s\mid H_K^{\rm graph}]$, then

$$
\mathbb E[g_K(Q_R-Q_{2R})]/|\kappa_K|\longrightarrow0.
$$

The full response equals the response of $F_s-g_K$ up to a vanishing term. No vanishing residual norm or signed lower bound follows. A fixed-torus ceiling suffices for an outer limit of these ultraviolet zeros; it does not authorize an arbitrary joint limit of cutoff and volume.

[The Gaussian counterexample](GAUSSIAN_GRAPH_RESIDUAL.md) addresses the attempted inference from geometric density to a small residual. [The weighted-window estimate](WEIGHTED_WINDOW.md) addresses a finite-time approximation to the signed response. Neither supplies the missing interacting Wilson residual estimate.
