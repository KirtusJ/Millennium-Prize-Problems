# Averaging before normalizing a signed curvature sum

The [typical strip estimate](typical-ribbon.md) yields a relative, fully averaged result on a growing family of observables in the four-dimensional interacting Wilson theory. On a one-cell-wide open ribbon with $L\asymp R$ consecutive plaquettes at fixed physical length in the box core, put
$$
 F_b=\sum_{i=1}^{L} b_i\,\tfrac12\operatorname{Re}\operatorname{Tr}U_{p_i},
 \qquad b\in\mathbb R^L .
$$
Here the real part of the usual two-dimensional trace is divided by two. Denote by $B$ the full pinned-cube update generator acting in the full equilibrium Hilbert space and by $B_{\rm in}$ its interior form. Fix $u_e\ge w_{\min}>0$ throughout the strip and $u_e\le1$. On the prescribed logarithmic trajectory,
$$
 \inf_{b\ne0}
 \frac{\|B F_b\|_2^2}
      {\langle F_b,B_{\rm in}F_b\rangle}
 \ \ge\ c w_{\min} e^{-5\beta}(1-o(1)) .
$$
Both averages are taken in the actual, unconditioned periodic Wilson law before the ratio is formed. The error is uniform in all deterministic real coefficients, with arbitrary sign and growing dimension. Subtracting any constant from $F_b$ leaves both forms unchanged.

Indeed each cell has two private longitudinal rail links, and all $2L$ are distinct. Updating one of them affects just its one summand. Its one-link conditional Haar density is tilted by a linear field of norm at most $6\beta$, hence bounded below by $e^{-12\beta}$ relative to Haar, uniformly over all other links. With the others fixed, the normalized plaquette trace is a unit linear coordinate of its unit quaternion. Under Haar that coordinate has variance $1/4$. Taking the infimum of the squared error over constants gives the conditional lower bound $e^{-12\beta}/4$. Therefore
$$
 \langle F_b,B_{\rm in}F_b\rangle
 \ge \tfrac12 w_{\min} e^{-12\beta}\sum_i b_i^2,\qquad
 \|F_b\|_\infty^2\le L\sum_i b_i^2 .
$$
In the additive-error formula the relative loss is at most $2 w_{\min}^{-1}e^{12\beta} L(3L+1)\mathbb P(H)$. The exterior estimate $\mathbb P(H)\le L e^{-c h}$, $h\asymp e^\beta$, dominates this entire factor since $\log L=O(\beta)$. This proves the result, including the normalized sum and oscillatory choices of the coefficients. Restoring $R^2$ gives a diverging margin of order at least $R^{2-55/(3\pi^2)+o(1)}$ for this restricted interior estimate.

There is no spatial susceptibility ceiling or lower bound on the physical transfer energies in this argument. The denominator here is the sum of single-link conditional variances; a susceptibility would use the full variance of the spatial sum. For outer-exterior-dependent coefficient vectors an exceptional configuration could receive disproportionate weight. A relative conclusion for arbitrary such choices still requires an estimate on their concentration.
