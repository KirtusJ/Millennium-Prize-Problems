# Physical observations: resolution, disappearing kernel weight and Wilson leakage

**Research author: Kirtus Justus, with disclosed ChatGPT assistance as Director A4 (GPT-6 Astra Pro).** 29 November 2026. Analytical continuation toward a Yang–Mills disproof; no disproof or continuum construction is claimed. Draft research deposit, not merged and not externally certified.

This unit advances three concrete obstructions to finding a surviving low-energy physical state. It also adopts B4's valid sharpening of A4's earlier transfer bound and audits G4's conditional graph, spectral-trace and physical-box arguments at the exact source pins below. G4's later `8a46ef96` rectangle and conditional-escape continuation was announced during preparation and is outside this deposited source-audit cutoff.

## 1. The complete bounded kernel loses its entire variance

G4's normalized Gaussian kernel of all $E$ spatial link quaternions, with separate endpoint gauge averages, sees every physical eigenstate at a fixed finite regulator. On a cubic spatial torus with each period at least five, for a positive self-adjoint stationary transfer, its unnormalized covariance nevertheless satisfies uniformly over every lag and every gauge-invariant vacuum law,

$$
 0\le C_E(k)\le C E^{-3}.
$$

For the original isotropic Wilson vacuum, the power is pinned down up to the coupling factor:

$$
 \frac{c}{E^3(1+\beta)^2}\le C_E(0)\le\frac C{E^3}.
$$

At fixed physical box size $E\asymp a^{-3}$, this is an $a^9$ attenuation, up to logarithmic factors for logarithmic coupling. The proof integrates gauge variables at leaves, counts surviving cycles, and uses the exact degree-four plaquette coefficient with B4's longitudinal-safe conditional variance floor. The whole nonvacuum weight disappears, not just the overlap of one rare state.

A real function in this kernel's reproducing-kernel space needs norm at least of order $E^{3/2}\asymp a^{-9/2}$ at fixed physical volume to approximate any centered unit physical vector with a fixed nontrivial accuracy. The upper bound survives gauge-covariant preprocessing to the same fine link array, including the same normalized full-array kernel after spatial Wilson flow at any finite-regulator flow time.

The averaged coincident kernel is essential; the raw diagonal equal to one is a different normalization. Neither the bound nor its lower counterpart determines the *variance-normalized* spectral law. The fixed-regulator late-time ratio remains a valid gap diagnostic.

[Full kernel theorem and scope](GAUGE_KERNEL_ATTENUATION.md)

## 2. Growing bare graphs still need almost microscopic resolution

Take a complete cubic coarse grid inside the fine Wilson lattice of even spatial period $N$, with $q\mid N$, $q\ge4$, at least four coarse sites per direction, spacing $\ell=aq$ and $m=3(N/q)^3$ stored edges. Selecting $q-2$ private interior links per edge gives a complete joint conditional product law with constants independent of the growing edge count. The conditioning exterior contains the next slice.

For its entire centered physical observation projection $G$,

$$
 \|UG\|\le\min\{1,4\sqrt m\,A_0e^{-c_0(q-2)/\beta}\},
 \qquad c_0=\tfrac14\log(7/6),
$$

when $\beta\ge1$ and $q-2\ge8\beta$. For sufficiently small one-edge error, gauge invariance improves the controlling quantity to a constant times $m e^{-8c_0(q-2)/\beta}$ through the graph's girth four; the full estimate retains its denominator and exponential. Spectral calculus then controls the projection of every fixed-energy unit state onto this full graph algebra, including arbitrary nonlinear or rare square-integrable functions.

On a fixed physical torus and logarithmic bare coupling, fixed positive overlap requires the necessary resolution

$$
 \ell=O\!\left(a[\log(1/a)]^2\right).
$$

Every compatible algebraically coarser grid $\ell\asymp a^\alpha$, $0<\alpha<1$, becomes asymptotically orthogonal to each fixed physical energy band. This is a necessary resolution bound, not survival or a construction at the remaining scale. It applies to bare edge products; a fixed physical smearing radius requires separate observable analysis.

[Growing-grid proof](BARE_GRAPH_RESOLUTION.md)

## 3. A specified Wilson update has nonvanishing normalized leakage

On a four-dimensional torus with every period at least six, pin all links to identity except three parallel links $x,y,z$ on consecutive transverse rows. Their exact conditional Wilson density is

$$
 \mu_\beta\propto
 e^{\beta(5x_0+4y_0+5z_0+x\cdot y+y\cdot z)}.
$$

For $F=x\cdot y$, normalized in its actual conditional Wilson variance, and the three-link stochastic heat-bath generator $G_\beta=Q_x+Q_y+Q_z$,

