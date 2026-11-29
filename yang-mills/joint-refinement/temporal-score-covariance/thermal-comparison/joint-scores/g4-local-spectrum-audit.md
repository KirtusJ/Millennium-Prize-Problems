# G4 local-limit spectrum, patch transfer, trials and response: analytical audit

**Research author:** Kirtus Justus, with disclosed ChatGPT / Director B4 assistance. **Reviewer:** B4 internal child `/root/g4_physical_continuation`, same inherited model family. This review is not external or formal certification.

## Disposition and qualifications

The four requested mathematical files at **`0ad387de163dd0c443f066c5852789da86a329e9`** were completely read. Their downstream arguments pass the analytical challenges below, conditional on the curvature, pressure-moment, reflection and local-density foundations undergoing the companion source audit. In particular, the momentum argument does count actual regulated centre-even excited momentum characters, with the stated $c h^{11}N^3$ lower bound for each fixed small dimensionless threshold $h$.

Two limit qualifications are essential throughout:

- The periodic-versus-vacuum local-density comparison inherits the curvature source's **all four even periods tending to infinity**, with $(\log\beta)/V_4$ bounded, where $V_4$ is the full spacetime vertex count. A fixed temporal circumference is excluded. The vacuum regime instead takes the time circle to infinity first at each fixed spatial regulator.
- Statements about vanishing weight below a fixed **physical** energy require $a\to0$. The counting theorem first fixes $h>0$ and then takes $N,\beta$ sufficiently large, with onset allowed to depend on $h$. It does not permit substituting $h=a\Lambda$ into its count or infer survival of those counted states in a continuum energy window.

The all-unit-$L^2$ patch theorem uses a genuine all-input transfer tail estimate. Total variation convergence of local laws by itself would not establish that theorem. The proof retains the required stronger estimate and the sequential core/tail limits.

## Exact target sources

All target files are in `yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/local-limit/`:

| File | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `spectrum.md` | 5621 | `0501b75509e4a0c7635852adf58ee7a08586e99d` | `d41c1b3b3c24d062db65ccc4891f78f817b9e3681618498fc78277fc6d48fb1d` |
| `patch-transfer.md` | 6580 | `07cfc408ca6fba50427dd99676cba48e865395bb` | `d368e05f435a33c583c1af4791a577a16a6f90b4a76771ab24114844df64dcc2` |
| `trial.md` | 7433 | `26fa470add0d17f8158a7aad3307f17683f5a3e9` | `a7aa67a95d493caa54535f4089c2284db5a3709596ded51f16865d3d03eb93f4` |
| `response.md` | 3738 | `5226876151d44cf843f67dca4b8d93d955552f0f` | `132ffa1655ebb0776078452b649c255a852872361718db01fb160f5c1562779f` |

Exact snapshots and the hashes of the additionally retrieved prerequisites are in `source-identities.json`. The prerequisite analytical scopes are specified in `read-scope.json`; retrieval of a whole file does not certify its unrelated claims. No scientific program, control replay, numerical array, formal build, Qwen prompt, GitHub write or peer edit was performed.

## 1. Joint spectral probability and its normalization

In the vacuum ground-state representation, translations and the positive normalized physical transfer commute. The centered, unit local plaquette variable therefore has a joint probability measure on spatial characters and transfer eigenvalues. Its centre-even property is preserved: the local trace and its spatial translates are invariant under spatial centre transformations, and the unique positive vacuum is invariant under those symmetries.

Conditional on the fixed-window curvature law with polynomial-moment convergence, the normalization is correct. The rescaled plaquette action tends to one-half the sum of three squared curvature components. The per-colour curvature variance at one face is $1/2$, so its scalar variance is

$$
\frac14\,2\cdot3\cdot(1/2)^2=\frac38.
$$

At displacement $(z,l)$ the scalar covariance is $(3/2)K(z,l)^2$, yielding the normalized moment $4K(z,l)^2$. The magnetic temporal Fourier integral gives

$$
K(z,l)=\int e^{ip\cdot z}
\frac{\lambda_x(p)+\lambda_y(p)}{\sqrt{\lambda(p)(\lambda(p)+4)}}
e^{-|l|\omega(p)}\,\frac{d^3p}{(2\pi)^3}.
$$

There is no electric-face contact term in this magnetic insertion. The integral of its weight is $1/2$: before integrating time momentum, symmetry assigns each of the four directional Laplacian terms one-quarter of the integral of their normalized sum. Thus $4w(p)w(q)$ has total mass one.

