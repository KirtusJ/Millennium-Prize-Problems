# A colour-neutral response across the block

On the four-dimensional open $SU(2)$ block of the [Dirichlet comparison](local-gaussian.md), prescribe a spatial transverse wave on each of the two time faces. Every tangential link on the lateral walls is the identity. The two faces are $\ell$ lattice spacings apart. The following mixed response cancels each boundary's separate weight exactly and detects whether the Wilson interior couples the two prescribed fields.

Let $\psi(x)=\sin(\pi x_2/\ell)\sin(\pi x_3/\ell)$. On the bottom and top faces take only the direction-1 links to be nonidentity, with principal log $s\psi(x)$ and $r\psi(x)$, respectively. Here $s,r\in\mathbb R^3$ are colour vectors in the same boundary frame. The sine vanishes where a direction-1 link also lies tangent to the lateral walls. Define $Z(s,r)$ using the exact Wilson integral of the preceding note. For fixed vectors $\tau,\sigma$ put
$$
 C_\ell=\ell^3/4,\qquad
 s=\sqrt{\ell/(\beta C_\ell)}\,\tau,\quad
 r=\sqrt{\ell/(\beta C_\ell)}\,\sigma .
$$
These are admissible for large $\beta$, uniformly on bounded colour vectors and $2\le\ell\le\beta^{1/64}$. Write $\lambda_\ell=8\sin^2(\pi/(2\ell))$, $\alpha_\ell=\operatorname{arcosh}(1+\lambda_\ell/2)$ and $k_\ell=\ell\sinh\alpha_\ell/\sinh(\ell\alpha_\ell)$. Then
$$
 \log\mathcal R(s,r)
 :=\log\frac{Z(s,r)Z(0,0)}{Z(s,0)Z(0,r)}
 = k_\ell\,\tau\cdot\sigma+O(\beta^{-3/40}).
$$
The estimate includes nonparallel endpoint colours. At any $\ell\ge2$ no plaquette in the fixed boundary action meets both prescribed time faces. Its four contributions in the log ratio cancel. The same formula therefore holds if each Dirichlet integral omits its fixed plaquette weights.

## Minimizing over every interior link

Extend the direction-1 potential by $u_t\psi(x)$ at all times, with all other directions zero. The endpoints of $u$ are $s,r$. This extends the face data and respects the relative temporal forest. Its squared curl equals
$$
 C_\ell\left(\sum_{t=0}^{\ell-1}|u_{t+1}-u_t|^2
               +\lambda_\ell\sum_{t=0}^{\ell}|u_t|^2\right).
$$
Indeed there are $\ell$ edges along direction 1 for each transverse site. The squared sine sums in the two remaining spatial directions are $\ell/2$ apiece, and their Dirichlet difference energies each have eigenvalue $4\sin^2(\pi/(2\ell))$. The second sum includes the two endpoint slices.

The first variation in every free direction-0, 2 or 3 link vanishes. The contributions of the two incident faces with direction 1 have opposite signs, and the curl is independent of $x_1$. If one of those faces is missing, the varied edge is tangent to the boundary at $x_1=0$ or $\ell$ and fixed. For every free direction-1 edge the variation vanishes precisely when $u_{t+1}+u_{t-1}=(2+\lambda_\ell)u_t$ at interior times, using the spatial sine eigenvector. Thus the field is stationary against **all** free curls. Orthogonality gives the global minimum by the squared-norm identity. [Formal check of the variational step](DirichletComparison.lean)

Writing $\alpha=\alpha_\ell$, the solution is
$$
 u_t=\frac{\sinh((\ell-t)\alpha)s+\sinh(t\alpha)r}{\sinh(\ell\alpha)} .
$$
Summing by parts, the minimized energy divided by $C_\ell$ is $s\cdot[(1+\lambda_\ell)s-u_1]+r\cdot[(1+\lambda_\ell)r-u_{\ell-1}]$. Its mixed term is $-2\sinh(\alpha)\,s\cdot r/\sinh(\ell\alpha)$. Multiplication by $-\beta/2$ in the log partition function and subtraction of the two single-face energies give the stated positive sign. The determinant cancels and the four block-comparison errors are uniform in the directions of the endpoint colours.

## Integrating out relative colour orientation

Integrate the positive ratio $\mathcal R(s,\operatorname{Ad}_g r)$ against probability Haar on $SU(2)$. The one-face partition $Z(0,\operatorname{Ad}_g r)=Z(0,r)$ by a constant gauge rotation of the entire block. This exactly specifies the orientation-averaged observable. Uniformity of the log error and positivity allow integration of the exponential. The adjoint action sends a direction to uniform measure on $S^2$, hence
$$
 \int \mathcal R(s,\operatorname{Ad}_g r)\,dg
   =\frac{\sinh x_\ell}{x_\ell}\big(1+O(\beta^{-3/40})\big),
 \qquad x_\ell=k_\ell|\tau|\,|\sigma|.
