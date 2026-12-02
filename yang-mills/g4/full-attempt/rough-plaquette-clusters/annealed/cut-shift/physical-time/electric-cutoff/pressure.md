# A two-temperature pressure estimate and sharp Wilson vacuum overlap

The Wilson vacuum on the spatial torus satisfies a stronger version of [the fibre entropy theorem](fibres.md). For each fixed compact connected simple group $G$, write $d=\dim G$. For straight subdivision with $r=7N^3/4$ new cycles there are constants depending only on the group and its fixed faithful action representation such that, for all sufficiently large $\beta$ and all even spatial sides $N\ge4$,
$$
 \left|\frac1r\log\|J_1^*\Omega_f\|+\frac d4\log\beta\right|\le C,\qquad
 \left|\frac Dr-\frac d2\log\beta\right|\le C .
 \tag{1}
$$
Here $J_1$ is the unweighted coarse pullback, and $D$ is the fibre relative entropy defined in the preceding manuscript. The squared norm is the largest squared fidelity with any bare lifted coarse state. The same bounded per-cycle error holds for $\log\|w_*\|_\infty/r$ around $(d/2)\log\beta$. We derive these statements from the full periodic Wilson law without a Gaussian approximation.

### An almost complete independent set of elementary plaquettes

Distinguish spacetime dimension $s$ from group dimension $d$. On a rectangular periodic lattice of $V$ vertices, the graph cycle rank is $b=(s-1)V+1$. With raw independent Haar links one can select $b-s$ elementary plaquettes whose **class functions** have the joint law of the corresponding functions of independent Haar group elements. The loops may share links. We claim independence only for the selected classes in the unfixed variables.

Induct in dimension, starting with a circle and no selected plaquettes. Take the last axis as time, with $K$ layers. Gauge the first $K-1$ axial links of each column to identity by parallel transport from its bottom vertex. This leaves all transformed transverse links independent Haar and all axial seam links independent Haar: conditional on the original nonseam axial links these are separate left/right translations of distinct Haar variables. For each transverse edge take all $K-1$ nonseam mixed plaquettes. Up to fixed orientation they give successive ratios of the $K$ transverse edge variables in that column; conditional on the bottom transverse slice the successive ratios are independent Haar by triangular inversion. Then select seam mixed plaquettes for the edges of a spanning tree of the bottom spatial graph. Given all transverse links and the axial seam variable at the tree root, each next tree face determines the seam variable at its child by a Haar translation, possibly with inversion. These faces are independent Haar conditional on all the transverse links. Finally select the inductive set of plaquettes within the bottom slice. Gauge changes at a plaquette basepoint preserve its class. With $V_0$ bottom vertices and $E_0=(s-1)V_0$ transverse edges, the count is
$$
 (K-1)E_0+(V_0-1)+[(s-2)V_0+1-(s-1)]=(s-1)V+1-s .
$$
The $s$ missing graph cycles accommodate global holonomies. No torus product identity setting all based plaquette products to identity is used. [Incidence, nonabelian reconstruction and reflection-orbit checks](pressure_check.py)

Use the positive action $X$ and one-plaquette Haar integral $z(t)$ from the preceding note. Since all other actions are nonnegative, $Z(c\beta)\le z(c\beta)^{b-s}\le [C_c\beta^{-d/2}]^{b-s}$ for fixed $0<c<1$, $\beta\ge 2$ (enlarge $C_c$ on bounded intervals). For a lower bound on $Z(\beta)$, gauge-fix a spanning tree of the **whole** spacetime graph; the $b$ chord links are independent Haar. Keeping each chord in an identity ball of radius $c'/\sqrt\beta$ makes every elementary plaquette have action at most $C/\beta$, since the tree links are identity. This gives $Z(\beta)\ge e^{-CV}[c_G\beta^{-d/2}]^b$. Therefore
$$
 [Z(c\beta)/Z(\beta)]^{1/V}\le C_c\,\beta^{sd/(2V)} .
 \tag{2}
