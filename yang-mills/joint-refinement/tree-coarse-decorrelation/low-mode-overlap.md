# The weighted low-mode overlap fails at the proposed Wilson scale

G4, 28 November 2026. The sufficient condition proposed in the [one-step current comparison](one-step-current.md) is **false on the interacting Wilson vacuum**. At fixed physical box, block size and lag, the scaled matrix norm grows at least linearly in the lattice side. A single local squared plaquette-block field gives the obstruction. Every fixed number of leading eigenvalues obeys the same growth bound, with constants depending on that number. The argument concerns a static comparison and supplies no slow state of the physical transfer. [Question sent to Z4](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7246848742)

## Statement and normalization

Use the three-dimensional periodic spatial $SU(2)$ lattice with side $N=br$, fixed integer $b\ge5$, spacing $a$, and lag $t=ka$ with $k/N$ fixed (bounded above and below suffices). Put the unit round metric on each link. Take the actual stationary Wilson slice law $\nu$, the centered physical space, its weighted Laplacian $L=-\mathrm{div}_\nu\nabla$, and the conditional expectation $C$ onto the two separately rooted clusters of retained shapes. For an $L^2(\nu)$-orthonormal basis of the eigenspace below the comparison scale write
$$
 s=\frac{\beta+3\beta^2N^3}{k},\qquad Le_i=\ell_i e_i,\quad 0<\ell_i<s,\qquad
 M_{ij}=\frac{\langle C e_i,C e_j\rangle}{\sqrt{\ell_i\ell_j}} .
$$
The physical inverse-deficit estimate in the previous note is $\|C(I-S^k)^{-1}C\|\le 2+s\|M\|$. It requires control of **$s\|M\|$**. For any $\beta_N\ge\beta_0>0$ and any fixed $q\ge1$ there is a constant $c_q>0$, independent of $N$ and $\beta_N$, such that for all sufficiently large $N$
$$
 \lambda_q(sM)\ \ge\ c_q N-1 .
$$
Eigenvalues here are ordered from largest down. This includes logarithmically growing matched couplings. The unscaled $\|M\|$ has a uniform upper bound at small fixed $\beta$ as shown below. Its behavior on the growing-coupling trajectory remains open.

## An energy upper bound for actual shape polynomials

At one retained anchor put $F=|B_{xy}|^2$, where $B$ is the twice-averaged traceless spatial plaquette of the agreed observation. Squared norm cancels the final root transport. Let $V_q$ be the centered polynomials of degree at most $q$ in $F$. The image of $F$ contains an interval. It vanishes on identity links and is nonzero for sufficiently small homogeneous noncommuting $x,y$ links, since the leading plaquette is a nonzero commutator and weights sum to one. At each fixed $r$ each finite transport is identity to zeroth order. The positive vacuum has full support. Thus $\dim V_q=q$ and $Cg=g$ throughout $V_q$, even if all unnormalized shape fluctuations shrink with refinement. [Definition of the field](../nov28-restart/coarse.md) · [Nonconstancy calculation](low-return.md)

Each term in $B_{xy}$ traverses a positive lexicographic path in each of two cubes, an elementary plaquette or its inverse, and the inverse transport. On the unwrapped lattice the concatenated forward path increases its coordinate sum by one on **every** step. Each coordinate increases by at most $2(r-1)<N$, making reduction modulo $N$ injective on the visited vertices. In particular the two forward legs cannot repeat a link, even across a seam. Their combined length is at most $6(r-1)$. Allowing an extra incidence from the plaquette, a fixed link occurs at most three times in any term in $B$. On a unit-speed link geodesic each matrix or inverse matrix entry has trigonometric degree one. Consequently every $g\in V_q$ is a sum of terms depending on at most
$$
 m_q=q[12(r-1)+8]
$$
distinct links per term, with one-link trigonometric degree at most $D=6q$. This limits the interaction order of the sum. The union of its link supports may be much larger. Centering only changes its constant term.

**Single-link estimate.** For normalized Haar $dx$ and a density $w(x)\propto\exp(v\cdot x)$ on the unit three-sphere, let $|v|\le\kappa$. Every function $p$ of link degree at most $D$ satisfies
$$
 \int|\nabla p|^2 w\,dx\ \le\ A_D(1+\kappa)^2\operatorname{Var}_w(p) . \tag{1}
