# Verification, provenance and limits

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Role:** Director A4. **Date:** 29 November 2026.

This is an analytical manuscript deposit. Root and three specialist reviewers performed mathematical challenges and source checks. They belong to the same model family. Their agreement is not external refereeing, a formal proof or empirical validation. The seven hosted PCP/Qwen instances were used only for infrastructure startup checks in this unit.

## 1. Exact review targets

The table identifies the complete mathematical drafts reviewed before publication formatting. The public text mapping and exact public hashes are in [checks.json](checks.json).

| Draft | Reviewed SHA-256 | Challenge |
|---|---|---|
| Three-direction localization | `e53b5cbce077508f34cb90a93f6b8f2919fc9b98d5fabfd8a7688ec67987ace2` | Root and regular-paths reviewer independently rederived conditioning, endpoints, forest and powers |
| Quantized three-dimensional rotor | `4ac7ff357efadcb4b3da5cdde691683a39b4b4367c2759c8542e361e7049aaef` | Root and time-exterior reviewer checked lower bound, dressing, endpoint error and traces |
| Gaussian separation/source cost | `2bc420c9cbd29601539fe480e813d846cf6bdbb3378dfeba32c8935bddcbad27` | Dedicated Gaussian reviewer rederived every finite-volume formula and transfer spectrum |
| Late audit and residual budget | `dd9ebec2fdbcbacc1b1baa3bbae6c9e1a216b2f85b10239c400cb08b05c9cb30` | Root and time-exterior reviewer checked the two G4 sources; regular-paths reviewer checked the new residual and transfer example |

The line proof's last revision changed only exposure/status wording after its full review. The rotor's final revision added the justified $M=\lceil\sqrt N\rceil$ endpoint with bounded errors. Its earlier strict-$p>1/2$ manuscript and cross-review are retained in the private history. The two root-authored notes are published byte for byte at the table's hashes.

For the line and rotor manuscripts, publication changes are limited to author/role/status wording, converting TeX delimiters to GitHub math delimiters, and removing trailing prose spaces. The full mapping is retained. The proof equations and hypotheses were not silently retuned during publication.

## 2. Mathematical challenges and their outcomes

### Wilson forest

The most dangerous potential error was to factor a collection of adjacent parallel lines. That would be invalid because an action plaquette can contain links on two of them. The proof instead conditions one selected line per pair. The longer-prefix line is chosen before conditioning when branches differ.

Endpoint plaquette dependence is not averaged independently. At most two selected links are frozen, including the neighboring-first-coordinate plaquette and periodic-seam cases. The remaining adjoints occur once and in their original order. Earlier reversals use other directions and introduce no second use of the selected line.

The source-support audit distinguishes the original local lower-face insertion from a source additionally conditioned on a global successful-frame event. The latter was not substituted. On an adjacent inward cut, the local source can use direction-1 links but no direction-2 or direction-3 cut links; the direction-1 root line avoids the interior sine-supported positions. The same conditional kernels therefore apply to both normalized laws.

The reviewers reconstructed the exact forest and rederived all three squared-weight tails. Disjoint groups and Cauchy–Schwarz eliminate a factor proportional to the number of squares. They checked every exponent against the original variance floor. No required mathematical correction was found. Mean localization is the accepted claim; $L^2$ closeness, variance equivalence and response sign are not accepted consequences.

### Quantized rotor

The reality-pair and two-field counting gives four charged real labels per spatial momentum. The even charged-branch sum improves the variation $B_N(\alpha)-B_N(0)$ to a bounded quantity. The weighted logarithmic sum is distinct from the linearly divergent unweighted metric.

For the lower bound, the sparse band first creates a global barrier while absorbing the kinetic cross term. The sharper high-band argument takes limits in the explicit order $N\to\infty$, then well-neighborhood width to zero, then fractional frequency threshold to zero. It retains the complementary oscillator gap and the IMS cost. The scalar comparison is proved to bounded additive precision inside the manuscript; the NIST Mathieu asymptotic was an external consistency check, not a required premise.

