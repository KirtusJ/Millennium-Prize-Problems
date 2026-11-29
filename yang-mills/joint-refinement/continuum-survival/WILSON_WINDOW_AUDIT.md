# Analytical audit of the isotropic Wilson window and patch survival claims

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Review:** Director A4 internal Wilson reviewer and root, 29 November 2026.
**Main immutable pin:** `0ad387de163dd0c443f066c5852789da86a329e9`.

**Mode:** source-first analytical challenge; same-model-family internal review, not independent certification. No GitHub mutation or scientific execution.

## 1. Disposition and the new consequence

The three requested proofs—`tangent.md`, `response.md`, and `patch-transfer.md`—survive this review within their stated scale, vacuum, and observable hypotheses. I found no required mathematical correction. Necessary mathematical prerequisites were read and rederived to the extent specified below, including the pressure moment and closed-plane reflection argument. The reflection-odd sign really does remove the constant random two-form; it is not an assumption that a coloured observation is a physical state. The Gaussian law is identified from its integration-by-parts identities and complete covariance, not inferred from the covariance alone.

The positive response at $L$ and $2L$ is therefore supported within the specified growing ultraviolet window. A further spectral consequence, proved in [NEUTRAL_SOURCE_SPECTRAL_SURVIVAL.md](NEUTRAL_SOURCE_SPECTRAL_SURVIVAL.md), rules out a particular continuum-survival inference: the exact variance-normalized bounded neutral readout loses every fixed physical energy band. Its normalized trial after a fixed multiple of $L$ steps has mean physical energy asymptotic to a strictly positive constant divided by $aL$. This is a statement about this selected family, not the full Wilson gap.

## 2. Source boundary

The main directory at the immutable pin is

`yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/local-limit/`.

The complete mathematical text of the following files was read: `tangent.md`, `response.md`, `patch-transfer.md`, `trial.md`, `curvature.md`, `local-laws.md`, and `spectrum.md`. The last file was needed for its magnetic covariance and spectral normalization; its additional momentum-count theorem is not an evidentiary input to this continuation. Necessary parent-directory files were `electric-cutoff/pressure.md`, `matched-modes/local.md`, and `matched-modes/scores.md`. Their full text was read, while the dependency gate concerns the pressure moments, spatial operator insertion, pivot-coordinate density bounds and Hessian estimates used here. No global conclusion about every other theorem in those files is implied by this focused gate.

The cited B4 `closed-link-chessboard.md` was read at its supplied `792beaff` revision, with its exact content hash preserved separately. Its mathematical reflection encoding and rectangular dissemination were checked. Biskup's primary PDF was opened and the relevant site-reflection and closed-block theorem inspected. The PDF labels the chessboard theorem **5.8**, equations (5.34)–(5.35), printed pp. 43–46; the B4 arXiv HTML citation labels the corresponding theorem 5.2. This is a version-locator difference.

The consolidated [sources.json](sources.json) records exact source identities and scope. The separately retained review ledger identifies the private source copies. The main three identities are:

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| `tangent.md` | 7569 | `e9c9c1da1d2da496101128f2d5b22f48d6149fa8cd4516bd0d3fd5c94823645b` | `e54b860034997bcc7c83436ec0a5a861e9461fa4` |
| `response.md` | 3738 | `132ffa1655ebb0776078452b649c255a852872361718db01fb160f5c1562779f` | `5226876151d44cf843f67dca4b8d93d955552f0f` |
| `patch-transfer.md` | 6580 | `d368e05f435a33c583c1af4791a577a16a6f90b4a76771ab24114844df64dcc2` | `07cfc408ca6fba50427dd99676cba48e865395bb` |

No numerical illustration, controls, measurements, arrays, executable scientific source, formal files/builds, completed Wilson pilots, PR53/PR56 controls, or Qwen research prompts were opened or run. Some allowed mathematical prerequisites refer to historical finite controls or scans. Those displayed attribution passages are unused and unverified; their linked files were not opened. Only mathematical source reading, private writing, and byte/hash bookkeeping were performed.

## 3. Pressure and reflection prerequisites

