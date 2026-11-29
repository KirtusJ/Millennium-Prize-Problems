# Can the two kinds of time increments become parallel?

Take the infinite-time vacuum of the finite, periodic spatial $SU(2)$ Wilson box. Fix a physical lag $t=ka$, a physical block side and the box side along refinement. Work on centered, real, gauge-invariant slice functions with $T=S^k=e^{-tH}$. The projection $C$ retains each cluster's internal shapes and alignments. The projection $R=P_1-P_J$ extracts information supplied by the two intervening planes after conditioning on the joint retained data. Thus $CR=0$ in the true vacuum Hilbert space. The estimates below apply to the complete spaces, including tests which change with the cutoff. Positive transfer and all finite-cutoff inverses used below follow from the Wilson transfer construction and the existing finite-box minorization. [Projection definitions](buffered-orientation.md) · [Lüscher's construction](https://bib-pubdb1.desy.de/record/396349) · [Finite-box minorization](wilson.md)

**Answer at this stage.** At each finite cutoff the maximal absolute increment correlation is strictly below one. A mixed mode approaching one along matched refinement remains possible. It would force a divergent, normalized sum of *retained-shape* autocorrelations. If both individual tests have a deficit bounded away from zero, it would also require both observables to fluctuate inside the small-field region. The estimate below quantifies how much variation each observable must retain there.

## A bound using only the retained shape

For unit $g\in C$, write $m_j=\langle g,T^jg\rangle$, $m_0=1$, and define
$$
M(g)=(1-m_1)\sum_{j=0}^\infty m_j.
$$
These are endpoint autocorrelations at true physical lags $jt$. Powers of the transfer compressed to the shapes can give different answers. For any unit $h\in R$, put $n_1=\langle h,Th\rangle$. For the endpoint differences $\Delta g=g(X_t)-g(X_0)$, $\Delta h=h(X_t)-h(X_0)$ one has
$$
|\operatorname{Corr}(\Delta g,\Delta h)|^2
=\frac{|\langle h,Tg\rangle|^2}{(1-m_1)(1-n_1)}
\le 1-\frac{1}{M(g)}.
$$
Indeed put $K=I-T$. The increment correlation is the cosine between $K^{1/2}g$ and $K^{1/2}h$. The latter is orthogonal to $K^{-1/2}g$ by equal-time orthogonality. Subtract from $K^{1/2}g$ its projection along $K^{-1/2}g$. Their inner product is one, and the two squared norms are $1-m_1$ and $\sum_jm_j$. This proves the inequality, with equality in the maximization over all $h\perp g$ when the projected vector is nonzero. The maximizing vector need not belong to $R$. The sum is taken at each finite cutoff before comparing regulators. A finite partial sum supplies a **lower** bound on $M(g)$ and cannot certify an upper bound on the angle.

A uniform upper bound on $M(g)$ over all retained shapes and refinements would exclude the mixed mechanism even if some orthogonal fine states were arbitrarily slow. A single exponential $m_j=\lambda^j$ has $M(g)=1$ at every relaxation rate. It cannot couple to an equal-time orthogonal test through the increments. Near-perfect coupling needs a spread of relaxation rates sampled by the **same** shape observable.

**Actual Wilson regimes.** If $\|T\|_0\le q<1$, put $d=1-q$. On $d\le x\le1$, $x^{-1}\le(1+d-x)/d$. Applying this to $K$, then maximizing the quadratic $x(1+d-x)$, gives $M(g)\le(1+d)^2/(4d)$ and
$$
c=\sup_{g,h}|\operatorname{Corr}(\Delta g,\Delta h)|\le q/(2-q).
$$
At $\beta=0$, $c=0$. In the proved strong-coupling region take $q=(18\tanh\beta)^k$. For arbitrary positive $\beta$ at finite side $N$ one may use $q=(1-e^{-6\beta N^3})^k$. The latter tends to one along the growing-coupling, fixed-physical-box refinement. It cannot distinguish a genuinely slow mixture from deterioration of the estimate. The angle inequality is the orthogonal-vector case of Wielandt's inequality applied to $K^{1/2}$. [Wilson estimates and their range](wilson.md) · [Lin and Sinnamon](https://arxiv.org/abs/1201.6294)

## Two physical lags and a finite stopping test

Orthogonality also gives $\langle h,Tg\rangle=\langle h,Tg-m_1g\rangle$. Consequently
$$
|\operatorname{Corr}(\Delta g,\Delta h)|^2
\le \frac{m_2-m_1^2}{(1-m_1)(1-n_1)}.
$$
For example, a proposed pair with both one-lag deficits at least $1/2$ and absolute correlation at least $0.99$ requires $m_2-m_1^2\ge0.245025$. The same bound holds upon exchanging $g$ and $h$. This tests a specified witness. A bound on the entire residual deficit and a uniform shape spread estimate would be required for a sector-wide upper test by this route. Lean checks the real inner-product inequality with $x=Tg$. Identifying $\|Tg\|^2=m_2$ uses vacuum self-adjointness. [Lean proof](Increment.lean)

**A class of mixed pairs excluded on the matched Wilson trajectory.** Let $D$ be the event that any of the $3b^3$ block vectors exceeds length $\tau$. The [conditional Wilson moment estimate](shape-scale.md) gives $T^j1_D\le p=\min(1,3b^3 h_r^3/\tau^2)$ for all positive integer $j$, with $h_r=O((1+\beta)/r)$. It gives $m_1,m_2\le p$ for every unit centered shape constant on the bulk $D^c$. For $p<1$ the two-lag inequality therefore gives
$$
|\operatorname{Corr}(\Delta g,\Delta h)|^2(1-n_1)\le p/(1-p).
$$
Along logarithmic refinement take $\tau\to0$ slowly enough that $p\to0$. If the residual has one-lag deficit bounded below, **every such excursion shape has vanishing increment correlation with it**, uniformly over the pair. If one of these shapes nevertheless has nearly parallel increments with a residual, the residual must itself have deficit $O(p)$. The statement also holds after interchanging the roles. Thus a genuinely mixed obstruction with both pure deficits positive must use variation *inside* the shrinking bulk on both sides.

There is a quantitative version for arbitrary unit tests. In centered full slice space let $E$ project onto all functions constant on $D^c$. This projection need not preserve $R$. At doubled lag the same Wilson estimate gives $\|TE\|\le\sqrt p$. Orthogonality at equal time gives
$$
\|(I-E)g\|\ \ge\ |\operatorname{Corr}(\Delta g,\Delta h)|\sqrt{(1-m_1)(1-n_1)}-\sqrt p,
$$
by bounding $|\langle h,Tg\rangle|$ after splitting $g=Eg+(I-E)g$. The corresponding inequality holds for $h$ by reversibility. Here $(I-E)g$ is exactly the fluctuation of $g$ about its conditional mean *within the bulk*, extended by zero on $D$. The estimate permits signs or quantiles to resolve very small fields. The scalar excursion bound is ineffective for the archived $r=1,2$ samples where $p=1$ at small thresholds.

There is a second stopping test if operator bounds are available. Set $W=C+R$, $u_j=\|CT^jC\|$, $v_j=\|RT^jR\|$. For any fixed positive integer $j$,
$$
\|WTW\|^j\le\|WT^jW\|
=\|T^{j/2}WT^{j/2}\|\le u_j+v_j .
$$
The first inequality is scalar Jensen on each unit vector's spectral measure. The last follows by adding the two positive terms from $C$ and $R$. If $u_j+v_j\le1-\eta$ uniformly for even one fixed $j$, the joint deficit at lag $t$ is at least $1-(1-\eta)^{1/j}$ and the angle bound above applies on $W$ with $q=(1-\eta)^{1/j}$. In the opposite direction a sequence of pairs with absolute increment correlation tending to one forces $\|WTW\|\to1$. The two-dimensional deficit matrix has diagonal $1-m_1,1-n_1$ in $[0,1]$ and determinant $(1-m_1)(1-n_1)(1-\operatorname{Corr}^2)$, so its smaller eigenvalue tends to zero. Hence $u_j+v_j\ge1-o(1)$ for every fixed physical multiple $jt$. This order of limits matters. A single measured feature gives a lower bound on a sector norm only in the exact vacuum variational problem. [Noé and Nüske on variational transfer estimates](https://arxiv.org/abs/1211.7103)

## What the available Wilson records can test

For the side-five coarse grid choose the cut $j_{\rm cut}=1$. The root and its first positive $x$ neighbor lie in the same retained cluster. Their signed $xy$ Gram entry and its sign therefore give two legitimate shape tests for this cut. We reused the four archived evaluation chains at fine sides 5 and 10. The lag is $L/5$ in each case and the second lag is $2L/5$. For each column we center and normalize the coordinate on the indicated chain, average over configurations and all periodic time origins, and form the difference without clipping. No transfer spectrum was fitted. [Original sampling and held-out design](resolution.md)

| Fine side | Start | $m_1$ Gram | $m_2$ Gram | $m_2-m_1^2$ Gram | $m_2-m_1^2$ sign |
|---:|---|---:|---:|---:|---:|
| 5 | Cold | .0471 | .0054 | .0032 | .0191 |
| 5 | Hot | −.0028 | .0350 | .0350 | −.0005 |
| 10 | Cold | −.0269 | −.0404 | −.0411 | −.0463 |
| 10 | Hot | −.0155 | −.0032 | −.0035 | .0073 |

Four of the eight full estimates are negative. For the side-five cold Gram value the two half-chain estimates are .0765 and −.0776. The finite temporal period is $L$, and the samples within a chain share time origins and successive sweeps. These numbers supply neither a vacuum bound for this pair nor a sector-wide exclusion. No new trajectories were run.

**Sharpness and failed converse.** In the [balanced hidden-sign example](shape-mixing.md), with the two-plane parity visible, $m_j=\rho^j/2$ for $j\ge1$. The residual completes the hidden sign and the absolute increment correlation is exactly $\rho/(2-\rho)$. Both the integrated and two-lag angle bounds are attained. For a separate control keep the hidden sign $H$ in the dynamics but observe only its noisy shape $X$ and an independent fair plane sign $Z$. Every observed plane residual (spanned by $Z,XZ$) has zero mixed increment with $X$, while $\sum m_j=1+\rho/[2(1-\rho)]$ diverges as $\rho\uparrow1$. A large shape return alone cannot locate its partner on the two planes. [Executable controls and full split-chain output](increment_checks.py) · [PCP read-backs](increment-receipts.json)

One more control tests the pure-deficit qualification. In the visible parity example set $\mathbb E[H\mid X]=\sqrt\eta X$ and $\rho=1-\eta^2$. Then $m_1=\rho\eta$, $m_2=\rho^2\eta$ both vanish, the residual deficit is $1-\rho(1-\eta)\sim\eta$, and the squared increment correlation tends to one. This example tests the moment inference only. It supplies no excursion set of the Wilson model.

**Handoff to Z4.** The outstanding interacting estimate can now be posed using the shapes alone. Bound the supremum of $M(g)$ for the true vacuum on the matched trajectory, or bound the two-lag spread relative to the two pure deficits. In an attempted disproof, retain the actual pair $g,h$ as witnesses and check its mixed matrix element. The hidden-fine control prevents interpreting a large shape return by itself as evidence for that pairing. This addresses the finite-box observation at one physical scale. The continuum construction and infinite-volume mass gap remain open.
