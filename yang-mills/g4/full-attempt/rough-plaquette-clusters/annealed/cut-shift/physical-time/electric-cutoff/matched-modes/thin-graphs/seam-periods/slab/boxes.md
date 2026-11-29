# A fixed physical box test for the four-dimensional transfer

The quantity in this test is a relaxation rate for the *classical spacetime* Wilson heat bath. The conclusion concerns energies of the physical transfer. Use unit-rate clocks on each four-dimensional link, normalized Haar and strictly positive periodic Wilson densities. Let $E_e$ integrate link $e$ conditionally on all others, $Q_e=I-E_e$ and $G=\sum_e Q_e$. Write $g$ for a lower bound on the $L^2$ gap above constants of $G$ throughout sufficiently long even time tori at the fixed spatial regulator. It suffices to work on spacetime-gauge-invariant functions. Then on even nondegenerate four-tori
$$
 a\Delta_{\rm phys}\ge \tfrac18\operatorname{arsinh}(\sqrt g/18).
 \tag{1}
$$
In particular a rate $g\ge c a^2$ with a common $c>0$ along refinement and box growth would yield a positive lower bound on finite-regulator physical gaps. A collection of observed autocorrelation times is insufficient to bound the full stochastic gap from below.

### From update time to physical Euclidean time

Each $E_e$ is an orthogonal projection. It preserves gauge invariance by covariance of the conditional Haar integral. A pair commutes unless both links occur in a common plaquette. Each link has at most 18 neighbours. Colour by the direction of the edge and the parity of the sum of its three transverse tail coordinates. On even tori this gives eight classes. Parallel edges in one plaquette have opposite transverse parity. Let $D$ be one ordered sweep, the product of the eight layers of commuting conditional projections. Their common fixed space consists of constants by equivalence of the finite Wilson law to product Haar. The detectability estimate gives, off the constants,
$$
 0\preceq S=D^*D\preceq b I,\qquad b=(1+g/18^2)^{-1}.
