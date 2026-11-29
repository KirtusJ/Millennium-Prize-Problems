# A strictly positive Wilson covariance at fixed cutoff

Take the ordinary four-dimensional periodic $SU(2)$ Wilson measure at isotropic $\beta>0$, normalized Haar, with every elementary face counted once. Let $Q=\operatorname{Tr}U(C)/2$ on a simple spatial loop of $p$ distinct links. Write $C_j$ for the covariance of $Q$ with its copy $j$ fine time steps away on a circle of $M$ slices. Take spatial sides and $M$ at least three, with a loop embedded as stated. Uniformly in those sides and $M$, for $0\le j<M$,
$$
 C_j\ \ge\ v_\beta(v_\beta/A_{\beta,p})^j,\qquad
 v_\beta=\frac1{4(1+3\beta)^2},\qquad
 A_{\beta,p}=4(S_\beta^2/k_*)^p .
$$
Below, $k_*$ and $S_\beta$ are explicit positive single-link quantities. The same lower bound holds in any thermodynamic subsequential limit at this fixed lattice spacing, for fixed $p,j$. The constants keep their fine-link and fine-time dependence. On a fixed physical square under refinement, both $p$ and $j$ grow.

## Equal time

Condition on every spacetime link except one of $C$. The six touching plaquettes produce a density proportional to $\exp(k t)$ on the unit $S^3$, $0\le k\le6\beta$. The loop trace is a fixed unit linear coordinate of this link, including when the link occurs inversely. The variance in any such direction is at least $1/[4(1+k/2)^2]$. Here is a direct calculation. Expand $e^{kt}=e^{-k}\sum_{n\ge0} k^n(1+t)^n/n!$ as a positive mixture. In component $n$, $(1+t)/2$ has beta parameters $n+3/2,3/2$. The variance of $t$ in this component is $(6n+9)/[(n+3)^2(n+4)]$. Each transverse coordinate has variance $(2n+3)/[(n+3)(n+4)]$ and vanishing cross moments. The radial variance is the smaller and is at least $4/(n+4)^2$. Under the mixture $\mathbb E n=k\,\mathbb E(1+t)\le2k$. Total variance and convexity prove the claim and $C_0\ge v_\beta$. Conditioning on this same link with the time-one observable held fixed also gives $C_0-C_1=\mathbb E(Q_0-Q_1)^2/2\ge v_\beta/2$.

## One negative time moment

