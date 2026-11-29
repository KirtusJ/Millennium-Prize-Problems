# A fluctuation near a Wilson boundary

There are two scale statements for the four-dimensional isotropic $SU(2)$ Wilson law on the weak-coupling trajectory of the [ultraviolet calculation](../ultraviolet.md). Write $w=2d/(R+1)$ on the pinned cube of side $R$, where $d$ is the smallest lattice distance to an exterior face. Let $\gamma_{R,p}(\xi)$ be the conditional gap for gauge-invariant functions and link weights $w^p$. The exterior $\xi$ has its actual periodic Wilson distribution. The periods are even and exceed $2R+2$, and $(\log\beta)/V$ stays bounded for spacetime site count $V$, as required by the parent pressure estimate.

* For $R\to\infty$, $R^5/\sqrt\beta\to0$, the probability of $R^2\gamma_{R,1}(\xi)<1.83$ tends to one. This falls below the new threshold $5/2$.
* On **every** growing box with $\beta\to\infty$, including $aR\to\ell>0$, the probability of $R^2\gamma_{R,2}(\xi)<1/3+\epsilon$ tends to one for each $\epsilon>0$. This rules out using the squared tent's sufficient threshold 2 on typical physical boxes. The physical Hamiltonian has a different spectrum. This obstruction is a boundary effect of the chosen update rates.

### Linear tent and a colour axis supplied by the pinned exterior

Use a compact smooth one-form $b$ inside a unit cube, discretized as in the [conditional compact-curl proof](../typical-box.md). Root its transported curvature $Z_R=F(db_R)$ at a vertex just outside a face. Place a plaquette loop wholly in the pinned exterior, based at this vertex, and take $n$ to be the unit vector along the imaginary quaternion component of its holonomy. The central exceptional set has probability zero by absolute continuity with respect to product Haar. One can define the readout to be zero there. Under gauge transformations $n$ and $Z_R$ rotate together. The scalar $n\cdot Z_R$ is invariant, even if one also transforms the exterior. All interior updates leave $n$ fixed.

Root paths and their single-edge bypasses of length $O(R)$ can now use the surrounding collar. Varying a link on an $e$-avoiding axis remains divergence free. Every link varied in the integration-by-parts sum with $b_R(e)\ne0$ is internal. Changing the root and allowing paths in the collar preserves the $O(R^2)$ filling area and the $O(R^5/\sqrt\beta)$ error in the conditional characteristic identity. For a varying exterior unit axis, contract that identity with $n$ and use the test $\exp(it n\cdot Z_R)$. The derivatives of $n$ are zero on the varied links. The explicit norm bounds in the identity are uniform in $n$, and arbitrary bounded exterior multipliers are allowed. The conditional law of this scalar tends in probability to $N(0,\sigma^2)$, $\sigma^2=\|db\|^2$. For the energy calculation the empirical squared-drift matrix converges before contraction with $n$. Multiplication by the common unit vector therefore needs no independence. The bounded readout $\sin(\eta n\cdot Z_R)/\eta$ gives a limiting Gaussian gradient-to-variance ratio tending to $1/\sigma^2$ as $\eta\downarrow0$. Fix $b$ and $\eta$ before taking the mesh limit.

Put $b=v\,dx_1$, $v=\prod_{j=2}^4\sin(\pi x_j)$ provisionally. Then $\|db\|^2=3\pi^2\|v\|^2$ and the interior codifferential is $3\pi^2v\,dx_1$. Compact smooth approximants preserve the two required norms $\|db\|$ and $\|\sqrt{w_*}\,\delta db\|$, with $w_*=2\min_j(x_j,1-x_j)$. Here are the boundary details. In each coordinate multiply by a smooth cutoff rising from zero to one as the distance $s$ from the nearer end ranges from $\epsilon^2$ to $\epsilon$, using a fixed smooth step of $\log(s/\epsilon^2)/|\log\epsilon|$. The first two derivatives are bounded by $C/(s|\log\epsilon|)$ and $C/(s^2|\log\epsilon|)$. At a transverse wall the sine vanishes linearly. The error in its second derivative on the transition strip is bounded by $C/(s|\log\epsilon|)+O(1)$, whose squared $w_*$-weighted integral tends to zero. Its cut first derivative stays bounded. In the longitudinal coordinate there is no pure second derivative of the cutoff in $\delta db$, and each mixed term has a bounded transverse first derivative times the longitudinal cutoff derivative. Its weighted squared integral is $O(1/|\log\epsilon|)$ as well. Dominated convergence gives the unweighted curl norm. Thus no normal boundary distribution is inserted into the Wilson trial.

