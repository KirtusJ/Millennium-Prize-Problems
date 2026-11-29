# A local boundary test for the norm itself

The positive two-offset difference in the [main note](README.md) rules out a purely static contribution. For the narrower goal of certifying a denominator, one can avoid a fourth cumulant and a second offset entirely. The following identity works directly on each finite Wilson time circle of even period, and yields a sufficient lower test in the prescribed order of limits.

Put the site reflection at time zero, with the second fixed plane at half the period. Fix the spatial link configurations on both of these slices, denoting the joint data by $\mathcal B$. Every plaquette either lies on an interface or has all its remaining links in one open half. Product Haar and the Wilson density therefore factor on the two halves conditional on $\mathcal B$. Reflection identifies their conditional laws. This argument uses the original link integral before any gauge fixing. Spatial seam observables may be passed to a gauge-invariant subalgebra afterward. For the bare real defining trace at $R/2$ put $m=\mathbb E[Q_{R/2}\mid\mathcal B]$. At the finite cutoff,
$$
 W_{s,K}(R)-|w_{s,K}|^2=\operatorname{Var}(m)/|\kappa_{s,K}|^2 .
$$
For a gauge-invariant **local seam observation** $\mathcal D\subset\mathcal B$, the right side is at least $\operatorname{Var}(\mathbb E[Q_{R/2}\mid\mathcal D])/|\kappa_{s,K}|^2$. This bound increases when one refines $\mathcal D$. It also holds if only a bounded physical patch on the first fixed plane is observed and the entire return seam is integrated out. Dropping the return factor from the joint law would change the conditional means. [Time-circle transfer and return seam](../spatial-shift.md)

For example, take two disjoint local seam events $A,B$ of probabilities $p_A,p_B>0$. The least-squares lower bound using the two conditional means is
$$
 H_{s,K}(R)\ \ge\
 \frac{p_Ap_B}{p_A+p_B}
 \frac{\left|\mathbb E[Q_{R/2}\mid A]-\mathbb E[Q_{R/2}\mid B]\right|^2}
      {|\kappa_{s,K}|^2}.
$$
To see this, retain the $A$ and $B$ contributions to the variance and minimize $p_A|m_A-c|^2+p_B|m_B-c|^2$ over $c$. Values on the complement need no estimate. The same bound, with $B=A^c$, is the projection onto a centered binary probe. Numerator and probabilities must come from the **unmodified Wilson law** at each regulator. Along the specified sequence a positive lower limit of this product suffices, even without separate limits for the two conditional means. The events may be transported with the physical block. No uniform lower bound is claimed here for two explicit continuum Wilson events.

There is a concrete seam observation which works at fixed cutoff: the trace $Q_0$ of the same square on the entrance. If $c=\operatorname{Cov}(Q_0,Q_j)>0$ for the insertion at lag $j$, the layer-cake formula $Q_0=-1+\int_{-1}^1\mathbf1_{\{Q_0>z\}}\,dz$ gives a threshold with $\operatorname{Cov}(\mathbf1_{\{Q_0>z\}},Q_j)\ge c/2$. Projecting onto this binary observation gives a bare reflected norm at separation $2j$ of at least $c^2$, since the indicator variance is at most $1/4$. The [inverse-moment proof](fixed-cutoff.md) gives a positive value of $c$ uniformly over volumes at fixed regulator. The optimizing threshold can depend on the regulator and volume.

We tested the normalization in the physical four-link $\mathrm Q_8$ cycle. With period eight, the scalar defining trace measured one step inside the half has mirror separation two. Given conjugacy classes $x,z$ on the two seams, its conditional mean is $[TQT^3]_{xz}/[T^4]_{xz}$. The seam weights are $[T^4]_{xz}[T^4]_{zx}/Z$. Summing all 25 pairs reproduces $C_2$ as the variance of these conditional means. Taking $A$ and $B$ to be the two central entrance classes, while integrating the return, yields a strictly positive lower bound. This tests the local-event instrument in a case with a known exact result. [Rational replay](finite_cycle.py) · [Recorded results](checks.json)