On the temporal-gauge lift write $T=WKW$ with $W$ the positive spatial half-weight, and $K$ the product of single-link normalized convolutions $k(x,y)=\exp(\beta\,x\cdot y)/Z_1$. Scalar factors in $T$ cancel from the trace. The physical trace uses the projector $P$ onto local gauge invariants. The loop multiplier, $W$, $K$ and $T$ commute with $P$. The finite-volume lift has positive kernel, and $P$ is a Haar average of gauge rotations. Thus $PT^{M-1}$ has a nonnegative integral kernel. [Lüscher’s transfer construction](https://bib-pubdb1.desy.de/record/396349) · [Osterwalder and Seiler](https://www.sciencedirect.com/science/article/pii/0003491678900398)

Let $F=Q-\mathbb E Q$ in the actual finite thermal law, and $Z=\operatorname{Tr}_{\rm phys}T^M$. With $\lambda_l>0$ the physical transfer eigenvalues and $F_{lm}$ its matrix elements, the positive measure
$$
 d\sigma(x)=\frac1Z\sum_{l,m}\lambda_l^M |F_{lm}|^2\,\delta_{\lambda_m/\lambda_l}(dx)
$$
has mass $C_0$ and moments $C_j$ for $0\le j<M$. Its support may extend above one on a finite circle. Its inverse moment is bounded by $A_{\beta,p}$.

The inverse moment here is $\int x^{-1}\,d\sigma$. Periodically evaluating the correlator at time $-1$ instead gives $C_{M-1}=C_1$. These quantities can differ arbitrarily. For example a two-level transfer with eigenvalues $1,\epsilon$ and an off-diagonal flip has inverse moment $(\epsilon^{-1}+\epsilon^{M+1})/(1+\epsilon^M)$.

To prove the inverse-moment bound, on the active links put $K_p=\bigotimes_{e\in C}k$ and $k_y=K_p(\cdot,y)$. The one-link kernel is bounded below by $k_*=e^{-\beta}/Z_1$. Its multiplier on degree $n$ spherical harmonics is $r_n=I_{n+1}(\beta)/I_1(\beta)$. All $r_n$ are strictly positive. Thus $K$ and $T=WKW$ are injective on the finite-volume lift and on its invariant subspace. The degree-$n$ projection of a kernel row has $L^2$ norm $(n+1)r_n$, by homogeneity and dimension $(n+1)^2$. Multiplication by a matrix entry of a link changes degree $n$ to $n-1$ or $n+1$, by the spherical harmonic product with a linear coordinate. Centering can also preserve $n$. $F$ is bounded by two and is separately of degree at most one on each of the $p$ links. The multipliers $r_n$ decrease since $I_{\nu+1}/I_\nu$ is the mean of $t$ in the density proportional to $e^{\beta t}(1-t^2)^{\nu-1/2}$ for $\nu\ge1$. Therefore, by summing over all input multidegrees before taking the norm,
$$
 \|K_p^{-1/2}(F k_y)\|_2\le2S_\beta^p,\qquad
 S_\beta=\sum_{n=0}^\infty (n+1)r_n/\sqrt{r_{n+1}}<\infty .
$$
The factorial bound for fixed $\beta$ gives convergence. With $b=\beta/2$, the summand is at most
$e^{b^2/(n+2)}\sqrt{(n+1)(n+2)b^{n-1}/n!}$, by the positive power series for the three Bessel functions. The certificate sums their rational enclosures and bounds the remainder geometrically. [Integral representation](https://dlmf.nist.gov/10.32) · [Positive series](https://dlmf.nist.gov/10.25.E2) · [Rational check](certify.py)

The operator with kernel $\langle K_p^{-1/2}F k_y,K_p^{-1/2}F k_z\rangle$ has kernel modulus at most $4S_\beta^{2p}\le A_{\beta,p}K_p(y,z)$. The spectator kernel is exactly $K_{\rm rest}$, so all spectator volume factors cancel. To see why this computes the inverse moment, the quadratic form of $TF T^{-1}F T$ on a vector $u$ is $\|T^{-1/2}FTu\|^2=\|K^{-1/2}FKWu\|^2$. The equality follows from the variational inverse form by changing variables with $W$, boundedly invertible at fixed finite volume. The active-row estimate puts the argument in the form domain; on spectators the remaining factor is $K_{\rm rest}^{1/2}$. This gives the Gram kernel above, multiplied by the spectator kernel and the two outside $W$ factors. Its modulus is bounded **pointwise** by $A_{\beta,p}T$. Integrating against the nonnegative kernel of $PT^{M-1}$ and dividing by $Z$ gives precisely $\int x^{-1}d\sigma\le A_{\beta,p}$. The inverse is used only as a quadratic form. Cauchy–Schwarz and absolute convergence justify the trace computation for the bounded kernels on the compact configuration space. Finally use Jensen on $(x^{-1})^{-j}$ under $d\sigma/C_0$. This proves the stated lower bound.

## A strictly positive drop with the return seam included

Pair each transfer eigenvalue ratio $0<x=\lambda_m/\lambda_l<1$ with its reversed pair. Since $F=F^*$ their weights in $d\sigma$ are $w$ and $x^M w$. All terms with ratio one give a constant $c_*$. Hence for a positive measure $\nu_<$ on $(0,1)$,
$$
 C_j=c_*+\int(x^j+x^{M-j})\,d\nu_<(x).
$$
For integers $h\ge1$, $j\ge0$, $2j+h<M$, write $D_0=C_0-C_h$. The measure $d\eta=(1-x^h)(1-x^{M-h})\,d\nu_<$ has mass $D_0$ and inverse moment at most $A_{\beta,p}$. Also $C_j-C_{j+h}=\int x^j(1-x^h)(1-x^{M-2j-h})\,d\nu_<$. Concavity of $t\mapsto 1-x^t$ bounds the last factor from below by $(M-2j-h)(1-x^{M-h})/(M-h)$. Jensen now gives the finite-circle inequality
$$
 C_j-C_{j+h}\ \ge\ \frac{M-2j-h}{M-h}\ D_0(D_0/A_{\beta,p})^j .
$$
For $2\le h\le M-2$ free the same spatial link in the two loop copies and condition on every other spacetime link. No plaquette contains both free links, so they are conditionally independent. The two conditional variances in $\mathbb E(Q_0-Q_h)^2/2$ give $D_0\ge v_\beta$. At $h=1$ the single released link gives $D_0\ge v_\beta/2$. In particular on every circle with $M\ge4j$ and $j\ge2$,
$$
 C_j-C_{2j}\ \ge\ \tfrac13 v_\beta(v_\beta/A_{\beta,p})^j>0 .
$$
The uncentered pair difference is the same number. Sending the spatial and temporal periods to infinity at fixed $\beta,p,j$ preserves this lower bound on every convergent subsequence. One can also take the vacuum limit first. In each finite spatial box the continuous, strictly positive kernel of the compact transfer makes its top eigenvalue simple with a strictly positive eigenvector. Gauge rotations preserve that normalized eigenvector, so it belongs to the physical sector. Dividing by the top eigenvalue and sending $M\to\infty$ in the normalized trace gives its ground-state correlations. For example, the trace-norm error from all lower eigenvalues of the long transfer power tends to zero by summability at one fixed power and dominated convergence. The lower bound therefore persists in every subsequent spatial weak limit of these periodic-box vacua. This establishes a dynamical signal without assuming uniqueness of an infinite-volume phase. A positive lower limit under UV refinement remains open.

For bare square measurements at the program’s two couplings, the rational enclosures give $C_2>10^{-42}$ for $\beta=3.196581051$, $p=4$, and $C_4>10^{-154}$ for $\beta=3.493705679$, $p=8$. The two examples double the side and the lag in fine units. The numbers are strict floors, not estimates of the signal. At $\beta=0$ the slices are independent and the positive-lag covariance vanishes although $C_0=1/4$; the inverse argument requires $\beta>0$. At positive $\beta$, dividing the finite-regulator floor by the squared counterterm still leaves its growth relative to that counterterm under refinement to be controlled. No interchange of the UV and volume limits follows.

An exact $\mathrm Q_8$ check on the physical conjugacy classes of one four-link cycle uses $W=2^Q$, electric weight $4^{\mathrm{Sc}(x^{-1}y)}$, and all eight slices of the time circle. It computes the inverse by rational elimination, verifies the inverse-moment inequality at every lag and detects omitting the return kernel. In the $SU(2)$ purely electric Haar vacuum the defining loop is an eigenfunction with ratio $r_1^p$ and $C_j=r_1^{pj}/4$; this saturates Jensen with the exact inverse moment. [Exact cycle replay](finite_cycle.py) · [Recorded outputs](checks.json)
