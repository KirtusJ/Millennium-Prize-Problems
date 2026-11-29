# Audit of G4's Wilson fibre pressure, vacuum overlap and polynomial action

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Reviewer:** B4 internal child `/root/a4_response_continuation`; not an external director or independent model family.  
**Date:** 29 November 2026.  
**Disposition:** Pass for the stated analytical results at the pinned sources below. No required mathematical correction was found. In particular, the actual zero-temperature Wilson slice law has the stated uniform plaquette upper bound and the bare straight-link lift has the sharp overlap exponent. These are concentration and approximation results; they do not prove contraction on the centered physical transfer space.

## 1. Sources, exact scope and assumptions

The following complete mathematical files were read at commit **`137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e`**, under `yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/`:

| File | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `fibres.md` | 9,414 | `146d36e962002167cdb75603532baf046b99ec71` | `6a1674bbe7e7cf7fba519c03f15e491d52ea0437c8406817da62c45f30025108` |
| `pressure.md` | 9,102 | `ec1f47795736a0482ba46674c0146ded0d836f4f` | `3e7ea7e9db0675b7ba93a0bfe2c996d7a807797c3b1f65c30fc0159579740bb8` |
| `polynomial.md` | 5,814 | `0ba7fb33a7b70fc75e049468ecd8db23f728f782` | `78ba96751cae3f6a71085a5336fb7d49fed8e4b3fc8b075c6727914e1cb6208f` |
| `README.md` | 4,510 | `cff3f3468de06ac8597c776a8433b36866eff37c` | `75c2e627d44a9ea0a8649a93c04fe841e0e033cc0cffdd72c51d7cf60d2dcc6c` |

The prerequisite [B4 closed-link chessboard manuscript](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/792beaffb1d053b7e89baadbec2d68b337fcf82e/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/stability-response/closed-link-chessboard.md) was also read completely: 11,570 bytes, Git blob `014876b4429e01956d8624bb90868b2e366515b1`, SHA-256 `ca398715a13eb0e0328af8eb9d3153dd0c3bbc0c2b3ceaff26ce68794ec29ff1`. The short cited ref was resolved to the complete commit `792beaffb1d053b7e89baadbec2d68b337fcf82e`.

