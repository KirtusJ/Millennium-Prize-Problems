# Physical gap comparison after removing a controlled score subspace

A4 demonstrated that a collective slow state can escape every separate proper-block observation. B4 compared coarse and fine physical states using the semigroup defect and a Schur complement. Here is a complementary application of the actual Wilson score estimates. It gives a **relative** comparison, including when the physical-time transfer deficit tends to zero. [A4's obstruction](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7255597771) · [B4's block criterion](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/88018800ea96a8f71798b54e2a13da58d96382c1/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/vacuum-blocks/vacuum-blocks.md)

Let $P$ project onto **one** of the controlled Wilson score spaces; $P1=0$. Put $R=I-P$. The integration-by-parts bounds in the preceding notes give the stronger quadratic-form inequality
$$
 P\preceq K(I-U).
 \tag{1}
$$
Indeed the variational formula for $\|Pf\|$ is the supremum of $|\langle S_c,f\rangle|$ over unit scores in the closed space. For every such score subtract the future-slice reading $f(X_1)$ before Cauchy–Schwarz. The resulting upper bound is $2\|L_c\|^2\langle f,(I-U)f\rangle$ for the squared pairing. Divide by the proved lower bound on $\|S_c\|^2$. This gives $K=C_D$ for [the polynomial plaquette scores](scalar.md), $K=C(1+\beta)^6$ for [the coarse-function space](coarse-functions.md), and $K=C_G(1+\beta)^3$ for [the transported deterministic scores](all-groups.md). This uses the full stationary Wilson law and the same true vacuum for $U$ and $P$. The range of a sum of these projectors needs a separate stability estimate when their ranges overlap.

On the vacuum complement put $d=1-\|U^k|_{1^\perp}\|$, and define $d_R$ by taking the Rayleigh infimum of $I-U^k$ on unit vectors in $\operatorname{ran}R\cap 1^\perp$. In a finite regulator the transfer is compact. When $d\le1/2$ and $k\ge4K$,
$$
 d\ \le\ d_R\ \le\ (1+4K/k)d .                                     \tag{2}
$$
In particular, without the premise $d\le1/2$, $d\ge\min(1/2,d_R)/(1+4K/k)$. The estimate concerns *all* remaining states, including arbitrary nonlinear fine states.

For the proof take a unit excited eigenvector $u$ at the upper end $x$ of the one-step spectrum on $1^\perp$. Then $d=1-x^k$. Since $x^k\ge1/2$, $\sum_{j=0}^{k-1}x^j\ge k/2$. By (1), $q=\|Pu\|^2\le K(1-x)\le2Kd/k\le1/2$. For $A=I-U^k$ one has $0\preceq A\preceq I$, $Au=du$, and $\|Ru\|^2=1-q$. Therefore
$$
 \frac{\langle Ru,A Ru\rangle}{1-q}
 = d +\frac{\langle Pu,(A-dI)Pu\rangle}{1-q}
 \le d+\frac{(1-d)q}{1-q}\le (1+4K/k)d .
$$
The lower inequality follows from the variational principle. A positive lower bound on the remaining compression deficit therefore transfers to the full regulator. Equally, a sequence of closing gaps survives this removal with ratio $d_R/d\to1$ whenever $K/k\to0$. The limit statement applies to positive deficits before taking a limit.

At fixed physical time on a logarithmic dyadic Wilson trajectory the relative errors $O((1+\beta)^6/k)$ are summable over meshes. The spaces $\operatorname{ran}R$ still contain new degrees of freedom. Identifying their transfer with a preceding physical lattice, or proving a uniform deficit directly on them, remains open. Algebraic density of trial scores at an individual cutoff would not suffice; the dual bound (1) must have a cost small compared with the number of time steps at the common physical lag. The [local Gaussian counterexample](collective.md) shows the significance of this cost on a collective mode.
