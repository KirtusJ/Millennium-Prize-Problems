# A growing set of omitted links for bounded physical-time observables

All input spaces below are the gauge-invariant subspaces. For an input on the full slice one can first average it over spatial gauge transformations, a contraction in every input norm used here. At positive time this implements the usual extension of the physical transfer. The Hamiltonian itself acts on the physical Hilbert space. A [sharper estimate](temporal-gauge.md) below the same physical time scale increases the allowed number of links to $k=o(\beta)$.

In the four-dimensional periodic spatial $SU(2)$ Wilson vacuum use probability Haar, the symmetric Wilson transfer, its normalized ground-state Markov step $P=e^{-aH}$, and its stationary slice law $\pi$. Let $J$ contain $k\ge1$ spatial links, no two in any one spatial plaquette. Let $Q_J$ subtract conditional expectation in $\pi$ given all other spatial links at that time. On the prescribed trajectory $\beta/\log(1/a)\to b=11/(3\pi^2)$, for every fixed $t>0$ and $2<p\le\infty$,
$$
 \sup_{|J|\le k}\|Q_J e^{-tH}\|_{L^p(\pi)\to L^2(\pi)}\longrightarrow0
 \quad\text{if}\quad k=o\!\left(\frac{\beta}{\log\beta}\right).
 \tag{1}
$$
The supremum uses the stated incidence restriction. The bound is uniform in periodic spatial volume with the ordinary plaquette incidence, with no momentum restriction. For example the input can be any normalized-trace spatial Wilson loop, even with size growing in lattice units. Centering costs a factor at most two in its supremum norm. Normalizing by a vanishing vacuum standard deviation can invalidate the input norm bound. Equation (1) concerns the absolute response at positive physical time of the same-cutoff vacuum transfer.

## A common direction on typical hidden histories

Condition at a central time on its retained spatial links $C$, and then on the two neighboring slices and the intervening temporal transports, denoted together by $Y$. As in the [one-link calculation](temporal-innovation.md), the omitted links $x_e$ given $(C,Y)$ are independent, with densities proportional to $\exp(w_e\cdot x_e)$ on the unit three-sphere. Write $w_e=\beta\sum_{j=1}^6s_{ej}$ in the unit quaternion coordinates that give each incident plaquette action $1-s_{ej}\cdot x_e$. The spatial sum $h_e=\sum_{j=1}^4s_{ej}$ is known from $C$. When it is nonzero set $n_e=h_e/|h_e|$. All inequalities below concern invariant scalar products.

Fix $\eta=1/10$. In the *actual stationary path* put $A_e=\sum_{j=1}^6(1-s_{ej}\cdot x_e)$, $A=\sum_{e\in J}A_e$. If $A\le\eta$, each $|h_e|\ge4-A_e\ge3$. Writing $A_s,A_t$ for its spatial and temporal parts at one link, one has
$$
 4-|h_e|\le A_s,\qquad 1-n_e\cdot x_e\le A_s/|h_e|.
$$
For each temporal staple, the squared triangle inequality gives $1-s_{ej}\cdot n_e\le2(1-s_{ej}\cdot x_e)+2(1-x_e\cdot n_e)$. The total deficit of the field at the retained direction thus satisfies
$$
 |w_e|-w_e\cdot n_e\le \beta[(4-|h_e|)+2A_t+4A_s/3]\le 3\beta A_e .