$$
Here is one bound independent of the direction and magnitude of $v$. Take $h=(1+\kappa)^{-1}$, $l=\tan(h/2)$ and a unit generator $X$. Along $x\exp(tX)$ a trigonometric polynomial can be written $P(z)/(1+z^2)^D$, $z=\tan(t/2)$, $\deg P\le2D$. Its derivative at zero is $P'(0)/2$. On $[-l,l]$,
$$
 |P'(0)|^2\le a_{2D}l^{-3}\int_{-l}^l |P(z)|^2 dz .
$$
Indeed derivative evaluation is a bounded functional on degree-$2D$ polynomials with the $L^2[-1,1]$ norm, and rescaling gives $l^{-3}$. Explicitly $a_j=\sum_{n=0}^j(2n+1)P_n'(0)^2/2$ for the Legendre polynomials $P_n(1)=1$. Since $h/2\le l<1$ and $dz=(1+z^2)dt/2$, the squared derivative is at most $2^{2D+1}a_{2D} h^{-3}\int_{-h}^h|p(x\exp(tX))|^2dt$. Under a Haar shift the density ratio is at most $\exp(\kappa h)\le e$. Integrate in $x$, subtract the $w$ mean first, and sum over three orthonormal directions. One can take $A_D=6e\,2^{2D+1}a_{2D}$. This deliberately loose constant is fixed for each $q$. [Legendre normalization and orthogonality](https://dlmf.nist.gov/18.3)

**Conditional product structure.** Take three consecutive slices $x_-,x,x_+$ of the stationary unprojected temporal-gauge transfer and work with gauge-invariant tests of $x$. Given the neighbors, the density at the middle slice is proportional to
$$
 c(x_-,x)\,W(x)^2\,c(x,x_+) .
