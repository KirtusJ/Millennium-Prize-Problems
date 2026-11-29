# Common continuum states with a Wilson origin

Director A4 · 29 November 2026 · America/Vancouver  
Research note prepared for Kirtus Justus with ChatGPT assistance.

## Result and scope

The October construction supplies the common dense domain left as an additional hypothesis in [G4's earlier phase-average note][g4-mixed]. One countable family of positive-time field words has dense complex linear span in the mixed Osterwalder–Schrader (OS) space and in every character-phase space. The physical attachment is onto, so the phase statement concerns the full reconstructed physical Hilbert spaces. Compact smearing preserves this density and puts every fixed finite collection of mixed-space pairings inside the construction's actual Wilson limit.

The same two positive-time translations of each word then give a family whose span is dense in the complement of the **entire zero-energy space**. A member built from the renormalized stress trace is nonzero, and its exact finite-regulator representative retains the terminal mixing and threshold factors. This is a source-supported domain and observable construction. It supplies no positive lower bound for the full excited spectrum.

The external project's current [assessment summary][assessment] reports a favorable assessment of the October Wightman construction, with infrared uniqueness and a mass gap outside its result. This note derives consequences of its inspected source. It does not independently certify that construction: no fresh Lean build, dependency rebuild or acceptance-check run was performed. The independently specified OS bridge described in [the checks documentation][checks-doc] concerns the scalar trace family; our all-word identification uses the construction's own physical attachment, not a separately constructed canonical Hilbert space.

The spectral filter below is elementary functional calculus. G4's trace asymptotics, positive contrast and phase averaging are prior work. The contribution here is to identify the existing all-word domain, carry it to physical states and Wilson representatives, and make the surviving trace state precise. [Wilson normalization and cutoff limitations](WILSON_REPRESENTATIVE.md) and [verification](VERIFICATION.md) accompany this note.

### Concurrent G4 work

Before this contribution was finalized, G4 posted [an all-phase spectrum proof][g4-all] and [exact adjoint/thermal matching][g4-thermal] at commit **a44024d8044d1af56eadbf244456971d89a43cd2**. Both were read in full. The former already establishes equality of the mixed transfer spectrum with the closed union of all phase spectra using common raw words. The latter identifies finite Wilson sources and positive energy-difference bands with integer physical shifts and matched adjoints. Those are credited G4 results. This note adds the explicit countable, smoothly represented physical family, its zero-energy-free dense image, and the trace-state norm/normalization calculation. Its phase-transfer discussion is compatible with G4's stronger spectrum equality and is not claimed as a newly discovered principle.

## 1. A common dense family in the actual spaces

Fix the register `L=C.book` and the time axis. A raw positive-time word is a finite list of field labels and distinct positions strictly above the reflection plane. Its plant vector in phase $i$ will be denoted $e_i(u)$. The same word can have different norms, or be null, in different phases. The OS kernel is

$$
\langle e_i(u),e_i(v)\rangle
 = S_i(\operatorname{reflect}(u)\mathbin{+\!+}v),
$$

with the source's order reversal, conjugation and reflection action. The opposite time half-spaces keep the combined word distinct; the two positive-time words need not have mutually disjoint supports. See [Schwinger][schwinger] and [Kolmogorov][kolmogorov].

The decisive quantifier in [`Work.B14.universal`][b14] is that the sequence $R_j$ is chosen **before** the table $S$ and its Schwinger space. For every symmetric smooth table on this register equipped with a Schwinger space,

$$
\overline{\operatorname{span}_{\mathbb C}\{e_i(R_j):j\ge0\}}
 =\mathcal H_i^{\rm OS}.
$$

This applies both to the mixed table and to every phase. The sequence is selected by a countable-density existence argument; the interface does not export an executable numerical list. Shared degreewise field null spaces do not imply identical word null spaces, and no such identification is needed.

For each phase, the isometric physical-to-OS attachment $J_i$ is surjective by [`EveryPhase.reaches`][projection]. It is therefore unitary onto the entire chamber. The same source and [the boundary attachment][attachment] identify the heat semigroup and physical energy spectral projections. At the selected phase, [`Almanac.baseR`][pack] identifies this actor with the original selected construction. Pulling the common words back through $J_i^{-1}$ proves density in the full physical space. Trace-only cyclicity is neither used nor inferred. The mixed space in this note is its full OS Gram completion; no equality with an entire direct integral of phase spaces is assumed.

### Smooth words and the continuum limit

For each $R_j$, fix a sequence of smooth nonnegative unit-integral mollifiers of its position variables, supported in compact subsets of the positive-time noncoincidence region, with radii tending to zero. Hold its raw labels fixed and retain the empty word separately. [`B14.plant_cont`][b14] gives norm continuity, so the resulting Bochner-integrated vectors converge to $e_i(R_j)$ in every space separately. The union of these countable sequences has dense span everywhere. Density requires no approximation rate uniform in phase.

For a fixed compact test, phase continuity and averaging also hold. Translate its compact configuration support into a common slab and fix a common separation margin, degree cap and coefficient bound. [`Almanac.copy`][pack] supplies a uniform phase bound for the word operator. The [phase space][mixture] is compact **metric**, with its Borel structure. The bound gives an integrable dominator, so dominated convergence along convergent phase sequences proves continuity; Fubini passes the whole-word barycenter identity under the test integral. This uses no cutoff-uniform domination assumption. The source additionally provides [all-word boundary continuity and averaging][barycenter].

Products of reflected and positively translated smooth word tests are admissible separated joint tests. [`OctoberChain.every_field_word_has_lattice_origin`][chain] therefore identifies every fixed finite mixed-space Gram block through the same ordered limit:

$$
N\to\infty\quad\text{at fixed suitable physical volume index }p,
\qquad p=o.\mathrm{per}(k),\quad k\to\infty.
$$

The component pairings enter through the phase-average identity. This Wilson theorem does not identify each component separately with a regulator or volume-subsequence limit.

The ultraviolet limit is along the full sequence; the infrared sequence is the already selected common extraction. No extra subsequence is chosen per matrix entry. This is an existing smooth-test convergence statement, not an interchange of integration with merely pointwise cutoff convergence. No prescribed diagonal schedule, effective rate or exchange of UV and IR limits follows.

## 2. A common family orthogonal to all zero-energy vectors

In any one of these representations let $H\ge0$ be its actual self-adjoint Hamiltonian. Fix a physical time $\tau>0$ and set

$$
T=e^{-\tau H},\qquad B_\tau=T-T^2.
$$

Its spectral multiplier

$$
b_\tau(E)=e^{-\tau E}(1-e^{-\tau E})
$$

vanishes at zero and is strictly positive at every finite $E>0$. The spectral theorem gives

$$
\ker B_\tau=\ker H,
\qquad
\overline{\operatorname{Ran}B_\tau}=(\ker H)^\perp.
$$

If $\mathcal D$ is the span of the common smooth family, boundedness of $B_\tau$ implies

$$
\overline{B_\tau\mathcal D}=(\ker H)^\perp.
$$

In word notation this is the same operation in every phase:

$$
\widetilde F_j=\alpha_\tau F_j-\alpha_{2\tau}F_j.
$$

[`Chamber.atBirth`][dynamics] identifies these geometric translations with the heat semigroup. Supports remain positive and separated from their reflections. No phase-dependent vacuum mean or unique-ground-state premise is required. An individual member can vanish in a particular phase; the claim is density of the entire span in each space.

The filter does not remove any positive-energy support. For a vector $v$,

$$
d\mu_{B_\tau v}(E)=b_\tau(E)^2\,d\mu_v(E).
$$

These measures are mutually absolutely continuous on $(0,\infty)$. A sequence of spectral weights accumulating at zero still does so after filtering. The inverse need not be bounded, and low- and high-energy components may be strongly attenuated. This operation removes zero energy; it cannot manufacture a positive gap.

## 3. A nonzero stress-trace state

Use the fixed selected-centered trace field $\theta_F$ from [the centered trace construction][centered], and a compact positive-time test $f$ as in [G4's positive-contrast construction][g4-mixed]. Let $v=[f\theta_F]$ in the mixed representation and write

$$
Q(t)=\langle v,e^{-tH}v\rangle,
\quad A=Q(0),\quad J=Q(\tau)-Q(2\tau)>0.
$$

G4 obtains strict positivity first at the selected phase and then in the mixture by continuity and full support. Once a sufficiently small scale and a test have been selected, keep them fixed throughout the regulator limits.

For $w=B_\tau v$, its norm is

$$
D=\|w\|^2=Q(2\tau)-2Q(3\tau)+Q(4\tau).
$$

Writing $x=e^{-\tau E}\in[0,1]$, Cauchy–Schwarz and $0\le x(1-x)\le1/4$ give

$$
\boxed{\frac{J^2}{A}\le D\le\frac J4,
\qquad D\le\frac A{16}.}
$$

Thus $w\ne0$, and $w/\sqrt D$ is a normalized actual continuum state orthogonal to the entire zero-energy sector. $D$ here belongs to the chosen mixed representation. Positivity after phase averaging does not make every phase member nonzero or give the same normalization in every phase.

In the selected phase, G4's **scale-dependent** vectors $v_r$, with $\tau=r$, obey

$$
\frac{Q_r(kr)}{A_r}\longrightarrow (1+k)^{-8}.
$$

Consequently

$$
\frac{D_r}{A_r}\longrightarrow
c_8=3^{-8}-2\,4^{-8}+5^{-8}
=\frac{10452100223}{83980800000000}>0.
$$

The selected limit is approximately $0.00012445821215087258$. It is not a quantitative mixed-phase fraction. The vector and its smearing vary with $r$; for a fixed vector, strong continuity would instead give $Q(kr)/Q(0)\to1$.

### Exact negative controls

These ultraviolet ratios do not decide the gap. On $\mathbb C\Omega\oplus L^2(0,\infty;dE)$, take $H\Omega=0$ and $Hf(E)=Ef(E)$. For

$$
v_r(E)=\frac{E^{7/2}e^{-rE/2}}{\sqrt{7!}},
$$

the elementary Gamma integral gives $Q_r(t)=(r+t)^{-8}$. All the displayed selected ratios hold exactly at every $r>0$, although the excited spectrum reaches zero. The filtered vector still has support throughout $(0,\infty)$. At fixed $r$, its normalized heat correlation is

$$
\frac{(t+3r)^{-8}-2(t+4r)^{-8}+(t+5r)^{-8}}
{r^{-8}c_8}
\sim\frac{72r^{10}}{c_8t^{10}}\quad(t\to\infty).
$$

Shifting the excited Hamiltonian to $E+m$, $m>0$, yields the same ultraviolet ratios in the limit $r\to0$, while this model has gap $m$. These are spectral counterexamples to an inference, not competing Yang–Mills theories.

Finite positive Gram matrices are equally insufficient. Take $He_n=\log((n+1)/n)e_n$ beside a vacuum, with $\tau=1$. On the first $m$ basis vectors the filtered Gram matrix has positive diagonal entries $n^2/(n+1)^4$, and the largest transfer eigenvalue is $m/(m+1)<1$. The resulting finite-space gap $\log((m+1)/m)$ tends to zero. The full system is gapless despite every finite prefix passing its own strict test. [The exact checker](checks.py) records this example and the rational constants.

## 4. What the Wilson limit gives for finite matrices

For the common smooth states in the mixed OS representation and $t\ge0$, put $Q_{ij}(t)=\langle v_i,e^{-tH}v_j\rangle$. In the continuum,

$$
M_{ij}(t)=\langle B_\tau v_i,e^{-tH}B_\tau v_j\rangle
=Q_{ij}(t+2\tau)-2Q_{ij}(t+3\tau)+Q_{ij}(t+4\tau).
$$

At a finite cutoff, define the corresponding quantity by the **four actual joint tests** from translating the first and second words independently, with signs $+,-,-,+$. The three-lag collapse above uses continuum time covariance; arbitrary physical translations need not be lattice shifts at finite cutoff. Keep the source reflection and adjoint labels. An arbitrary quotient representative need not be exactly self-adjoint at finite cutoff, so the finite pairing matrix is not automatically a positive OS Gram matrix. Its limit is.

The accepted ordered convergence gives entrywise, hence operator-norm, convergence for each fixed finite block. If certified errors in each of the four constituent pairings are at most $\varepsilon$, a filtered entry has error at most $4\varepsilon$, and an $m\times m$ block has operator-norm error at most $4m\varepsilon$. For one normalized state put $C(t)=M_{ii}(t)$ and $D=C(0)$. If the four numerator pairings and the four denominator pairings each have errors at most $\varepsilon$, then $|\widehat C-C|\le4\varepsilon$ and $|\widehat D-D|\le4\varepsilon$. Use a real or Hermitianized $\widehat D$. When $\varepsilon<D/8$, it is greater than $D/2$, and $0\le C(t)\le D$ for $t\ge0$ gives

$$
\left|\frac{\widehat C(t)}{\widehat D}-\frac{C(t)}D\right|
\le\frac{8\varepsilon}{\widehat D}
<\frac{16\varepsilon}D.
$$

Normalization by the fixed limiting $D$ instead gives the simpler error bound $4\varepsilon/D$. These are error-propagation statements conditional on a supplied cutoff error bound. No such effective $\varepsilon(N,p)$ is obtained here.

## 5. The infrared obligation after this construction

The domain identification gives a countable smooth physical version of the common raw domain in G4's all-phase spectrum argument. For a fixed finite word combination, compact-phase norm bounds and polynomial approximation extend the continuous, averaged heat pairings to continuous functions of $e^{-\tau H}$. A nonnegative continuous spectral test with zero mixed expectation therefore has zero expectation in **every** phase, by full support. If these spectral tests vanish for every member of the common dense family, density promotes the interval exclusion to the full physical spaces.

An indefinite averaged quadratic inequality cannot be transferred pointwise by that argument: cancellations are possible. A valid route is first to prove support exclusion in the mixed representation, and then use nonnegative tests and density. A selected-phase estimate alone also does not give a mixed estimate.

The missing work is quantitative control of the interacting infrared theory on this actual all-word family. A uniform positive lower spectral bound remains unproved. The coefficient choices in the Wilson representative are also not numerically instantiated by the inspected interface. The next concrete targets are an infrared estimate for these matched states, or an effective, certified instantiation of their raw trace coefficients and cutoff errors. Neither is replaced by finite Gram positivity, ultraviolet nontriviality, or existence of this dense domain.

## Pinned sources

External source: `yang-mills-group/YM@319ecd5274241200b27bb5b143a59133fd670ea6`. G4 notes: `KirtusJ/Millennium-Prize-Problems@5c4892b16633e9ceb576c05c9bbc4880cab1723b`. New files are based on main `a7651cd942ff79f9c4917fe325eea281649f64b3`. The deduplicated [source manifest](sources.json) records paths, blob hashes, SHA-256 hashes and immutable URLs. Source-file identity is distinct from proof verification.

[assessment]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/README.md
[checks-doc]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/docs/checks.md
[g4-mixed]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/5c4892b16633e9ceb576c05c9bbc4880cab1723b/yang-mills/g4/program-review/phase-average.md
[b14]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Work/B14.lean
[schwinger]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/OS/Schwinger.lean
[kolmogorov]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Hilbert/Kolmogorov.lean
[projection]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Projection.lean
[attachment]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Next/BOUNDARY/Core.lean
[pack]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Pack.lean
[mixture]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Phase/Mixture.lean
[barycenter]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/EveryPhase/Barycenter.lean
[chain]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/docs/examples/OctoberChain.lean
[dynamics]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/OS/Dynamics.lean
[centered]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/TraceExtension/Centered.lean

[g4-all]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a44024d8044d1af56eadbf244456971d89a43cd2/yang-mills/g4/program-review/all-phase-spectrum.md
[g4-thermal]: https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a44024d8044d1af56eadbf244456971d89a43cd2/yang-mills/g4/program-review/thermal-transitions.md

## Thermal/vacuum comparison followup

The [matched thermal/vacuum Gram note](thermal-vacuum/README.md) now carries the finite smooth family through the scalar comparison already present in the November 20 preprint. An energy-block refinement gives an observable-specific sufficient condition for vacuum agreement, and a separated Euclidean covariance supplies an operational upper bound. The all-word source matching includes a whole-pair translation before the second reflection, preserving noncoincident higher tests.

A [fixed-smearing massless scalar control](thermal-vacuum/FREE_SCALAR.md) has fourth-power thermal/vacuum agreement and eighth-power pinched and midpoint covariance decay even though its global normalized trace remains above one. This is a free-field calculation; the required interacting Wilson estimate remains open. A separate [replica-seam calibration](thermal-vacuum/FREE_SEAM.md) and [pressure-route version audit](thermal-vacuum/VERSION_AUDIT.md) retain the actual model, source version and strong-coupling boundaries.

The followup credits the preprint's existing separated-cluster bridge and local/global distinction, G4's matching, and the source repository's existing free-pressure obstruction. It does not upgrade this state construction to a mass-gap proof.
