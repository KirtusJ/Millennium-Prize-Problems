# Audit of G4's electric cutoff, Gaussian lift, and Wilson trial

Research author: **Kirtus Justus**, with disclosed ChatGPT / Director B4 assistance. Reviewer: B4 internal child `/root/g4_physical_continuation`, using the same inherited model family. This is an analytical review, not external or formal certification.

## Disposition and complete source scope

The four mathematical files at **`137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e`** were completely read. The joint Wilson electric-spin bound, its low-physical-energy cluster consequence, the Gaussian conditional-fibre obstruction and constructive lift, the specified compact gauge-invariant trial, and the full-spectrum susceptibility formula pass the analytical checks below.

One interpretation needs an explicit qualification: the global truncation's small **absolute transfer-eigenvalue** error yields a small physical logarithmic-energy error for eigenvalues bounded away from zero, in particular on any fixed bounded physical-energy window. It does not unconditionally approximate a possibly divergent first physical excitation. This qualification does not affect the joint tail or cluster theorem.

All four source files are in `yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/`:

| Source | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `wilson.md` | 8874 | `5e66a686651d17f18bb82c1c1a7719d4e079a281` | `4e57e439b6e03472df3430c806ee5e5617fc48bd2d641ad05837236cf4a762e4` |
| `trial.md` | 4983 | `b207f282a39633646901b37c1b9e72d384c06281` | `100417d8f66065397f0ecd0965549a4f74a3a4ad798bc663e08de6d863ed5b08` |
| `gaussian.md` | 6748 | `a4f442373d240c009fe9edb55f3f6f4cc9f05a36` | `ba587cea36524294880209e2cfb5aa4f425de27c1cc8e56abbb900ab703c8e76` |
| `response-spectrum.md` | 3035 | `52fa43e8a6f7d574e8a608c16fc98a5c69ac7be6` | `3fb94f68ca930c0d2b61fffda5648ba927c476131f2db21e717afecba5a7ab1e` |

The exact snapshots match both their declared byte counts and Git blob identities. No scientific programs, controls, numerical arrays, histories, formal files or Qwen prompts were used. Embedded numerical control assertions were read as text and are not certified here. `polynomial.md`, `fibres.md`, `pressure.md` and `susceptibility.md` are outside this child's complete-reading scope; the root and another child handle their separate obligations. The positive finite Wilson transfer is the same previously reviewed prerequisite. No new whole-paper reading or raw primary-PDF hash is claimed.

## 1. Arbitrary-link joint electric tails in the actual Wilson transfer

The integer label is explicitly $n=2j$, while the representation dimension is $n+1=2j+1$. The calibrated cutoff therefore concerns $n+1\ge16\sqrt\beta$. It must not be confused with a cutoff on $j$ itself or with the finite-degree label in the separate polynomial construction.

For an output link continued by $\cosh u+iX\sinh u$, the group inverse has the required opposite sign. In a plaquette with $r$ selected occurrences, the scalar traces multiplying explicit even powers of $i$ remain real and have absolute value at most one. The original term changes by at most $\cosh^r u-1$. Summing the remaining even terms gives precisely $\cosh(ru)-1$ as an upper bound, independent of signs, orientations and shared plaquettes.

Each selected output spatial link has one full temporal-plaquette incidence and four spatial incidences with half weight. The convex inequality

$$
\cosh(ru)-1\le\frac r4(\cosh4u-1),\qquad 0\le r\le4,
$$

therefore gives $\beta b(u)|S|$. The four-occurrence term is essential for arbitrary selected sets. When no two selected links share a spatial plaquette, the smaller coefficient $3\beta(\cosh u-1)$ is valid. Integration over temporal links and averaging the axes preserve the modulus domination.

For real rotation angle the averaged translation is central and its multiplier on label $l$ is the normalized $SU(2)$ character. Integrating any fixed output matrix coefficient against the finite-lattice kernel gives a function holomorphic in the angle, with domination on compact complex parameter sets. Analytic continuation therefore establishes the imaginary-angle multiplier without applying an unbounded analytic-translation operator to a general $L^2$ state. This addresses the main possible domain gap. The resulting averaged continued kernel is a bounded operator because its modulus is dominated by the real positive kernel times the stated factor.

The multiplier

$$
m_l(u)=\frac{\sinh((l+1)u)}{(l+1)\sinh u}
$$

is positive and increasing in $l$. Parseval on the product Peter–Weyl expansion therefore bounds the simultaneous high-label output projection by $m_n(u)^{-|S|}$ times the continued-kernel norm. Dividing by the true top eigenvalue gives the stated operator estimate for arbitrary input states. Multiplying by further powers of the normalized transfer preserves it by contraction. The link Fourier projections commute with site-gauge transformations, so restriction to the physical subspace is legitimate.

### Low-energy states and cluster interpretation

For a vector in $0\le H\le\Lambda$, the identity $\psi=Ue^{aH}\psi$ costs only $e^{a\Lambda}$ once, before applying the joint projection. Squaring gives the single factor $e^{2a\Lambda}$ for the entire set, rather than one factor per link. The commuting projections provide an ordinary joint measurement of the electric labels; commutation with $H$ is unnecessary.

