# Physical-time transfer after removing a growing set of fine cycles

Let $T$ be the finite-volume physical Wilson transfer on a four-dimensional isotropic lattice of even spatial side $N\ge4$, positive coupling $\beta\ge2$, lattice spacing $a$ and compact connected simple group with fixed faithful action representation. The positive real vacuum is $\Omega$ and its slice law is $\nu=\Omega^2\mu$, with $\mu$ product Haar. Use the vacuum Markov operator $U f=\Omega^{-1}(T/\lambda_0)(\Omega f)$ on $L^2(\nu)$ restricted to gauge invariants; $0\le U\le1$. At time $t=ak$ the normalized physical propagation is unitarily equivalent to $U^k$. Spatial energies are measured by $X(g)=1-\operatorname{ReTr}R(g)/\dim R$. [Wilson transfer](https://doi.org/10.1007/BF01614090) · [Periodic joint moment input](../pressure.md)

**Result.** Select any $m$ of the $r=14(N/2)^3$ new rectangle variables from [the exact straight-link subdivision](../fibres.md). Write $b$ for all remaining spatial coordinates, including the subdivision frames. There is a positive conditional weight on a subset of each fibre, independent of the incoming state, such that projection $P_m$ onto its weighted functions of $b$ satisfies
$$
 \|(I-P_m)U^k\|\le C k^{-\delta}\quad
 (1\le m\le c\log k,\ k\text{ sufficiently large})
 \tag{1}
$$
for some $c,\delta>0$ depending only on the group and action. The constants are uniform in $N,\beta$ and in the choice and placement of the selected cycles. Zero-norm fibres of the weight are omitted. The norm includes the complete physical spectrum. At fixed physical time through refinement, (1) controls the coupling to the discarded states as well as their own compression. It leaves most new cycles in $b$ when $r\gg\log k$. The weight uses the true Wilson vacuum path law; it has not been identified with the unweighted conditional expectation or the transfer of an independently constructed coarse action.

### Magnetic events for arbitrary propagated states

The periodic estimate for distinct plaquettes on a torus with $V$ vertices is
$$
 \mathbb E_\beta\exp[(\beta/8)\sum_{p\in S}X_p]\le
 (C\beta^{2\dim G/V})^{|S|}.
$$
It follows from the two-temperature pressure estimate and the closed-link site-reflection chessboard theorem. [Proof](../pressure.md) · [Z4's scoped check](https://github.com/KirtusJ/Millennium-Prize-Problems/commit/23c3b8c8) · [Biskup §5.3](https://www.math.ucla.edu/~biskup/PDFs/papers/Biskup-Prague-notes.pdf)

For a symmetric two-step slab with marked spatial plaquettes at its middle slice and reflected sets of marked temporal plaquettes on both sides, let $S=\beta\sum X_p$ for the marked set, of size $s$. Inserting $e^{S/8}$ in this slab gives a positive semidefinite kernel $R$: its two halves are adjoints with positive middle multiplication. When only spatial marks occur $R=T e^{S/8}T$. The normalized trace of $R^n$ divided by $\operatorname{Tr}T^{2n}$ is the expectation of the repeated insertions on the periodic time circle of length $2n$. The marked plaquettes in distinct two-step slabs are distinct. Take the $n$th root and $n\to\infty$ at *fixed* regulator. The periodic bound gives $\|R\|/\lambda_0^2\le C^s$. The traces exist, for example for powers at least two by continuity of the finite-regulator kernels. Thus for only spatial marks, any $g$ with $\|g\|_{L^2(\nu)}\le1$ and $f=U^k g$, $k\ge1$, satisfies $\int |f|^2 e^{S/8}d\nu\le C^s$. In particular for a unit state in the band $H\le\Lambda$ the bound is $e^{2a\Lambda}C^s$, obtained by undoing one time step on that band.

For marks on temporal plaquettes too, write $f_0,f_-,f_+$ for the values on the middle and adjacent slices of the stationary vacuum path. The scalar bound $x^{2k}(1-x)\le1/(2k+1)$ on $[0,1]$ gives
$$
 \mathbb E|f_0-f_\pm|^2=2\langle f,(I-U)f\rangle\le 2/(2k+1).
$$
The absolute kernel of the insertion $\mathbf1_{S>z}$ is bounded by $e^{-z/8}R$. Testing its vacuum sandwich on $|f|$ shows $|\mathbb E[\overline f_- f_+\mathbf1_{S>z}]|\le C^s e^{-z/8}$. For complex scalars $v,v_-,v_+$, expansion about $v$ and Young's inequality give $|v|^2\le 2\operatorname{Re}(\overline v_-v_+)+3(|v_--v|^2+|v_+-v|^2)$. Consequently
$$
 \mathbb E[|f_0|^2\mathbf1_{S>z}]\le 2 C^s e^{-z/8}+12/(2k+1).
 \tag{2}
$$
This uses time reflection of the insertion and the true Euclidean transfer. Heatbath sweep time has no role.

### Comparison within a fibre

The selected $Y_j$ are independent Haar under reference measure conditional on $b$. Define $A=\{\beta\sum_j X(Y_j)\le y\}$ for $y>0$. Comparing the rectangle actions to their elementary plaquettes as in the pressure proof, the sum is at most four times the elementary sum over at most $2m$ plaquettes. The spatial version of the preceding operator estimate gives
$$
 \int_{A^c}|f|^2d\nu\le C^{2m}e^{-y/32}.
 \tag{3}
$$

Holding the frames fixed, each $Y_j$ enters at most four final fine links. Each final link word uses at most three selected occurrences, one per subdivision stage. Indeed a new transverse coordinate enters one link when made; at each later stage a transverse link is copied to at most two descendants, and an axial one to one. Let $d(g,h)=\|R(g)-R(h)\|_F/\sqrt{\dim R}$, so $d(g,I)^2=2X(g)$. Set all the selected coordinates to identity to obtain a comparison configuration. On $A$, telescoping link words and Cauchy–Schwarz give $\sum_e d(U_e,U_e^0)^2\le24 y/\beta$. Each changed link is in six spacetime plaquettes and each plaquette has at most four changed occurrences. Thus the sum of squared plaquette-holonomy changes is at most $576 y/\beta$. Mark all spacetime plaquettes touching the potentially changed spatial links, including both adjacent temporal sides. This is a fixed symmetric set of size at most $24m$. Write $S$ for its action times $\beta$ and $S_0$ for its value at the comparison configuration. By the squared triangle inequality, on $A$,
$$
 S_0\le 2S+576y,\qquad S\le2S_0+576y .
$$

Condition on the entire spacetime exterior $\xi$ except the selected $Y$ at slice zero; it includes $b$. Conditional density is proportional to $e^{-S}$ relative to product Haar of those $m$ variables. For the infinite-time vacuum path this follows either from the Gibbs specification or by conditioning the finite slab between slices $-1,+1$, keeping its temporal links; the exterior vacuum endpoint factors are fixed. The good event $G=\{S_0\le2z+576y\}$ depends only on $\xi$. On $G\cap A$ the oscillation of the log density on $A$ is at most $4z+1728y$. Let $\bar f_A(b)$ be the normalized **Haar** mean of $f$ over $A$, well-defined at each finite cutoff almost everywhere by strict positivity and compactness. The restricted conditional law $p$ on $A$ has $d\mu_A/dp\le L=\exp(4z+1728y)$ for this normalized Haar law $\mu_A$. Consequently $\int|f-\bar f_A|^2dp\le L\,\operatorname{Var}_p f$: the squared difference of the means is bounded by $\operatorname{Var}_p f\,\int(d\mu_A/dp-1)^2dp\le(L-1)\operatorname{Var}_p f$. Multiply by the conditional mass of $A$ and use the conditional variance decomposition. Finally $\mathbb E\operatorname{Var}(f_0\mid\xi)\le\mathbb E|f_0-f_+|^2$, since $f_+$ is exterior measurable.

Set $\theta(x)=\Pr(G\mid X_0=x)$. Approximate $f$ by $\mathbf1_A(x)\theta(x)\bar f_A(b)$. Conditional Jensen compares its error to that of the random function $\mathbf1_A\mathbf1_G\bar f_A$. On $A\cap G^c$ one has $S>z$. The preceding variance comparison, (2) and (3) give
$$
 \|(I-P_m)U^k\|^2\le
 \frac{2e^{4z+1728y}+12}{2k+1}
 +C^{2m}e^{-y/32}+2C^{24m}e^{-z/8}.
 \tag{4}
$$
Here $P_m$ projects onto the closed span of $\mathbf1_A\theta h(b)$. Equivalently normalize this weight by the square root of its conditional second moment given $b$ wherever that moment is positive. The area cutoff and $G$ are gauge invariant. Under independent site gauges the stored frames and all retained loops transform without using the removed $Y$; each removed $Y$ transforms by basepoint conjugation. Setting it to identity and averaging it with Haar therefore commute with the gauge action. This proves that the approximants for physical inputs are physical. The estimate also gives $\|U^k-P_m U^k P_m\|\le2\|(I-P_m)U^k\|$ and, for a band $H\le\Lambda$, $\|(I-P_m)\mathbf1_{H\le\Lambda}\|\le e^{ak\Lambda}\|(I-P_m)U^k\|$.

For explicit asymptotic choices take $y=z=\log k/4000$ and enlarge $C\ge e$. Then $4z+1728y<\tfrac12\log k$. With $m\le\log k/(4{,}000{,}000\log C)$ both tail exponents in (4) are strictly negative multiples of $\log k$. This proves (1). The constants here are conservative; the assertion is asymptotic. Summing the resulting errors over all $r$ coordinates would lose control. [Collective slow-mode control](collective.md)