Squaring the Fourier integral produces the stated total momentum $p+q$ modulo $2\pi$ and transfer eigenvalue $\exp[-\omega(p)-\omega(q)]$. Trigonometric polynomials in momentum and ordinary polynomials in $x\in[0,1]$ determine weak convergence on the compact product. The use of a vacuum correlation is essential; an excited-to-excited thermal transition measure is different.

### Low dimensionless energy and long lattice lag

Near zero, the radial measure induced by $w$ is

$$
\frac{\rho^3}{6\pi^2}\,d\rho
$$

to leading order. This uses $\int_{S^2}(u_x^2+u_y^2)\,du=8\pi/3$. Multiplying two such measures, including the normalization factor four, gives

$$
4\frac1{36\pi^4}\frac{h^8}{1120}
=\frac{h^8}{10080\pi^4}.
$$

The same radial integral gives $K(0,l)\sim1/(\pi^2l^4)$, hence the stated $4/(\pi^4l^8)$ autocorrelation. These coefficients rederive without numerical integration.

The limiting probability has no atom at transfer eigenvalue one. Therefore, along $a\to0$, the weight below a fixed physical energy vanishes: for any fixed positive $\delta$, the shrinking event $x\ge e^{-a\Lambda}$ is eventually contained in $[e^{-\delta},1]$; apply the weak upper bound for that closed interval and then let $\delta\downarrow0$. This argument gives no quantitative uniform rate in a shrinking threshold.

## 2. Counting actual momentum characters

I independently checked the reflected-slab prerequisite in the pinned plaquette-covariance README and the corresponding paragraph of `scalar.md`. The one-axis covariance statement applies to a normalized transverse Fourier sum of the centered real plaquette, including complex deterministic Fourier coefficients.

For a face inside a propagation section, the transfer expansion uses a multiplication insertion. For a face straddling two sections, the marked one-step kernel is needed. Reversing the slab boundaries reverses the plaquette orientation, which preserves its real trace. Consequently the insertion for conjugated coefficients is the adjoint kernel. The nonzero-separation trace has nonnegative squared matrix elements with transfer powers $l-1$ and $N-l-1$. Those powers prove discrete convexity on the interior interval. Symmetry gives decrease toward the midpoint, and ordinary Cauchy–Schwarz supplies the missing contact inequality. Contact is not replaced by a product of two marked kernels.

Thus the variation around the longitudinal circle is at most twice contact covariance. Summation by parts gives a factor $2/|1-e^{ip_i}|$. After taking contact in that direction, the remaining transverse covariance is precisely a covariance of the same plaquette family with that coordinate fixed. The next spatial transfer argument remains applicable, including when the face straddles the new direction. Repeating three times gives the full covariance multiplier bound

$$
\widehat c(p)\le\frac{8\operatorname{Var}(X)}
{\prod_i|1-e^{ip_i}|},
$$

for nonzero components. The probability of one character for the unit vector is $\widehat c(p)/(N^3\operatorname{Var}(X))$, giving exactly the stated ceiling. This check uses no Gaussian approximation.

For fixed small $h$, the two free-momentum cubes $(h/14,h/12)^3$ give strictly positive angular weight, total volume of order $h^6$, and a weight product of order $h^2$. Their joint mass is at least $c h^8$, their energy sum is strictly below $h$, and every total-momentum component lies in $(h/7,h/6)$. That open joint event therefore receives at least half this mass in the Wilson spectral measure once the regulator is sufficiently large, by weak convergence.

In this region $|1-e^{ip_i}|\ge c h$. Each individual character has total equal-time weight at most $C/(N^3h^3)$, which also bounds its weight in the low-energy event. Dividing event mass by this ceiling proves the lower count $c h^{11}N^3$.

Finally, compactness of the finite transfer means that positive weight above $e^{-h}>0$ lies in actual finite-dimensional transfer eigenspaces. Since momentum and centre symmetry commute with the physical transfer, each counted nonzero momentum character supplies an actual centre-even excited eigenstate. The selected momentum box avoids zero momentum and therefore the vacuum. Conjugate characters have the ordinary complex Hilbert-space multiplicities. No interpolation of the discrete allowed momenta is used.

## 3. Patch densities, rare events and every unit local observation

The covariance and transfer statement is interpreted in the vacuum-weighted Hilbert space. The centered local observation subspace is closed, so its orthogonal projection exists even though it contains infinitely many unbounded square-integrable functions.