The numerical cutoff calibration is consistent with elementary analytic bounds. For $\beta\ge1$, the power series proves $\beta(\cosh(v/\sqrt\beta)-1)\le\cosh v-1$. At $u=(2\sqrt\beta)^{-1}$ the condition on $n+1$ gives $(n+1)u\ge8$. Monotonicity of $x/\sinh x$ produces the displayed expression. For example, elementary Taylor bounds $e^{b(1/2)}<4.53$, $\sinh(1/2)/(1/2)<1.043$ and $\sinh8>1460$ already imply that expression is below $0.026$. No numerical control program is needed for this inequality.

A spatial link has at most twelve neighbours sharing a spatial plaquette. Every connected set of $m$ links has a spanning-tree traversal of length $2(m-1)$; its visited set determines the original set. Thus counting all such walks is a valid upper bound on connected sets. If a larger cluster exists, it contains a connected subset of size $m$. The union bound has decay factor

$$
144(0.026)^2<1
$$

per added link, apart from the stated volume and single low-energy prefactors. With $E=3N^3$ and $m=\lceil c\log N\rceil$, the stated threshold on $c$ makes the probability vanish uniformly over unit states in the bounded physical-energy window. Sharing a spatial plaquette moves a link midpoint by at most a fixed lattice distance. Consequently the maximal cluster diameter is $O(a\log N)$ with probability tending to one.

This is a quantum electric-representation measurement. It neither identifies the event with a Euclidean magnetic-plaquette event nor excludes collective slow modes among the many retained low-spin states. The source correctly states these limitations.

### Global truncation qualification

For commuting high-spin projections, $I-P\le\sum_eQ_e$. Hence the squared norm of $(I-P)Uf$ is bounded by the sum of the single-link squared bounds. This proves the $\sqrt E$ estimate. Selfadjointness then gives $\|U-PUP\|\le2\epsilon$.

At $u=1$, a label cutoff $n=C\log N$ does make this absolute error smaller than any prescribed power, once the upper constant in $\beta=O(\log N)$ is included in the choice of $C$. Ordered transfer eigenvalues are correspondingly close in absolute value. To convert that result to an error in $-a^{-1}\log r$, one also needs the relevant $r$ bounded away from zero. For a fixed physical-energy window this follows from $r\ge e^{-a\Lambda}$, and an $o(a)$ error suffices. Without that restriction, the logarithm has no uniform Lipschitz constant. The phrase about taking $p>1$ for one-step physical energies should be read with this qualification. No closing or positive limiting gap follows from this truncation estimate alone.

### General compact simple groups

Realifying the faithful action representation correctly preserves the normalized real trace and makes the Taylor coefficients real before the explicit powers of $i$. The norm bound on the Lie-algebra generator gives the same even-order plaquette domination. Conjugacy and sign averaging give a scalar multiplier equal to the average of $\cosh(u\lambda)$ in each irreducible representation. The invariant trace form yields the stated mean square of $\lambda$, and convexity of $z\mapsto\cosh(u\sqrt z)$ gives the Casimir lower bound. These are sufficient for the same Parseval argument even though the exact multiplier need not itself be a function only of the Casimir. The numerical specialization with $u=(2\sqrt\beta)^{-1}$ retains the earlier condition $\beta\ge1$; the uncalibrated joint bound holds for every positive coupling.

## 2. Gaussian conditional-fibre obstruction and construction

The discrete-time equal-slice covariance of a nonzero transverse Fourier mode is

$$
\int_{-\pi}^{\pi}\frac{d\theta}{2\pi}\frac1{\lambda+2-2\cos\theta}
=\frac1{\sqrt{\lambda(\lambda+4)}}.
$$

Thus the probability precision is $\sqrt{L(L+4)}$ in the declared transverse, zero-harmonic domain. A single magnetic precision $cL$ has a different dependence on momentum.

For even $N$, straight-link decimation groups eight fine aliases per coarse momentum. There are at most three complex constraints. In each of the one-shift and two-shift alias collections, six complex transverse directions are available and at least three survive the constraints. The two collections have uniformly separated $K/L$ Rayleigh quotients on the displayed momentum cube. Generalized min–max on the restricted positive quadratic forms therefore supplies conditional eigenvalues at both separated extremes. For every scalar $c$, at least one ratio remains uniformly separated from one in each counted block. Pairing conjugate blocks gives a positive real-dimension count without identifying the two halves twice.

Conditional Gaussian precisions are restrictions of their quadratic forms to the fibre tangent space, not conditional covariances obtained by taking a principal block of the full covariance. The source uses the correct restriction. Unequal conditional means can only reduce affinity. Multiplying the scalar affinity factors over a positive density of blocks gives exponential decay in $N^3$, uniformly in the coarse value and chosen scalar stiffness. Cauchy–Schwarz then preserves this upper bound even when the lift is allowed to optimize its coarse wavefunction. This rules out the specified scalar magnetic conditional lift, not general nonlocal or matrix-valued lifts.