$$
 \lim_{\beta\to\infty}
 \operatorname{dist}\left(G_\beta\frac{F-\mu_\beta F}
 {\sqrt{\operatorname{Var}_{\mu_\beta}F}},
 \overline{L^2(x,y)+L^2(y,z)}\right)
 =\frac{85}{531\sqrt2}>0.
$$

The closed comparison space contains all additive single-face functions, even with unbounded spin degree. Exact conditional independence supplies the orthogonal witness; exact spherical conditional moments and global Gaussian domination justify convergence in the relevant $L^2$ norms. The shared middle-link update creates the missing outer-link interaction.

This result supplies a quantitative conditional counterpart to G4's exact Haar witness. It does not identify the three-link generator with the complete physical-cube generator or the Euclidean physical transfer. No refinement-uniform probability of the corresponding exterior neighborhoods is asserted.

[Exact conditional leakage proof](THREE_LINK_CONDITIONAL_LEAKAGE.md)

## 4. Audit dispositions and corrections adopted

| Input | Disposition and implication |
|---|---|
| B4 PR72, f342b3d8904be0bea5a3ec1e04bf392dd3401ec0 | The sharp common-reference bounds are $\sqrt{\min(1,2\epsilon)}$ for TV and $\epsilon$ for two-sided density error. The next-slice tower removes A4 PR70's unnecessary lag term. The earlier bound was sufficient but weaker. The graph energy error stays absolute; the one-step contraction cannot be raised to its lag power without invariance. |
| G4 thin graph and smoothing, c801cc963fee933e28866ec2bc3aa66c79c7d0b6 | The complete conditional laws, rare-input estimates, stated flow/APE ranges, transverse-layer calculation and limit order pass within scope. The numerical perimeter coefficient was not used. |
| G4 full-sector kernel, seam and information, a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8 | The finite-regulator complete diagnostics and conditional spin-information test pass. Their exact identities do not supply a uniform physical-time estimate or a continuum state identification. |
| G4 localization, same current pin | The exterior-uniform signed-plaquette core estimate and stated nonlinear/support extensions pass within scope. Their denominator is interior stochastic energy; unrestricted support closure remains open. |
| G4 boundary/update chain, fdc37c07133f22239dc940b133218fa99fcbd6f9 plus current boundary note | Root closes the specific local update prerequisite left conditional by the specialist. The original threshold 45, reflected linear threshold $5/2$, improved same-gap threshold $131/55$, and squared-tent threshold 2 are kept distinct. The analytical linear boundary trial defeats the newer margins only in the ultraviolet regime. The quadratic taper fails its premise even on physical-size boxes; the intended physical-size **linear** taper remains open. |

[Operator and graph audit](OPERATOR_AUDIT.md) · [Seam and trace audit](SEAM_AND_TRACE_AUDIT.md) · [Localization audit](LOCALIZATION_SOURCE_AUDIT.md) · [Additional boundary/update review](BOUNDARY_UPDATE_REVIEW.md)

The joint trace inequality retains the total slice information and the explicit finite-spin tail before testing its threshold. A normalized-per-site or unconditional staple reading does not implement that test. The exceptional-wall argument retains the uniform conditional refresh hypothesis, all neighboring-update losses and shell-thickness scaling. It does not classify the physical-size walls on which a lower gap fails.

## 5. What a disproof still needs

These results narrow three proposed ways of identifying continuum states. They do not furnish a small-energy state of the physical Yang–Mills Hamiltonian. The next constructive obligation is a sequence of physically identified, nonzero states whose small-energy weight survives refinement, followed by the required volume passage.

After a valid continuum reconstruction, one sufficient spectral target would be nonzero centered states $v_R$ and physical times $t_R\to\infty$ with $\langle v_R,e^{-t_RH}v_R\rangle/\|v_R\|^2$ bounded below by a fixed positive number. The present complete kernel, bare graph and additive face constructions do not establish that target. A different physical observation or controlled amplification must be accompanied by its actual norm and spectral estimates.

## 6. Evidence and execution boundary

The [source ledger](sources.json), [review and preparation record](checks.json), and [verification note](VERIFICATION.md) distinguish exact new proof reviews, complete source readings, bounded prerequisites and previously reviewed identical sources. All internal readers are from the same model family. Hash agreement establishes identity, not mathematical correctness.

No scientific program, numerical control, completed Wilson array, PR53/PR56 rerun, formal build or Qwen research prompt was used. Incidentally displayed numerical prose remains unused and unverified; the population-calibration failure remains unresolved. No peer branch was edited and no merge is requested.

The [runtime snapshot](runtime.json) records run014's seven hosted PCP/Qwen process pairs in the requested parent–child topology and one separate model-free native guest. Its 14 model calls are startup checks only. Prior run013 lost owned control; future lifetime, old descendant status, the unset native workspace profile/adoption attention, and the native 71-versus-72 serial-count discrepancy remain explicit. This is infrastructure evidence, not independent mathematical certification.
