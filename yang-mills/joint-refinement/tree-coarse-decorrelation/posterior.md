# A dimension-independent alternative to counting unresolved modes

Use the actual two-time law of the agreed observation, with positive reversible operator $M$ on $L^2(\nu)$. Let $E$ condition on a finite partition of the first observed endpoint $X$, and let $L$ be the centered norm of the table $EME$. For a cell $C$ of positive mass, draw $X$ from $\nu(\cdot\mid C)$, then draw the second observed endpoint $Y$ from its actual conditional law given $X$. Redraw $X'$ independently from the posterior given $Y,C$. This reversible auxiliary update preserves the cell law.

Assume every such cell update has gap at least $\alpha>0$. Its Dirichlet form is the expected posterior variance. Summing over cells and using conditioning gives
$$\alpha\|(I-E)f\|^2\le\mathbb E\,\mathrm{Var}(f(X)\mid Y,C(X))\le \mathbb E\,\mathrm{Var}(f(X)\mid Y)=\langle f,(I-M^2)f\rangle.$$
Both endpoints here are the observed variables. $M^2$ is the composition of observed conditional kernels and is generally different from the compression at twice the physical lag.

At a fixed Wilson cutoff $M$ is compact as a compression of the compact transfer. For its centered top eigenvalue $\lambda>0$ and normalized eigenvector $v$, positivity gives $M\ge\lambda vv^*$ and $L\ge\lambda\|Ev\|^2$. Also $\lambda^2 vv^*\le I-\alpha(I-E)$. For $\alpha<1$, conjugate by the inverse square root of the right side to get $\lambda^2(1-\alpha\|Ev\|^2)\le1-\alpha$. Hence
$$\lambda^2-\alpha L\lambda\le1-\alpha,\qquad
\lambda\le\frac{\alpha L+\sqrt{\alpha^2L^2+4(1-\alpha)}}2.$$
At $\alpha=1$, the same rank-one inequality forces $v=Ev$ and $\lambda\le L$. This recovers the polynomial in [the earlier relative cell estimate](../plaquette-cell-sums/relative.md) with a different sufficient input, $u=(1-\alpha)/\alpha$. The posterior formulation does not sum a trace over arbitrarily many small modes.

For example, independently refresh an unresolved label with probability $1-\rho$ on $m$ equiprobable labels, otherwise keep it. Take an independent observed cell process with a positive centered gap. Conditional on the starting cell, the posterior update of the unresolved label has gap $1-\rho^2$; its contribution to the one-lag trace grows as $(m-1)\rho$ even with fixed $\rho<1$. This illustrates the difference between the two sufficient inputs. For Wilson, a common row component of mass $\epsilon$ throughout a cell would suffice for $\alpha\ge\epsilon$: conditioning additionally on the independent refresh flag bounds the expected posterior variance from below. Quantile binning by itself provides no such lower estimate. Binning $Y$ before computing the posterior only increases its conditional variance and can conceal an unresolved persistent label.