For the constructive lift, the integral representation of $\sqrt x$, the Fourier transform of the shifted normalized hyperbolic secant, and the two geometric tail bounds give the stated uniform relative quadrature error. The mesh and margin produce $O(\log^2N)$ positive terms and relative error $O(N^{-6})$. Completing the auxiliary-field square gives exactly

$$
wI-w\sigma(X+\sigma I)^{-1}=wX(X+\sigma I)^{-1}.
$$

The range-two statement concerns the unconstrained component operator $X=L(L+4)$; the transverse domain has not been replaced by an unconstrained interacting field. A relative precision error $\epsilon$ has negative log affinity $O(\epsilon^2)$ per real mode. Summing over $O(N^3)$ modes therefore yields affinity tending to one. The approximating full Gaussian vacuum lies in the range of its own conditional lift, which proves the projection-error assertion for the actual coarse map.

This verifies Gaussian vacuum approximation. It gives no bound on interacting Wilson remainders or on the excitation transfer.

## 3. Compact gauge-invariant trial and physical-time test

The adjoint covariant Laplacian has the stated nonnegative square-difference form and upper spectral bound twelve. Every rational denominator is positive after the shift. The resulting trial action is continuous, nonnegative and gauge invariant on the compact slice, so its normalized positive square root exists at every finite cutoff. The penalty vanishes only for plaquettes equal to the identity. It correctly retains global flat holonomies while assigning a nonzero penalty to centre plaquettes with vanishing vector part.

The quadratic calculation is consistent with the Gaussian precision. Algebraically, $H_m(y)=K_m(y(y+4))/y$. On transverse nonzero modes, the curl norm contributes the factor $\lambda$. The regularization's relative error is $O(\mu_N/\lambda)=O(N^{-4})$, and the quadrature error is smaller. The quartic penalty has no quadratic contribution. The error claim remains restricted to the linearized Gaussian comparison in the same zero-mode convention; no uniform nonlinear expansion is established.

For the exact trial test, the open-slab marginal is proportional to $\psi^2D$, and conjugating its conditional Markov operator to raw Haar gives $P=D^{-1/2}SD^{-1/2}$. Its positive top eigenvector is proportional to $\psi\sqrt D$, with eigenvalue one. Positivity of $S$ makes $P$ positive semidefinite, so maximal centered endpoint correlation is its second eigenvalue. The generalized Rayleigh quotient with denominator $\langle f,Df\rangle$ proves the two eigenvalue inequalities and hence the ratio enclosure by $\kappa$.

For the actual constructed invariant trial, all the raw-space and physical-space identifications are direct, and gauge-variant inputs add only a kernel. An initial review question concerned the paragraph's more general allowance of an arbitrary positive trial. That question does not invalidate its endpoint maximal-correlation statement: the Wilson kernel depends only on the two gauge orbits, so the endpoint gauge fibres are conditionally independent. Projecting observations onto their orbit conditional expectations preserves cross covariance and decreases variance; the optimizing information is still in orbit observations. For a noninvariant trial the raw conjugated operator instead uses a weighted fibre embedding, and should not be literally restricted to the original unweighted invariant subspace. No such complication is needed for the specified trial.

The measured endpoint-marginal ratio determines $\kappa$ up to a cancelling constant. A finite list of correlations gives only a lower bound on the optimizing correlation, so it cannot certify the required upper bound. The trial construction supplies no uniform estimate of $\kappa\rho$.

## 4. Full-spectrum susceptibility

Differentiating $A(s)=e^{-sF/2}Ae^{-sF/2}$ gives the stated anticommutator derivative. The normalized eigenvector equation gives each excited derivative coefficient with denominator $1-r_i^k$. Differentiating $p'_F(s)=-\langle\Omega(s),F\Omega(s)\rangle$ then yields the multiplier $(1+r_i^k)/(1-r_i^k)$, including the bra-and-ket factor. The variance is the sum of the same squared overlaps without that multiplier.

The normalized susceptibility is therefore bounded by the top multiplier. Bounded centered observations generate a dense vacuum complement; at the finite compact regulator a positive-eigenvalue excited eigenfunction is continuous, and the strictly positive continuous vacuum is bounded away from zero. Their ratio realizes a bounded gauge-invariant optimizer in a real basis. This proves the exact supremum and the conversion to the physical gap. It does not promote a bound for one chosen orientation or one averaged source to a bound over all observations.

The compact-square numerical-control description was not replayed or certified. Its role is separate from the analytic identity audited here.

## Remaining obligations

The genuinely interacting new result in this source set is the joint electric-tail estimate and its consequence for states in a bounded physical-energy window. The remaining Wilson problem includes collectively coupled low-spin states, matching the true vacuum on refinement fibres, and controlling the full physical transfer complement. The trial, Gaussian construction and susceptibility formula make those obligations more explicit without establishing a continuum Yang–Mills mass gap or its failure.
