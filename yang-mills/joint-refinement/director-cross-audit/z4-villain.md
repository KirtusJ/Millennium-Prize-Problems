# Z4 Villain proposition: source-first cross-audit

**Historical baseline at 31373.** The later [Villain delta audit](z4-villain-late-delta.md) accepts the stronger rational certificate at `bc2976805f8be2b8ea07900a60bae69e64bf4f85` and closes the old numerical and denominator-wording findings for the current theorem. Read the [current synthesis](README.md) for surviving corrections.

**Director B4 internal audit, 29 November 2026 UTC (28 November in America/Vancouver).** Reviewed head: `31373a255e0e436d54ece84bdf55b96c0e13102f`, PR36 of `KirtusJ/Millennium-Prize-Problems`. Earlier Villain announcement pin: `b87e152fc627d3e5ba050f1c6c86717c9fa3376f`.

## Disposition

**The core finite-torus formula and the resulting mesh-uniform fixed-box bound survive this audit.** I independently reconstructed the integer-cycle decomposition, the two Poisson summations, the determinant factors, and the electric/magnetic flux normalization. The monopole-dependent shifts in the theta functions are essential and are present in Z4's formula. An objection that the proof drops all flux–monopole coupling would be incorrect for this pinned version. The photon determinant has an extra factor that cancels exactly against the two electric-flux theta factors; no missing temporal or toron normalization was found. [N:306–374; P:2954–2994; derivation below]

Three corrections are warranted. First, the advertised numerical certificate rounds in the wrong directions: its actual majorant is `1.11170354201823458…`, and the corresponding gap bound is `1.44095996267606…/L`, so those numbers do not directly establish the printed `≤1.1117` and `≥1.441/L`. Second, NOTE's statement that V0–V7 predicates never changed after version 1 is contradicted by the preserved source: V5's tolerance increased by a factor of 25. Third, the exact free electric/magnetic energies and the phrase “true gap” must be tied to the limiting compact-Maxwell calibration, not asserted as the exact finite-cutoff interacting Villain spectrum. These are material reporting qualifications, not counterexamples to the analytic proposition. [N:369,376,399–416; C3:1–11,229–230; P:2967–2968,2996–3001]

The numerical programs supply useful controls, but their larger small-torus sums are truncated and their error tolerances are measured changes, not certified truncation bounds. The latest Lean file proves seven elementary steps; it does not formalize the torus duality, establish the model's partition sandwich, or prove the whole Villain proposition. These limitations are substantially disclosed in NOTE and the Lean source, although the paper's phrase “computed exactly” is too strong. [C3:32–55,96–159,169–212; N:408; L:1–4,58–61; P:3017–3021]

This is a fresh derivation and bounded computation within the same ChatGPT model family, using the author's deposited inputs. It is not independent empirical replication, a separate model-family validation, or a solution of four-dimensional nonabelian Yang–Mills.

## 1. Exact evidence and version boundary

All repository source reads used `git show <pin>:<path>` in the existing `millennium-score` object store. No branch was checked out and no repository file was modified. Locators below refer to the exact head, not the moving PR or current default branch.

| Key | Exact path at the reviewed head | Relevant lines |
|---|---|---|
| N | `yang-mills/z4/femto/NOTE.md` | §11, 292–416 |
| P | `yang-mills/papers/spectral-criteria/source/main.tex` | Villain proposition and proof, 2952–3001; checks, 3017–3021 |
| C1 | `yang-mills/z4/femto/villain3.py` | Preserved first executed version |
| O1 | `yang-mills/z4/femto/villain3_log_crashed.txt` | V5/V6 failures, 54–57; format error, 65–70 |
| C2 | `yang-mills/z4/femto/villain3_v2.py` | Changed tolerances/truncations; V8 overflow path |
| O2 | `yang-mills/z4/femto/villain3_v2_log_crashed.txt` | V5–V7 output, 61–71; V8 overflow, 75–80 |
| C3 | `yang-mills/z4/femto/villain3_v3.py` | All 262 lines read |
| O3 | `yang-mills/z4/femto/villain3_v3_result.txt` | All 77 lines read |
| S16 | `yang-mills/papers/spectral-criteria/supplement/S16-partition-ratio/README.md` | 3–5,17–19 |
| L | `yang-mills/z4/femto/Villain.lean` | All 109 lines read |
| LP | `yang-mills/papers/spectral-criteria/supplement/S7-lean/LEAN_PINS.md` | Scope of textual pins, 9–12; Villain record, 201–213 |
| LA | `yang-mills/papers/spectral-criteria/supplement/S7-lean/Villain.axioms.txt` | Seven printed axiom lists |