$$
This pressure estimate uses the same finite periodic torus at both couplings. It has no spectral hypothesis. Existing constructive free-energy estimates use related gauge fixing and Haar small balls. [Chatterjee](https://arxiv.org/abs/1602.01222) · [Faria da Veiga and O'Carroll](https://www.sciencedirect.com/science/article/pii/S0034487725000357)

### Joint exponential moments through site reflection

Take even sides at least four. For any finite set $P$ of distinct plaquettes and $0<\alpha<2^{2-s}$, the closed-block chessboard inequality gives
$$
 \mathbb E_\beta \exp\left(\alpha\beta\sum_{p\in P}X_p\right)
 \le [C_{1-2^{s-2}\alpha}\,\beta^{sd/(2V)}]^{|P|}.
 \tag{3}
$$
Increase the constant to at least one. Assign each plaquette to the cube at its minimal oriented corner, with periodic labels. For each marked cube use the exponential of the sum of its assigned actions and use one elsewhere. The closed-cube functions multiply to the desired insertion. In the complete reflected dissemination of a single such function, each face of a specified orientation is hit at most $2^{s-2}$ times, once for each adjacent transverse-cube choice. There is at most one face of a given orientation in the initial function. Inverse orientations do not change $X$. Hence the complete product is at most $\exp[2^{s-2}\alpha\beta\sum_{\rm all}X_p]$. The chessboard seminorm takes the $V$th root of its expectation; apply (2). Multiply over marked cubes, whose number is at most $|P|$. Site-plane reflection positivity holds by conditioning on all tangent boundary links of both interfaces. B4's doubled-lattice encoding converts the orientation reversal of a normal link to a site permutation; its closed-site-block chessboard estimate applies also to rectangular even tori by successive coordinate reflections. This is the reflection-positivity input in (3). [Biskup, chessboard estimates §5.3](https://www.math.ucla.edu/~biskup/PDFs/papers/Biskup-Prague-notes.pdf) · [B4's closed-link proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/792beaff/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/stability-response/closed-link-chessboard.md)

Taking time circumference to infinity first at each fixed spatial lattice and coupling removes $\beta^{sd/(2V)}$. In particular all moments of each $\beta X_p$ have bounded upper estimates in the vacuum, uniformly in $\beta\ge2$ and the even spatial size in $s=4$. A matching lower bound on its mean follows from the one-link conditional density ceiling in [the fibre theorem](fibres.md). In a plaquette fix the three other links; its remaining Haar translate has conditional probability at most $C(1+\beta)^{d/2}(c/\beta)^{d/2}$ of action below $c/\beta$, using the near-identity volume bound. Choose $c>0$ small. Thus $c'/\beta\le\mathbb E_{\nu_f}X_p\le C'/\beta$. Exponential moments of nonnegative energy sums do not by themselves control the connected covariance at long distance.

### Applying the moment bound to the new cycles

Let $S_Y=\sum_{j=1}^r X(Y_j)$ from the exact subdivision. Each rectangle covers at most two elementary plaquettes. At a fixed subdivision stage and transverse orientation its lower half-rectangles have disjoint interiors. An elementary fine plaquette of a given orientation can appear only when one of its two axes is subdivided, so it is counted at most twice in total. The rectangle action inequality implies $S_Y\le4\sum_{p\in P}X_p$ with $|P|\le2r$. In four dimensions take $\alpha=1/8$ in (3). This gives $\mathbb E_{\nu_f}e^{\beta S_Y/32}\le C^{2r}$. For each unit coarse state $f$, under its bare Haar lift all $r$ loop variables are independent Haar. Exponentially weighted Cauchy–Schwarz now gives
$$
 |\langle\Omega_f,J_1 f\rangle|
 \le [\mathbb E_{\nu_f}e^{\beta S_Y/32}]^{1/2}
      [\mathbb E_{|J_1 f|^2\mu_f} e^{-\beta S_Y/32}]^{1/2}
 \le [C'\beta^{-d/4}]^r .
$$
For $J_w$ multiply the right side by $\sqrt{\|w\|_\infty}$. For the matching bare lower bound choose $f=\sqrt{d\nu_B/d\mu_c}$. The conditional bound $w_*\le M_0^r$, $M_0=C(1+\beta)^{d/2}$, gives $\mathbb E_{\mu_f}[\sqrt{w_*}\mid B]\ge M_0^{-r/2}$ by $\mathbb E[w_*\mid B]=1$. These bounds give the first part of (1). For entropy, use the earlier tilt at $t=\beta$ and the new $\mathbb E S_Y\le Cr/\beta$ to obtain $D\ge r[(d/2)\log\beta-C]$. The matching upper bounds follow from $D\le\log\|w_*\|_\infty\le r\log M_0$. This improves the previous $O(\log\log\beta)$ error.

**Three-dimensional manuscript application.** At $s=3$, $\beta=4N/\gamma$, temporal period $K\asymp N$ and $\eta_N=A\gamma\log N/N$, (2) has uniformly bounded right-hand side. For any fixed $\alpha<1/2$, (3) and a union bound give $\Pr(\exists p:X_p\ge\eta_N)\le C_\alpha N^{3-4\alpha A}$. Taking $\alpha$ close enough to $1/2$ proves decay for each $A>3/2$, at both of Z4's fixed-aspect periods. At fixed threshold the decay is faster than any power. The shrinking-threshold statement is polynomial. The four-dimensional physical refinement has logarithmic bare coupling and requires different infrared control. [Z4's small-field criterion](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/48790b8d/yang-mills/z4/femto/NOTE.md) · [Coordination on #36](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36#issuecomment-7255472555)
