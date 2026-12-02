# Recovering the gap at one physical time from the full midpoint density

The bounded score in [the midpoint theorem](singlet.md) uses ordinary sample averages at a sequence of periods. A different measurement is possible if the **full joint density** of the two opposite spatial slices can be controlled. One fixed physical lag then suffices. The associated comparison under blocking includes all states introduced at the new cutoff.

Fix the same finite Wilson regulator, its physical slice orbit space with normalized Haar pushforward $\mu$, and midpoint separation $k$ steps. Let $p(x,y)$ be the two-slice joint density at periodic circumference $2k$ with respect to $\mu\otimes\mu$. Define $A$ as the integral operator whose kernel is the pointwise nonnegative square root $\sqrt{p(x,y)}$. Cutting the torus into two equal slabs and using symmetry and pointwise positivity of the physical Wilson transfer kernel gives
$$
 p(x,y)=\frac{T^k(x,y)^2}{Z(2k)},\qquad A=\frac{T^k}{\sqrt{Z(2k)}} .
$$
The eigenvalues of $A$ are nonnegative, and its Hilbert–Schmidt norm is one. Its first two singular values in decreasing order give
$$
 \frac{s_2(A)}{s_1(A)}=\exp(-ka\Delta_{a,L}).
$$
The optimizing singular vectors range over the full physical space. The first singular vector is the positive vacuum wavefunction. The affinity $\int\sqrt{p(x,y)f(x)g(y)}\,d\mu(x)d\mu(y)$ optimized over probability densities $f,g$ is $s_1(A)$, attained at the vacuum marginals $f=g=\Omega^2$. More generally $s_1(A)^{-2}=Z(2k)/\lambda_0^{2k}$ and $\sum_j s_j(A)^4=Z(4k)/Z(2k)^2$. These identities follow directly from the transfer spectrum. The squared kernel formula uses a real nonnegative symmetric slab density and the complete orbit slice; observing a few loops and taking a marginal square root can change the spectrum. [Lüscher's transfer construction](https://doi.org/10.1007/BF01614090) · [Thermal amplitudes in doubled Hilbert space](https://arxiv.org/abs/hep-th/0106112)

## Comparing two regulators and the entire fine complement

The slice spaces at two successive cutoffs may differ. Choose a measurable coarse map $B$ and take reference probabilities $\mu_f,\mu_c$ such that $B_*\mu_f=\mu_c$. Standard finite-lattice product blocking of Haar links on disjoint chains has this property before taking the gauge quotient if the coarse links and orbit maps are compatible. Alternatively choose any compatible reference measures, with the densities transformed accordingly. Let $w(x)\ge0$ satisfy $\mathbb E_{\mu_f}[w\mid B]=1$. Then $Ju(x)=\sqrt{w(x)}u(Bx)$ is an isometry. A reference joint law on fine endpoints is obtained by independent conditional draws inside each coarse fibre, with the same $w$ used at both ends. Its density is $q(x,y)=w(x)w(y)p_c(Bx,By)$. Its square-root kernel is exactly $J A_c J^*$, as follows by disintegration. Its nonzero singular values are those of $A_c$.

Use genuine coarse and fine Wilson densities at common physical separation $t=ak$ (rounding requires separately comparing the physical times). Put $q_n=s_2(A_n)/s_1(A_n)$ and
$$
 \eta_n=\frac{\|A_n-J A_{n-1}J^*\|_{\rm op}}{s_1(A_{n-1})}.
$$
For $\eta_n<1$, min–max for singular values gives
$$
 q_n\le\frac{q_{n-1}+\eta_n}{1-\eta_n},\qquad
 1+q_n\le(1+q_0)\prod_{j=1}^n(1-\eta_j)^{-1}.
$$
Indeed, changing the operator by norm $d$ can move each singular value by at most $d$, via the best approximation by operators of rank less than its index. All estimates act on the full fine space, including vectors whose conditional mean on the coarse space vanishes. In particular $\inf_n\prod_{j\le n}(1-\eta_j)>(1+q_0)/2$ suffices for a positive uniform physical gap on this sequence of boxes. The statement is conditional. Mere summability with arbitrarily large total loss does not give that conclusion from this inequality.

There is a way to express a sufficient defect in ordinary probability laws. Put $d_H(p,q)^2=\int(\sqrt p-\sqrt q)^2$. Then $\eta_n\le d_H(p_n,q)/s_1(A_{n-1})$. For the fine density disintegrated over its pair of coarse endpoints, write $p_{n,B}$ for that pair density, $P_{z,z'}$ for its conditional two-fibre law, and $W_z,W_{z'}$ for the fibre distributions selected by $w$. Expanding the affinity, with consistent reference measures, gives the exact split
$$
 d_H(p_n,q)^2 =
 d_H(p_{n,B},p_{n-1})^2+
 \int\sqrt{p_{n,B}(z,z')p_{n-1}(z,z')}\,
       d_H(P_{z,z'},W_z\otimes W_{z'})^2\,d\mu_c(z)d\mu_c(z').
$$
Thus both the change of the coarse Wilson pair law and memory between the two fine fibres can contribute. A pointwise bulk normalization or conditioning on a single link would miss these distinctions. One may also compare *operator-normalized* amplitudes. For $\xi_n=\|A_n/s_1(A_n)-J(A_{n-1}/s_1(A_{n-1}))J^*\|_{\rm op}$ the direct bound is $q_n\le q_{n-1}+\xi_n$. This form needs estimates in operator norm and on the normalizations.

## A volume obstruction to the probability-law bound

Add $M$ independent two-state coordinates to a coarse comparison regulator. Give each a positive symmetric transfer with eigenvalues $1,r$, $0<r<1$, and constant vacuum. Put $v=r^k$. In counting-measure coordinates the midpoint amplitude for one coordinate is the matrix with diagonal entries $(1+v)/(2\sqrt{1+v^2})$ and off-diagonal entries $(1-v)/(2\sqrt{1+v^2})$. Its square gives the ordinary midpoint law entry by entry. Replacing its endpoints by two independent stationary draws gives entries $1/2$ in the amplitude. Their affinity is $1/\sqrt{1+v^2}$. Tensorization yields
$$
 d_H^2=2[1-(1+v^2)^{-M/2}],\qquad
 q_{\rm fine}=\max(q_{\rm coarse},v).
$$
The Hellinger distance approaches its maximal value with increasing volume even for fast coordinates and an unchanged physical gap when $v\le q_{\rm coarse}$. Yet the operator-normalized defect in this example is **exactly $v$** for every $M\ge1$. In a common eigenbasis the spectator vacuum block agrees identically with the coarse amplitude, and the largest eigenvalue on its complement is $v$ times the normalized coarse vacuum eigenvalue. This distinguishes a globally accumulating statistical error from the physical worst slow mode.

These formulas identify a potential target for 4D Wilson block estimates using neutral orbit amplitudes. A uniform operator-norm bound or a sufficiently accurate fibre comparison at the actual refining coupling remains to be proved. The twelve pilot histories contain kernel evaluations, not estimates of a complete slice density or its singular values. [Finite transfer, disintegration and spectator controls](refinement_check.py)
