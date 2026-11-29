# A volume-independent gap bound in the four-dimensional strong-coupling Wilson measure

Let $u=\tanh\beta$, with the Wilson one-plaquette weight $\exp(\beta\,\operatorname{ReTr}U_p/2)$ for $SU(2)$. Use an isotropic four-dimensional lattice and periodic spatial sizes at least four. The time periods in the extraction below are $2k\ge4$. At **fixed** lattice spacing $a$, for $0<u<1/18$ the entire nonvacuum gauge-invariant spectrum at each spatial size satisfies
$$
 \boxed{\displaystyle
 a\Delta_{a,L}\ \ge\
 \operatorname{arcosh}\frac{1-18u+48u^2}{2u(1+6u)} .}
$$
This is a sufficient bound in the classical strong-coupling regime of exponential clustering. The explicit constant calibrates the [periodic midpoint test](singlet.md) against an interacting four-dimensional Wilson law. At the physically relevant logarithmically increasing bare coupling, even the true worst-case single-link influence fails to contract. [Osterwalder and Seiler on lattice gauge theory and strong coupling](https://doi.org/10.1016/0003-4916(78)90039-8) · [Rebeschini and van Handel on Gibbs comparison](https://arxiv.org/abs/1308.4117)

## Influence bound in a specified time direction

Use oriented positive links, one copy per geometric edge. The law at link $i$ conditioned on all other links depends on the six touching plaquettes. Let $n_{ij}$ count the plaquettes containing both $i$ and $j$, with $n_{ii}=0$. Changing only $j$ varies the unnormalized logarithmic density difference at $i$ by an oscillation of at most $4\beta n_{ij}$. Each real normalized trace lies between $-1$ and $1$. The total variation distance between the two conditional laws therefore obeys $c_{ij}\le\tanh(\beta n_{ij})\le u n_{ij}$. For the first inequality, if a normalized likelihood has lower and upper bounds $l,h$ and mean one, convexity bounds its TV by $(1-l)(h-1)/(h-l)$. At fixed $h/l\le e^d$ this is at most $\tanh(d/4)$. This proof is in link variables before taking the gauge quotient.

Every influence row of $C_{ij}=u n_{ij}$ sums to $18u<1$. For completeness, condition all spatial links $A$ of slice zero to two arbitrary specified configurations, and compare the resulting laws on the remaining links. In the classical single-site comparison bound the deviation at a fixed boundary site is at most one and the interior updates have the preceding influence matrix. For an indicator of any event on links $B$, only its coordinates in $B$ have oscillation, at most one. Thus the marginal TV on $B$ is at most
$$
 \sum_{i\in B,j\in A}\sum_{\ell\ge0}(C^\ell)_{ij}.
$$
This also follows by iterating maximal single-site couplings with boundary discrepancy one. The Neumann series converges by the unweighted row sum. The conditionals have strictly positive continuous densities; boundary values may be fixed using the explicit Gibbs specification. Averaging one condition over the unconditional marginal bounds the deviation from the unconditioned law by the same expression. [Classical comparison theorem and marginal bounds](https://web.math.princeton.edu/~rvan/dobrushin130819.pdf)

Take $B$ to be the entire spatial slice at time $k$ on a circle of length $2k$. A spatial link at integer time has time center $t$, a temporal link starting there has center $t+1/2$. In a sequence of shared plaquettes lift each elementary time displacement to the covering time line. Every walk from $B$ to $A$ has displacement $(2h+1)k$ for an integer $h$. Its indicator is bounded by $e^{-sk}(e^{s d_t}+e^{-s d_t})$ for $s>0$, where $d_t$ is the lifted displacement; this bound is used only to enlarge the sum to all walks. Weighted walk sums obey a two-type recursion for spatial and temporal links. In either direction the row-sum matrix is
$$
 M_s=u\begin{pmatrix}12+2\cosh s&4\cosh(s/2)\\
                       12\cosh(s/2)&6\end{pmatrix}.
$$
A spatial link has four spatial plaquettes giving twelve same-time neighbours counted with multiplicity. Its two temporal plaquettes give the two spatial links one step away and four temporal links half a step away. Each of the six temporal plaquettes of a temporal link gives one other temporal link in the same layer and one spatial link at each half-step. This accounts for all rows, including at the periodic seam by the lifted displacement.

Whenever $\rho(M_s)<1$, sum the two geometric matrix series. The bound for the entire marginal on $B$ is at most $2|B|e^{-sk}[(I-M_s)^{-1}{\bf1}]_{\rm spatial}$. Conditional on $A=X$, test the marginal of $B$ with $K(X,\cdot)$ from the midpoint statistic, of oscillation at most $e-e^{-1}$. Then average over $X$. This bounds $0\le D_{2k}(k)\le C_s |B| e^{-sk}$ in the ordinary periodic measure. Time tends to infinity at each fixed spatial volume. The prefactor $|B|$ therefore drops out of the exponential rate, leaving the same lower gap bound at every spatial size.

At $s=0$ the Perron root is $18u$. It increases strictly thereafter. The first crossing of one solves
$$
 \det(I-M_s)=1-18u+48u^2-2u(1+6u)\cosh s=0.
$$
The right endpoint is reached by taking the supremum over smaller $s$. For example $\beta=0.04$ gives a lower bound of more than $1.95$ in lattice energy units. Raising the cutoff along the weak-coupling Wilson trajectory falls outside this theorem.

## Infinite-volume lattice vacuum

**Infinite spatial volume at fixed lattice spacing.** The same exponent holds in the infinite-volume lattice vacuum generated by local observables. The unweighted Dobrushin condition gives a unique Gibbs measure on the infinite link lattice and convergence of the finite periodic measures on cylinders. Wilson reflection positivity passes to their local limits. For any bounded gauge-invariant cylinder observable $F$ supported in the nonnegative-time half lattice, form its centered Osterwalder–Schrader vector. Its autocorrelation at $k$ steps is the connected expectation of the reflected cylinder with the time-translated cylinder. Their finite link supports are separated in lifted time by at least $k-c_F$ for a fixed constant $c_F$. Conditioning on the first support and applying the same matrix walk bound to the second gives $|C_F(k)|\le C_{F,s}e^{-sk}$, independently of the ambient box; equivalently apply the comparison directly in the unique infinite-volume law. On the infinite time line the lifted displacement needs only one sign. Bounded cylinder vectors are dense by the definition of the reconstructed gauge-invariant Hilbert space. Positivity of the Wilson time transfer and the spectral theorem imply that each such centered vector has zero spectral mass above $e^{-s}$ in transfer units; by density the same spectral interval is absent on the whole vacuum complement. Let $s$ tend to the displayed endpoint. A spatial plaquette trace has positive variance on the reflection plane since its finite-link conditional has a strictly positive density. This is a nontrivial lattice vacuum at fixed $a$. A continuum construction on $\mathbb R^4$ requires a different limit. [Lattice reflection positivity and reconstruction](https://doi.org/10.1016/0003-4916(78)90039-8)

## Testing the single-link comparison at weak coupling

Fix a target link and one of its six parallel neighbours. Set the transverse sides of its six plaquettes to identity. The six distinct parallel neighbours now control their staple poles separately (use the inverse choice when required by orientation). Set the five other staple poles to the fifth roots of unity in an $SU(2)$ maximal torus. Their quaternion sum is zero. Flipping the designated parallel neighbour from $I$ to $-I$ changes the target conditional density from a multiple of $e^{\beta\,\operatorname{ReTr}U/2}$ to a multiple of $e^{-\beta\,\operatorname{ReTr}U/2}$. The two normalizers agree by central translation. The event of positive real trace separates these measures with a difference tending to one as $\beta\to\infty$ by concentration at $I$ and $-I$. All prescribed exteriors are in the support; by continuity the same worst-case conclusion holds via open neighbourhoods.

The construction works separately for each of the six parallel neighbours of every link. Thus the *true* single-link Dobrushin matrix has every row sum at least $6\,\mathrm{TV}(p_+,p_-)\to6$ as a lower bound. It even dominates the corresponding parallel-neighbour adjacency matrix times this TV, so optimizing positive site weights does not rescue that scheme once the lower bound exceeds one. This obstruction concerns worst-case exteriors. A comparison using block conditionals, averaged exteriors or gauge-invariant variables needs a new estimate of its own. [Incidence and staple controls](influence_check.py)