$$
The usual projection proof applies on this Hilbert space. For a sequential sweep, the loss in squared norm is the sum of the squared rejected components. To bound the final $\sum_e\|Q_e Df\|^2$, commute each $Q_e$ backward through commuting later factors and telescope at its at most 18 noncommuting later factors. Each rejected norm enters at most 18 such bounds. Cauchy–Schwarz gives $18^2(\|f\|^2-\|Df\|^2)$ as an upper bound, while the gap gives $g\|Df\|^2$ from below for centered $f$. [Anshu–Arad–Vidick](https://arxiv.org/abs/1602.01210)

Take the degree-$k$ Chebyshev polynomial $p_k(s)=T_k(2s/b-1)/T_k(2/b-1)$. It preserves constants at $s=1$, and on $[0,b]$ its norm is at most $2\exp[-2k\operatorname{arsinh}(\sqrt g/18)]$. Suppose two full-slice observables $f_0,f_d$ have support distance $d$ in plaquette adjacency (the temporal lag around either direction of the ring is at least $d$). For $16k<d$,
$$
 \langle f_0,p_k(S)f_d\rangle=\langle f_0,f_d\rangle .
$$
A layer propagates dependence by at most one plaquette adjacency: at the start of the layer put last all projections whose links actually appear in the input, using commutativity. Up to the stated distance the active projections never update a link in the support of $f_0$, so they can be removed from its pairing by self-adjointness. This proves the identity for every monomial and $p_k(1)=1$ gives it for the polynomial. For centered observables Cauchy–Schwarz now bounds their absolute correlation by the Chebyshev norm times their two standard deviations. This estimate has no size-of-support factor. [Gosset–Huang](https://arxiv.org/abs/1509.06360)

At fixed spatial regulator let the time circumference tend to infinity first, then use a normalized physical vacuum eigenfunction at the two slices and send $d\to\infty$ with $k=\lfloor(d-1)/16\rfloor$. Thermal centering tends to vacuum centering and the normalized correlation is $(\lambda_1/\lambda_0)^d$. This proves (1). If $g$ is available on the unrestricted pinned slabs as well, the same filter bounds the full interior-pair maximal correlation of the [three-interval bridge](bridge.md) at separation $h$. In particular this verifies the bridge criterion uniformly in spatial size at sufficiently large $h$ whenever $18\tanh\beta<1$. For that assertion the global or pinned stochastic generator has gap at least $1-18\tanh\beta$. Indeed the single-link influence comparison couples two continuous-time evolutions so the supremum of site disagreements decays as $e^{-(1-18\tanh\beta)s}$ in update time $s$. The union bound introduces the finite number of links as a prefactor. At fixed volume this gives the same lower spectral rate for all bounded functions, and then all of $L^2$ by spectral projection and density. The earlier direct physical strong-coupling estimate has a better constant. [Wilson coupling proof](../strong-coupling.md)

### A local, pinned-box hypothesis

Take a cube of link tails $z+[1,R]^4$, $R\ge4$, with all four positive directions at each included vertex. All other links are pinned. Its conditional law uses just the surrounding plaquette boundary. On this cube give the update at $z+x$ weight
$$
 w(x)=\frac{2}{R+1}\min_{\mu}\{x_\mu,R+1-x_\mu\}
$$
and set $w=0$ outside. Put $W_1=\sum w$, $W_2=\sum w^2$. These sums are over tail sites. There is no direction multiplicity in them. For distinct directions the same tail displacement can occur. Let $D_R$ be the maximum of $\tfrac12\sum_x(w(x)-w(x+d))^2$ over tail displacements $d$ of links in a common face. Write $\gamma_R$ for any lower bound on the gap above constants of the *weighted* heat bath in this one cube for every pinned boundary. A lower bound on the interior-gauge-invariant conditional space suffices for the globally gauge-invariant version.

For periods larger than $2R+2$ the volume-independent implication is
$$
 g\ \ge\ (\gamma_R W_1-18D_R)/W_2 .
 \tag{2}
$$
Indeed $B_z=\sum_e w(x_e-z) Q_e$ acts within each exterior fibre. The local hypothesis gives $B_z^2\succeq\gamma_R B_z$. Translation and summation give $\sum_z B_z=\!W_1G$. The diagonal coefficient in $\sum_z B_z^2$ is $W_2$. For a pair with displacement $d$ the coefficient of its anticommutator is $\sum_xw(x)w(x+d)\le W_2$. For commuting terms the missing weight only decreases the upper comparison with $W_2G^2$. For each of the other pairs use $\{Q_e,Q_f\}\succeq-(Q_e+Q_f)$, from $(Q_e+Q_f)^2\succeq0$. At most 18 losses, each at most $D_R$, enter per link. Thus $\sum_zB_z^2\preceq W_2G^2+18D_R G$. Conditional restrictions of globally invariant functions are invariant under gauge rotations supported strictly inside the cube which preserve the pinned links, and all the local heat baths preserve that space. [Finite-size criteria in higher dimensions](https://arxiv.org/abs/2112.07756) · [Critical inverse-square scaling](https://arxiv.org/abs/2409.09685)

The weight varies by at most $2/(R+1)$ between the relevant tails, including across the support boundary. $W_2\gtrsim R^4$ on the middle half and $W_1/W_2$ is bounded. Hence $D_R/W_2=O(R^{-2})$. For $R\sim\ell/a$ at a fixed physical $\ell$, a strictly positive lower bound on $R^2(\gamma_R W_1-18D_R)/W_2$ would imply a volume-uniform physical transfer gap for all boxes larger than $2\ell$ along the refinement. This reduces the spatial-volume obligation to *one* four-dimensional physical box and its possible Wilson boundary values. A proof of the weighted local bound at weak bare coupling remains open. The physical energy inference also requires the target continuum construction to pass these spectral estimates to its Hilbert space.

### Is the inverse-square threshold attainable?

Use a real massive Gaussian scalar with precision $\mu^2 I-\Delta_{\rm lat}$ in four Euclidean dimensions, here $-\Delta_{\rm lat}$ the positive nearest-neighbour Laplacian and $\mu=ma$. With arbitrary pinned exterior the covariance uses Dirichlet boundary values. Shifting the mean removes the exterior. On first Gaussian chaos the local gap equals the infimum of
$$
 \frac{\|\nabla u\|^2+\mu^2\|u\|^2}{(8+\mu^2)\sum_x |u(x)|^2/w(x)}
$$
over vectors zero off the cube. To see this, residualizing a linear field against all neighbours gives the rank-one projection along its coordinate innovation. Its Gram matrix is the precision divided by its diagonal. Weighting and using the nonzero singular values of the synthesis operator gives the displayed form. On each positive higher chaos the conditional projections are tensor powers of the one-particle projections. $I-P^{\otimes k}\succeq(I-P)\otimes I^{\otimes(k-1)}$ shows their generator has at least the first-chaos gap on symmetric tensors.

Writing $d(x)$ for the minimum distance to a wall, the discrete Hardy inequality on a line, applied from both ends in each of four directions, gives $\sum |u|^2/d^2\le8\sum|\nabla u|^2$ (each one-sided bound is 4). Therefore $\sum |u|^2/w\le\sqrt{2}(R+1)\|u\|\|\nabla u\|$. The quotient is at least $\sqrt{2}\mu/((R+1)(8+\mu^2))$. Choosing $R\sim K/\mu$ with a sufficiently large fixed $K$ beats the loss in (2) and returns an auxiliary lower bound of order $\mu^2$. The transfer bound then has the physical order $m$, independently of spatial volume. For a scalar use its site update graph (degree eight and two colours on even tori). The looser constants in (1)–(2) also suffice. This checks that the pinned-box requirement is achievable for a continuum model with propagating modes.
