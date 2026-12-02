# Relative contribution of the controlled Wilson states to the semigroup defect

This gives a directly testable liaison with [B4's semigroup-defect identity](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/88018800ea96a8f71798b54e2a13da58d96382c1/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/vacuum-blocks/vacuum-blocks.md). Let $J$ isometrically include straight coarse observations with the actual fine-vacuum marginal, $Q=I-JJ^*$ and $D_k=J^*U^kJ$. For any one of the score spaces in [the comparison](gap-comparison.md), its projection $P\preceq Q$ and $P\preceq K(I-U)$. Thus
$$
 D_{2k}-D_k^2 = J^*U^k P U^k J + J^*U^k (Q-P) U^kJ,\qquad
 0\preceq J^*U^k P U^k J \preceq \frac{K}{2k}(I-D_{2k}).
$$
In fact $2k x^{2k}(1-x)\le 1-x^{2k}$ for $0\le x\le1$, by summing $2k$ terms each at least $x^{2k}(1-x)$. Sandwich the score form inequality by $U^kJ$ and apply the spectral calculus. Positivity of $U$ here is physical Wilson transfer positivity. [Lüscher](https://doi.org/10.1007/BF01614090)

For a coarse state whose two-lag persistence is close to one, its coupling into these discarded modes is proportionally smaller. The full semigroup defect can therefore be large relative to the available deficit only through the orthogonal remainder $Q-P$ when $K/k$ is small. In particular, writing $X=D_{2k}-D_k^2$ and $Y=J^*U^k(Q-P)U^kJ$, one has the directly comparable inequalities
$$
 0\preceq X-Y\preceq [K/(2k)](I-D_{2k})\preceq [K/(2k)](I-D_k^2).
$$
The last inequality uses $X\succeq0$. These statements concern the Wilson coarse compression at one mesh. Comparing it with a separately defined coarse Yang–Mills transfer and estimating $Y$ remain open.
