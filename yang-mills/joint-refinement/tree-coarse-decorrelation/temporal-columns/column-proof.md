# Time-column comparison for the anisotropic Wilson vacuum

Use the transfer and normalization in the [full-lattice identity](README.md). All bounds here are uniform in the spatial side $N\ge5$. Time is measured in lattice steps. Independent temporal and spatial Wilson couplings are denoted by $b,s\ge0$. Expansions that keep the temporal coupling exact and treat the spatial action separately have a history in finite-temperature gauge theory. The argument here uses positive temporal bridges and conditional distributions in an open slab. [Billò, Caselle, D’Adda and Panzeri](https://arxiv.org/abs/hep-lat/9609027) · [Rebeschini and van Handel, block comparisons](https://arxiv.org/abs/1308.4117) · [Shen, Zhu and Zhu, strong-coupling control](https://arxiv.org/abs/2204.12737)

## Bare convolution and the positive bridge

The normalized one-link temporal kernel $k_b$ on $SU(2)$ has multiplier $r_l=I_{l+1}(b)/I_1(b)$ on degree $l\ge0$; at $b=0$ only the constant survives. This follows by integrating the character $\sin((l+1)\theta)/\sin\theta$ against $e^{b\cos\theta}(2/\pi)\sin^2\theta\,d\theta$, then dividing by its dimension $l+1$ and the constant coefficient. For the $m$-step density, $|k_b^{*m}-1|\le d_m=\sum_{l\ge1}(l+1)^2 r_l^m$ by character inversion. At $s=0$ the vacuum is Haar. The exact largest nonconstant **physical** eigenratio on the cubic torus is $r_1^4$. In a gauge-invariant Peter–Weyl sector the active link graph has no vertex of degree one. Its shortest possible cycle has four links. All nonconstant one-link multipliers are at most $r_1$, and the fundamental plaquette character attains $r_1^4$. [Bessel integral](https://dlmf.nist.gov/10.32) · [Recurrences](https://dlmf.nist.gov/10.29)

For an elementary universal estimate let $t$ have density proportional to $e^{bt}(1-t^2)^{n-1/2}$ for integer $n\ge1$. Log differentiation gives $\mathbb E t=I_{n+1}/I_n$. Integrating the derivative of $e^{bt}(1-t^2)^{n+1/2}$ gives $(2n+1)\mathbb Et=b\,\mathbb E(1-t^2)\le 2b(1-\mathbb Et)$. Hence $r_l\le[1+3/(2b)]^{-l}$. For $m=\lceil3(1+b)\rceil$ use $\log(1+3/(2b))\ge1/(1+b)$, so $r_l^m\le x^l$ with $x=e^{-3}<1/20$. Consequently $d_m\le(1+x)/(1-x)^3-1<1/4$. At the matched $b$ we instead use the first eight Bessel ratios with rational remainders, then sum the remaining geometric majorant.

Fix all spatial link columns except one in a finite open time slab. Its conditional one-dimensional law has bonds $k_b$ and one-site factors $\exp(s S_t)$ with $|S_t|\le4$, since four spatial faces touch the link. Endpoint half-weights only decrease this bound. Over $m$ time steps the kernel with the $m-1$ interior factors lies between $e^{\pm4(m-1)s} k_b^{*m}$. For any valid $d_m<1$ set
$$
R=e^{8(m-1)s}(1+d_m)/(1-d_m),\qquad
\theta=(R-1)/(R+1),\qquad L(j)=\theta^{\lfloor j/m\rfloor}.
$$
Two rows reweighted by any common future message have total variation distance at most $\theta$. Their log likelihood-ratio oscillation is at most $2\log R$; for log oscillation $H$ the sharp TV upper bound is $\tanh(H/4)$. The same argument applies backwards with a common past. It includes arbitrarily pinned endpoints by leaving the last short bridge untreated. [Cohen and Fausti, Hilbert metric and TV](https://arxiv.org/abs/2309.02413)

## From the auxiliary heat bath to physical time

A change of one exterior spatial link at time $u$ alters one face of an adjacent link. At $u$ the tilt of the entire path is a function only of that site's value with log oscillation at most $4s$. Maximally couple the one-site marginals there, incurring mismatch at most $\tanh s$. Given the value at $u$, draw each half-path outwards, coupling bridge endpoints every $m$ steps. After an agreement copy the whole remaining segment. If endpoints differ, draw the interiors from their exact bridges. In a last partial segment the mismatch bound is that at its start. This gives **one joint coupling** with mismatch at time $t$ at most $\tanh(s)L(|t-u|)$. Conditional densities and the common-part construction with their pointwise minimum give measurable couplings. To compare multiple exterior changes, telescope one site at a time and glue the finite couplings by disintegration. Counts have multiplicity one here; each edge has twelve distinct neighbours sharing a face. [Exact incidence checks](geometry.py)

For $z\ge1$ with $\theta z^m<1$, put
$$
B(z)=\frac{\sum_{i=0}^{m-1}z^i}{1-\theta z^m},\qquad
Q_z=12\tanh s\, [B(z)+B(1/z)-1].
$$
Let $Q_1$ denote the same expression at one. Resample a uniformly chosen **whole time column**, of the $d=3N^3$ columns. With identical time boundaries, expected total Hamming disagreement contracts by $1-(1-Q_1)/d$ when $Q_1<1$: average the removed column and sum the new mismatches using the column sums of the influence bound. On any fixed finite slab the starting distance is bounded by its total number of variables. Exact Hamming coupling thus gives an exponential total variation bound after repeated updates, also on this continuous state space. The heat bath $P$ is the average of orthogonal conditional-expectation projections. Its positivity and the spectral theorem applied to bounded centered $F$, then density, give a spectral gap at least $(1-Q_1)/d$. Indeed $\langle F,P^j F\rangle$ has a finite prefactor times the $j$th power of the same contraction, which rules out any larger spectral value. It follows that
$$
\operatorname{Var}F\le(1-Q_1)^{-1}\sum_e
   \mathbb E\operatorname{Var}(F\mid\text{other whole columns}).
\tag{1}
$$

For the temporal transfer, compare two fixed initial slices at time zero and use a free far end at $T$. Upon resampling column $e$, a change of the entrance at $e$ adds mismatch at most $L(t)$ at its time $t$ by the bridge construction with different starting values. All other boundary terms at time zero are constants in the conditional law. Start the coupled random scans from any coupling of the two slab laws, so their marginals remain stationary. If $p_{e,t}$ is their mismatch probability and $M=\max_{e,t} z^t p_{e,t}$, after one scan update
$$
 M'\le [1-(1-Q_z)/d]M+\sup_{t\ge1}z^t L(t)/d .
$$
The supremum is finite when $\theta z^m<1$. Iterating at fixed $T$ bounds the difference of any bounded slice expectation at $k$ by $2d\|F\|_\infty z^{-k}\sup_t z^tL(t)/(1-Q_z)$. Send $T$ to infinity **at fixed $N,k$**. Strict positivity and compactness of the finite-volume transfer take its free terminal weight to the positive Perron message; convergence is uniform after one kernel application. This yields the vacuum Markov transition from each entrance. Centering against the stationary measure and using positivity and spectral calculus, as above, removes the finite-volume prefactor from the spectral radius. Thus $\|S^k\|_{\mathbf1^\perp}\le z^{-k}$, in particular on the gauge-invariant subspace. Passage from the temporal-gauge lift to invariant observables uses common slice rotations and the invariant top vector. An open slab has no periodic Gauss return seam.

## Raw score and static Poisson energy

Take $F$ depending on one central slice. In (1) the law of its single active link after conditioning on other columns has density ratio (maximum/minimum relative to Haar) at most $V_*=e^{8s}R^2$, provided both ends are at least $m$ steps away. Each incoming or outgoing $m$-step positive message has ratio at most $R$, even after integrating its further boundary. Comparing normalized variances by the infimum over constants and comparing Dirichlet forms gives the one-link Poincaré constant $V_*/3$, from the unit $S^3$ Haar gap of three. Taking both ends to infinity gives
$$
\operatorname{Var}_\nu F\le P_*\,\mathbb E_\nu|\nabla F|^2,\qquad
P_*=\frac{V_*}{3(1-Q_1)} .
$$
For the first slice after a **fixed entrance** $x$, only the outgoing message is present in addition to the bare first bond and the one-site weight. The single-link density ratio relative to $k_b(x_e,dy_e)$ is at most $U_*=e^{8s}R$. The bare variance of $v_e\cdot Y_e$ for $v_e\perp x_e$ is $r_1|v_e|^2/b$ by spherical integration (or the transverse Hessian of the radial log partition function). Applying (1) to the full sum, then passing the far endpoint to infinity, gives
$$
J_x(v)\le \frac{U_* b r_1}{1-Q_1}|v|^2
$$
for **every** $x$ and tangent $v$, now in ambient components. The expression is zero at $b=0$. For $L=-\operatorname{div}_\nu\nabla$ and centered $f$, $\mathbb E_\nu|\nabla L^{-1}f|^2\le P_*\|f\|^2$. These estimates apply simultaneously to all retained sources, regardless of their dependence on $x$.

With $m=\lceil3(1+b)\rceil$ and $0\le s\le1/(64m)$, take $z=1+1/(8m)$. Then $R<2$, $\theta<1/3$, $Q_1\le9/16$, $Q_z\le9/13$ and $P_*<4$. In this region $J_x(v)\le6b|v|^2$ and $\mathbb E_\nu J_X(\nabla L^{-1}f)\le24b\|f\|^2$. The physical transfer bound above implies contraction tending to zero if $k/(1+b)\to\infty$ *along this anisotropic region*. At matched temporal coupling the certificate is sharper.

| $b=3.493705679$, spatial interval | $m$ | $z$ | Upper bound on $Q_z$, rounded up |
|---|---:|---:|---:|
| $0\le s\le1/500$ | 7 | 1.19 | 0.887 |
| $0\le s\le1/250$ | 6 | 1.09 | 0.967 |
| $0\le s\le1/200$ | 6 | 1.005 | 0.998 |

## A lower obstruction on the isotropic line

At a full-weight interior time $u$ choose the three unchanged staples of one link to be $1$, and two unit quaternions whose real parts are $-1/2$ and whose imaginary parts cancel. Their sum vanishes. Change a single link of the fourth staple, taking that staple from $1$ to $-1$, or from $1$ to a pure imaginary unit. The three links for each staple are disjoint from the other staples. At all other times take two positive and two negative unit staples, keeping an unchanged spectator staple equal to $1$. With free ends the bare column is a stationary Haar chain. The only insertion is $e^{s\,a\cdot U_u}$ with one of the above axes $a$. Ends with half spatial weights still have cancelling staples. The construction uses genuine spatial plaquettes, including at seams.

The unchanged spectator plaquette measures $t=\mathrm{Sc}(U)$ in this frame. For the opposite-axis switch its two means at lag $j$ differ by $2r_1(s)r_1(b)^{|j|}$. For the imaginary-axis switch the **squared** trace means differ by $r_2(s)r_2(b)^{|j|}$ since $4t^2-1$ is the degree-two character. Dividing by their respective range lengths of two and one gives lower bounds on total variation. At each of the twelve exterior neighbours the worst case is taken separately, as required for an entrywise influence matrix. At $s=b=3.493705679$ its same-time row sum is at least **7.4030** for the trace test and **3.5241** for its square. Summing all time displacements in the infinite free-column limit raises the floors to **31.2473** and **6.4546**. The spatial degree-twelve adjacency matrix already prevents a positive diagonal reweighting from making the same-time comparison contract. With a fixed entrance the same interior tests follow by moving the injection away from it in the bare chain. These lower bounds concern the worst-case comparison. The physical vacuum averages and the sign of the side-ten trial require different information. [Rational checker](certificates.py) · [Certificate output](certificates.json)