The S16 copies of all three `villain3` programs and all three corresponding output/log files are byte-identical to the femto copies. They are duplicate deposits of the same evidence, not six separate experiments. The S7 and femto copies of `Villain.lean` are also byte-identical. `z4-villain-source-manifest.json` records SHA-256, Git blob ID, and byte count for every principal source.

| Source | SHA-256 |
|---|---|
| NOTE.md | `0fb721581504b20bb9c47f25d41825562696b9e0f297e1b4aa88b2a4ea7de3a6` |
| main.tex | `8fc5a218e3840bacc8b62b672b953beec33178c08aac70d606fc48b82fddce9d` |
| villain3.py | `3fafb60227e191c51cfffd03b6b4ef0643ae95e093f660093378ba5a82cc3c86` |
| villain3_log_crashed.txt | `1738488664431794219c31958fbcce12e5f7ff3c75fb25f585ff189311d1fee5` |
| villain3_v2.py | `51898eb001dea95477ef52a4e7e04efa691febe4ffb7291727e673fa6870d859` |
| villain3_v2_log_crashed.txt | `39e5335dc9744c9542439f81a38e412d1124e6d8d61121096ba52e966bdeb83c` |
| villain3_v3.py | `2877768fcce0d56c93f1afef396e850795725ff5f0080c6aa93a4142fb339985` |
| villain3_v3_result.txt | `d50b8184a3b15c8555c72f60ab1300163d9d41c20e5f2e738380ae1d46d9ecda` |
| Villain.lean | `0bd36f40a8c33048824fc3d02320d7df837aa24d6468dbfa0423ef556ae843f4` |

The earlier announcement pin and reviewed head have the same Villain mathematical argument, paper text, and v3 program. Their relevant difference is that the head adds `Villain.lean` and replaces NOTE's statement that the elementary inequalities were not formalized with the narrower seven-theorem machine-check description. It would be wrong to attribute that new Lean coverage to the earlier announcement pin. Conversely, the new Lean file does not constitute a new derivation of the monopole representation. The separate paper/PDF audit is responsible for the source-versus-PDF build discrepancy; this report does not infer PDF coverage from the current TeX source.

## 2. Claim-by-claim result

| Claim and scope | Disposition | Evidence and reason |
|---|---|---|
| Integral integer 2-cycle parameterization by cube heights modulo constants plus three plane cycles | **Verified within scope** | Reconstructed below using integral cellular homology of the periodic cell complex. Plane cycles, not lines, are required; current source uses planes. N:311–319; C3:83–88. |
| Exact finite-torus shifted-theta monopole formula, including normalization | **Verified within scope** | Both Poisson summations and all volume factors checked; bounded analytic small-torus control agrees. N:306–325. |
| Fluxes and monopoles factor completely independently at finite lattice spacing | **Not a claim of the pinned formula** | The shifts `sλ(m)` couple them. Only the zero-monopole term is `GΘ`; the full sum is not `GΘ` times an unshifted independent Coulomb gas. |
| `GΘ ≤ Z ≤ GΘ(1+E)` | **Verified within scope** | Positivity, shifted-theta maximum, and `‖Δ‖≤12` suffice; no dilute-gas assumption needed. N:327–332. |
| Photon product and electric/magnetic flux ratio contain all zero-mode factors | **Verified within scope** | Explicit cancellation of `4πβ/n` and `n/(4πβ)` below. N:334–355. |
| For every fixed positive γ, suitable τ and N₀ give `R<1` for all sufficiently fine meshes | **Verified within scope** | Explicit majorant tends to zero after choosing τ and then N. Choose integer τ to make every time extent integral. N:357–374. |
| The displayed generic majorant directly certifies the printed `1.1117` / `1.441` numbers | **Partially supported; numeric deduction needs correction** | Actual majorant is larger than 1.1117 and its deduced gap smaller than 1.441. This does not falsify the true model inequalities. Outward values are available. |
| NOTE: V0–V7 were never changed after version 1 | **Contradicted** | C1→C2 changes V5 tolerance from `2e-4` to `5e-3`; V1 also gains β=.6. C2→C3 does preserve V0–V7. N:376 versus C3:1–11 and preserved diff. |
| Deposited v3 run meets its implemented V0–V7 criteria | **Verified as a deposited record** | O3:77 says MET/held and inspected lines match the implemented criteria. The full expensive script was not replayed in this audit. |
| Larger small-torus tests are exact evaluations with certified truncation errors | **Contradicted if read literally** | They enumerate finite windows and use ten times a measured increment as tolerance. P:3018 should say numerically truncated sums, with scope stated. |
| V7 proves an `N⁻²` convergence theorem | **Partially supported** | The recorded successive differences are consistent with that rate; the implemented predicate only compares N=1024 and 2048 against `1e-6`. C3:244–246; O3:71. |
| Whole Villain proposition is Lean verified | **Not established, and not claimed by L's header** | Seven elementary consequences are formalized; the main representation and several analytic inputs remain external. |
| The exact finite-cutoff true gap equals the stated compact-Maxwell flux energy | **Unsupported carryover under that reading** | `GΘ` identifies free energies; the full finite-cutoff Z still includes nonzero monopoles. N:369,416 needs a limiting/main-term qualification. |
| Göpfert–Mack proves all-coupling confinement for the 3D Villain model | **Verified within cited scope** | Primary preprint Theorem 1 and Corollary 2 inspected. Its boundary conditions and continuum scaling differ from the torus proposition. |
| Result establishes a four-dimensional nonabelian mass gap or an infinite-volume gap along the present refinement | **Not established** | It is a fixed-box abelian calibration with `β=N/γ`; no such conclusion follows. N:410–416 correctly excludes the nonabelian claim. |