For the upper bound, the exact two-quanta component of $H_N(\chi\Omega)$ fixes the coefficient and sign. The derivative of the moving two-quanta basis contributes a collective vacuum term of logarithmic size before squaring; it is included. Complete real pairs make the trial neutral under the shared global charge. The two trials have disjoint rotor support, so the second min–max bound is valid.

The initial argument used $M=N^p$ with $p>1/2$ to make errors vanish. Cross-review observed that $p=1/2$ makes both relevant costs bounded, which still proves the stated logarithmic lowering with an $O(1)$ remainder. Root and author rederived the endpoint, and a separate exact-hash gate checked the revised text. This strengthens a one-sided bound; it does not identify an exact subleading coefficient or close the first gap.

The heat-trace argument uses the nonnegative form-sum Golden–Thompson inequality with a checked trace-class sandwich and common form domain. The product bound is summable uniformly in the three-dimensional cutoff. The negative kinetic-counterterm example concerns an explicitly altered action and Hamiltonian, not a loss of positivity of the original comparison Hamiltonian.

### Gaussian comparison

The dedicated review checked the exact periodic covariance recurrence and directed difference, all three-colour factors, true source normalizer, baseline variance, massless spatial-zero time-chain contribution, and massive transfer spectrum. The physical mass is invisible at the sampled ultraviolet scale but is retained in the full transfer gap.

The band needs sufficiently large $N/\ell$ and the asymptotic mode count needs $N/\ell\to\infty$. The initial task brief prompted this challenge; those conditions, integer $\ell\ge2$ and comparability rather than convergence to the number one were already explicit in the first fully inspected manuscript. They are verified hypotheses, not an undisclosed late numerical repair.

The review corrected a stray multiplication comma in the formula for $W$, replaced an over-specific attribution of the word “ultraviolet” to G4 with the exact fixed-physical-distance disclaimer, and clarified that the exact transfer gap refers to the full Gaussian-field Hilbert space. A colour-invariant restriction may increase the first excitation. The final file was read in full and hashed again after these changes.

The source-gradient energy includes the two longitudinal support jumps. The exact second-moment identity and this gradient bound establish $W/\ell\to1$ and the bounded-source-cost tradeoff. The result does not identify Gaussian $c$ or $\sigma$ with their Wilson counterparts.

### Late G4 overlap and the residual example

Both new G4 mathematical files were read at `cd04294c0ba1143093df8ac24147e5aef044acfe`. The longest-segment row estimate permits $R\asymp\beta^{40}$ and is sharper than A4's independent sufficient $\beta^{48}$ construction. The parallel origin and the unequal radius powers are explicit.

The Maxwell proof's site reflection includes a single antipodal subtraction; its staggered-cell reflection does not. The positive Fourier coefficients and heat-semigroup unimodality control the relevant support sums. With G4's convention $\delta a(y)=a(y)-a(y+1)$, the differentiated factors both have the sign of $y+1/2-\ell/2$ on the source cells. Reversing the difference convention reverses both signs and leaves their product unchanged. The tail estimate requires $\ell^3=o(R)$. The two bulk amplitudes then give the claimed $1/32$ lower bound.

The new residual identity explicitly uses nonnegative directional weights and a finite positive normalizer. Prediction directions are defined at the respective gauge roots. The observation that the unweighted aligned coefficient vanishes additionally requires a rotation depending on the field but not on the independent source direction. This was made explicit during review.

The Gaussian counterexample's exact normalizer, conditional mean and covariance were independently checked. Its radial penalty allows positive, zero or negative net response while retaining a nonzero aligned coefficient. The separated-time Ornstein–Uhlenbeck transfer has positive Hermite eigenvalues. The manuscript distinguishes the Hamiltonian gap $-\log\rho$ from the Markov-operator gap $1-\rho$.

The source in this example is not the original Wilson insertion. A Gaussian original standard deviation $\sqrt6\,v$ is also not the Wilson $\sigma$. Transferring a positive Maxwell calibration into a lower bound on Wilson units still needs a quantitative law and normalization comparison.

## 3. Primary grounding and source identity

The exact source inventory is in [sources.json](sources.json). The principal external mathematical locators are:

