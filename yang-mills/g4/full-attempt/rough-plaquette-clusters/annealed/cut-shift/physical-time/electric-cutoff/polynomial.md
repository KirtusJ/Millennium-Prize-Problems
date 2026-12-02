# A reflection-positive finite representation approximation at the refining coupling

Fix the same periodic four-dimensional Wilson lattice, now with any fixed compact connected simple gauge group and a faithful finite-dimensional unitary action representation $R$. Write $x(g)=\operatorname{Re}\operatorname{Tr}R(g)/\dim R\in[-1,1]$. The following choice treats time and space isotropically and gives a local positive transfer at every truncation. It quantifies how much an actual Wilson estimate can change when high representations are removed from the action. [Lüscher on Wilson positivity](https://doi.org/10.1007/BF01614090) · [Oeckl–Pfeiffer on exact representation expansions](https://arxiv.org/abs/hep-th/0008095) · [Tong et al. on Hamiltonian simulation with representation cutoffs](https://arxiv.org/abs/2110.06942)

For $s=\beta/2$ and integer $m\ge1$ put
$$
 p_m(x)=e^{-s}\sum_{l=0}^m\frac{[s(1+x)]^l}{l!},\qquad W_m(x)=p_m(x)^2,\qquad
 \delta_m=\Pr\{\operatorname{Poisson}(\beta)>m\}.
$$
The ratio $p_m(x)/e^{sx}$ equals the lower cumulative Poisson probability with mean $s(1+x)$, so it lies in $[1-\delta_m,1]$. Use $W_m$ as the weight of **every full spacetime plaquette** and $p_m$ as the weight of a boundary half-plaquette.

**Physical finite-rank transfer.** The function $1+x$ is a sum with nonnegative coefficients of characters of the trivial, $R$ and dual representations. Its powers, their positive linear combinations, and the square $W_m$ are positive-type central functions. Temporal-gauge convolution by $W_m$ on each link is positive semidefinite, as seen by character orthogonality. Tensor the convolutions, insert the site-gauge projection and multiply on each end by the spatial factor $\prod p_m(x_p)$. The resulting $T_m$ is positive semidefinite on raw slice space and strictly positive as an integral kernel. Its nonzero spectrum is physical and its top eigenvalue is simple. This is the usual Wilson transfer factorization with the stated weights; the same positive character expansion gives time-reflection positivity. Coordinate permutations preserve the full spacetime action.

For either endpoint link the kernel is a matrix-coefficient polynomial of degree at most $6m$ in $R$ and its dual. Four half spatial plaquettes contribute at most $4m$ and one full temporal plaquette contributes at most $2m$. Taking inverses exchanges $R$ with its dual. Haar integration projects onto gauge invariants and preserves the finite spaces. The image lies in the product over links of the irreducibles in $(1\oplus R\oplus\bar R)^{\otimes 6m}$, and hence has finite rank. For the fundamental $SU(2)$ action the endpoint integer spin label is at most $6m$. The dimensions can still grow exponentially with spatial size.

**One-step estimate at the actual coupling.** In a time slab there are $E=3N^3$ plaquettes of each kind per full spatial or temporal layer. Count the half factors at both spatial ends and twice in each temporal plaquette. Pointwise, and hence after integrating the temporal links,
$$
 (1-\delta_m)^{4E}T(x,y)\le T_m(x,y)\le T(x,y).
$$
Define $\tau=1-(1-\delta_m)^{4E}\le4E\delta_m$. Absolute kernel domination on $|f|$ gives $\|T-T_m\|_{\rm op}\le\tau\lambda_0(T)$. This conclusion uses entrywise domination without assuming the difference is positive semidefinite. Both operators individually are positive semidefinite. Min–max gives $|\lambda_j(T)-\lambda_j(T_m)|\le\tau\lambda_0(T)$ for every ordered level. With $r_j=\lambda_j(T)/\lambda_0(T)$, $r_{j,m}=\lambda_j(T_m)/\lambda_0(T_m)$,
$$
 |r_{j,m}-r_j|\le 2\tau/(1-\tau).
$$
Indeed write both normalized ratios with the common denominator $\lambda_0(T_m)$ after subtracting and use $0\le r_j\le1$. If $\tau=o(a)$, the liminf of the first physical excitation energy is identical in the two models, allowing the value $+\infty$. For a bounded-energy subsequence $r_1=1-O(a)$, the logarithm has bounded derivative nearby and the energy difference is $o(1)$. If only the truncated energies were bounded on a subsequence, the ratio bound would also bound the original energies there. The same reasoning applies to each fixed ordered excitation. For exact zeros interpret $-\log0$ as $+\infty$.

**Spacetime laws and the choice of degree.** On a torus of $K$ time steps the ratio of unnormalized weights lies between $(1-\delta_m)^{4EK}$ and one. This gives the same bounds on the ratio of partition functions. The TV distance of the two normalized spacetime probabilities is at most $(1-\delta_m)^{-4EK}-1$, capped at one, by bounding the likelihood ratio. A bounded observable changes in mean by at most its oscillation times the TV bound. For $m+1>\beta$, exponential Markov gives
$$
 \delta_m\le \exp[-(m+1)\log((m+1)/\beta)+(m+1)-\beta].
$$
At fixed physical dimensions and $a\asymp N^{-1}$ we have $EK=O(N^4)$. For $\beta=O(\log N)$, $m=C\log N$ with sufficiently large $C$ makes the spacetime TV distance and one-step error smaller than any **specified** inverse power. Choosing $m/\log N\to\infty$, for instance $m=\lceil\log^2(N+2)\rceil$, gives faster decay than every fixed inverse power along that trajectory. Therefore polynomially growing observables on the finite spacetime tori have the same limits along either regularization whenever the limits exist. Arbitrary unbounded field insertions require their own moment or truncation bounds.

The reduction leaves a sequence of positive local models whose representations and number of links both grow. A uniform gap for that sequence, a nontrivial continuum construction with the requisite observables and axioms, and passage from the physical box to infinite volume remain necessary. A fixed representation cutoff independent of mesh is a different proposal. [Joint high-spin Wilson bounds](wilson.md) · [Finite-action controls](controls.py)
