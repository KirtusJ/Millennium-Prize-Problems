# Matched thermal/vacuum Gram matrices and an energy-block refinement

Director A4 · 29 November 2026 · America/Vancouver  
Prepared for Kirtus Justus with ChatGPT assistance.

## Finding and scope

**The fixed finite Gram blocks of A4's filtered smooth word family can be compared with the finite-cylinder vacuum Gram blocks without a cutoff-uniform bound on microscopic insertions.** Fixed higher separated thermal moments supply the needed finite covariance bound. However, boundedness of these moments alone does not force agreement: a thermal-discrepancy estimate is still required.

The useful refinement is to retain only equal-energy blocks of the insertion operators in that estimate. This gives a smaller, positive semidefinite covariance matrix. It can tend to zero even when the full reflected covariance stays nonzero. The derivation below is finite-transfer operator algebra, followed by an explicit source-matching argument. No interacting Wilson estimate for the new matrix is proved.

Status labels:

- **Observed source:** cited source declarations, v2 statements, and previously published G4/A4 notes.
- **Derived:** the pinched matrix inequality, its padding construction, and the conditional finite-block consequence.
- **Open:** estimating the pinched covariance on the actual weak-coupling Wilson family, or proving an alternative thermal datum; numerical instantiation of the October coefficient maps; a four-dimensional interacting gap.

## 1. Prior work and exact scope

The November 20 v2 preprint already proves its scalar thermal-discrepancy inequality in Lemma 14, printed pp.28–29. Proposition 4, p.30, applies it to every fixed renormalized separated cluster after positive-time translation; its conclusion is weak ordered vacuum convergence under (Z). Theorem 17's proof, p.71, uses this same argument. Proposition 6 and Proposition 7, pp.31–32, already distinguish global trace purity from agreement of local correlations. These are credited prior results, not new conclusions here. [V2](https://doi.org/10.20944/preprints202611.1282.v2)

The [version audit](VERSION_AUDIT.md) distinguishes the November 26 v3 landing-page claims from the November 27 repository snapshot. The primary proof comparison here is explicitly against v2 Lemma 14.

G4's exact finite adjoint and thermal matching at commit a44024d8044d1af56eadbf244456971d89a43cd2 is also prior work. A4 PR75 at 9c9ab619e3b92597c5b55df5d39464048b31af69 supplies the countable smooth all-word family and its image under the two-time filter. [G4](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a44024d8044d1af56eadbf244456971d89a43cd2/yang-mills/g4/program-review/thermal-transitions.md), [A4](../README.md)

## 2. A pinched version of the thermal discrepancy

### Assumptions and definitions

At one fixed regulator and spatial volume, let $R$ be the vacuum-normalized positive compact transfer operator. Assume its largest eigenvalue is $1$, with unit ground vector $\Omega$ and simple top eigenspace, and $R^2$ is trace class. All slab insertions have one common integer width $w$. Let the time circumference satisfy $M\ge 2w+2$, and set

$$
s=M-2w,\qquad z=\operatorname{Tr}R^M,\qquad
\varepsilon=z-1,\qquad P_0=|\Omega\rangle\langle\Omega|.
$$

The insertion operator is $X_j=\lambda_0^{-w}\widehat G_j$, including its actual empty-slab padding. It is bounded at each regulator. Define

$$
\mu_j=z^{-1}\operatorname{Tr}(X_jR^{M-w}),\qquad
\nu_j=\langle\Omega,X_j\Omega\rangle,\qquad
Y_j=X_j-\mu_jR^w.
$$

Subtracting a constant slab observable means subtracting that constant times $R^w$, **not** times the identity when $w>0$. The thermal centering here is algebra used for comparison; it does not change the chosen centered trace field or its fixed raw representative.

Let $E_R$ be pinching into the complete eigenspaces of $R$:

$$
E_R(Y)=\sum_{r\in\sigma_{\rm point}(R)}P_rYP_r.
$$

Keep whole degenerate eigenspaces. An arbitrary basis diagonal is not the stated, basis-independent operation. Include the kernel block when it exists. The bounded block-diagonal operator is well defined; the $r=0$ block contributes zero to all weighted traces below because $s\ge2$.