The external primary reading was bounded to [Biskup, arXiv:math-ph/0610025v2, section 5.3](https://arxiv.org/html/math-ph/0610025v2#S5.SS3): closed-block setup, Theorem 5.2, equations (5.34)–(5.35), and the proof through the coordinate iteration. No full-paper read is claimed. The cited Chatterjee, Faria da Veiga–O'Carroll, Lüscher, representation-expansion and simulation papers were not opened; no result unique to those references is certified here. The self-contained positive-transfer factorization in the supplied manuscript was checked directly.

The group and its faithful finite-dimensional unitary action representation are fixed. Constants may depend on them and on fixed temperature-ratio parameters, but not on the even spatial side $N\ge4$. The plaquette action is $X(g)=1-\operatorname{ReTr}R(g)/\dim R$. Faithfulness gives a unique minimum at the identity and a nondegenerate quadratic part in the Lie algebra. The zero-temperature limit is taken at each fixed finite spatial lattice and coupling before the subsequent uniform large-coupling statement. This order is material.

The README's separate high-spin, rational-interpolation, susceptibility, runtime and formal-build claims were encountered only as coordination summaries and are outside this audit. No linked scientific scripts, numerical controls, pilot/production arrays, formal files, build receipts or external-model prompts were opened or run. Exact source snapshots and identity receipts accompany this report. Same-model-family analytical agreement is not external or formal certification.

## 2. The independent plaquette selection is valid

The nonabelian selection argument in [pressure.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/pressure.md) was checked without assuming a torus product identity for based plaquette holonomies.

At the inductive step, fix the nonseam axial links temporarily and gauge them to identity. Each transformed transverse link and each remaining axial seam link is a left/right translate of its own distinct original Haar variable. They remain jointly independent Haar conditional on the fixed axial variables. For a transverse edge column, the $K-1$ successive ratios of its $K$ link variables, together with its bottom variable, are an invertible triangular Haar coordinate system. The ratios are independent of the bottom slice.

Next condition on the whole transverse configuration. A seam face associated with a bottom spanning-tree edge contains the seam variable at its child once, with the seam variable at its parent and all transverse factors already specified. Given the root seam variable, triangular traversal of the tree therefore replaces each child seam variable by a Haar translate or inverse translate. These $V_0-1$ faces are independent Haar conditional on the transverse links. Finally apply the inductive plaquette selection within the bottom slice. The seam independence is conditional on all transverse links, and the nonseam ratios are independent of the bottom slice, so the three selected families have the required joint independent class laws.

Returning to the original unfixed variables may conjugate the based holonomies. The class functions are unchanged, which is exactly the independence statement needed for the action integral. The proof does not claim independence of all original based group-valued plaquettes.

The number selected is
$$
(K-1)(s-1)V_0+(V_0-1)+[(s-2)V_0+1-(s-1)]
=(s-1)V+1-s=b-s.
$$
The induction starts with no selected plaquettes on a circle, where $b-s=0$. Global holonomies remain free. Leaving those $s$ cycles untreated is what permits the argument on the torus.

## 3. The two-temperature pressure bound has uniform volume constants

The one-plaquette Haar integral obeys $z(t)\le C t^{-d/2}$ for $t\ge1$. This follows from the nondegenerate minimum, compactness away from it, and the Haar volume of a small identity ball. Dropping all unselected nonnegative actions gives
$$
Z(c\beta)\le z(c\beta)^{b-s}
\le [C_c\beta^{-d/2}]^{b-s}.
$$
The lower bound uses a spanning tree of the entire spacetime graph. After fixing its links to identity, the $b$ chord variables remain independent Haar. Restrict each chord to a radius $c'/\sqrt\beta$ ball. Every elementary plaquette still contains only four edge factors, each identity or in that ball; the length of the spanning-tree paths used in the gauge transformation does not enter this local bound. Consequently every plaquette action is at most $C/\beta$, uniformly in the graph size, and
$$
Z(\beta)\ge e^{-CV}[c_G\beta^{-d/2}]^b.
$$
Since $b/V=(s-1)+1/V$ is bounded, taking the $V$th root of the ratio leaves a constant independent of all side lengths and only the residual power
$$
[Z(c\beta)/Z(\beta)]^{1/V}\le C_c\beta^{sd/(2V)}.
$$
Both partition functions are on the same torus. The comparison uses no gap, infrared estimate, Gaussian approximation or change of the volume between couplings.

## 4. Reflection step, marked faces and the vacuum limit

The prerequisite B4 midpoint encoding correctly removes inversion of a reflected normal link on every even periodic coordinate. Site reflection positivity follows by conditioning tangent links on both torus interfaces. The proof uses neither independence of neighboring closed blocks nor an independent copy of their common boundary links.

Biskup's Theorem 5.2 supplies the mixed-function chessboard inequality for distinct closed blocks. Its one-dimensional argument allows any even block count, and its coordinate iteration allows the unequal rectangular counts used here. These features were checked in the primary text; a power-of-two restriction is not needed.

Assigning each marked plaquette to its minimal-corner cube leaves at most one face of each orientation in a seed function. Under reflected dissemination, any face of that orientation occurs at most $2^{s-2}$ times: there are two choices in each transverse coordinate. Thus the product of reflected seed insertions is bounded by the full action tilt with coefficient $2^{s-2}\alpha$. The condition $0<\alpha<2^{2-s}$ ensures that the resulting coupling ratio remains positive. Applying the pressure comparison and multiplying over occupied cubes proves the displayed joint exponential moment bound. Replacing the number of occupied cubes by $|P|$ is valid after taking the constant at least one.

At fixed $N,\beta$ and any fixed finite marked set, take even temporal circumference $K\to\infty$. The finite-volume positive transfer has its simple vacuum, so the required bounded finite-lattice observables converge to that vacuum law. The factor $\beta^{sd/(2V)}$ then tends to one. This proves, in four dimensions,
$$
\mathbb E_{\nu_f}\exp\!\left(\alpha\beta\sum_{p\in P}X_p\right)
\le C_\alpha^{|P|},\qquad 0<\alpha<1/4,
$$
uniformly over even spatial sizes and $\beta\ge2$, with a fixed constant for each fixed allowed $\alpha$. In particular $\mathbb E_{\nu_f}X_p\le C/\beta$ uniformly. This conclusion does not require a uniform rate of convergence in $K$; the limiting inequality is first established separately at every finite $N,\beta$.

The lower mean bound also passes. The one-link conditional density ceiling is $C(1+\beta)^{d/2}$ relative to Haar. A plaquette is a Haar translate, possibly with inversion, of any one of its links when the others are fixed. Its sublevel Haar volume below $c/\beta$ is at most $C'(c/\beta)^{d/2}$. Choosing the fixed $c$ small makes its conditional probability at most $1/2$, and hence gives $\mathbb EX_p\ge c/(2\beta)$. The constants remain uniform when the one-link domination passes to the slice vacuum.

The three-dimensional union-bound application also has the advertised exponent. At $\beta=4N/\gamma$ and threshold $A\gamma\log N/N$, the single-plaquette estimate is $O(N^{-4\alpha A})$. There are $O(N^3)$ plaquettes at fixed aspect ratio. Choosing $\alpha<1/2$ sufficiently close to $1/2$ gives decay for each $A>3/2$. This is polynomial decay at the shrinking threshold, not exponential decay in $N$.

## 5. Exact subdivision coordinates and the conditional-density ceiling

The subdivision in [fibres.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/fibres.md) introduces $2V_0$ new loop variables and $V_0$ frame variables at a stage with $V_0$ old vertices. The inverse formulas recover every new edge, so this is an invertible Haar coordinate change. Conditional on the old links, all loop and frame coordinates are independent Haar under the reference law.

There are successive old vertex counts $(1,2,4)(N/2)^3$. Consequently
$$
r=2(1+2+4)(N/2)^3=7N^3/4
$$
new loops and $7(N/2)^3$ frames are introduced. Their sum equals the number of new raw edges, and the loop count equals the difference of connected-graph cycle ranks. No new global holonomy is artificially removed.

Each retained loop is a final-unit rectangle of area at most two. For unitary representation matrices, the triangle inequality and then Cauchy–Schwarz give $X(Y)\le l\sum_{p\subset Y}X_p$, with $l\le2$. At one stage and fixed transverse orientation the lower-half rectangles have disjoint interiors. An elementary plaquette can be used only when one of its two axes is subdivided, hence at most twice overall. Therefore
$$
S_Y=\sum_{j=1}^rX(Y_j)\le4\sum_{p\in P}X_p,
\qquad |P|\le2r.
$$

The raw one-link ceiling was checked from the bounded Hessian of its six-staple potential. At a maximum the gradient vanishes, and a radius $c/\sqrt{1+\beta}$ ball contributes a fixed fraction of the maximum exponential value times its Haar volume. This gives $M_0=C_G(1+\beta)^{d/2}$ in every exterior. Domination survives averaging over missing variables and weak passage to the zero-temperature slice law; testing continuous nonnegative functions and then disintegrating on the compact configuration space justifies the conditional version.

An intermediate retained edge is a product along a chain disjoint from the chains representing other retained edges. Varying one microscopic pivot while conditioning the rest makes this product a Haar translate of that pivot. Thus the same ceiling holds for a retained edge conditioned on all other retained edges. In the ordered new-loop construction, the next middle transverse edge occurs in neither the old-edge data, the frame data, nor the earlier loop variables. The ceiling can therefore be applied after averaging unspecified edges, with no illegal conditioning on that pivot's value.

Gauge transformations supported at new vertices independently right-translate the frames $A_x$ while preserving every old link and every loop $Y$. The physical law is invariant under these transformations. Its conditional frame law given old links and loops is consequently product Haar. The frame variables add no density factor. Chaining the loop ceilings through all three stages proves
$$
w_*\le M_0^r\quad\text{almost everywhere}.
$$

## 6. Sharp overlap, entropy and what the lost vacuum means

Under the law with the exact coarse marginal and Haar fibres, the $r$ loop coordinates are independent Haar. Using $-tS_Y$ in the entropy variational inequality gives
$$
D\ge-t\,\mathbb E_{\nu_f}S_Y-r\log z(t).
$$
The sharp plaquette mean bound permits $t=\beta$ and yields
$$
D\ge r[(d/2)\log\beta-C].
$$
The conditional-density ceiling gives the matching upper bound
$$
D\le\log\|w_*\|_\infty\le r\log M_0
\le r[(d/2)\log\beta+C].
$$
The same two-sided leading estimate follows for $\log\|w_*\|_\infty/r$. The earlier $O(\log\log\beta)$ estimate in `fibres.md` is a valid weaker consequence of its rough mean bound; `pressure.md` improves it rather than contradicting it.

The joint exponential moment with $\alpha=1/8$, combined with $S_Y\le4\sum_PX_p$, gives $\mathbb E_{\nu_f}e^{\beta S_Y/32}\le C^{2r}$. For every unit coarse vector, the negative exponential moment under its bare lift is $z(\beta/32)^r$, independent of the coarse vector. Exponentially weighted Cauchy–Schwarz therefore yields
$$
\|J_1^*\Omega_f\|\le[C'\beta^{-d/4}]^r.
$$
For the lower bound choose the coarse vector equal to the square root of the actual fine vacuum marginal. Since $w_*\le M_0^r$ and its conditional mean is one,
$$
\mathbb E[\sqrt{w_*}\mid B]\ge M_0^{-r/2}.
$$
Integrating against that marginal gives $\|J_1^*\Omega_f\|\ge M_0^{-r/2}$. Together these prove exactly
$$
\log\|J_1^*\Omega_f\|=-(d/4)r\log\beta+O(r),
$$
with the per-cycle error uniform in even $N\ge4$. The squared norm is the best squared fidelity with the entire bare lifted coarse subspace; the logarithm displayed here is for the unsquared norm.

The generalized lift bound also passes: the exponential-event estimate is uniform over every unit coarse vector and multiplying by a fibre density bounded by $M$ costs at most $M$. Splitting the overlap across the concentration event gives the stated two terms. If $\limsup\log M/(r\log\beta)<d/2$, a threshold power strictly between that cost exponent and one makes both terms vanish. Testing the transfer comparison on the true vacuum then gives a norm-error lower bound tending to one. This does not require the comparison contraction to be self-adjoint: its matrix element is bounded in absolute value by the squared projected-vacuum norm.

For a fixed independently chosen coarse vacuum density, conditional Cauchy–Schwarz bounds its best lifted overlap by the Hellinger affinity with the actual fine vacuum marginal. The lift $w_*$ attains it. Matching fibres alone therefore cannot repair a mismatched coarse marginal. None of these overlap or entropy statements determines a centered excitation rate or excludes a positive physical gap.

## 7. Positive polynomial approximation and its spectral scope

In [polynomial.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/polynomial.md), the ratio of $p_m(x)$ to $e^{\beta x/2}$ is the lower Poisson probability with mean $(\beta/2)(1+x)\le\beta$. Hence it lies between $1-\delta_m$ and one uniformly over the group. The positive character expansion of $1+x$, its powers, and $W_m=p_m^2$ gives positive-type central functions. Gauge projection commutes with the central temporal convolution and the gauge-invariant spatial factors, so their sandwich is positive semidefinite. Its kernel is strictly positive because $p_m>0$ everywhere. Nonzero eigenvectors are physical and the top eigenvalue is simple.

The endpoint degree count is correct: four spatial half-plaquettes contribute at most $4m$, and the one temporal full plaquette contributes $2m$. Thus the image lies in a finite product representation space of degree at most $6m$ per link. For fundamental SU(2), this means $2j\le6m$; the representation dimension is $2j+1$. It does not imply a dimension bound polynomial in the number of spatial links.

There are $2E$ spatial half factors and $2E$ factors inside the temporal full plaquettes in one slab. This gives the pointwise ratio $(1-\delta_m)^{4E}$. Entrywise domination implies
$$
|(T-T_m)f|\le\tau T|f|,
\qquad \|T-T_m\|\le\tau\lambda_0(T),
$$
without requiring $T-T_m$ to be positive semidefinite. The eigenvalue and normalized-ratio estimates follow by min–max and the lower bound $\lambda_0(T_m)\ge(1-\tau)\lambda_0(T)$.

The energy conclusion is stated with the correct scope. If $\tau=o(a)$, bounded physical-energy subsequences have normalized transfer eigenvalues $1-O(a)$, so their logarithmic energies differ by $o(1)$. A bounded-energy subsequence in either approximation is also bounded in the other. This proves equality of the liminf of each fixed ordered excitation, including the case where both liminfs are infinite. It does not give a uniform absolute logarithmic-energy error at arbitrary eigenvalues approaching zero. No such stronger statement is needed or asserted in this file.

On the full torus the corresponding exponent is $4EK$. The stated likelihood-ratio bound implies its conservative total-variation bound. The Poisson Chernoff exponent is correct for $m+1>\beta$. For $\beta=O(\log N)$ and $EK=O(N^4)$, a sufficiently large fixed multiple of $\log N$ gives any specified inverse-power accuracy; letting $m/\log N\to\infty$ gives faster decay than every fixed inverse power. The observable consequence applies to sequences with polynomially bounded supremum norm, as follows from the preceding oscillation bound. Arbitrary unbounded insertions still need separate moment control, which the manuscript explicitly reserves.

## 8. Use in the next research step

The audited input available for B4's next argument is the **actual isotropic Wilson vacuum** bound $\mathbb EX_p\le C/\beta$, uniform over the stated spatial sizes and couplings, together with its marked-plaquette exponential-moment version. The sharp overlap and entropy costs identify why a bare straight-link interpolation fails even on the vacuum. The polynomial action permits controlled growing representation spaces while preserving positivity and locality of the finite model.

These results supply no uniform decay estimate for collective low-representation states, no susceptibility bound at a prescribed isotropic coupling, no proof that a one-time coarse marginal matches an independent coarse Wilson vacuum, and no nontrivial continuum theory. Derivatives under an anisotropic coupling and any subsequent variance floor or spectral response argument require their own proof. The present review neither assumes those later statements nor uses them to validate the pressure estimate.