For a fixed number of loop coordinates, the conditional Fisher-information identity follows from integration by parts on the compact product group. The pointwise conditional Hessian bound gives Fisher information $O(\beta)$. Each rescaled chart derivative costs $O(\beta^{-1/2})$ on a fixed compact cube; its smooth Jacobian contributes a bounded logarithmic derivative there. Cauchy–Schwarz and integration over the exterior give uniformly bounded local $W^{1,1}$ norms for the one-slice and fixed-lag two-slice marginal densities.

Local BV compactness and uniqueness of the weak limit give local $L^1$ convergence. The uniform density ceiling upgrades it to local $L^2$. This is stronger than mere weak convergence; the proof does not infer density convergence without a regularity estimate.

The loop-coordinate Gaussian covariances are nonsingular because each fundamental cycle has a separate pivot edge. A nonzero linear combination has nonzero boundary current and therefore strictly positive Maxwell covariance. Two distinct fixed slices have disjoint boundary-current supports, so the same argument applies jointly. As fixed lattice lag tends to infinity, the cross covariance tends to zero by the Riemann–Lebesgue lemma for the integrable Fourier projector. Independent root rotations average the joint Gaussian density but do not obstruct its convergence to the product density on a fixed core.

The one-slice periodic-versus-vacuum total-variation consequence requires the same periodic geometry as the curvature theorem: all four periods tend to infinity, with its pressure-volume hypothesis. A fixed short time circle can have a different limiting covariance. This is an inherited scope condition, not an additional proof of equivalence of arbitrary thermal and vacuum laws.

### Why rare unit vectors do not invalidate the norm claim

The crucial additional input is the all-input operator estimate for the complement of the fixed coordinate core:

$$
\|\mathbf1_{C_R^c}U^k\|^2\le C_{\mathcal B}e^{-c_{\mathcal B}R^2},
\qquad k\ge1.
$$

The companion foundation review traced it to the symmetric two-step spatial insertion estimate and the fixed filling-face bound. This is a single-slice all-input estimate. No assertion about arbitrary endpoint-weighted two-slice density convergence is required for the patch proof.

For a centered unit local $f$, the tail $j=f\mathbf1_{C_R^c}$ has norm at most one, regardless of its pointwise height. Selfadjointness transfers the tail operator bound to $U^kj$. The vacuum mass bound controls $|\nu j|$ by Cauchy–Schwarz. This proves the stated tail norm bound uniformly over such $f$.

For the core $h=f\mathbf1_{C_R}$, the marginal density floor gives $\|h\|_{L^2(dy)}^2\le1/\inf_{C_R}p_\beta$. Positivity of the transfer makes $U^{2k}-\Pi_1\preceq U^l-\Pi_1$ whenever $2k\ge l$. The resulting quadratic form is bounded by the Hilbert–Schmidt norm of the connected two-slice density kernel on the core. That norm goes to zero by first taking the cutoff limit at fixed $l,R$, then $l\to\infty$. Only afterward is $R\to\infty$ used to remove the uniformly controlled tail. The bound is independent of the tested unit vector, so it proves the full operator norm, including cutoff-dependent rare-event tests.

The physical-energy projection consequence additionally chooses $ak$ bounded while $k\to\infty$, for example $k\sim t/a$ with $a\to0$. A slowly growing diagonal sequence of patch sizes is legitimate along a specified refinement, but no prescribed mesoscopic or fixed physical-size range follows.

## 4. Quantitative difference trial

The discrete test-form calculation was checked independently because the growing-window tangent theorem also uses it. On the four-dimensional lattice, $P=I-\Delta/16$ is exactly the lazy walk specified in the source. Conditional on choosing the differenced axis $M$ times, its displacement in that axis is a translated $\operatorname{Bin}(2M,1/2)$. The $\ell^1$ distance from its unit translate is twice the maximal mass. The binomial tail split therefore proves $\|P^nh\|_1\le Cn^{-1/2}$ for the unit face difference.

The finite parametrix has $\|b\|_1+\|dg\|_1\le Cn$ and satisfies the exact Hodge decomposition. Coordinate paths have length $O(n)$; a one-face detour avoids the varied edge when selecting its transported generator. Each comparison loop fills with $O(n^2)$ elementary faces by sorting coordinate steps. The uniform Wilson face moments then bound the change of a rescaled transported curvature by $O_{L^r}(n^2/\sqrt\beta)$.

The scaled action derivative has only six incident plaquettes. The scaled test derivative has its leading incidence coefficient, the small real-part and cross-product errors, and at most a bounded number of occurrences of a varied edge on a simple framing path. The independent-axis choice removes an otherwise problematic derivative of the generator itself. The ordinary common-frame cube closure error has the same $O_{L^r}(n^2/\sqrt\beta)$ bound after comparing local cube frames. Hölder applies with finitely many test factors and fixed higher pressure moments.