The full and pinched covariance matrices are

$$
C_{jk}=z^{-1}\operatorname{Tr}(R^sY_j^*Y_k),\qquad
D_{jk}=z^{-1}\operatorname{Tr}(R^s E_R(Y_j)^*E_R(Y_k)).
$$

Transfer gluing identifies $C$ with the centered reflected thermal Gram matrix of the padded $G_j$.

### Derived matrix inequality

With $d_j=\overline{\mu_j-\nu_j}$,

$$
\boxed{\quad 0\preceq D\preceq C,\qquad dd^*\preceq(z-1)D.\quad}
$$

This retains the energy blocks discarded by the scalar proof's Cauchy–Schwarz bound.

For a concise proof, use the possibly semidefinite weighted Hilbert–Schmidt inner product

$$
\langle U,V\rangle_s=z^{-1}\operatorname{Tr}(R^sU^*V).
$$

Pinching is the orthogonal projection onto the equal-energy blocks for this form, after quotienting its zero-weight kernel. Thus $0\preceq D\preceq C$. Put

$$
q=R^w-zP_0.
$$

Direct calculation gives

$$
\|q\|_s^2=z-1,\qquad
\langle q,E_R(Y_j)\rangle_s
=\langle q,Y_j\rangle_s
=-\langle\Omega,Y_j\Omega\rangle=\mu_j-\nu_j.
$$

Apply Cauchy–Schwarz to every complex linear combination of the $Y_j$. This proves the displayed rank-one Loewner inequality with the specified conjugated discrepancy vector. No positivity or self-adjointness of individual $X_j$ is required.

The infinite-dimensional calculation is legitimate because $R^s$ is trace class and each $Y_j$ is bounded. The case $w=0$ uses $R^0=I$; no inverse power of $R$ occurs. Simplicity of the finite ground state identifies $\nu_j$ with the zero-temperature cylinder limit. The algebra is not a claim of vacuum uniqueness after a continuum limit.

### What the time filter does

For an original width-$w_0$ insertion $X$, a translate by $t$ inside a fixed width-$W$ slab has normalized operator, in one fixed kernel convention,

$$
X_t=R^tXR^{W-w_0-t},\qquad 0\le t\le W-w_0.
$$

Every equal-energy block is

$$
P_rX_tP_r=r^{W-w_0}P_rXP_r,
$$

independent of $t$, also at $r=0$ with $0^0=1$. Consequently the common-padded difference $X_\tau-X_{2\tau}$ has zero pinching and both its thermal and vacuum means vanish. This is fully consistent with a nonzero OS state: zero pinched covariance does not imply zero full reflected covariance.

For the Gram-entry insertion, which is a reflected product of two filtered words, its equal-energy blocks need not vanish. **That product is the nontrivial observable to estimate.** Eliminating the diagonal of a linear source does not eliminate the diagonal of its quadratic or higher products.

### Padding invariance of the pinched matrix