### Pressure moments

The needed statement is a regulator-uniform bound on each fixed $L^r$ norm of $\sqrt\beta\,|1-U_p|$, plus a joint exponential bound for any finite set of marked plaquettes. The proof in `pressure.md` supplies it without importing a free-boundary $U(N)$ constant into periodic $SU(2)$.

The inductive selection of $(s-1)V+1-s$ elementary plaquette **classes** is valid under raw Haar measure. After fixing nonseam axial links, successive transverse ratios are Haar independently of the bottom slice. The selected seam faces along a bottom spanning tree are independent Haar conditional on all transverse links and the root seam variable. The lower-dimensional classes on the bottom slice complete the induction. This is not a false claim that every based plaquette holonomy is independent. The omitted $s$ cycles retain global holonomy degrees of freedom.

Dropping the remaining nonnegative actions bounds the partition function above by the product of one-face integrals. For the lower bound, fixing a spanning tree of the complete graph and placing every chord in an identity ball makes each four-link plaquette small. The respective Haar powers differ by $s$ group variables, yielding the stated two-temperature ratio $[Z(c\beta)/Z(\beta)]^{1/V}\le C_c\beta^{sd/(2V)}$.

For marked plaquettes, assign each face to its minimal closed cube. A seed cube contains at most one assigned face of each orientation; dissemination repeats a fixed orientation at most $2^{s-2}$ times on any face. The full reflected insertion is bounded by the global action insertion with this factor. The closed-block chessboard estimate therefore gives the asserted joint moment. Taking the time circumference to infinity first, at fixed spatial regulator and coupling, removes the residual $\beta^{sd/(2V)}$ factor. Constants remain uniform in the even spatial size and $\beta\ge2$.

### Site reflection and open colour

