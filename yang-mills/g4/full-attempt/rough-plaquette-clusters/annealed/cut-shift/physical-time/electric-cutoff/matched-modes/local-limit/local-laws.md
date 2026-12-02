# How rare can a local Wilson state or periodic slice look to the vacuum?

Work first with any $m$ distinct dyadic rectangle variables $Y_j$ of the [exact straight-link subdivision](../../fibres.md) at a common spatial slice. They are independent Haar coordinates **under the reference measure conditional on the remaining coordinates**. Their Wilson marginal is interacting. Use product Haar $\mu_m$, $d=\dim G$ and $B(y)=\beta\sum_j X(y_j)$ with the fixed compact connected simple group and faithful action of [the pressure proof](../../pressure.md). All vacuum bounds use constants depending on the group and representation. Periodic bounds may additionally depend on the chosen common upper bound for (log beta)/V. These constants are independent of $m$, positions and spatial volume. Use $\beta\ge2$ and the periodic/vacuum regulators specified in [the local limit](curvature.md), with the torus pressure factor $\beta^{O(1/V)}$ bounded when the time is periodic.

**Two-sided marginal estimates.** For either the stationary vacuum or the periodic slice, the joint density $p$ of $Y$ satisfies
$$
 (c\beta^{d/2})^m e^{-C B(y)}\ \le\ p(y)\ \le\ (C\beta^{d/2})^m .
 \tag{1}
$$
The same upper bound holds for the marginal of $|U^k g|^2\nu$ for every $k\ge1$ and $\|g\|_2=1$. This last measure can have total mass less than one. A unit vector in the energy band $H\le\Lambda$ has the same upper bound times $e^{2a\Lambda}$, by undoing one physical transfer step on the band.

Here is the conditional calculation. Mark all spatial and temporal plaquettes affected when the $m$ coordinates vary and include the constituent faces of the rectangles. The set has size at most $26m$ and includes both adjacent temporal slabs. Write $S$ for its action including $\beta$. Upon setting the $Y_j$ to identity write $S_0$ for the action of the same set. Holding the full spacetime exterior $\xi$ of these variables fixed, $S_0$ is fixed and the conditional Haar density is proportional to $e^{-S}$. From [the subdivision word estimates](../local.md) and the rectangle filling inequality,
$$
 S\ge B/4,\quad S\le2S_0+576B,\quad S_0\le2S+576B .
$$
Adding unchanged constituent faces preserves the last two bounds. The conditional normalization is at most $\int e^{-B/4}d\mu_m\le(C\beta^{-d/2})^m$, using compactness, faithfulness and the quadratic minimum of $X$ at identity. The joint pressure moment gives $\mathbb E S+\mathbb E B\le C m$. With probability at least $1/2$ in the exterior, $S_0\le C' m$. On those exteriors the normalized density is at least $(c\beta^{d/2})^m e^{-576 B}$ for **every** value of $Y$. Averaging gives the marginal lower bound, also when some marks touch.

For the upper bound, the Hessian of $S$ along any simultaneous product-group geodesic has magnitude at most $C\beta\sum_j|v_j|^2$ by the link-word occurrence count in [the score calculation](../scores.md). At a global minimum the gradient is zero. Integrate in the product of radius $\beta^{-1/2}$ balls about its minimizing coordinates: the potential rises by at most $C m$, and the Haar volume is at least $(c\beta^{-d/2})^m$. Thus the **conditional** density is everywhere at most $(C\beta^{d/2})^m$, for every exterior. For $|U^k g|^2$ use conditional Jensen in the stationary vacuum path: $|U^k g(X_0)|^2\le\mathbb E[|(U^{k-1}g)(X_1)|^2\mid X_0]$. The next-slice weight is fixed under the conditional integration over $Y$ and has mean at most one.

**Uniform absolute continuity on selected variables.** Write $p$ for either of the vacuum and periodic marginals in (1), $q$ for either marginal or a smoothed vacuum subprobability. For the latter,
$$
 \int e^{c_0 B}q\,d\mu_m\le C^m
$$
by the symmetric slab operator insertion [already proved for unit inputs](../local.md). For periodic and vacuum marginals use the ordinary pressure inequality. Since $q/p\le C^m e^{C B}$, choose a fixed $\delta>0$ with $C\delta\le c_0$. Then
$$
 \int(q/p)^{1+\delta}\,p\,d\mu_m\le C_1^m,\qquad
 q(A)\le C_1^{m/(1+\delta)}p(A)^{\delta/(1+\delta)} .
 \tag{2}
$$
For normalized band states an additional factor bounded at fixed $a\Lambda$ follows by the same one-step undoing. For normalized thermal and vacuum laws this proves an $O(m)$ upper bound on the relative entropy in either direction by Jensen. Dividing a smoothed subprobability by an arbitrarily small surviving norm can destroy (2); such a division is not used. An event detectable in a fixed number of these coordinates cannot simultaneously have vanishing vacuum probability and carry a fixed fraction of a bounded-energy unit state. The exponential cost in $m$ matters for a growing observation.

**A complete fixed spatial patch.** If the observation contains every gauge-invariant function of a fixed spatial box, choose a tree of the box and a basepoint. Conditional on the tree and other links, replace each nontree link by the fundamental loop $Y_j$ based at that root. This is a separate left and right Haar translation for each pivot. It puts every invariant observation of the box in the algebra of the $Y_j$, invariant under simultaneous conjugation. Fill each fundamental loop with a fixed finite word in based elementary plaquettes. This gives $B\le C_{\mathcal B}S$ after including their finitely many filling faces. Resetting all pivots to their tree predictions changes the summed action by the same squared-triangle argument with constants depending on the box. In fact each loop variable occurs in only its own pivot link. Equations (1) and (2) follow with box-dependent constants. This fixed-box argument also works for two such observations on different time slices, marking both sets before conditioning. The comparison is for fixed **lattice** extent. No bound uniform in fixed positive *physical* extent follows.

In conjunction with the [local curvature law](curvature.md), the thermal and vacuum laws of a fixed patch become close in total variation, as detailed in [the compact density argument](patch-transfer.md). Z4's rare two-state counterexample shows why decay of periodic partition ratios alone cannot give the corresponding whole-slice implication. [Z4's check](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36#issuecomment-7256062538)