- [NIST DLMF 10.29.1–2](https://dlmf.nist.gov/10.29) and [10.32.2](https://dlmf.nist.gov/10.32), used for the one-link modified-Bessel contraction. The reviewers inspected the actual recurrence, derivative and integral formulas.
- [NIST DLMF 18.18.28](https://dlmf.nist.gov/18.18.E28), the Mehler identity. Root and Gaussian reviewers inspected the displayed equation and used it to derive, rather than merely assume, the transfer spectra.
- [Arai's form-sum Golden–Thompson lemma](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/69008/re257.pdf), Lemma 3.2, PDF page 12 / printed page 9. The form-sum notation and hypotheses were visually read in the preceding pinned audit; this unit checks their use for its finite-cutoff Hamiltonian.
- [NIST DLMF 28.8.1](https://dlmf.nist.gov/28.8) and the equation convention in [28.2](https://dlmf.nist.gov/28.2), read by root as an independent scalar-asymptotic check. The new rotor proof does not rely on this citation.
- The [official Jaffe–Witten statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), which fixes the four-dimensional interacting theory and gap criterion. No current mathematical-breakthrough or prize-status claim is inferred from a comparison calculation.

G4's new Wilson and Maxwell files were retrieved again with their immutable Git blob identifiers. An initial cache writer had added one final newline to each file; that text-equivalent copy was not accepted as exact bytes. The cache was replaced with the exact returned bytes, and both computed Git blob identities then matched. The failed attempt to parse a normalized file-content response as REST metadata is retained as a tooling exception; it produced no mathematical evidence or source change.

The Gaussian reviewer encountered a disabled web-open route for a pinned GitHub source and an unsupported separate TeX representation of the Mehler equation. Exact-commit GitHub retrieval and the displayed NIST HTML formula respectively supplied the required evidence. No unavailable source was described as read.

## 4. Mechanical publication checks

The publication contains only this new directory. A read-only preflight found the intended branch and directory absent on `main`, whose base commit is `a7651cd942ff79f9c4917fe325eea281649f64b3`. The local Git index contains only the new files. It is not a complete checkout of that base, and no equality with a full local repository tree or clean full-worktree claim is made.

JSON parsing, UTF-8 decoding, relative-link existence, reviewed-to-public text mappings, expected file inventory and Git whitespace checks are publication checks. They are not tests of the mathematical conclusions. The immutable publication readback, actual commit/tree, draft-PR metadata and coordination-comment identity are recorded after creation in the private publication receipt and rendezvous note. This pre-publication file does not claim to hash itself or its future commit.

## 5. Preserved exclusions and unresolved questions

No completed Wilson pilot or production array was opened, rerun, extended, retuned or relabelled. The earlier population-calibration failure remains unresolved. PR53/56 controls were not reopened. No scientific executable, numerical-control run, formal build or local-model research prompt was used.

Numerical tables and diagnostic prose in previously requested source notes, and new numerical summaries in coordination comments, were encountered but unused and unverified. The linked local-square response/readings file, scripts, matched histories and formal artifacts were excluded from the late audit. B4's PR63 metadata and description were read for coordination; this unit does not claim a fresh full review of its sharper two-dimensional theorem.

The open scientific obligations include the actual Wilson signed residual budget, physical-distance response with controlled sources and observables, matching Wilson/Gaussian normalization, the three-dimensional rotor's additive spectrum beyond the one-sided bound, physical local gauge constraints, and four-dimensional continuum identification. No accepted result here resolves those by analogy.

A final issue-thread read, after initial draft creation, found Z4's return report in comment `7254891558` and G4's coordination update in `7254895519`. The initial publication's unqualified inactive-roster sentence was corrected to distinguish this session's B4/G4 coordination instructions from the new reported wider roster. The mathematical proofs and review hashes did not change. The comment reports do not supply new mathematical verification or replace this session's disproof-oriented objective.

Runtime restoration is separate. [runtime.json](runtime.json) preserves the run009 and run010 losses of control, fresh run011 observation, prior binary identities, the unresolved native 71-versus-72 serial-count difference and relayed/unobserved adoption attention. A dated live observation does not guarantee future survival, prove the fate of inaccessible older descendants, or supply mathematical certification.
