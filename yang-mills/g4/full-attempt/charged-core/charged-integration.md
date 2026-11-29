# Integrating the full charged Wilson links at large Higgs stiffness

In the one-cell, trace-zero four-dimensional model with extended coupling $\beta=\beta_s$ and mixed coupling $\kappa=\beta_\parallel$, or equivalently the three-dimensional fixed-length adjoint-Higgs theory in unitary gauge, keep all residual compact abelian phases $\theta_e$. On cubic tori of side at least three (or finite free boxes) there exist absolute constants $C,\varepsilon_0>0$ such that for $\varepsilon=\beta/(2\kappa)<\varepsilon_0$, $\kappa>0$, their exact marginal density relative to product circle Haar is proportional to
$$
 \exp\left[\beta_{\rm eff}\sum_p\cos(d\theta)_p+\sum_X R_X(\theta)\right],
 \quad
 \beta_{\rm eff}=\beta\left(\mathbb E\sqrt{1-y}\right)^4,\qquad
 \sup_p\sum_{X:\,p\in X}e^{m(X)}\|R_X\|_{\rm strip}\le C\varepsilon^2 .
 \tag{1}
$$
Here $y$ has the exponential law of rate $2\kappa$ conditioned on $0\le y\le1$, $m(X)$ counts plaquettes with multiplicity, and the support of each term is connected by shared links. The norm is a supremum over all complex link phases with $|\operatorname{Im}\theta_e|\le1$. Terms can be indexed by clusters with the same support. The constants do not depend on volume, real background, or the absolute magnitude of $\beta$. The regime is anisotropic. The [isotropic core Hessian](README.md) relies on a different estimate.

## A convergent small parameter for the exact compact measure

Both Wilson couplings are nonnegative, with $\kappa>0$. At fixed $\beta$ one has $\beta_{\rm eff}\to\beta$ as $\kappa\to\infty$ by concentration of $y$ at zero.

The $SU(2)$ Haar coordinates are $a=\sqrt{1-y}\,e^{i\theta}$, $b=\sqrt y\,e^{i\varphi}$, with independent uniform $y\in[0,1]$ and circle phases before applying the Higgs weight. This follows from the uniform complex unit sphere in two coordinates. The pinning reduction gives $e^{-2\kappa y}$. Denote the resulting independent charged-link product law by $\nu$, leaving the $\theta$'s fixed. For one face set $d_p=\tfrac12\operatorname{tr}U_p-\cos(d\theta)_p$. Continue the diagonal entries as $\sqrt{1-y}\,e^{\pm i\theta}$, using the inverse matrix for a reversed link. On the strip,
$$ |d_p|\le 3e^4 Y_p,\qquad Y_p=\sum_{e\in p}y_e . $$
Indeed the diagonal-only attenuation costs at most $e^4\sum y_e$. A closed color path switches an even number of times. The six two-switch choices cost at most $(3/2)e^4\sum y_e$ by $2\sqrt{y_i y_j}\le y_i+y_j$. The four-switch choice costs at most $e^4\sum y_e/4$. Every other factor has modulus bounded by its strip factor. This proof works for arbitrary real face flux, including a core.

The exact remaining factor after extracting $\exp[\beta\sum\cos(d\theta)_p]$ is $\mathbb E_\nu\prod_p(1+F_p)$ with $F_p=e^{\beta d_p}-1$. Put $h=3e^4\varepsilon$. The random variable $2\kappa Y_p$ is stochastically dominated by a sum of four independent rate-one exponentials. For $h<1/4$,
$$
 \|F_p\|_{L^4(\nu)}\le q=840^{1/4}h(1-4h)^{-2}.
$$
Use $|e^z-1|\le |z|e^{|z|}$ and the fourth exponentially tilted moment of the Gamma$(4,1)$ law. For any distinct face set $S$, $\mathbb E\prod_{p\in S}|F_p|\le q^{|S|}$, even for neighboring faces. Integrate one independent link at a time using Hölder with exponent four for each incident factor, inserting a unit factor when needed. Each link appears in at most four plaquettes, and the iterated fourth norms are the full product-measure norms.

Expand the product over face subsets. Expectations factor across components in the adjacency graph of faces sharing a link. A connected set $\gamma$ has activity $\mathbb E\prod_{p\in\gamma}F_p$, bounded by $q^{|\gamma|}$; simultaneous sets cannot intersect or be adjacent. The face graph has degree at most 12. At most $144^{j-1}$ connected $j$-sets contain a prescribed face, by a fixed depth-first tour of length $2(j-1)$. For clarity take $u=(200e^2 q)^{-1}\ge1$ when $q>0$ is sufficiently small. After multiplying each activity by $(ue)^{|\gamma|}$, the sum of its incompatible majorants times $e^{|\gamma'|}$ is at most
$$
 13|\gamma|\,(ue^2q)/(1-144ue^2q)\le |\gamma| .
$$
The Kotecký–Preiss expansion of the logarithm is absolutely convergent. Its cluster sum touching a specified face, weighted by $(ue)^{m(X)}$, is bounded by a constant independent of $q$ and the box. For example test the standard rooted bound against a zero-activity singleton incompatible with sets containing that face; the same geometric sum is below one. All bounds apply to majorants, so the sum of the strip suprema is controlled. Clusters with $m(X)\ge2$ consequently give $O(q^2)$ in (1). [Kotecký and Preiss, theorem and rooted estimate](https://www.math.ucla.edu/~biskup/290k.1.24w/PDFs/Kotecky-Preiss.pdf)

For $m=1$, $\mathbb E d_p=( (\mathbb E\sqrt{1-y})^4-1)\cos(d\theta)_p$. Off-diagonal color paths average to zero by the independent $\varphi_e$'s. Subtracting this linear term from $\mathbb E F_p$ leaves $O(h^2)$ uniformly on the strip by the second tilted moment bound. This completes (1); $\beta=0$ is immediate. Each term is invariant under residual real link gauge transformations and under simultaneous charge conjugation $\theta\mapsto-\theta$, by a change of charged integration variables. These properties survive the first-order subtraction. The majorants also define the infinite-lattice potentials by the same finite-support formulas.

## Relative probabilities of a prescribed magnetic core

Fix the same exterior phases in this marginal and in the compact $U(1)$ Wilson law at $\beta_{\rm eff}$. Vary a finite set $B$ of links. Only terms touching one of at most $4|B|$ incident faces can vary. Their summed oscillation is at most $8C|B|\varepsilon^2$. Consequently, for any event depending on these links, its conditional probability under the integrated theory lies between its reference conditional probability times $\exp(\pm8C|B|\varepsilon^2)$. This controls *relative* error even if the reference probability is exponentially small. It includes the principal-angle magnetic charge of a prescribed cube when its boundary links are varied. An unconditional charge fugacity also samples the exterior, whose marginal can change. The [separated-pair action](pair-action.md) instead compares two explicit backgrounds after all charged links have been integrated.

The leading residual action is the compact cosine Wilson action. Göpfert–Mack use the Villain action for their exact Gaussian duality. Equation (1) gives a local analytic perturbation of the matched cosine action; transferring an interacting monopole-gas screening theorem still requires its own argument. [Göpfert–Mack, Appendix A](https://doi.org/10.1007/BF01961240) · [Scope of the logarithmic confinement bound for central $U(1)$](https://arxiv.org/abs/2602.00436)