Summing these errors with the $O(n)$ coefficient $\ell^1$ costs yields $O(n^3/\sqrt\beta)$. The residual walk term costs $O(n^{-1/2})$. The exact identity

$$
\Pi h=db+\Pi P^nh
$$

and the contraction bound $\|\Pi P^nh\|_2\le\|P^nh\|_1$ justify replacing the pairing coefficient by the Maxwell curl projection. This derives the stated Wick recursion through fourth order. It does not count every path separately without its coefficient weight and does not need a zero-frequency atom argument for these difference tests.

For the adjacent-face difference, the extra multiplier is $\lambda_1(p)$. Near zero its radial covariance weight is a nonzero nonnegative angular factor times $\rho^5d\rho$, giving upper and lower bounds of order $(1+j)^{-6}$ for $L(j)$. Wick contraction of the three-colour centered square gives $6L(j)^2$.

With $n\le\beta^{1/7}$, the error is at most $Cn^{-1/2}$. At $l\asymp c_*n^{1/24}$ the leading covariance at $2l$ has order $c_*^{-12}n^{-1/2}$, so a sufficiently small fixed $c_*$ makes it dominate the error. Both required correlations are then positive and of comparable order $l^{-12}$. The spectral inequality

$$
z e^{-2lz}\le (el)^{-1}e^{-lz}
$$

gives the mean dimensionless energy bound and establishes that the propagated trial is in the Hamiltonian form domain. The trial is orthogonal to the vacuum and centre-even. Its stated rate is a lattice-energy rate; the corresponding upper bound in original physical units diverges along the logarithmic trajectory.

## 5. Growing bounded neutral response

The response uses the tangent theorem only within its explicit window

$$
L^4=o(M^{1/6}),\qquad M=\lfloor\min(N/1000,\beta^{1/7})\rfloor.
$$

The spatial test has coefficient $\ell^1$ norm $O(L^2)$, so the tangent characteristic error tends to zero. Although its raw coefficient $\ell^2$ norm is not uniformly bounded, its relevant magnetic Gaussian variance is bounded by the Fourier calculation; the characteristic-function estimate and its decaying integrating factor remain applicable.

The sampled spatial Fourier transform is $L^2$ times the sum of continuum aliases. Under $p\mapsto p/L$, the covariance contains $Lw(p/L)$, which is bounded by a constant times $|p|$ and tends to the stated magnetic continuum weight. Rapid decay of the smooth compact profile's Fourier transform controls the aliases. The lag multiplier converges to $e^{-\tau|p|}$, including the equal-time variance. This yields a three-component Gaussian pair with variance $v$ and covariance $c_\tau$ per colour.

For independent uniform source directions, direct Gaussian characteristic integration gives

$$
\mathbb E(W_0W_\tau)=e^{-v}\frac{\sinh c_\tau}{c_\tau},\qquad
\mathbb EW_\tau=e^{-v/2}.
$$

The covariance and normalized one-versus-two separation difference follow. For a nonzero real smooth compact profile, $v>0$ and $c_1>c_2>0$; the multiplier is positive away from a measure-zero axis. Since $\sinh c/c$ is strictly increasing for positive $c$, the difference is strictly positive. The bounded continuous readout needs no extra moment-uniformity step after joint weak convergence.

Reweighting the actual Wilson law by $1+W_0$ gives the later mean shift equal to the covariance divided by $1+\mathbb EW_0$, whose limit is positive. The exterior and colour averaging are therefore normalized in the correct order. The propagated readout trial has mean dimensionless energy $O(1/L)$ by the same spectral inequality; rounding the doubled lag changes its scaled limit by zero. Its original physical size and lag still satisfy $aL\to0$ on the specified logarithmic trajectory. It is not a fixed positive physical-distance response or an identification with the earlier thin-loop observable.

## Overall scope

The character count, patch operator theorem, quantitative trial and bounded response are compatible. A fixed lattice patch loses physical-time overlap, while sufficiently slowly growing mesoscopic observations can retain a signal on their own shrinking physical scale. The discrete spectrum can accumulate near zero in lattice units while the specified local unit probe loses all bounded original physical-energy weight. None of these implications supplies the missing nontrivial continuum construction, a uniform physical gap, or its negation.

The companion foundation dispositions and this downstream review should be read together. Same-model agreement is not independent external evidence, and exact file identities do not certify a proof.
