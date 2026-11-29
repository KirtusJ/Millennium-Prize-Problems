# Revealing the Wilson slice one link at a time

There is a four-dimensional version of the two-slice information test which needs neither a trial vacuum wavefunction nor a Poincaré constant for the full slice. It gives a finite-time sufficient test with an explicit single-link constant. The unresolved estimate concerns conditional expectations under the actual physical thermal law.

Fix an order of the $E$ positively oriented spatial links of $X$. Let $S_i=(U_1,\ldots,U_i)$, with $S_0$ empty. Observe the opposite complete slice $Y$ of the ordinary $2h$-step torus. Fix $2h\ge4$ and spatial sides at least three. Let $G_i$ be the three-component left gradient of the log of the **full Wilson path density** at $U_i$. It is the sum of the derivatives of the six incident plaquette terms, including both temporal faces and four spatial faces. Define
$$
 D_i=\mathbb E[G_i\mid S_i,Y]-\mathbb E[G_i\mid S_i],\qquad
 V_h=\sum_i\mathbb E|D_i|^2 .
$$
It is important here to integrate every unrevealed link of $X$ even when conditioning on $Y$. Using two paths cut at a fully known $X$ estimates a different quantity.

For $s=S_{i-1}$ let $\mu_s$ be the conditional law of $u=U_i$. Its density relative to single-link Haar has log oscillation at most $12\beta$. Before integrating any other unfixed variables, changing $u$ changes only six plaquette terms, each by at most $2\beta$. This pointwise ratio bound survives all the marginalizations and the normalization at fixed $s$. Haar on the unit three-sphere has log-Sobolev constant at most $1/2$ in the convention $\operatorname{Ent}(f^2)\le 2C\int|\nabla f|^2$, by Ricci curvature $2g$. Bounded-density perturbation multiplies the constant by at most $\sup(d\mu_s/du)/\inf(d\mu_s/du)\le e^{12\beta}$. The last step follows also by using the variational formula for entropy as the infimum of $\int [f^2\log(f^2/c)-f^2+c]\,d\mu_s$ over $c>0$, followed by Dirichlet-form comparison. [Bakry–Émery](https://www.numdam.org/item/SPS_1985__19__177_0/) · [Holley–Stroock](https://dspace.mit.edu/entities/publication/9e4cddf5-d77c-400e-b719-5371b8a3625b)

For fixed $(s,y)$ write $d\mu_{s,y}=r(u;s,y)d\mu_s$. Direct differentiation of the positive compact integrals gives $\nabla_u\log r=D_i(u;s,y)$: derivatives of the two unnormalized marginals are the two conditional means of $G_i$, and their conditional normalization factors are constant in $u$. Inserting $f=\sqrt r$ into the one-link inequality and using the chain rule for mutual information gives
$$
 \log\left(1+\sum_{j>0}e^{-2haE_j}\right)\le I(X;Y)
 =\sum_i I(U_i;Y\mid S_{i-1})\le \frac{e^{12\beta}}4 V_h .
$$
The left inequality uses the [physical endpoint kernel](information.md). A strict upper bound $B<\log 2$ on the right yields $\Delta\ge-\log(e^B-1)/(2ha)$. This constant has no spatial-volume exponential. Its coupling dependence is a power of inverse mesh for logarithmic bare coupling. The sum retains its full volume normalization.

A conditional uniform-norm variant has a coupling-independent prefactor. The Haar-geodesic diameter of the unit sphere is $\pi$, so the log ratio has oscillation at most $\pi\|D_i(\cdot;s,y)\|_\infty$. For a tilt of $\mu$ by $e^f$ the relative entropy of the tilted law is $\int_0^1 t\operatorname{Var}_{\mu_t}(f)dt$, with $\mu_t\propto e^{tf}\mu$. The variance is at most one quarter of the squared oscillation. In the last bound above one may therefore substitute $(\pi^2/8)\sum_i\mathbb E_{s,y}\|D_i(\cdot;s,y)\|_\infty^2$.

### What has to be measured or bounded

For any predictor $g_i(S_i)$, expose $(S_i,Y)$ and draw two full Wilson completions conditionally independently. Their product of residual scores $(G_i^{(1)}-g_i)\cdot(G_i^{(2)}-g_i)$ has expectation $\mathbb E|D_i|^2+\mathbb E|\mathbb E[G_i\mid S_i]-g_i|^2$. This gives a sufficient upper test. Another identity avoids fitting the predictor: subtract the independent-completion dot product conditioned on $S_i$ alone from the dot product conditioned on $(S_i,Y)$. The signed difference has mean exactly $\mathbb E|D_i|^2$. Conditional completions require their correct normalized laws; the practical cost of sampling them is open. For a random link index chosen uniformly, multiply its expectation by $E$. One may first reveal a spanning tree. The tree link law conditional on any $Y$ is product Haar by independent endpoint gauge invariance and successive leaf rotations. All increments throughout that prefix vanish. Other orderings also give valid bounds.

At a fixed cutoff this test detects the first gap in its exponential rate. Let $d\nu=\Omega^2dx$, $f_j=\psi_j/\Omega$, $f_{j,i}=\mathbb E_\nu[f_j\mid S_i]$. Relative to $\nu(dx)\nu(dy)$ the jointly observed density is $1+2r_1^h\sum_{E_j=\Delta}f_j(x)f_j(y)+o(r_1^h)$ in $C^1$ by the smoothing bound. Integrate the remaining coordinates with their $\nu$-conditional density. The latter is smooth and uniformly bounded with its first derivatives at fixed cutoff, as its marginal denominator has positive minimum. Marginalizing $Y$ instead removes the first-order term. Consequently
$$
 \lim_{h\to\infty}r_1^{-2h} V_h
 =4\sum_{E_j=\Delta}\sum_i\mathbb E_\nu|\nabla_{U_i} f_{j,i}|^2 .
$$
The coefficient is finite and positive. If every term vanished for one nonconstant $f_j$, each smooth $f_{j,i}$ would be independent of its last variable by connectedness and positivity. The tower property would give $f_{j,i}=f_{j,i-1}$ throughout, contradicting $f_{j,E}=f_j$. Thus a single positive common exponential rate for these aggregated conditional responses at all sufficiently late times would bound every finite-regulator gap. The constants of the fixed-regulator expansion are uncontrolled under refinement. The interacting four-dimensional physical-time decay remains to be proved.