$$
Use the continuous value one at $x_\ell=0$. Along any admissible sequence with $\ell\to\infty$, $\ell\alpha_\ell\to\sqrt2\pi$ and $k_\ell\to k_*=\sqrt2\pi/\sinh(\sqrt2\pi)>0$. For unit endpoint amplitudes the limiting connected excess is $\sinh(k_*)/k_*-1>0$. The signed linear term averages to zero. Averaging the **partition ratio** retains an even response. No lower bound on the response to every individual relative orientation is asserted. Rotating just the top prescribed field changes its orientation relative to the bottom and the fixed lateral wall transports. A common constant rotation is a symmetry of the full integral.

This couples prescribed transverse fluctuations through an increasing number of true Wilson time steps. Their physical separation $a\ell$ and wavelength $O(a\ell)$ shrink in logarithmic refinement. Already in the matching Maxwell problem a tube of the same transverse width but $j\ell$ steps in time gives mixed coefficient $\ell\sinh\alpha_\ell/\sinh(j\ell\alpha_\ell)$ with the same endpoint scaling. It can go to zero exponentially in $j$. Uniform transport of physical **low** modes at a fixed positive separation, integration of the lateral boundary law and passage to infinite volume remain open. This calculation also does not supply the normalized flowed-loop response on the torus. [Periodic Wilson-loop problem](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/52) · [Classical background fields in the Schrödinger functional](https://arxiv.org/abs/hep-lat/9207009)

## Integrating the temporal seams in the compact theory

The calculation extends to a rectangular tube of time length $m=j\ell$ with three spatial sides $\ell$, whenever $2\le\ell\le m\le\beta^{1/64}$. Integrate the intermediate slice fields at $t=\ell,2\ell,\ldots,(j-1)\ell$ with probability Haar on **every** free seam link. Only the tangential edges of the outer boundary stay prescribed. In the product of closed slab integrals each spatial plaquette in an internal seam appears twice, including those at the lateral wall. Divide by its Boltzmann factor once. Each other plaquette appears once. This gives the actual Wilson integral on the union. We fix the relative gauge directly on the entire rectangle for the Gaussian comparison. The free calculation never integrates an unrestricted noncompact gauge orbit.

Here are the error bounds when $j$ varies. On the full rectangle, put $M=\max(m,\ell)=m$. The number of links and faces is $O(M^4)$, the vertical strips have length at most $M$, and the comparison to a lateral wall uses at most $M^2$ faces and $3M$ boundary links. Relative forest fixing on the whole rectangle has one incoming edge per strictly interior vertex. Hence both the additive and compact bounds for free links hold with $M$ replacing the cube side. In each of the four partition functions, the exterior data obey the same cutoff for bounded $\tau,\sigma$. The Wilson estimate from the small integration balls costs at most $CM^4(\log\beta+1+\beta b_0^2)=o(\beta^{1/5})$. The Gaussian boundary curl mean has norm at most $CM^2b_0=o(\sqrt\eta)$ and the covariance bound is still $1/\beta$ coordinatewise. On the common good set the log density error is bounded by $C(\beta M^8\eta^{3/2}+\beta M^{12}\eta^2+M^8\eta)\le C'\beta^{-3/40}$. Thus the two normalized tail estimates and the relative partition estimate apply separately to the entire tube at each boundary choice. No error proportional to $j$ is accumulated by replacing individual kernels.

The temporal recurrence now has its far endpoint at $m$. Transversality and the spatial normalization remain unchanged. Replace $k_\ell$ everywhere in the mixed response by
$$
 k_{\ell,j}=\frac{\ell\sinh\alpha_\ell}{\sinh(j\ell\alpha_\ell)} .
$$
At fixed $j$ with $\ell\to\infty$, its limit is $\sqrt2\pi/\sinh(j\sqrt2\pi)>0$. Consequently the compact orientation-averaged excess survives exact integration across any fixed number of these temporal seams. When $j\to\infty$ in the allowed window the ratio tends to one for bounded amplitudes. Indeed $\ell\alpha_\ell$ stays bounded away from zero and $\ell\sinh\alpha_\ell$ stays bounded. The absolute comparison error can exceed the Gaussian excess in a long tube, so an exponential **relative** rate for the connected Wilson signal does not follow. The outer lateral boundary remains fixed. [Seam counts and full free-curl stationarity](boundary_controls.py)

As a finite independent check of the seam integration, the $2\times2\times2$ spatial box with four time steps has six free spatial links on the middle slice in the common relative forest. In the reference Gaussian, integrating the other 13 one-colour coordinates and then those six gives the same determinant and the same mixed log ratio $1/102$ as the unsplit calculation. The numerical check assembles both original slab Hessians and subtracts the duplicated seam curl before integrating. [Direct seam calculation](boundary_controls.py)
