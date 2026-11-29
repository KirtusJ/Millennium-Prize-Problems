# Rectangular time tori sharpen the physical vacuum estimates

In four-dimensional $SU(2)$ Wilson theory with probability Haar and action $\beta\sum_p(1-\mathrm{ReTr}\,U_p/2)$, the expected action of each plaquette in the finite-spatial-volume vacuum is at most $C/\beta$, with $C$ independent of spatial side. A related action-density estimate holds for every normalized low-energy state. Together with a normalized overlap estimate this extends the [growing-link theorem](growing-links.md) to **every $k=o(\beta)$**, equivalently $k=o(\log(1/a))$ on the specified bare trajectory. The operator norm remains $L^p(\pi)\to L^2(\pi)$ for $p>2$, uniformly in sets of $k$ spatial links sharing no spatial plaquette, at fixed $t>0$.

## Cancel the full bulk normalization before sending time to infinity

Let $V=N^3$, $\ell=3V$, and $M\ge3$ be the periodic time length. Assume the ordinary nondegenerate plaquette incidences. Temporal gauge fixes all time links except those wrapping from the last slice to the first, one per spatial site. This follows by successive site gauge transformations along each of the $V$ disjoint open time columns. Conditional on the original temporal variables, all changes to spatial Haar variables preserve their joint product measure, and the product of the time links on each column has probability Haar. The winding variables are integrated with their original measure. We use the temporal-gauge idea in the stability literature and count the remaining seam explicitly for this rectangular geometry. [Faria da Veiga and O’Carroll, §§2 and 6](https://repositorio.usp.br/directbitstream/ef6d3c36-bb3e-4609-acf3-305a632492f3/3265110.pdf)

Set $z(s)=\int_{SU(2)} e^{-s(1-\mathrm{ReTr}\,u/2)}du$. The polar Haar integral $(2/\pi)\int_0^\pi e^{-s(1-\cos\theta)}\sin^2\theta\,d\theta$ lies between $c s^{-3/2}$ and $C s^{-3/2}$ for $s\ge1$. For the upper bound use $1-\cos\theta\ge2\theta^2/\pi^2$ and $\sin\theta\le\theta$. For the lower bound integrate the cap of radius $s^{-1/2}$. Dropping every spatial plaquette and all electric plaquettes at the seam leaves $\ell$ open chains of $M-1$ interactions. Haar integration from their ends is exact and gives
$$ Z_M(s)\le z(s)^{\ell(M-1)}. $$
For a lower bound restrict each of the $\ell M+V$ remaining links, including the seam, to the same identity cap. Every plaquette has angle at most $4s^{-1/2}$ by the bi-invariant metric, so each exponent costs at most eight. The number of plaquettes is $6VM$. Absorbing numerical constants into $C$ gives, for $s\ge1$,
$$
 Z_M(s)\ge e^{-CVM}s^{-(3/2)(\ell M+V)} .
$$
For $F_M=-\log Z_M$, concavity gives $(\beta/2)\mathbb E_\beta S\le F_M(\beta)-F_M(\beta/2)$. With $\beta\ge2$ the bounds on the two partition functions cancel their $\ell M\log\beta$ terms. The remainder gives
$$
 \mathbb E_\beta S/(VM)\le C/\beta+C'(1+\log\beta)/(\beta M).
$$
Translation invariance and nonnegativity bound the mean action of every single orientation by the right side. Take $M\to\infty$ at each fixed $N,\beta$ before refinement. The physical Wilson transfer gives convergence of each bounded slab observable to its vacuum expectation. This proves the asserted $C/\beta$ estimate. The seam term matters at finite time period. [Lüscher’s transfer construction](https://bib-pubdb1.desy.de/record/396349?ln=en)

## Every state in a finite energy band has small average spatial action

As $Z_M=\mathrm{Tr}\,T^M$, its $M$-th root tends to the top eigenvalue $\lambda_0$ in the same probability-Haar convention. The lower bound above and the upper bound on $z$ give $\lambda_0\ge e^{-C V}z(\beta)^\ell$. Write $T=D K D$ where $D(U)=e^{-\beta S_{\rm sp}(U)/2}$. The nonnegative electric kernel $K$ has row and column integrals $z(\beta)^\ell$, since for fixed temporal transports and one spatial endpoint every link of the other endpoint is Haar. Hence $\|K\|_{2\to2}\le z(\beta)^\ell$ by the Schur test. The gauge projection introduces no factor in this bound.

For a normalized Haar-representation vector $\psi$ in physical energy $[0,E_*]$, spectral calculus gives $\psi=T v$, $\|v\|\le e^{aE_*}/\lambda_0$. Consequently
$$
 \|\mathbf1_{\{S_{\rm sp}\ge s\}}\psi\|_2^2
 \le \min(1,\exp[2aE_*+2CV-\beta s]),\qquad
 \mathbb E_{|\psi|^2} S_{\rm sp}/V\le
 \frac{2C}{\beta}+\frac{2aE_*+1}{\beta V}.
$$
This improves the exceptional-set term in the [five-link comparison](finite-energy.md) to $O(1/\beta)$ at fixed energy. That upper bound still does not yield a summable error for dyadic refinements where $\beta$ grows linearly with the refinement index.

## The common cap after normalizing the conditional Wilson densities

Use the notation of the [growing-link proof](growing-links.md). In particular the retained links fix $n_e$, the good hidden fields satisfy $\beta\le |w_e|\le6\beta$ because $|h_e|\ge3$, and $D_e=|w_e|-w_e\cdot n_e$ has $\sum_e D_e\le3\beta\eta$ with $\eta=1/10$. The vacuum probability of a bad history is now $O(k/(\beta\eta))$ by the plaquette bound. On the angular cap of radius $\beta^{-1/2}$ about $n_e$, the triangle inequality squared gives
$$
 |w_e|-w_e\cdot x\le 2D_e+|w_e|\,|x-n_e|^2\le2D_e+6.
$$
The normalized component density there is at least $c\,\beta^{3/2}e^{-2D_e-6}$ because its partition function is exactly $e^{|w_e|}z(|w_e|)$. The cap has Haar mass at least $c'\beta^{-3/2}$. Thus every pair of good products has common mass
$$ d\ge c_0^k e^{-6\beta\eta},\qquad 0<c_0<1. $$
At $\beta/\log(1/a)\to b=11/(3\pi^2)$ and $k=o(\beta)$, both $a/d\to0$ and $k/\beta\to0$, using $6\eta<1/b$. Insert these bounds into the variance estimate (3) of the companion proof. For bounded inputs the contraction defect after $\lfloor t/a\rfloor$ time steps is at most $O(a/t)$, while the bad-history term is bounded by four times the squared input supremum times its vacuum probability. Fractional-time approximation and $L^p$ truncation then give the claimed operator norm. This sharpens the number of omitted links; a physical-scale spatial block contains many more. The calculation leaves the response of general unit-variance states and a nonzero continuum mass gap open.