The limiting linear quotient is
$$
 \frac{\pi^2}{2}\int_0^1(1-t)
   \left(1-t+\frac{\sin(\pi t)}{\pi}\right)^3dt
 =\frac{\pi^2}{10}+\frac74-\frac{217}{24\pi^2}<1.83 .
$$
Indeed under density $v^2/\|v\|^2$ the longitudinal coordinate is uniform and the other three have density $2\sin^2(\pi x)$. Integrate the tail probability of $w_*$, expand the cube and integrate by parts. The strict inequality follows already from $\pi<22/7$. Choose the compact approximation and then the bounded readout retaining a strict margin. This proves the first assertion.

### A physical box with a quadratic update taper

Choose an integer window side $r\to\infty$ with $r/R\to0$ and $r^5/\sqrt\beta\to0$. Such a choice exists for every simultaneous divergence of $R,\beta$. Put the window beside an interior flat face of the large cube, away from intersections with other faces. In the window write $s$ for distance from that face in units of $r$. Every link there satisfies $R^2w^2\le4r^2(s+O(1/r))^2$. Pick a compactly supported smooth one-form
$$
 b=h(s)v(x_2,x_3,x_4)\,dx_1,\qquad
 h\in C^\infty_c(0,1),\quad 0\ne v\in C^\infty_c((0,1)^3).
$$
All rooted paths for the observable can stay in the window. Use the rotation-invariant bounded readout $\exp(-\eta|Z_r|^2/(2\sigma^2))$. Its Gaussian gradient-to-variance ratio tends to $2/\sigma^2$, with $\sigma^2=\|db\|^2=\|h\|^2\|\nabla v\|^2$. The exterior of the physical box is a subalgebra of the exterior of the window. The bounded conditional moment and energy convergence on the small window passes by the tower property and $L^1$ contraction to this smaller algebra. In particular the conditional variance follows by applying the tower to both first and second moments. All updates outside the window leave this trial unchanged. The upper comparison for energy uses deterministic weights $4(s+O(1/r))^2$ on the window after diffusive scaling by $r^2$. The empirical matrix and increment bounds of the parent proof apply to any bounded deterministic window weights; Riemann sums converge. Thus upper limits in probability of $R^2$ times the conditional Rayleigh quotient can approach
$$
 \frac43\left[
 \frac{\int s^2 h'^2}{\int h^2}
 +\frac{\int s^2 h^2}{\int h^2}\,
       \frac{\|\Delta v\|^2}{\|\nabla v\|^2}\right].
$$
To evaluate the infimum needed here fix a smooth nonzero bump $\psi$ supported in $(1,2)$ and set $h(s)=s^{-1/2}\psi(-\log(s)/L)$. It is smooth and compact for each finite $L>0$. In the coordinate $u=-\log(s)$ the first ratio equals $1/4+L^{-2}\|\psi'\|^2/\|\psi\|^2$, by integration of the cross term. The second is at most $e^{-2L}$. Choose $v$, then $L$ large but fixed, then $\eta$ small but fixed, before the lattice limit. This proves the bound $1/3+\epsilon$. Using this radial trial keeps the proof independent of an exterior colour reference. A single massless small window next to the physical boundary suffices.

For a stronger taper $w^p$ with fixed $p>2$ the same fixed window trial gives $R^2\gamma_{R,p}\to0$ in probability: its energy compared to the quadratic taper gains $O((r/R)^{p-2})$. For the linear tent the analogous window estimate costs a growing factor $R/r$. A Wilson lower bound at physical scale for the linear tent therefore remains a separate question. [Wilson ultraviolet estimates and their normalization](../ultraviolet.md) · [Uniform pressure input](../../../../../pressure.md)