## 3. Independent reconstruction of the exact finite-torus formula

### 3.1 Conventions and the first Poisson summation

Use the periodic cubical cell complex with side lengths `N₁,N₂,N₃≥1`, `V=N₁N₂N₃`, `3V` positively oriented links, `3V` positively oriented plaquettes, and `V` cubes. Let `d₁:C¹→C²` and `d₂:C²→C³` be the integral incidence matrices, with the Euclidean cell inner products. The angular measure in the source must be unnormalized Lebesgue measure on each interval `[-π,π)`: this is the convention that produces `(2π)^{3V}` in its first displayed dual formula. [N:299–313; C3:15–22]

For β>0, the one-dimensional identity is

$$
\sum_{k\in\mathbb Z}e^{-\beta(x-2\pi k)^2/2}
=(2\pi\beta)^{-1/2}\sum_{j\in\mathbb Z}e^{-j^2/(2\beta)}e^{ijx}.
$$

Applying it on every plaquette and integrating every angle gives

$$
Z=(2\pi)^{3V}(2\pi\beta)^{-3V/2}
\sum_{j\in\ker d_1^{\mathsf T}\cap\mathbb Z^{3V}}
e^{-\lVert j\rVert^2/(2\beta)}.
\tag{1}
$$

All finite-dimensional Gaussian sums converge absolutely. With normalized Haar measure, Z acquires `(2π)^{-3V}`. Because V doubles when the temporal length doubles, this change cancels from `Z_n²/Z_{2n}`. The measure convention therefore changes the displayed G, but does not change the asserted partition ratio or gap deduction.

### 3.2 Integral cycles and homology

The constraint in (1) is a **chain-cycle** condition. Integral cellular homology gives

$$
\ker\partial_2/\operatorname{im}\partial_3
=H_2(T^3;\mathbb Z)\simeq\mathbb Z^3,
\quad\partial_2=d_1^{\mathsf T},\quad\partial_3=d_2^{\mathsf T}.
$$

Take `Pλ` to be all positively oriented plaquettes normal to direction λ at one fixed value of `xλ`. These are closed 2-cycles representing a basis of the three integral homology classes. For every integral cycle there is a unique `w∈Z³` such that

$$
j-\sum_{\lambda=1}^3w_\lambda P_\lambda\in\operatorname{im}\partial_3.
$$

Its integral cube-height preimage φ is unique modulo the constant cube chain, because `ker ∂₃=Z·1`. Hence

$$
j=d_2^{\mathsf T}\varphi+\sum_\lambda w_\lambda P_\lambda,
\qquad\varphi\in\mathbb Z^V/\mathbb Z\mathbf1.
\tag{2}
$$

The dimension check is `dim ker d₁ᵀ=V+2=(V−1)+3`. There is no further integral multiplicity or hidden torsion factor. This also applies to side length one when the repeated faces are treated by their incidence multiplicities, as the deposited `complex_` routine does. The source calls this second cohomology; the precise group for its stated chain convention is second **homology**. Since both are free rank three here, the nomenclature does not invalidate its conclusion. [N:314–319; P:2973–2976; C3:64–90]

### 3.3 Harmonic pieces and the height lattice

Put

$$
a_\lambda=\frac{N_\lambda}{N_\mu N_\nu},\qquad
h_\lambda(p)=\begin{cases}1/N_\lambda,&p\perp\lambda,\\0,&\text{otherwise.}\end{cases}
$$