$$
Call a hidden history good if all $|h_e|\ge3$ and $\sum_e(|w_e|-w_e\cdot n_e)\le 3\beta\eta$. Goodness is measurable given $(C,Y)$, and $A\le\eta$ implies it. The probability of a bad history under the vacuum path is at most $C_0 k(1+\log\beta)/(\beta\eta)$ for $\beta\ge2$. Indeed a full periodic path has $\beta\mathbb E S\le-\log Z\le C V_4(1+\log\beta)$ by concavity and restriction of every link to a ball of radius $\beta^{-1/2}$. Translation invariance and nonnegativity bound the expectation of each orientation's plaquette action by that bound per site. Apply Markov's inequality to $A$, counting its $6k$ terms. At fixed spatial regulator the finite time torus converges to the vacuum path on each fixed slab by the simple top eigenvalue of the physical transfer. For these bounded local actions the uniform expectation estimate passes to that limit before any mesh limit. [Wilson transfer construction](https://bib-pubdb1.desy.de/record/396349?ln=en)

Given $C$, all good histories have the same centers $n_e$. On the product of angular balls of radius $r=(1+6\beta)^{-1}$ about these centers, the sum of tilt deficits increases by at most $k$. Each Haar ball has mass at least $8r^3/(3\pi^3)$. Since each one-link partition function is at most $\exp |w_e|$, any two good conditional product laws have common mass at least
$$
 d=\left[\frac{8}{3\pi^3\exp(1)(1+6\beta)^3}\right]^k
       e^{-3\beta\eta}.
 \tag{2}
$$
If there are no good histories for a given $C$, the later variance inequality still holds there using its bad-history term. No independence between the two temporal walls is needed.

## Averaging the variance before the limit

For $|f|\le M$, write $m_y$ for its conditional mean at fixed $(C,Y=y)$, $W_C$ for the average of its within-history variances, and $q_C$ for the conditional bad probability. Draw two independent histories given $C$. On good pairs insert $f$ between their means and integrate against the common subdensity to obtain $d|m_y-m_z|^2\le2(\mathrm{Var}_y f+\mathrm{Var}_z f)$. The probability of encountering a bad history in the pair is at most $2q_C$ and its squared mean difference is at most $4M^2$. Total variance, with the factor $1/2$ in the pair representation, gives
$$
 \mathbb E_\pi |Q_J f|^2
 \le (1+2/d)\langle f,(I-P^2)f\rangle_\pi
       +4M^2\,\Pr_{\rm vac}(\text{bad}).
 \tag{3}
$$
Here $\mathbb E W_C=\mathbb E\,\mathrm{Var}(f(U_0)\mid C,Y)\le\mathbb E\,\mathrm{Var}(f(U_0)\mid U_{-1})=\langle f,(I-P^2)f\rangle_\pi$. In particular an exceptional exterior has been accounted for under the original Wilson vacuum. The supremum norm is what makes its probability applicable to an observable chosen after fixing the regulator.

For $\|g\|_\infty\le1$, take $m=\lfloor t/a\rfloor$ and $f=P^m g$. Integer Markov steps preserve the supremum bound. With $0\le x\le1$ in the spectrum of $P$, $(1-x^2)x^{2m}\le1/(m+1)$, so the defect in (3) is $O(a/t)$. Because $k\log\beta=o(\beta)$, (2) gives $a/d=\exp[-(1/b-3\eta)\beta+o(\beta)]\to0$. The bad probability also vanishes uniformly. To pass to the exact physical time use $\|e^{-tH}-P^m\|_{2\to2}\le a/(\exp(1)ma)$ for $m\ge1$, by maximizing $E e^{-maE}$. The proof uses positivity preservation only at integer steps.

For $2<p<\infty$, truncate an input with $\|g\|_p\le1$ radially at amplitude $M$. Its discarded part has $L^2$ norm at most $M^{1-p/2}$. Both $e^{-tH}$ and $Q_J$ contract the $L^2$ norm. Apply the bounded result at each fixed $M$ and then let $M\to\infty$. The same truncation proves convergence for individual families whose squared magnitudes are uniformly integrable. It does not give the operator estimate on the full $L^2$ unit ball.

The one-link result controls arbitrary normalized states. The [five-link result](finite-energy.md) controls all unit vectors in a definite-momentum finite-energy band. Equation (1) now reaches a growing joint complement for inputs with amplitude control. A family of rare, increasingly large normalized fluctuations can evade this last estimate, as can collective variables retained by every sparse deletion. Control of a full physical blocking, comparison of Wilson actions between meshes, and a positive infrared spectral threshold remain open.