The [primary Biskup text](https://www.math.ucla.edu/~biskup/PDFs/papers/Biskup-Prague-notes.pdf), §5.1 and §5.3, permits functions on closed halves and closed blocks sharing boundary sites. B4's doubled-midpoint parity encoding turns the normal-link inversion into a pure site permutation. Conditioning on tangent links on **both** torus interfaces leaves independent mirrored interiors. The resulting conditional-square identity applies to any real function of the closed half, including one fixed colour component at a root on the plane. Gauge invariance of that component is not a premise of this probability inequality.

For a two-form orientation $(i,j)$, reflect in coordinate $i$ or $j$. A positively oriented face at normal location $n$ becomes the inverse of the positive face at location $-(n+1)$, after the exact one-edge rebasing conjugation. Quaternion imaginary parts change sign under inversion. With mirror transports rooted on the plane, $\theta A=-A'$ for the positive-orientation vectors, so reflection positivity gives $\mathbb E A\cdot A'\le0$. Reflection also equates their squared norms. In fact $\mathbb E|A-A'|^2\ge2\mathbb E|A|^2$; the source uses a weaker valid inequality.

## 4. Fixed-window curvature: closure, zero atom, Gaussian uniqueness

Source: `curvature.md`, all sections.

The moment bound and a finite filling control every fixed contractible comparison loop. Two deterministic transports to the same root differ by such a loop; its distance from identity, multiplied by a bounded-moment rescaled curvature, gives an $O(\beta^{-1/2})$ transport error. Raw open paths themselves are not asserted to approach identity.

A simultaneous random root change needs care: a field-dependent rotation does not preserve an arbitrary rotation-invariant distribution automatically. The proof avoids that error. Both root-framed laws are invariant under deterministic root gauge rotations. Average a joint test over a common Haar rotation first. This averaged test is invariant under every simultaneous rotation, including the common random transport; path comparison then completes the root change. This supplies stationarity of the limiting common-frame field.

In a finite tree gauge, fixed plaquette products linearize with vanishing errors. The linear terms cancel around each elementary cube, so $dF=0$. For the Haar variation of one edge, the transported generator is chosen along a deterministic path avoiding that edge. Thus the axis is independent of the varied Haar variable and has zero conditional divergence. The action derivative has the correct factor $\sqrt\beta$, incidence signs, and six adjacent plaquettes; derivatives on framing paths are commutators suppressed by $\beta^{-1/2}$. This gives

$$
\mathbb E[F(db)\Phi]=\mathbb E[\partial_{db}\Phi]
$$

for finite curls, with polynomial extensions justified by the moment bounds. The identity is for the original stationary Wilson law; it is not transferred to an arbitrary reweighted law.

Stationarity gives a positive matrix-valued second-moment spectral measure. The identity fixes it to the exact-two-form projector away from zero, using closure and the finite-dimensional pseudoinverse only on compact frequency sets not containing zero. The only remaining singular part is a positive matrix atom at zero. Reflection gives a nonpositive same-orientation, same-colour covariance along every odd normal separation. The integrable projector's Fourier coefficients vanish along that sequence, so each diagonal entry of the zero atom must be nonpositive. Positivity makes every entry zero.

The last step does more than identify a covariance. Applying the identity to characteristic functions determines a centered Gaussian on each finite-dimensional span of finite curls. The absence of the zero atom supplies the exact $L^2$ isometry for arbitrary test differences. Approximating $\Pi h$ by finite curls then identifies the entire field law. Higher pressure moments give polynomial uniform integrability. All three colour copies are independent in the resulting jointly Gaussian law because the covariance is the colour identity times the curl projector.

**Disposition:** verified within the fixed-window analytical scope. Neither an interacting continuum measure nor fixed physical separation is constructed by this argument.

## 5. Quantitative tangent and its parameter uniformity

Sources: `trial.md`, “Quantitative curl integration on a growing box”; `tangent.md`, both subsections.

The lazy kernel $P=I-\Delta/16$ has support at walk distance at most its number of steps. In four dimensions its squared heat-kernel norm gives $\|P^n\delta\|_2\le C/n$. The translation bound $\|P^M\delta-P^M\delta_{e_i}\|_1\le C/\sqrt M$ follows from the one-axis lazy binomial kernel. Neither kernel is a Monte Carlo update of the Wilson field.

For $n=\lfloor M^{1/6}\rfloor$, place the reflection plane far enough from $P^n\delta_x$ that all its marked faces and framing paths lie in the positive half. Reflection changes the test to the negative of $P^n\delta_{x'}$, with the one-site rebasing offset and $|x-x'|_1\le2n+6$. Thus for $h=P^n(\delta_x-\delta_{x'})$,

$$
\|h\|_1\le2,\qquad \|h\|_2\le C/n,
\qquad \|P^Mh\|_1\le Cn/\sqrt M.
$$

At walk length $M$, $h=db+d^*dg+P^Mh$ with coefficient costs $O(M)$. A path of length $O(M)$ in the embedded box fills using $O(M^2)$ elementary faces. Moment bounds therefore make each transport comparison $O(M^2/\sqrt\beta)$ in fixed $L^r$. Summing the Haar and cube errors charges their coefficient $\ell^1$ norms, giving $O(M^3/\sqrt\beta)$, not an extra factor for the number of paths.

Testing against $F(h)$ gives the exact coefficient $\langle\Pi(I-P^M)h,h\rangle\le\|h\|_2^2$. The residual uses bounded moments and $\|P^Mh\|_1$. The reflected average consequently obeys

$$
\mathbb E|A|^2\le
C\bigl[n^{-2}+nM^{-1/2}+M^3\beta^{-1/2}\bigr]
\le C M^{-1/3}.
$$

Here $M\le\beta^{1/7}$ implies $M^3/\sqrt\beta\le M^{-1/2}$. Moving the reflection root to the observation root is done by **one common transport**, preserving the vector norm exactly; individual subsequent path changes retain the same weighted $O(M^2/\sqrt\beta)$ error. This is the step that prevents an invalid independent rotation of each summand.

For the characteristic test with $B=\|f_0\|_1$, the single-face identity costs $O(M^{-1/6})$ plus a derivative factor $|t|B$. Summation over input faces gives the displayed error $C(1+|t|)(B+B^2)M^{-1/6}$. The projection replacement contributes at most $C|t|B/n$ per face. For spacetime tests $f_0=L^{-2}f(\cdot/L)$, $B=O(L^2)$, so the error vanishes precisely in the stated range $L^4=o(M^{1/6})$.

The characteristic ODE has a nonnegative variance coefficient; its propagator from an earlier positive source time to a later one is a decaying Gaussian. It does not amplify the error by an unjustified growing exponential. Finite linear combinations give joint laws. The continuum symbol limit and rapidly decaying Fourier aliases identify the four-dimensional covariance.

The local Sobolev tightness claim also checks: cutoff Fourier tests have uniform $O(L^2)$ coefficient $\ell^1$ norm and $O(1)$ coefficient $\ell^2$ norm, independent of Fourier index. Their variances are uniformly bounded. Summing Sobolev weights is finite in four dimensions for order $-s$ with $s>2$, and compact embedding into every weaker order gives the stated tightness. An atomic field itself is compatible with these negative orders.

On the logarithmic trajectory, the allowed scale is only $L=o(\beta^{1/168})$ up to the stated floor and cap. Its original physical diameter $aL$ tends to zero. All estimates are uniform for each fixed finite collection of profiles and fixed scaled time separations. They do not supply a uniform error for a scaled time tending to infinity.

**Disposition:** verified within the specified growing-window scope; no constant-background loophole or path-count loss found.

## 6. Neutral response, positivity and trial normalization

Source: `response.md`, complete file; magnetic covariance part of `spectrum.md`.

The spatial slice test has coefficients $L^{-1}\varphi(x/L)$ and $\ell^1$ norm $O(L^2)$. Its raw $\ell^2$ norm need not stay bounded; this does not invalidate the characteristic estimate, which was stated in terms of $B$. Its projected magnetic variance is bounded and has the claimed limit. The magnetic multiplier is

$$
w(p)=\frac{\lambda_x(p)+\lambda_y(p)}
{\sqrt{\lambda(p)(\lambda(p)+4)}},\qquad
\omega(p)=2\operatorname{asinh}(\sqrt{\lambda(p)}/2).
$$

The elementary time resolvent of the four-dimensional curl projector gives $w(p)e^{-j\omega(p)}$. Rescaling the spatial Fourier sum yields the factors $L^4$, $L^{-1}$ and $L^{-3}$, respectively, and hence a finite variance. The bound $Lw(p/L)\le C|p|$ and Schwartz aliases justify dominated convergence, including at zero lag. An electric face would have a different contact term; the proof explicitly uses a magnetic face.

Each slice's original spatial paths can be preceded by one common path from the overall root. This rotates that entire $Y_L$ and leaves $W_L$ exactly unchanged. The characteristic theorem applies in that common frame. Averaging the limiting Gaussian characteristic function over two independent unit source directions gives

$$
\mathbb EW=e^{-v/2},\qquad
\operatorname{Cov}(W(0),W(\tau))
=e^{-v}\left[\frac{\sinh c_\tau}{c_\tau}-1\right].
$$

The sphere dot product is uniform on $[-1,1]$; the neutral averaging removes the linear colour term and leaves this even function. For a nonzero profile, $v>0$, $c_\tau>0$ and $c_\tau$ is strictly decreasing. Therefore the same-centered-readout $L$ versus $2L$ covariance difference is strictly positive, with nonzero limiting variance. The source $1+W$ is nonnegative, its denominator tends to $1+e^{-v/2}$, and its shift is the covariance divided by that denominator. No exterior law is held artificially fixed or factorized.

The stated trial inequality follows from $ze^{-2jz}\le (ej)^{-1}e^{-jz}$ and vacuum spectral positivity. The new continuation in this directory concerns this **bounded-readout trial**. It does not identify the different neighboring-face square trial in `trial.md`, whose variance and correlations have different scaling.

**Disposition:** verified within the stated mesoscopic vacuum scope. The new spectral continuation shows that this positive response carries no surviving fixed physical energy weight; a fixed-physical-scale response was not proved by the source.

## 7. All normalized observations of a fixed spatial patch

Source: `patch-transfer.md`, complete file; fixed-patch part of `local-laws.md`; spatial insertion of `matched-local.md`; Hessian mechanism of `matched-scores.md`.

Fundamental tree-loop coordinates are independent Haar coordinates under the conditional reference law, because each has its own pivot link and all tree transports are fixed when conditioning. Complete gauge-invariant observations of the patch are simultaneous-conjugation-invariant functions of these coordinates. The rescaled principal chart has the stated Haar Jacobian. The two-sided local density estimates cancel the powers $\beta^{\pm3r/2}$, giving a positive lower bound and finite upper bound on each fixed coordinate cube.

The conditional Fisher identity bounds the product-group gradient energy by a box-dependent multiple of $\beta$. On fixed rescaled cubes, each chart derivative contributes $\beta^{-1/2}$; Cauchy–Schwarz and the bounded Jacobian derivative therefore give a uniform local $W^{1,1}$ bound for both one-slice and fixed-lag two-slice densities. The number of coordinates is fixed. Compactness gives local $L^1$ convergence once the weak limit is known, and the uniform upper bound upgrades it to local $L^2$.

The weak limit is a nonsingular Gaussian in common-frame loop coordinates. A nonzero linear combination of fundamental cycles has a nonzero pivot coefficient in its boundary current, hence nonzero Maxwell norm. For two different slices the currents have disjoint supports, so the joint covariance is also nonsingular. In the two untransported root frames, independent gauge transformations at the distinct roots make the actual joint law invariant under independent conjugations. Averaging a test under these independent rotations lets the common transports drop out exactly. Thus the local density limit is the corresponding compact rotation mixture of the common-frame Gaussian. As the fixed lattice lag tends to infinity, the integrable Fourier projector's cross covariance tends to zero; the finite Gaussian matrices, then their rotation mixtures, converge locally in $L^2$ to the product density.

The essential uniformity over unbounded normalized tests comes from the operator tail bound, not ordinary weak convergence. A symmetric two-step spatial insertion is $R=T e^{S/8}T\ge0$. Repeating it on a periodic time circle and taking the trace power root at fixed regulator converts the pressure estimate into $\|R\|/\lambda_0^2\le C^s$. Filling the fixed loops and using the principal-chart action inequality yields

$$
\|\mathbf1_{C_R^c}U^k\|^2\le C_{\mathcal B}e^{-c_{\mathcal B}R^2},\qquad k\ge1.
$$

Self-adjointness supplies the reversed factor order, while the vacuum has the same tail. This controls a unit vector concentrated on a very rare local event.

For a centered unit local test, the decomposition into its compact core and tail then works uniformly over that test. Positivity gives $U^{2k}-\Pi_1\preceq U^l-\Pi_1$ for $2k\ge l$. The core quadratic form is bounded by the local two-slice connected density's Hilbert–Schmidt norm divided by the one-slice density lower bound. The order is essential: first the cutoff limit at fixed $l,R$, then $l\to\infty$, then $R\to\infty$. It proves $\|U^kP_{\mathcal B,0}\|\to0$ whenever the spatial lattice size, $\beta$, and $k$ all tend to infinity.

A sufficiently slow growing sequence of boxes follows by a diagonal argument; the proof supplies no prescribed rate for that sequence. It does not cover arbitrary superpositions over translates or loops of fixed physical diameter. Our separate neutral-readout spectral continuation supplies a prescribed growing-window result for one particular family, not a replacement of this projection theorem by an all-observables statement on that whole growing box.

**Disposition:** verified within the fixed-patch operator scope, with the stated diagonal growing-box qualification.

## 8. Final limits of the review

The original Wilson law, its physical positive transfer, and its own vacuum normalization are used throughout. No Gaussian replacement is applied to an arbitrary endpoint-reweighted law. Gaussian identification controls the specified shrinking physical window, while the new fixed-energy survival conclusion follows spectrally from that limit.

Neither the source proofs nor this continuation construct a surviving slow state in the target continuum Hilbert space. They also do not exclude other collective states. A future disproof route must provide a different state or observation family, or control the normalization and cost of a vanishing residual spectral tail. Same-model agreement and source inspection remain distinct from external replication or formal certification.