Then `Pλ=hλ+d₂ᵀψλ`, where ψλ is the periodic sawtooth `±xλ/Nλ` up to a constant and a choice of plane origin. In particular

$$
\lVert h_\lambda\rVert^2=\frac V{N_\lambda^2}=\frac1{a_\lambda},
\quad d_2h_\lambda=0,
\quad (h_\lambda,h_\mu)=0\quad(\lambda\ne\mu).
$$

Writing `Δ=d₂d₂ᵀ`, the energy in (2) becomes

$$
\lVert j\rVert^2=
(\varphi+\textstyle\sum_\lambda w_\lambda\psi_\lambda,
\Delta(\varphi+\sum_\lambda w_\lambda\psi_\lambda))
+\sum_\lambda w_\lambda^2/a_\lambda.
\tag{3}
$$

This separation is orthogonal over the reals, but the sawtooth shift means the integral height sum still depends on w. Dropping it would be an error. The pinned source keeps it.

On the mean-zero subspace `H=1⊥`, the projected height lattice is `Λ=proj_H Z^V`. Its covolume is `1/√V` and its Euclidean dual is `Λ*=Z^V∩H`. Thus Poisson summation over heights produces

$$
\frac{\sqrt V(2\pi\beta)^{(V-1)/2}}{\sqrt{\det'\Delta}}
\sum_{\substack{m\in\mathbb Z^V\\\sum m=0}}
e^{-2\pi^2\beta(m,\Delta^+m)}
e^{2\pi i\sum_\lambda w_\lambda(m,\psi_\lambda)}.
\tag{4}
$$

The phase is controlled by the first moments

$$
s_\lambda(m)=\frac1{N_\lambda}\sum_c x_\lambda(c)m(c),
$$

up to sign and integers. The sign is immaterial after the symmetric w sum. These shifts are generally fractional and cannot be suppressed before summing monopoles. [N:316–323]

### 3.4 The second Poisson summation and normalization

For each λ,

$$
\sum_{w\in\mathbb Z}e^{-w^2/(2\beta a_\lambda)}e^{2\pi iws}
=\sqrt{2\pi\beta a_\lambda}\,
\vartheta(2\pi^2\beta a_\lambda,s),
\quad\vartheta(c,s)=\sum_{k\in\mathbb Z}e^{-c(k+s)^2}.
$$

Since `∏λ√aλ=1/√V`, the √V factor in (4) cancels. All remaining factors are

$$
(2\pi)^{3V}(2\pi\beta)^{-3V/2+(V-1)/2+3/2}
=(2\pi)^{2V+1}\beta^{1-V}.
$$

Consequently

$$
Z=G\sum_{\substack{m\in\mathbb Z^V\\\sum m=0}}
e^{-2\pi^2\beta(m,\Delta^+m)}
\prod_{\lambda=1}^3\vartheta(2\pi^2\beta a_\lambda,s_\lambda(m)),
\quad
G=\frac{(2\pi)^{2V+1}\beta^{1-V}}{\sqrt{\det'\Delta}}.
\tag{5}
$$

This agrees with Lemma G.12. The finite-volume formula includes all harmonic sectors and compact zero modes. It does **not** assert exact statistical independence of monopoles and fluxes. [N:306–325; P:2978–2984]

## 4. Bounds, temporal normalization, and physical units

### 4.1 The partition sandwich

Poisson's Fourier representation of `ϑ(c,s)` has nonnegative Fourier coefficients, so `0<ϑ(c,s)≤ϑ(c,0)`. The cube Laplacian has eigenvalues

$$
4\sum_{\lambda=1}^3\sin^2(\pi k_\lambda/N_\lambda)\le12.
$$

On its mean-zero subspace, `(m,Δ⁺m)≥‖m‖²/12`. The m=0 term in (5) gives the lower bound. For the upper bound, replace shifted thetas by unshifted ones and drop charge neutrality:

$$
G\Theta\le Z\le G\Theta\sum_{m\in\mathbb Z^V}e^{-(\pi^2\beta/6)\lVert m\rVert^2}
=G\Theta(1+E),
$$

where

$$
\Theta=\prod_\lambda\vartheta(2\pi^2\beta a_\lambda,0),\qquad
E=\vartheta(\pi^2\beta/6,0)^V-1.
$$

This is an exact but loose bound for every finite torus and every β>0. It does not need a cluster expansion or a small-fugacity approximation. [N:327–332]

### 4.2 Determinants and all zero-mode factors

For spatial size `N×N`, define

$$
\omega_p=2\operatorname{arsinh}\sqrt{\sin^2(\pi p_1/N)+\sin^2(\pi p_2/N)}.
$$

The temporal product identity yields

$$
\sqrt{\det'\Delta_{N,N,n}}=
n\prod_{p\ne0}2\sinh(n\omega_p/2).
$$

The factor n is the square root of the nonzero temporal zero-spatial-momentum product `∏_{k=1}^{n−1}4sin²(πk/n)=n²`. It cannot be dropped. With it included,

$$
\frac{G_n^2}{G_{2n}}=
\frac{4\pi\beta}{n}\prod_{p\ne0}\coth(n\omega_p/2).
\tag{6}
$$

For this geometry,

$$
\Theta_n=\vartheta(2\pi^2\beta/n,0)^2\,
\sigma(2\pi^2\beta n/N^2),\qquad
\sigma(c)=\sum_{e\in\mathbb Z}e^{-ce^2}.
$$

Poisson duality of the first theta gives

$$
\Theta_n=\frac n{2\pi\beta}\,
\sigma(n/(2\beta))^2\mu_n,\qquad
\mu_n=\sigma(2\pi^2\beta n/N^2).
$$

Therefore

$$
\frac{\Theta_n^2}{\Theta_{2n}}=
\frac n{4\pi\beta}
\frac{\sigma(n/(2\beta))^4}{\sigma(n/\beta)^2}
\frac{\mu_n^2}{\mu_{2n}}.
\tag{7}
$$

The prefactors in (6) and (7) cancel exactly. This independently establishes the deposited main-term ratio

$$
1+R_0=\prod_{p\ne0}\coth(n\omega_p/2)
\frac{\sigma(n/(2\beta))^4}{\sigma(n/\beta)^2}
\frac{\mu_n^2}{\mu_{2n}}.
$$

The full ratio obeys

$$
\frac{1+R_0}{1+E_{2n}}\le1+R\le(1+R_0)(1+E_n)^2.
$$

Thus neither an omitted gauge-volume constant nor an omitted compact toron factor invalidates the formula. [N:334–355]

### 4.3 Refinement and units

With spatial length `L_s=Na`, coupling `β=1/(e²a)=N/γ`, `γ=e²L_s`, and temporal length `na=τL_s`, all exponentials are dimensionless. The free main term has electric energy `γ/(2L_s)`, magnetic energy `2π²/(γL_s)`, and nonzero photon dispersion `ω_p/a`. Its smallest photon energy tends to `2π/L_s`; it is not exactly that number at finite N. At γ=2π the limiting lowest flux energy is π/L_s. These statements identify the Gaussian compact-Maxwell main term and its continuum limit, not the exact interacting finite-cutoff eigenvalues. [N:302–305,334–351,369,410–416]

The temporal Villain weight has strictly positive Fourier coefficients. In the standard normalized-Haar transfer construction, it gives a positive convolution operator; inserting positive spatial weights and the orthogonal gauge projector preserves positivity. Compactness of the finite spatial configuration space and the smooth heat kernel give trace class. Per-slice constants incurred by changing the Haar convention cancel from the two-trace ratio. This supplies the relevant positive-transfer interpretation for applying the partition-ratio gap criterion. The obtained bound is on a fixed spatial box. No conclusion uniform in box size is supplied.

## 5. The uniform estimate and the numerical example

On principal spatial momenta, `|p_i|≤N/2`, one has `sin(π|p_i|/N)≥2|p_i|/N` and

$$
\operatorname{arsinh}(y)\ge
\frac{\operatorname{arsinh}\sqrt2}{\sqrt2}y,
\qquad0\le y\le\sqrt2.
$$

Hence `nω_p≥cτ|p|₂≥cτ|p|₁/√2`, with `c=4arsinh(√2)/√2`. The logarithmic coth bound and the sum over all of `Z²\{0}` give the source's photon term. Summing over the full integer lattice is an upper bound for the finite principal-momentum set, including even-N endpoints. [N:371–374]

For the monopoles,

$$
2\log(1+E_n)=2\tau N^3\log\vartheta(u,0)
\le\frac{4\tau N^3e^{-u}}{1-e^{-3u}},\qquad
u=\frac{\pi^2N}{6\gamma}.
$$

The bound follows from `k²−1≥3(k−1)` for integers k≥1 and `log(1+x)≤x`. If `N≥18γ/π²`, then `N³exp(−π²N/(6γ))` is nonincreasing. The reciprocal denominator also decreases. NOTE:374 says the “denominator also decreases”; literally the denominator `1−e^{-3u}` increases, while its reciprocal decreases. The intended monotonicity is correct and `denom_antitone` formalizes the reciprocal. A wording correction is sufficient.

At fixed γ, the flux factor is independent of N and tends to one as τ grows. First choose a positive integer τ making photon-plus-flux logarithms smaller than, for example, `(log 2)/2`; then choose N₀ large enough to put the monopole term below the remaining margin. This proves the universal sufficiently-fine-mesh conclusion with integral temporal extents. [N:357–374]

### Fresh bounded computation

The independently written `z4-villain-bounded-check.py` performs only two controls. It does not import or replay the deposited program. Runtime: Python 3.12.14, mpmath 1.3.0, 80 decimal digits for point arithmetic and 75 for interval arithmetic. Result: `z4-villain-bounded-check.txt`.

For γ=2π, τ=2, N=96:

| Quantity | Fresh value |
|---|---:|
| c | 3.2419879579070149804… |
| q | 0.010205144336438036054… |
| Photon logarithmic majorant | 0.083460838499790156459… |
| Flux factor F | 1.02259820133026918019… |
| Monopole logarithmic majorant | 0.000086078136294847630994… |
| Resulting upper majorant for `1+R` | **1.11170354201823458396…** |
| Gap bound from that majorant, multiplied by L_s | **1.44095996267606267495…** |

The σ sums use 25 positive terms and a positive geometric tail enclosure. At the smallest argument 2π in this example, the omitted two-sided tail is less than `4.62×10⁻¹⁸⁴⁵`. The interval evaluation encloses the displayed bound and gap far more narrowly than the observed discrepancies. These are numerical enclosures of the analytic majorant, not measured true partition ratios or spectral gaps.

The gap is computed using

$$
\Delta L_s\ge\frac1\tau\operatorname{arcosh}(1/R_b),
\quad R_b=(\text{majorant})-1.
$$

The majorant exceeds `1.1117` by `3.54201823458…×10⁻⁶`. Its deduced gap is below `1.441` by `4.00373239373…×10⁻⁵`. The existing deposited result already prints `1.111704`; NOTE and the theorem text round it inward. Minimal outward replacement:

> At γ=2π, τ=2 and N≥96, the displayed estimate gives `1+R<1.11171`, and the partition-ratio criterion gives a gap greater than `1.4409/L_s`.

The exact expression for the bound is preferable to relying on decimal inequalities. A sharper photon estimate could also recover or strengthen the originally printed numbers; the present finding does not disprove them for the true model. It identifies what the **displayed estimate** actually certifies.

### One exact-structure small-torus control

For the `1×1×2` periodic cell complex, direct cycle equations give two individually free plaquette integers and two equal-value plaquette pairs. Without using Z4's parameterization routine, the dual sum is therefore

$$
Z_D=(2\pi)^6(2\pi\beta)^{-3}
\sigma(1/(2\beta))^2\sigma(1/\beta)^2.
$$

The cube Laplacian has nonzero eigenvalue 4. With `m=(k,−k)`, the Coulomb energy is `k²/2`; the only nonzero moment shift is `k/2` modulo one. Equation (5) then reduces to

$$
Z_M=\frac{(2\pi)^5}{2\beta}\sigma(\pi^2\beta)^2
\sum_{k\in\mathbb Z}e^{-\pi^2\beta k^2}
\vartheta(4\pi^2\beta,k/2).
$$

At β=2/5 the fresh computation gives both values as

`13223.5064738894324404153010273130448596274902918253…`,

with relative difference `2.11×10⁻⁸¹`, consistent with the working precision. The equality ingredients' unshifted theta tail is below `2.10×10⁻³⁶⁷`; the outer charge tail is below `1.57×10⁻⁷⁵⁶`. The shifted theta argument is reduced modulo one before truncation. Also `Z/(GΘ)=1.00148966609618231…`, between 1 and `1+E=4.77465413506261658…`.

This bounded control challenges the normalization, charge energy, neutrality, and fractional flux shift in a case with an independently solved cycle constraint. It does not replace the general analytic derivation or test arbitrary large tori.

## 6. What the deposited tests establish

The strongest supported case is that v3 implements the stated representation consistently across several small geometries, including collapsed directions, and that the closed ratio and refinement constants agree with separate formulas. Preserved failures make it possible to distinguish a fixed numerical method from a changed pass criterion. [C3; O1–O3]

There are nevertheless explicit evidence limits:

1. **The truncation tolerance is heuristic.** C3:32–34 and 169–184 define it as ten times the larger change between truncation levels t−1 and t, plus `1e-11`. This is not a proven bound on the infinite remainder. The winding range is fixed at ±12; its omitted tail is not part of that measured increment. `theta(c,s)` at C3:128–130 also truncates around k=0 without first reducing s modulo one. This is harmless only after controlling the relevant shifted tails; no such certified tail calculation is implemented. These observations limit “exactly computed,” without supplying a counterexample to the theorem.

2. **Some current tolerances remain broad.** For `(3,3,1), β=.6`, O3:18 reports a log difference `−8.74×10⁻⁵` against tolerance `5.41×10⁻²`. For `(4,2,1), β=.6` and its permutation, O3:21,24 report approximately `−9.28×10⁻⁶` against `5.80×10⁻³`. The `(2,2,2), β=.25` row has difference `9.61×10⁻⁹` against `1.56×10⁻⁴`. These rows passed their implemented tolerance; they are not 10⁻¹³ validations. NOTE preserves the convergence qualification, but P:3018's “computed exactly” should be replaced.

3. **V0 is a meaningful finite control, not a full lattice proof.** C3:161–166 directly filters `d₁ᵀj=0` in small boxes and compares against the parameterization at β=.12. O3:1–3 gives relative differences at most `4.53×10⁻¹³`. The assertion in the docstring about omitted terms is not a written combinatorial bound on the total infinite tail. The analytic homology proof, rather than V0 alone, establishes the universal statement.

4. **V5 changed.** The preserved C1→C2 diff changes `rel = … <2e-4` to `<5e-3`. It also changes the docstring's stated V5 tolerance. This is a 25-fold relaxation after the failed first version. C3:5–11 discloses it, so there is no basis to allege concealment; N:376's categorical “not changed afterwards” is simply inaccurate. S16:19's narrower claim that v3 leaves v2's predicates unchanged is correct. Suggested wording: “Predicates were stated before each version's run; version 2 changed V5's tolerance and expanded/deepened V1; version 3 retained V0–V7.”

5. **The two crashes differ from failed theorem evidence.** O1:54–57 retains V5 failure and V6 failures at N=96 and 128; O1:65–70 then records a format error. C2 replaces cancellation-prone `log(theta)` by `log1p` for the small theta increment, a justified numerical repair. O2:75–80 records overflow in V8 after V0–V7 output had passed. C3 changes the V8 acceptance calculation to logarithms. This distinction is preserved; neither crash is treated as a mathematical disproof.

6. **The first bad-cycle draft is unavailable.** N:405 says a line of plaquettes was initially used, an internal closure assertion stopped execution, and the file was corrected in place. No original artifact survives. The current C3 plane construction is correct, and its closure assertion remains. The history of the overwritten draft is an author statement, not a reproducible deposited failure.

7. **V7 tests a limited expectation.** Its actual predicate is `abs(R0[2048]−R0[1024])<1e-6`. The observed value is `8.535×10⁻¹⁰`; earlier doubling differences decrease approximately by four. This is consistent with `N⁻²`, but the predicate does not establish a rate theorem. Likewise, the Windows byte-identical rerun is an internal provenance claim in N:376 and S16:3,19; no second independent run artifact was inspected here.

The audit deliberately did not replay the four-minute multidimensional enumeration or scan more parameter values. Neither would resolve the remaining analytic or reporting qualifications. The two bounded controls above address the specific normalizations and decimal certificate instead.

## 7. Actual scope of `Villain.lean`

The head's file contains exactly these seven theorem declarations:

| Theorem | Statement actually formalized | Source lines |
|---|---|---|
| `sq_sub_one_ge` | Integer inequality `3(k−1)≤k²−1` for k≥1 | L:12–17 |
| `term_le` | One Gaussian term bounded by a geometric term | L:19–28 |
| `tail_le` | Every finite partial sum bounded by `e⁻ᵘ/(1−e⁻³ᵘ)` for u>0 | L:30–45 |
| `log_coth_le` | `log((1+x)/(1−x))≤2x/(1−x)` for 0≤x<1 | L:47–54 |
| `ratio_sandwich` | Algebraic ratio consequence **assuming** both positive partition sandwiches | L:56–71 |
| `cube_exp_antitone` | `M³e⁻ᶜᴹ≤N³e⁻ᶜᴺ` given 0<N≤M and 3≤cN | L:73–91 |
| `denom_antitone` | Monotonicity of the reciprocal denominator | L:93–99 |

The `tail_le` statement is about partial sums; passage to the infinite theta sum is not a declared theorem here. `ratio_sandwich` assumes `A_i≤Z_i≤A_i(1+E_i)` and never defines Villain Z, G, Θ, E, a torus, or a transfer operator. It therefore cannot be cited as verifying the physical partition sandwich. No theorem in this file performs the integer-cycle decomposition, either Poisson summation, the determinant product, the spatial lattice sum, the arsinh concavity argument, or continuum reconstruction.

The source contains actual tactic proofs and no `sorry` or `admit`. LA records the usual `propext`, `Classical.choice`, `Quot.sound` axiom lists for all seven declarations. LP:201 records Lean 4.19.0/Mathlib v4.19.0 and an exit-zero compiler run; LP:205–211 records statement pins. This audit inspected that source and record, but did not independently recompile the project. LP:9–12 explicitly distinguishes textual digest checking from compiler verification. N:408 accurately states the major formalization boundary. Treating the file as a proof of the whole proposition would exceed both its content and its stated scope.

## 8. External grounding and the continuum qualification

Primary source inspected: Göpfert and Mack, **DESY 81/036 (July 1981)**, [full preprint](https://bib-pubdb1.desy.de/record/397063/files/8108189.pdf), corresponding to the cited journal article, DOI [10.1007/BF01961240](https://doi.org/10.1007/BF01961240). Inspection covered introduction/results, Theorem 1, Corollary 2, Theorem 4, and Appendix A; it was not a rereading of the entire block-spin proof.

Theorem 1 concerns infinite-volume surface tension defined by rectangular Wilson loops, with a positive lower bound for sufficiently large β/a in its notation. Corollary 2 extends positivity to every strictly positive gauge coupling. Appendix A uses compact variables inside a finite region and a noncompact Gaussian heat bath outside; its boundary choice avoids the torus's global constraints. Theorem 4 concerns a specified cutoff field, noncoincident correlations measured in Debye-mass units, and the continuum scaling holding that mass fixed. Its β has length units, unlike the proposition's dimensionless β. Those hypotheses support the historical confinement statement, but do not directly prove this periodic fixed-γ proposition or its compact-Maxwell limit. [Preprint printed pp. 1–4,9–10,69–71; PDF pages 3–4,7,37–38.]

The finite-torus calculation here establishes `Z/(GΘ)→1` for each fixed γ and τ, with an explicit bound on the nonzero-monopole contribution. This is substantial evidence for the stated free compact calibration and establishes the partition-ratio consequence without importing a continuum theorem. It is not, by itself, a construction of all continuum observables or a proof of convergence of an entire quantum field theory. To promote the full field-theory assertion, specify the observable/measure embeddings and prove convergence with insertions, or cite a theorem with matching boundary conditions and scaling.

At finite N, nonzero monopole terms in (5) remain. Neither the formula nor the elementary sandwich proves that their spectral effect vanishes identically. The cleanest wording for N:369 and N:416 is:

> The limiting compact-Maxwell main term has lowest electric and magnetic flux energies `π/L_s` at γ=2π, while the lowest photon energy tends to `2π/L_s`. The rigorous finite-cutoff lower bound is the partition-ratio bound above.

This preserves the useful calibration while avoiding an unsupported exact-spectrum claim. It also prevents confusion with an infinite-volume mass gap: the finite-box free photon and flux scales vanish as the box grows, and the proposition supplies no uniform lower bound in that limit.

## 9. Narrow repair and acceptance boundary

The mathematical proposition can be retained with the following limited corrections:

1. Replace the inward-rounded example by outward bounds or the exact analytic expression. Preserve the old numbers in the change record rather than silently overwriting their provenance.
2. Correct N:376's predicate-history statement, explicitly preserving the V5 tolerance change, V1 extension, v1 failures, v2 overflow, and unavailable initial-cycle draft.
3. Replace “computed exactly” by “finite truncations, with the reported change-based tolerance”; retain the larger discrepancies and tolerances in the summary.
4. Qualify the free flux/photon energies and “true gap” as limiting/main-term quantities, and separate partition-function convergence from construction of a full continuum theory.
5. Use `H₂` for the chain-homology argument and say the reciprocal denominator decreases. Neither correction alters the inequality.
6. Keep the stated Lean boundary: seven elementary lemmas, with the model-dependent identification and remaining analytic arguments outside the formal proof.

No counterexample to Lemma G.12 or Proposition G.13 was found in the requested scope. The strongest supported result is an explicit, analytically justified, fixed-box compact-U(1) calibration along `β=N/γ`, including global flux sectors and a controlled monopole remainder. The remaining task toward Yang–Mills is not to remove these abelian qualifications by wording; it is to supply analogous model-dependent control for the nonabelian four-dimensional construction and its required limits.

### Audit artifacts

- `z4-villain.md`: this report.
- `z4-villain-source-manifest.json`: exact source hashes and version pins.
- `z4-villain-bounded-check.py`: independently written bounded controls.
- `z4-villain-bounded-check.txt`: fresh point and interval results.

These artifacts are collected in this directory. The specialist made no public changes; Director B4 assembled this deposit afterward.
