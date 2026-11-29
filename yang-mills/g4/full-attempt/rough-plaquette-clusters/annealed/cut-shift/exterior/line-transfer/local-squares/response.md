# Signed response and the loss of residual curvature variance

Use the [local group vectors](wilson.md) and let $S_{\rm loc}=\sum_g |V_g|^2$. To compare with one common source colour, work in the joint law of a unit direction $u$ and the links. Initially $u$ is independent and uniform in the frame of the local source tree. The changed joint law has density $G(u)/c$, where $c$ averages over the links and over $u$. Its link marginal is the original $\nu$. For the two bulk groups $g=L,H$ with low $y,z$, use the short $x$ segments and carry their two vectors from the cut root to the source root by the straight temporal line. At the source root $u$ and the two vectors are in the same frame. The remaining groups enter only through their norms.

Fix the two scalar Gaussian one-face amplitudes $b_L,b_H$ for these same **truncated bulk groups**. Put $B=b_L^2+b_H^2$, $P=u\cdot(b_L V_L+b_H V_H)$ and
$$
 J_t=|V_L-tb_Lu|^2+|V_H-tb_Hu|^2+\sum_{g\ne L,H}|V_g|^2 .
$$
The quadratic identity $J_t=S_{\rm loc}-2tP+t^2B$ holds on every field and colour. Hence, when $B>0$, choosing $t_*=\nu P/B$ gives the exact population decomposition
$$
 \frac{(\nu-\mu)S_{\rm loc}}{\sigma}
   = \frac{(\nu P)^2}{B\sigma}
       + \frac{\nu J_{t_*}-\mu S_{\rm loc}}{\sigma}.
$$
Here $\nu P,\nu J$ denote expectations in the changed **joint** law. The independent-direction baseline has $\mu P=0$. The second term includes both the residual squared bulk fields and the energy change of all the other groups. The equality uses the original $\sigma$ even though the readout and trial fields are local. By the preceding Wilson reduction the target for the two original squares has the same right-hand side up to $o(1)$ in the stated refinement regime.

This gives two individually testable sufficient inputs for an interacting lower bound. For some $\epsilon>0$, it suffices that the aligned term be at least $2\epsilon$ and that the residual energy drop be at most $\epsilon$ in the original standardized units eventually. A variant uses the unfitted $t=1$, with signed contribution $(2\nu P-B)/\sigma$. In the periodic Maxwell comparison $\nu P=B$, and the residual term is the nonnegative squared mean of the other groups over the original standard deviation. In Wilson theory neither that alignment nor the residual sign has been proved. In particular [the Gaussian amplitude floor](maxwell.md) controls $B$ and leaves the interacting ratio $B/\sigma$ undetermined.

## An isotropic cancellation check

An isotropic check shows why the residual estimate needs information about the Wilson law. Take independent uniform unit vectors $e,u$, an independent scalar $X$ equally likely to be 1 or 2, and $V_L=V_H=Xe$ with $b_L=b_H=1$. Tilt by $1+h\,u\cdot e$ for $0<h<1$. Averaging the colour first leaves the marginal of $(e,X)$ unchanged, so the two-square shift is exactly zero and the coherent baseline variance is positive. Yet $\nu P=2h\,\mathbb EX\,\mathbb E(u\cdot e)^2=h$. The positive fitted contribution is exactly cancelled by the residual. This is an algebraic comparison under a different law.

## Four paired Wilson histories

The first two columns below refer to the radius sequence $R=\ell$ and $R=2\ell$ of the local observable. The last quantity uses the **untruncated** two-square estimator that integrates the full first-direction line of the original observable. All entries use the empirical standard deviation of the same unintegrated original coherent square on that history.

| Spatial side and start | Local shift at $\ell$ | Local shift at $2\ell$ | Two original squares |
| --- | ---: | ---: | ---: |
| 14 cold | −0.000284 | +0.001180 | +0.006614 |
| 14 hot  | +0.000365 | +0.001785 | +0.014511 |
| 28 cold | +0.001442 | −0.002506 | −0.033453 |
| 28 hot  | +0.000644 | −0.002460 | +0.039718 |

On both fine histories the local estimate changes sign as the radius doubles. At $R=8$ the fitted aligned contributions are $+0.000502$ cold and $+0.000315$ hot. The corresponding residuals are $-0.003008$ and $-0.002775$. At $R=4$ the fine residuals are positive. Thus the residual energy can dominate the aligned component on these samples in either direction. Squaring a fitted sample mean can itself upward-bias the aligned estimate. The unfitted decomposition and signed score are also deposited.

Deleting each complete reading in turn gives ranges $[-0.04988,+0.01786]$ cold and $[-0.01727,+0.06556]$ hot for the fine untruncated two-square shift. For the radius-eight local shift the ranges are $[-0.00645,+0.00051]$ and $[-0.00403,-0.00099]$. These are sensitivity checks on ten serial readings, each with sixteen translated origins. They do not supply confidence intervals. The proof takes $R\gg\ell^3$ and ultimately $R=\lceil(1+\beta)^{40}\rceil$ on logarithmic refinement. Neither finite radius is in that asymptotic hierarchy, and the two matched tori have $P=2\ell$. The observed sign reversals do not disprove a uniform Wilson response in the target sequence.

Each of the four previously deposited histories was replayed with its old seed, burn-in, sampling stride, anchor order and source directions. At every one of the 640 origins the raw coherent square and angular-averaged face insertion reproduced the earlier deposit to absolute tolerance $2\times10^{-14}$. The per-direction face integration leaves the two cut vectors and the temporal connector fixed, so their product with the conditional source estimate is admissible. The five antipodal direction pairs and the radial quadrature are the original numerical approximation; there are no new independent chains. The per-origin square residual was computed directly from shifted vectors and checked against the quadratic identity. [Replay](replay.py) · [Inputs and outputs](measurements.json) · [Local signed decomposition](response.py) · [Two-square estimates](paired.py)