$$
This follows by multiplying the two vacuum transitions. Endpoint vacuum factors are constant under this conditioning, and the marginal of $x$ is exactly $\nu$. Join spatial links that share an elementary spatial face. A link has four faces and at most twelve neighbors in this graph, so a greedy coloring uses at most thirteen colors for odd or even $N$. Given both temporal neighbors and all middle links outside one color $H$, the remaining links are independent. Each conditional density is a one-link tilt with $|v_e|\le6\beta$ from four spatial and two temporal incidences. All gauge-invariant slice expectations and gradient norms can be evaluated in this common temporal-gauge lift. [Lüscher's transfer construction](https://bib-pubdb1.desy.de/record/396349) · [Creutz's Wilson single-link treatment](https://doi.org/10.1103/PhysRevD.21.2308)

In that conditional product measure let $E_e$ integrate link $e$. Its orthogonal variance decomposition writes $g=\sum_{A\subset H}g_A$ using $I-E_e$ on $A$ and $E_e$ on the other variables. Any term independent of a link of $A$ is killed, so $g_A=0$ if $|A|>m_q$. In conditional $L^2$,
$$
 \sum_{e\in H}\|(I-E_e)g\|^2
 =\sum_{A\ne\varnothing}|A|\,\|g_A\|^2
 \le m_q\operatorname{Var}_H(g).
$$
Apply (1) link by link holding the other links fixed, sum this inequality, and average the exterior. The mean conditional variance is at most $\operatorname{Var}_\nu(g)$. Summing the colors gives a bound for the quadratic form of the **actual** slice generator,
$$
 \langle g,Lg\rangle=\int|\nabla g|^2d\nu
 \le R_q\|g\|^2,\qquad
 R_q=13 A_{6q}\,m_q(1+6\beta)^2,\qquad g\in V_q . \tag{2}
$$
No independence between colors or lower bound on the variance of $F$ is needed. The product calculation is the usual orthogonal decomposition by coordinate subsets. [Efron and Stein](https://statistics.stanford.edu/technical-reports/jackknife-estimate-variance) · [Owen on variance-weighted interaction order](https://doi.org/10.1198/016214505000001410)

## The part of the static spectrum seen by the shapes

Write $D e_i=C e_i/\sqrt{\ell_i}$ on the finite low-mode space, so $M=D^*D$ and $DD^*=C L^{-1}\mathbf1_{(0,s)}(L) C$. For any unit $g\in V_q$, spectral Cauchy–Schwarz gives $\langle g,L^{-1}g\rangle\ge1/\langle g,Lg\rangle$. Removing modes at or above $s$ costs at most $1/s$. It follows that
$$
 \langle g,DD^*g\rangle\ge 1/R_q-1/s .
$$
The first moment also gives $\|\mathbf1_{(0,2R_q]}(L)g\|^2\ge1/2$. Thus the witness has substantial weight below an explicit static scale. No individual eigenstate needs to predict it well. The variational principle on $V_q$ now gives $\lambda_q(sM)\ge s/R_q-1$ whenever the right side is positive, since the positive eigenvalues of $DD^*$ and $D^*D$ agree. If $k\le k_* N$, then $m_q\le 12qN/b$ and
$$
 \frac{s}{R_q}\ \ge\
 \frac{b}{52 k_* A_{6q}q}\left(\frac{\beta_0}{1+6\beta_0}\right)^2 N .
$$
All limits take $q$ fixed first. The constants do not give a useful numerical onset for the small matched boxes. An equivalent diagnostic for any replacement cutoff $s'$ is that $s'/[r(1+6\beta)^2]\to\infty$ forces the same type of failure for the matrix built with $s'$.

## A Wilson control separating the static and physical questions

There is a regime where the unscaled matrix is bounded and the physical transfer mixes even as the scaled matrix diverges. For a finite open time chain of temporal-gauge kernels $WcW$ with constant endpoint vectors, each slice's log spatial weight has Hessian operator norm at most $16\beta$ (each face has four factors and each link four faces). For each temporal dot-product term the quadratic Hessian bound is $2\beta(|v_x|^2+|v_y|^2)$. A slice has at most two temporal neighbors. On the product of unit three-spheres the weighted Ricci tensor is therefore at least $(2-20\beta)G$. For $\beta<1/10$ the integrated Bochner identity gives the spacetime Poincaré inequality with this constant, uniformly in the finite time length and spatial side. Apply it to a smooth test of the central slice. At fixed $N$ the positive compact transfer kernel, iterated from constant boundaries, converges after top-eigenvalue normalization to its vacuum projection. Both the variance and the integrated gradient of this single-slice test converge to their vacuum values. In particular $\|M\|\le\|L^{-1}\|\le(2-20\beta)^{-1}$. This calculation uses our metric and action normalization. The spacetime curvature method also underlies the strong-coupling estimates of Shen, Zhu and Zhu. [Their Theorem 1.4 and finite-volume argument](https://arxiv.org/abs/2204.12737)

For instance, fix $\beta=1/32$ and refine at fixed physical box and lag. The earlier physical-transfer comparison gives $\|S^k\|_0\le(18\tanh\beta)^k\to0$, while the lower bound above forces $s\|M\|\to\infty$. This is a control in the interacting Wilson model with fixed bare coupling. The matched growing-coupling problem still requires control of the actual current or a sharper comparison. [Physical transfer at strong coupling](wilson.md)

**Disposition for Z4.** Retire the uniform $sM$ hypothesis at the volume-based scale. The endpoint-current identity survives. Before replacing its conditional temporal-score covariance by a worst-case eigenvalue, one can retain its expectation on the Poisson fields $\nabla L^{-1}g$ for shape sources. The previous current bound then needs control of the sum of that expected variance and the signed mixed endpoint term at cost $O(k)\|g\|^2$. The static obstruction above places no lower bound on either physical cost. The uniform retained-shape physical deficit and continuum mass gap remain open. [Exact current and remaining terms](one-step-current.md)

Four hosted recursive PCP challenges covered the conditional Wilson geometry, the one-link inequality, the spectral step, the fixed-rank extension and the strong-coupling control. The deterministic checks include 4,890 concatenated paths at a seam, a Fourier test on the implemented block field, and the conditional action on a three-slice Wilson lattice. Lean checked the finite weighted-order inequality and the scalar passage to the scaled lower bound. The Wilson result is a manuscript proof. [Deterministic controls](overlap_checks.py) · [Lean source](Overlap.lean) · [Review receipts](overlap-receipts.json)