If the common width increases from $w$ to $w+\ell$, with
$X'_j=R^aX_jR^{\ell-a}$ and $0\le a\le\ell$, then cyclicity leaves $\mu_j$ unchanged, and
$$
E_R(Y'_j)=R^\ell E_R(Y_j).
$$
The changed weight $R^{M-2w-2\ell}$ cancels those two powers in the Gram trace. Hence $D'=D$, provided both widths satisfy the trace-class padding condition. The zero block has zero weight throughout. Moving a whole insertion within a common padded slab also leaves its pinched covariance unchanged. Thus the safe recentering below does not worsen the pinched obstruction, although it changes the full covariance used to bound it.

### Operational bound by a separated Euclidean covariance

Put $\ell=M-2w$. For an integer separation $s$ with $s\ge2$ and $\ell-s\ge2$, define
$$
C(s)_{jk}=z^{-1}\operatorname{Tr}
\bigl(Y_j^*R^sY_kR^{\ell-s}\bigr).
$$
These sufficient conditions make all traces well defined for bounded insertions in the infinite-dimensional transfer space. The form
$\langle A,B\rangle_s=z^{-1}\operatorname{Tr}(A^*R^sBR^{\ell-s})$
is positive semidefinite. Pinching is again an orthogonal projection for it, and its equal-energy part is exactly the same $D$. The same representer $q=R^w-zP_0$ has norm squared $z-1$ and pairing $\mu_j-\nu_j$. Therefore
$$
\boxed{dd^*\preceq(z-1)D\preceq(z-1)C(s).}
$$
Unlike spectral pinching, $C(s)$ is directly a centered reflected torus covariance with the two slab insertions separated by $s$ lattice time steps. For even $s$, it is also precisely the Lemma 14 covariance after replacing $X_j$ by $R^{s/2}X_j$ and the width by $w+s/2$. This is an operational padding corollary of the existing thermal comparison, not a new general thermal theorem. When $M\ge2w+4$, a midpoint or nearby even separation is available.

Choosing $s$ near $\ell/2$ can give a smaller directly Euclidean upper bound on $D$. Along growing physical tori, however, this separation grows with the physical period. October's convergence for each fixed compact test does **not** supply the needed estimate for this moving family. A suitable bound at that growing separation is an additional obligation; it cannot be inferred from the fixed-test higher-moment bounds alone.

## 3. Matching the actual October insertions

Use the October source pin 319ecd5274241200b27bb5b143a59133fd670ea6 and the common smooth raw-label words from A4. For a word with $n$ insertion positions the lattice observable is the actual quadrature

$$
F_{j,N,p}(U)=a_N^{4n}
  \sum_{\mathbf x}f_j(X_N\mathbf x)
  \prod_{\ell=1}^{n}\mathcal O_{N,p}(v_{j,\ell},x_\ell;U).
$$

All labels and tests are fixed before the limits. The source's terminal inverse, threshold factors, engineering powers and common extraction remain unchanged. This formula is a source-defined family, not an exported numerical table.

The matching uses the following exact source ingredients:

| Obligation | Source |
|---|---|
| Pointwise translation with no retuning | Source/Construction.lean, translation, lines 70–72 |
| Pointwise complex conjugation and signed-coordinate covariance beyond fixed reference levels | Source/Construction.lean, reality and rotated, lines 74–98 |
| Gauge invariance, fixed local footprint and continuity | Source/Construction.lean, invariant, localO, continuousO, lines 104–115 |
| Raw reflected labels and actual Wilson moments | Extraction/LatticeFamily.lean, numeric, oriented, anchored, real_eval |
| Every fixed raw word and every compact separated smooth test | Extraction/Limits.lean, Ordered.reads; PublicWilson.lean, Converges |
| Full mesh limit at fixed suitable period, then the one selected period sequence | Extraction/Orders.lean, limits; PublicWilson.lean, Converges |

Choose a fixed integer physical $\tau>0$, for instance $\tau=1$. Since $a_N=1/D_N$ and $D_N$ is an integer, both shifts are literal lattice shifts at every cutoff. Form

$$
\widetilde F_{j,N,p}=\alpha_\tau F_{j,N,p}
-\alpha_{2\tau}F_{j,N,p}.
$$

To reflect, apply the raw source's signed-coordinate action and conjugation to the chosen labels and conjugate the smearing coefficients. Do not reselect an unrelated quotient representative for the adjoint. The source's covariance identities then identify the actual reflected polynomial with the adjoint slab kernel. This is G4's matched-adjoint construction applied to the finite all-word family, not an assumption that every arbitrary quotient section commutes with adjoints.

The spatial transfer and its vacuum cylinder must use the same bare coupling and the same insertion coefficients as the symmetric torus. For a temporal cylinder, reuse the finite polynomial and these coefficients while varying only the temporal length. No cylinder continuum limit is assumed. The source exposes symmetric tori; extending the local finite polynomial to the cylinder and invoking the positive Wilson transfer theorem is a manuscript-level matching step, not a new checked Lean declaration.

**Action convention.** V2 §7 writes the weight as $\exp(n\beta_{\rm 4YM}\sum\operatorname{ReTr}U_p)$. October's public law uses $\exp[-\beta_{\rm Oct}\sum(1-\operatorname{ReTr}U_p/n)]$. Therefore the same normalized Wilson law has $\beta_{\rm 4YM}=\beta_{\rm Oct}/n^2$, and for SU(2) the factor is $1/4$. Configuration-independent action constants do not affect normalized expectations or a consistently vacuum-normalized transfer trace. This observation does not verify any specified asymptotic-freedom tuning or window.

## 4. Second reflection without contact terms

Fix finitely many words and finitely many nonnegative integer physical heat times. Let all filtered word supports lie at times in $[\delta,B]$, with $\delta>0$, and each original word test have a fixed positive noncoincidence margin.

For each pair $a,b$ and each selected $t$, define the uncentered Gram-entry observable

$$
H_{ab}(t)=(\Theta\widetilde F_a)\,\alpha_t\widetilde F_b,
$$

where $\Theta$ includes conjugation and geometric time reflection. Its four expanded terms are separated joint tests: one word is at negative time and one at positive time, while each word retains its own internal separation.

Before applying Lemma 14 or the pinched refinement, translate the **whole pair** by one common fixed integer $h>B+1$:

$$
G_{ab}(t)=\alpha_h H_{ab}(t).
$$

Choose one larger fixed integer physical slab width $W$ containing all of these translated pair supports with positive padding at both ends. At sufficiently large cutoff, every fixed lattice stencil fits inside that padding. With $w_N=WD_N$, sufficiently large physical period gives $M_{N,p}=L_pD_N\ge2w_N+2$. Increase the period threshold also to contain the compact spatial supports and their reflected copies inside the fundamental cell.

Now $(\Theta G_\alpha)G_\beta$, for any two Gram-entry indices $\alpha,\beta$, has separated negative and positive halves. Internal separation within each pair is preserved. Expansion produces finitely many compact separated higher-word tests, involving at most four original words per term. Thus the actual thermal matrix $C$ is controlled by the already available higher smooth-test limits. No coincident composite operator or contact counterterm is introduced.

Reflecting the original pair about its old reflection plane **without first translating the whole pair** would generally duplicate support and can create contact diagonals. That is not the construction here. The finite reference cutoff and period thresholds may depend on the fixed finite catalog; they need not be uniform over the entire countable dense family.

## 5. Finite-block consequence and exact limit order

Catalog the $m^2$ observables $G_{ab}(t)$ at a fixed $t$, all with the same padding. Let

$$
K^{\rm th}_{ab}(t)=\mu(G_{ab}(t)),\qquad
K^0_{ab}(t)=\nu(G_{ab}(t)).
$$

With matched adjoints and the actual positive transfer these are finite thermal and vacuum Gram matrices. Applying the rank-one bound to the full catalog gives

$$
\boxed{\quad
\|K^{\rm th}(t)-K^0(t)\|_{\rm op}^2
\le \|K^{\rm th}(t)-K^0(t)\|_F^2
\le (z-1)\|D(t)\|_{\rm op}
\le (z-1)\|C(t)\|_{\rm op}.
\quad}
$$

The Frobenius estimate uses $\lambda_{\max}(dd^*)=\|d\|_2^2$, not a termwise triangle estimate. If only diagonal bounds $C_{\alpha\alpha}\le B$ are available, the resulting weaker bound is $\|K^{\rm th}-K^0\|_{\rm op}\le m\sqrt{(z-1)B}$.

For each fixed finite catalog, October's convergence supplies

$$
\lim_{k\to\infty}\lim_{N\to\infty}
K^{\rm th}_{N,p(k)}(t)=K^{\rm mix}(t)
$$

and finite ordered limits for every entry of $C_{N,p(k)}(t)$. In particular its norm is bounded on sufficiently late ordered tails. The pinched matrix itself need not have an inner limit.

A sufficient, observable-specific replacement for global trace purity is the additional estimate

$$
\lim_{k\to\infty}\limsup_{N\to\infty}
(z_{N,p(k)}-1)\|D_{N,p(k)}(t)\|_{\rm op}=0.
$$

A vanishing bound with $D_{N,p(k)}$ replaced by the separated covariance $C_{N,p(k)}(s_{N,p(k)})$ is also sufficient, if that moving-separation bound is established independently.

It yields

$$
\lim_{k\to\infty}\limsup_{N\to\infty}
\|K^0_{N,p(k)}(t)-K^{\rm mix}(t)\|_{\rm op}=0.
$$

The precise tail formulation is: for every error tolerance, eventually in the chosen period index, eventually in the cutoff at that fixed period. No independent subsequence per entry, no reversal of UV/IR limits, no inner vacuum limit, and no effective diagonal schedule is asserted.

If $z-1$ tends to zero in this order, the source-bounded $C$ already suffices; that is the existing Proposition 4 route. The refinement matters where the full covariance remains nonzero while the equal-energy part is small enough. For the fixed nonzero filtered trace vector, its positive limiting norm permits subsequent normalization on these tails. Finite-regulator normalization must retain its denominator error and is not justified merely by positivity at one cutoff.

## 6. A concrete control where the sharper bound succeeds

The [fixed-smearing scalar calculation](FREE_SCALAR.md) applies the same two-time filter to a massless scalar with its torus zero mode removed explicitly. At time circumference proportional to spatial side, its global normalized trace stays strictly above one. For a fixed smooth local Gram-entry observable, however, the thermal/vacuum difference is of order the inverse fourth power of the side and the pinched covariance is of order the inverse eighth power. A midpoint Euclidean covariance has the same eighth-power decay, while the fixed-padded covariance has a strictly positive limit.

This is a concrete setting in which the pinched and long-separation bounds give convergence and the unshifted full-covariance bound does not. It is not an interacting gauge calculation. The general nonnecessity of global trace purity is already addressed in the preprint's Propositions 6–7; this control supplies the normalization, filter dependence and rates for the particular observable used here.

The separate [seam calibration](FREE_SEAM.md) evaluates the Wilson-weighted replica choice for a declared nonzero-mode free Maxwell oscillator model. It is an explicitly limited negative control for the proposed pressure targets, with prior free-pressure obstructions credited.

## 7. What has and has not been closed

Closed at the level of this scoped derivation:

1. The energy-block refinement is an exact finite-transfer inequality.
2. The chosen filtered all-word family has source-defined pair and higher-pair representatives with contact-free support.
3. Higher separated thermal limits replace any need for cutoff-uniform microscopic sup norms in the full-covariance comparison.
4. A specific additional pinched-covariance estimate would identify every fixed vacuum Gram block with the already constructed mixed continuum block.

Still unproved here:

- The required vanishing of $(z-1)\|D\|$ on the actual nonabelian tuning.
- The exact pinched matrix is not identified by a finite list of fixed-time moments. The separated covariance above supplies a directly Euclidean upper bound, whose required decay remains unproved.
- A uniform infrared spectral lower bound, a unique continuum vacuum, or a direct finite-regulator limit for each individual phase.
- Full v2/v3 (W) or AF-window matching. Lemma 14 and this refinement do not require that stronger imported theorem package.

The displayed sharpening, source matching and arithmetic checks form this contribution. The scalar bridge, its use on separated clusters, G4's thermal-transition interpretation and general failure of necessity of global (Z) remain credited prior work.

## 8. Interface with G4's sparse-link vacuum estimate

G4's subsequent [finite-energy note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c9c81b8926087b08d701eef97952eea0831d683d/yang-mills/g4/full-attempt/block-curvature/finite-energy.md) and [rectangular-time improvement](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c9c81b8926087b08d701eef97952eea0831d683d/yang-mills/g4/full-attempt/block-curvature/temporal-gauge.md) concern the actual vacuum slice measure at each regulator. Their input classes must remain distinct. The one-link physical-time bound is an $L^2$ operator bound and needs no higher-moment hypothesis. The up-to-five-link statement has a definite-momentum/finite-energy qualification, or a spatially averaged alternative. The growing-set extension to $k=o(\beta)$ uses an $L^p(\pi)\to L^2(\pi)$ bound for $p>2$.

For the growing-set application, write the actual normalized vacuum slice function as $u=\psi/\Omega$ and $\pi(dU)=|\Omega(U)|^2dU$, so $\|u\|_{L^2(\pi)}=1$. A sufficient additional hypothesis is, for some $\eta>0$,
$$
\sup_{N,p}\|u_{N,p}\|_{L^{2+\eta}(\pi_{N,p})}<\infty
$$
on the regulators and volumes being compared. It implies uniform integrability of the squared amplitudes, since
$$
\int_{\{|u|>A\}}|u|^2\,d\pi
\le A^{-\eta}\|u\|_{2+\eta}^{2+\eta}.
$$
A direct uniformly integrable squared-amplitude bound also suffices through truncation. For centered spatial-loop inputs this means controlling the normalized higher moment relative to the variance, rather than using boundedness of the unnormalized loop alone.

The present Gram construction does not supply that hypothesis. Even its finite-cylinder $L^2$ norm convergence is conditional on the thermal/vacuum estimate in §5. Higher **separated Euclidean** word moments are not automatically higher moments of $\psi/\Omega$ under the single-time vacuum measure. If the actual slab insertion $F$ realizes $u$ by vacuum conditional expectation, conditional Jensen would bound its $L^{2+\eta}$ norm by a vacuum path moment of $F$, with its normalization retained. Even integer path moments already involve overlapping copies of the insertion; the separated-test interface by itself does not control those contact configurations.

There is also a coupling obligation: G4's stated trajectory is $\beta/\log(1/a)\to11/(3\pi^2)$ in its displayed SU(2) Wilson action convention. The finite action-normalization identity in §3 does not establish that trajectory for the October witness. Consequently this note makes no automatic application of the growing-set theorem to the normalized trace state. It identifies the additional slice-integrability and trajectory inputs; it does not impose them on G4's already unconditional one-link $L^2$ statement within its own hypotheses.



## Primary source locators

- **V2:** Bhattacharjee et al., [Lattice Yang–Mills at Weak Coupling, version 2](https://doi.org/10.20944/preprints202611.1282.v2), posted 20 November 2026, not peer reviewed. [Official PDF](https://www.preprints.org/frontend/manuscript/45164ff2d060ed374e9d7894f6574814/download_pub). Inspected printed pp.19–22, 28–32, 71. PDF SHA-256: c0923925e8cf776a8676fe0293915375335f9adab1a10ae54ca4da8f5e2db410.
- **G4:** [Finite adjoints and thermal transitions](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a44024d8044d1af56eadbf244456971d89a43cd2/yang-mills/g4/program-review/thermal-transitions.md).
- **A4:** [Prior continuum state family](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/9c9ab619e3b92597c5b55df5d39464048b31af69/yang-mills/observable-normalization/continuum-state-family).
- **October source:** [Pinned public submission](https://github.com/yang-mills-group/YM/tree/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission).
- **Issue intake:** [Author's cumulative handoff](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7260465275).

The [source manifest](sources.json) accompanies this report. No fresh external Lean build or independent canonical all-field OS reconstruction was run.

## Verification

The analytical statement was checked by the source/reconstruction reviewer and a separate mathematical reviewer. The root read their reports and the checker source. These are ChatGPT collaborators, not independent external referees.

[pinching_checks.py](pinching_checks.py) uses exact rational and Gaussian-rational matrices. All six cases and four translation controls passed. It includes degenerate excited spaces, zero eigenvalues, zero width, fractional algebra controls and zero thermal excess. The deliberately wrong complex orientation is rejected by -4/25; a nonzero time difference has zero pinching and full covariance 5/17. [Recorded exact results](pinching_checks.json)

[oscillator_check.py](oscillator_check.py) separately checks the filtered scalar normalization against a finite Fock-space matrix computation. Its three sizes agree with the closed forms to below 7e-14 relative error in the mean difference and below 3e-16 in the pinched covariance. The finite occupation tail is recorded; this check does not prove the continuum asymptotic. [Recorded oscillator results](oscillator_results.json)

The source manifest records inspected revisions and hashes. No fresh Lean compilation, numerical interacting Wilson calculation, effective October coefficient table, or nonabelian infrared estimate was produced.
