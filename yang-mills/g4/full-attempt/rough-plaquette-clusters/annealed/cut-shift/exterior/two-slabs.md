# Reweighting a whole fluctuating exterior slab

**Result.** In a four-dimensional $SU(2)$ Wilson rectangle, a signed curvature shift survives integration over every link on the source face and throughout the slab behind it. The outer boundary is pinned to identity. The curvature test, its spatial Fourier weights, its transport paths and the additive one-face insertion are those used on the periodic lattice in [PR #59](../wilson.md). The theorem identifies the effect of a fluctuating shared face with a specified far wall. In the full periodic problem the far wall and the rest of the cut also fluctuate.

Embed $[-d,m]\times[0,\ell]^3$ in the periodic torus. The source starts at time zero, $k=m/2$ is an integer, $d/\ell$ and $m/\ell$ stay in compact subsets of $(0,\infty)$, and $H=\max(d+m,\ell)\le\beta^{1/128}$. Take even spatial periods $N$ with $N/\ell$ sufficiently large and temporal period $P\ge2(d+m)+2$. Condition only outside the open rectangle, pinning its tangential boundary and all outside links to identity. All unfixed links inside, including the shared face, are integrated in the actual Wilson measure. Use the original positive-coordinate spatial paths rooted at the source corner on the middle slice. Denote its unchanged law by $\mu$, the original insertion by $G$, and the original torus band-curvature square by $F$. There exists $c>0$, depending on the aspect-ratio bounds, such that on growing admissible rectangles
$$
 \frac{\mu(GF)/\mu G-\mu F}{\sqrt{\operatorname{Var}_\mu F}}\ge c .
$$
This is an ultraviolet result on a specific exterior conditioning. The standard deviation here is for this whole fluctuating rectangle. It differs from both the variance at a prescribed interface and the unconditional periodic variance.

## How much of the imposed wave reaches the cut?

Use link logs scaled by $\sqrt\beta$ in the reference Maxwell measure. The seam source $S$ has a single direction-1 component $(2/\ell)\sin(\pi y/\ell)\sin(\pi z/\ell)$ and $\|S\|^2=\ell$. Write $\lambda=8\sin^2(\pi/(2\ell))$ and $2(\cosh\alpha-1)=\lambda$. On every interior slice resolve the spatial potential into $a_t S$ and its orthogonal complement, with one vector amplitude $a_t$ for the three colours. The spatial curl energy splits since $d_s^*d_s S=\lambda S$ on free edges. In the temporal plaquette energy, the gradient of a temporal link potential is orthogonal to $S$ by summation over the direction-1 line: the endpoints are on fixed lateral walls and the wave is constant along the line. Thus the mode separates even with the full seam fluctuating. Forest-fixed temporal links cause no restriction on any free spatial links. The kinetic and spatial terms for this mode are $\ell|\Delta a_t|^2/2$ and $\ell\lambda|a_t|^2/2$.

Assign the spatial plaquettes on the common face to the upper slab exactly once. Put $z=a_0$. The raw insertion at a unit colour $u$ changes the spatial curvature there and the inward temporal differences, leaving the outward temporal differences in the lower slab unchanged. In the upper Gaussian action this is exactly the substitution $z\mapsto z+u$, including its spatial self-energy. Eliminating all bulk variables therefore gives the seam density proportional to
$$
 \exp[-K|z|^2/2-J|z+u|^2/2],\qquad
 J=\ell[\sinh\alpha\coth(m\alpha)+\lambda/2],\quad
 K=\ell[\sinh\alpha\coth(d\alpha)-\lambda/2].
$$
For instance, on the upper slab the harmonic mode is $a_t=(z+u)\sinh((m-t)\alpha)/\sinh(m\alpha)$. The boundary derivative of its minimum energy is $\ell[(1+\lambda)a_0-a_1]$ with the upper endpoint convention. On the lower slab omitting the shared spatial action replaces $1+\lambda$ by $1$ in that derivative. These give $J,K$ above, with $K>0$. The Gaussian integral runs over **all** orthogonal seam modes as well. They have their unchanged joint law and make no source-dependent contribution to the mean. [Fixed-face mode derivation](../bridge.md)

Let $q$ denote the spatial curl of the prescribed periodic band-pass wave, and set
$$
 b=\langle q,d_sS\rangle\frac{\sinh((m-k)\alpha)}{\sinh(m\alpha)},\qquad
 V=\operatorname{Var}(\langle q,d_sA(k)\rangle)
$$
for one colour in the unchanged joint Gaussian law. After averaging the seam, $\mathbb E(z+u)=Ku/(J+K)$. The cut vector has mean $bKu/(J+K)$ and unchanged covariance $VI_3$ at each fixed direction. The normalizing partition is direction independent by colour symmetry. Hence integrating the colour before normalization gives the signed standardized shift
$$
 D_{\rm joint}=\frac{b^2}{\sqrt6\,V}\left(\frac{K}{J+K}\right)^2.
$$
A full-face calculation at four geometries compares this expression with a direct projection using the rectangular curl matrix, without imposing a mode truncation. [Projection check](slab_check.py)

Both $J$ and $K$ are bounded above and away from zero through refinement at the stated aspect ratios. The unfiltered curl of the zero-extended $S$ is supported inside the spatial box, so $\langle q,d_sS\rangle=N^{-3}\sum_{\mathcal W}|\widehat S|^2\lambda_\perp\asymp\ell^{-1}$ by the [periodic band estimate](../../witness.md). Thus $b\asymp\ell^{-1}$. Variance from the fluctuating seam amplitude alone gives $V\ge b^2/(J+K)$. Conversely every zero-boundary free potential extends by zero to the periodic spacetime torus with the same curl norm. By the variational formula for the norm of the projection onto exact curls, $V$ is at most the periodic Maxwell variance of this same $q$, which is $O(\ell^{-2})$ by its Fourier sum with $P/\ell$ bounded below. The factors in $D_{\rm joint}$ therefore have compatible orders and $D_{\rm joint}$ has a positive uniform floor.

## Control of the compact Wilson integral

For fixed $u$ compare the two full-rectangle integrals, with and without the one-face change. The source root lies on a fixed lateral wall. Relative vertex gauges fix it, and a simultaneous conjugation of all links rotates $u$ while preserving the pinned data. The colour integral can consequently be taken after these scalar calculations.

Use the [relative temporal forest](../../../local-gaussian.md) on the entire rectangle. Each time column is rooted at the bottom, the upper endpoint holonomy is bounded by a strip to the lateral wall, and the bottom, lateral and upper outer links are identity. Every strip has at most $H^2$ plaquettes. If all original plaquettes have $1-\operatorname{Re}U_p\le\eta=\beta^{-4/5}$, each relative-forest link log has norm at most $\rho=C H^2\beta^{-2/5}$. This argument takes place in the contractible rectangle; the surrounding torus adds only identity links. The linear forest estimate for an additive curl follows from the same strips.

In this gauge both local tree transports at a changing edge are within $CH\rho$ of identity. With original log $A_e$, local frame endpoints $g,h$ and $s_e=S_e/\sqrt\beta$, the changed physical log is
$$
 \log\{g^{-1}\exp[\log(g\exp(A_e)h^{-1})+s_e u]h\}
   = A_e+s_e u+O(|s_e|H\rho).
$$
The map is smooth on the common small chart, is exactly $A_e$ at zero displacement, and its displacement derivative differs from the identity by $O(H\rho)$ there by bounded second derivatives. This controls the source-dependent frame error even though the seam itself is integrated. On the common good set every plaquette action differs from the quadratic action with its assigned shifted or unchanged links by $O(\rho^3+(\max|s_e|)H\rho^2)$, from quaternion multiplication and the cosine expansion. The log Haar-density error is $O(\rho^2)$ per link. Summing gives an absolute error in the unnormalized log density bounded by $C\beta H^5\rho^3+CH^4\rho^2=O(\beta^{-1/10})$ for both laws.

Under either compact measure the excluded set has probability at most $\exp(-c\beta^{1/5})$. Each changed link moves by at most $|s_e|$ in the group distance by the Lipschitz bound for the exponential in a bi-invariant metric. Thus any excluded original plaquette still costs at least $c\beta\eta$ in its assigned action. Restricting the forest variables to balls of radius $\beta^{-1/2}$ gives a partition lower bound $\exp[-CH^4(1+\log\beta)]$ for either action, including its fixed faces. For the Gaussian the raw action shift has Euclidean curl norm $O(\sqrt{\ell/\beta})$ since its squared norm is the sum of the inward sheet norm $\|S\|^2/\beta$ and the spatial curl norm $\lambda\|S\|^2/\beta$. Orthogonal projection bounds the original curl mean by this norm and each coordinate variance by $1/\beta$. The mean is $o(\sqrt\eta)$. A union bound and the additive forest estimate put the Gaussian in the common good domain except with exponentially small probability, since the group-versus-additive curl error $O(\rho^2)$ is $o(\sqrt\eta)$. Normalization preserves the stated relative error on that domain.

On the middle slice all nonidentity plaquettes lie inside the rectangle. There $\|q\|_\infty\le C/\ell^2$ by Fourier inversion, hence $\sum |q_p|\le C\ell$. Each nontrivial path segment to an inside plaquette has length at most $H$. On the good set the $\ell\sqrt\beta$-scaled compact cut vector differs from its additive counterpart by at most $CH^7\beta^{-3/10}$, using $O(\rho^2)$ for the plaquette expansion and $O(H\rho^2)$ for transport. Its Gaussian moments through order eight are uniformly bounded by the bounds on $\ell b,\ell^2V$. The compact scaled vector is deterministically $O(\ell^2\sqrt\beta)$ even on the excluded set. Thus the scaled second moments and the baseline fourth moment transfer with error $O(\beta^{-1/10})$. The scaled baseline variance is bounded away from zero. This proves the displayed positive result with signed standardized shift $D_{\rm joint}+O(\beta^{-1/10})$.

The calculation integrates a whole exterior slab and the face at once. A periodic far exterior can carry a field correlated with both the source weights and the cut, as in the [smooth conditioned counterexample](../cavity.md). No uniform probability for the pinned outer environment is assumed. The [actual exterior covariance](periodic.md) retains this dependence.
