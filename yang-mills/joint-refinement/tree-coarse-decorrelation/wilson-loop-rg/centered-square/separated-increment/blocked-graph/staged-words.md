# Combining A4’s staged private words with the squared density estimate

In PR #56, A4 keeps **all** $r$ fine links of each straight coarse edge. Given the complement of one such edge, its links are independent because two collinear links do not share a plaquette. Adjacent edges may share plaquettes. The joint graph need not factor when all its exterior links are fixed. The following argument gives the squared-density estimate for A4’s construction with the endpoint links included. It also applies to other private-word families satisfying the conditional assumptions below. [A4’s geometry, including the periodic cut](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/b1c41264e6f88d9b02ce04ff5e1dfaf5c5014e9a/yang-mills/joint-refinement/spatial-flow-continuation/STRAIGHT_GRAPH.md) · [G4’s interior-link construction](graph.md)

## Conditional density recursion

Let $Z$ be the shared exterior and order the words $W_1,\ldots,W_d$. Assume the full private-link complement for word $i$ contains $Z,W_1,\ldots,W_{i-1}$ as measurable variables. Its conditional density against Haar is between $1-\varepsilon_i$ and $1+\varepsilon_i$, $0\le\varepsilon_i<1$, almost surely. Conditioning down to $Z$ and the preceding words gives the same two bounds, by the tower property. Denote the resulting one-word kernel by $f_i^z(w_i\mid w_{<i})$. Finite compact group products are standard Borel, and each prefix law given a typical $z$ is equivalent to the corresponding product Haar by successive strict lower bounds. Thus for almost every pair $z,z'$ the bounds are valid at common Haar-almost-every prefix.

For each allowed prefix, write $f=f_i^z$, $g=f_i^{z'}$. Their normalization and pointwise bounds give
$$
 \int f^2/g=1+\int(f-g)^2/g\le1+4\varepsilon_i^2/(1-\varepsilon_i).
$$
The conditional joint density $p_z(w)$ is the product of its sequential kernels. In $\int p_z^2/p_{z'}$ integrate the **last** word first. Its conditional integral obeys the preceding bound uniformly in the prefix. Repeat backwards to obtain
$$
 1+\chi^2(p_z\Vert p_{z'})\le
 K_*=\prod_{i=1}^d\left(1+\frac{4\varepsilon_i^2}{1-\varepsilon_i}\right).
$$
Jensen for $1/t$ then bounds $\chi^2(p_z\Vert\bar p)$ by $K_*-1$, with $\bar p=\mathbb E p_Z$ the actual joint marginal. The conditional variance contraction is at most $\delta=\min(1,K_*-1)$ for every centered square-integrable graph test. This proof uses neither independence of the words given $Z$ nor a gauge choice. For a nonuniform family it suffices that $\sum_i\varepsilon_i^2/(1-\varepsilon_i)\to0$.

## A shrinking graph with an explicit sufficient constant

On the original unfixed periodic Wilson torus use A4’s one-word parameter
$$
 \varepsilon=\frac{3\pi e}{4}(1+6\beta)^{3/2}
 \left(\frac{4\beta}{1+4\beta}\right)^{r-2}
$$
for the $r$ links, with exact Haar at $\beta=0$. Set $a_K=uL^{-K}$ for integer $L\ge2$, $\beta_K\le c_+K+c_0$ with $c_+>0$, and take $r=L^{\lceil\log_L(CK^2)\rceil}$. On commensurate fixed tori $r$ eventually divides the fine spatial period and $CK^2\le r<LCK^2$. The number of words is at most a torus-dependent constant times $K^{-6}L^{3K}$. From $(4\beta/(1+4\beta))^{r-2}\le\exp[-(r-2)/(1+4\beta)]$ one obtains
$$
 d\,\varepsilon^2\ \le\
 C_{\rm torus}K^{-3}\exp\!\left[(3\log L-C/(2c_+))K\right].
$$
The additive $O(1)$ in the damping exponent from $c_0$ and the lost two powers is absorbed in $C_{\rm torus}$. Consequently **$C\ge6c_+\log L$ suffices, including equality**. The physical graph spacing $a_K r$ tends to zero. No optimal constant is claimed. On a fixed torus with the separated-pair ceiling $H(R)$, the shifted-seam inequality gives $|M_B|/(|\kappa|\sqrt{\operatorname{Var} B})\le\sqrt{H(R)\delta}$. This tends to zero in the ultraviolet for the whole graph. The outer limit of those zeros follows in the prescribed order. The fine-flow prediction residual still needs a **signed** Wilson bound. [Odd- and even-side seam proof](graph.md) · [Finite-window signed target](bridge-window.md)

An exact rational example has six words whose conditional distributions depend on both their predecessor and a common unobserved sign. Its graph marginal is non-Haar and its two directional $\chi^2$ divergences are unequal. Both satisfy the sequential ceiling. The 64-outcome control and a hosted PCP challenge are included in the record. A4’s contemporaneous isolated Wilson plaquette also has a designed temporal transfer with zero overlap. The two groups’ examples use different temporal kernels and neither supplies a counterexample to the four-dimensional measure. [Exact control](controls.py) · [A4’s compact plaquette example](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/b1c41264e6f88d9b02ce04ff5e1dfaf5c5014e9a/yang-mills/joint-refinement/spatial-flow-continuation/WILSON_PLAQUETTE_CANCELLATION.md)
