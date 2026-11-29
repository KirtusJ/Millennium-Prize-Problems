# Review of the actual-Wilson vacuum-moment descent and current bound

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver; calculations on 29 November UTC. Scoped review of G4's deposit at **cc9348b84fe28ff514a2465d8d50e5d6781836ba**. B4's reviewing agent and supervisor share a ChatGPT model family. This is internal mathematical review, not an external referee report, formal verification or independent experimental validation.

## Disposition

**The side-ten $g/1024$ descent, including the charge of twice its raw temporal-score variance, and the stated finite-cutoff physical-transfer lower bound are supported by the pinned proof and the bounded exact replays performed here. No substantive mathematical correction was identified in these claims.**

The result concerns one specified retained shape polynomial at one spatial cutoff and the stated coupling. Its conditional estimates are uniform over the exterior configurations used in the disintegration. They are not an operator bound for the full pointwise temporal-score covariance, a comparison uniform over the entire retained source space, or a uniform refinement/mass-gap result. The source explicitly preserves these distinctions and supplies a conditional all-source interface whose hypotheses remain open.

The finite moment-hierarchy convergence argument is also sound at fixed finite spatial size under the full collection of stated linkwise identities. It is a characterization with no effective degree or time-window bound, and the full matched-coupling $g/128$ sign remains unresolved.

## Sources actually read

At the pinned commit, the following were read in full:

- [`vacuum-moments/README.md`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cc9348b84fe28ff514a2465d8d50e5d6781836ba/yang-mills/joint-refinement/tree-coarse-decorrelation/vacuum-moments/README.md).
- [`vacuum-moments/moment-hierarchy.md`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cc9348b84fe28ff514a2465d8d50e5d6781836ba/yang-mills/joint-refinement/tree-coarse-decorrelation/vacuum-moments/moment-hierarchy.md).
- [`vacuum-moments/spherical-polynomials.md`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cc9348b84fe28ff514a2465d8d50e5d6781836ba/yang-mills/joint-refinement/tree-coarse-decorrelation/vacuum-moments/spherical-polynomials.md).
- `shape-trial/README.md` and `finite-time-residual/README.md`, including the source/mark normalization and the two transported temporal branches.
- `vacuum-moments/haar_words.py`, `colour_budget.py`, `tilted_cap.py`, `checks.py`, `checks.json`, and `Moments.lean`.

The earlier `one-step-current.md` and `temporal-score.md` at `f69e3d5615ece4087805bf49731f71b1f7ff2346` had already been read in full in the preceding task. The pertinent current identities were rederived below, rather than assumed from their prior disposition. The lengthy PCP `receipts.json` was only partially inspected; this review does not claim to have reread every helper response. No external citations were treated as a substitute for the displayed finite-dimensional arguments.

## 1. Source, metric, and exact marked-branch normalization

The source is
$g=|A(0)|^2-|A(2\hat z)|^2$, where each $A$ is the twice-averaged transported imaginary $xy$-plaquette vector at $r=2$. Each of its 64 ordered paths has weight $\alpha=1/64$. The source has 156 active spatial links. It is real, invariant and retained; translation symmetry centers its difference. All link metrics are unit-round $S^3$, so the Haar coordinate eigenvalue is 3 and Ricci curvature is $2G$.

Let $V=\nabla f$, $L=-\operatorname{div}_\nu\nabla$, and $\nu=\Omega^2dx$. In the common temporal frame a marked drift is

$$
 D_\pm f=\Delta f+2\nabla\log W\cdot\nabla f
          +2\beta\nabla f\cdot\widetilde Y_\pm.
$$

The vacuum equation gives
$\nabla\log\Omega=\nabla\log W+\beta P_x\mathbb E[\widetilde Y\mid X=x]$. Thus each branch has conditional mean $-Lf$, and its conditional variance is **four** times the one-bond raw-score variance. The two vacuum branches are independent given the central slice, with the temporal transports retained in their laws. Consequently

$$
 M_f=(D_+f+D_-f)/2,
 \qquad
 \mathbb E M_f^2=\|Lf\|_\nu^2+2I_f. \tag{R1}
$$

This confirms the factor of two in the variance charge. Replacing the raw transported score by the orbit-effective score would change this identity; the note correctly does not make that substitution.

Given both adjacent slices, their temporal transporters, and the rest of the central slice, $M_f$ is the ordinary conditional generator
$\Delta f+\beta\nabla S\cdot\nabla f$. The two factors of the spatial half-weight give the full spatial Wilson drift, while averaging the two marked temporal drifts leaves one ordinary contribution from each neighboring temporal face. The conditional law is an actual Wilson Gibbs law. No estimate of thermal occupation or replacement of the vacuum by a periodic sample enters this step.

## 2. The block Bochner estimate and the coefficient $18\beta$

For the invariant orthonormal link fields $X_i$, let $h_j=X_jg$. Their commutator normalization on unit $SU(2)$ makes

$$
 \sum_{i,j}|X_i h_j|^2
 =\|\nabla^2g\|_{\rm HS}^2+2|\nabla g|^2.
$$

The antisymmetric connection contribution is orthogonal to the symmetric Hessian; its squared sum is exactly the Ricci term. Integrated weighted Bochner therefore gives

$$
 \mathbb E_\mu M_g^2
 =\sum_{i,j}\mathbb E_\mu|X_i h_j|^2
   -\beta\mathbb E_\mu\operatorname{Hess}S(\nabla g,\nabla g). \tag{R2}
$$

The curvature count is correct. A spatial plaquette contributes at most four times the sum of the squared speeds of its moving edges; an active link belongs to four such plaquettes, giving 16. Each of its two temporal faces contains only one moving central spatial link after the exterior is fixed, giving one per face rather than four. Hence the absolute Hessian bound for the conditional action is $18G$. The sign in (R2) is also correct: the density is proportional to $e^{\beta S}$, so the Bochner curvature term is $-\beta\operatorname{Hess}S$.

## 3. Single-link polynomial bounds and the six-colour budget

The one-link conditional law has a linear quaternion tilt of strength $k\le6\beta$. The angular/radial decomposition in `spherical-polynomials.md` includes complete polynomial sectors of ambient degree at most d, not only a single highest-degree harmonic. This is important because centering and differentiation may create cancellations across degrees.

The stated energy matrices check out directly. With $s=(1-t)/2$, $\Gamma(s,s)=s(1-s)$, and a sector-m basis proportional to
$2^m s^{i+m/2}(1-s)^{m/2}Y_m$, radial differentiation gives the coefficients $a_i=-(2i+m)$, $b_i=2(i+m)$, and the angular term contributes $m(m+1)$. These yield exactly the three moment terms used in `tilted_cap.py`. Different angular sectors remain orthogonal under the axisymmetric tilt.

The interval certificates have the appropriate directions. The Taylor polynomial is a lower approximation to the positive shifted exponential with relative loss at most $10^{-3}$. Across an interval of width h, the unshifted weights have ratio bounded by $e^{\pm h/2}$. Since $1-h\le e^{-h}$, the certificate factor
$(1-h)(1-10^{-3})$ is conservative for both the upper energy-to-norm comparison and the normalized lower energy comparison. The full degree-d upper comparison can be applied to $p-\mathbb E_kp$, giving the claimed variance bound. The degree-two lower comparison retains all nonconstant radial and angular directions and therefore covers the complete terminal-link polynomial, including its linear part.

For the colour estimate, conditioning on the other links makes links of a colour independent tilted spheres. The conditional product decomposition by exact coordinate subsets is legitimate. In the energy of a derivative in coordinate e, two contributing subsets R and S remain orthogonal whenever they differ: since both contain e, they differ on another centered coordinate. Derivatives in e preserve that centering. Thus the budget is
$\max_R\sum_{e\in R}C_{d_e(R)}$, with the maximum multiplicity allowed to come from a different containing word for each e. The code implements this componentwise maximum; it does not incorrectly choose one common maximizing word.

A Lie derivative preserves ambient link degree and support. The differentiated trace words therefore obey the same multiplicity ceilings as the words retained for that link. Choosing the best parity partition separately for each gradient component and direction is valid: each choice independently bounds that component's energy, and the choices depend only on the finite graph. No probabilistic independence between different colour decompositions is assumed.

The exact trace normalization is also consistent: for unit plaquette quaternions u,v,
$2\operatorname{Im}u\cdot\operatorname{Im}v=\operatorname{Sc}(uv^{-1})-\operatorname{Sc}(uv)$. Hence the code correctly expands $2\cdot64^2g$ in integer trace words.

The bounded replay reproduced the 5,231 words, 156 active links, degree ceiling 128, and both budgets:

$$
 \sum_{i,j}\mathbb E|X_i h_j|^2
 \le1837\,B_g\quad(6\beta\le21),
 \qquad
 \le245.31\,B_g\quad(6\beta\le2).
$$

Combining with (R1)--(R2) proves

$$
 \boxed{\quad A_g+2I_g\le(1837+18\beta)B_g.\quad} \tag{R3}
$$

The uniformity here is over the exterior configurations at this fixed graph and for this specified polynomial. It is not uniformity over all retained sources or pointwise tangent vectors.

## 4. Terminal-link lower energy and the absolute margin

The terminal links are absent from every transport path and belong to exactly one affected plaquette of exactly one anchor. Their conditional source restriction has degree at most two, with a common Haar isometry of the moving quaternion and one or two proper adjoint rotations. Thus the conditional one-link energy floor applies to the full polynomial.

For a symmetric 4-by-4 matrix Q, Haar energy on $S^3$ is

$$
 D_0(u^TQu)=\frac23\|Q-\operatorname{tr}(Q)I/4\|_{\rm HS}^2.
$$

This follows from the fourth moment and the degree-two eigenvalue 8. The linear part is orthogonal to the traceless quadratic part in Haar energy, so it cannot cancel the lower bound. One path gives eigenvalues $\alpha^2(0,1,1,1)$, yielding $\alpha^4/2$. For two paths, $O_1+O_2$ has squared singular values $4,v,v$, $0\le v\le4$; adjoining the zero quaternion-real direction gives squared traceless norm $8+(v-2)^2$, and energy at least $16\alpha^4/3$.

The exact incidence replay confirms eight one-path and twelve two-path terminal links at $r=2$. Summing their separate conditional energy contributions needs no independence between those links. Therefore

$$
 B_g\ge\frac{8(1/2)+12(16/3)}{1100\cdot64^4}
 =\frac{68}{1100\cdot64^4}
 =\frac{17}{4613734400}. \tag{R4}
$$

At the literal matched value $\beta=3493705679/10^9$,

$$
 R=1837+18\beta=\frac{949943351111}{500000000}
 =1899.886702222<1900,
 \qquad6\beta<21.
$$

For $b(c)=\|g-cLg\|^2$, direct expansion and (R3) give

$$
 b(c)+2c^2I_g\le b(0)-c(2-cR)B_g. \tag{R5}
$$

In particular, at $c=1/1024$, the guaranteed gain is at least

$$
 \frac{1258963031113}{2418925581107200000000000}
 >5.0\times10^{-13}.
$$

The same calculation gives strict descent for $0<c\le1/950$, since the strict inequality $R<1900$ includes the stated endpoint. For $0\le\beta\le1/3$, the weak cap gives $R\le251.31<256$, and the $g/128$ margin is at least
$7973/20615843020800>3.8\times10^{-10}$. All these scalar comparisons were independently recomputed with exact fractions. They are in the original source normalization, not divided by $\|g\|^2$.

## 5. Physical-transfer current: factors, signs and limits

For the aligned stationary endpoint density p and $V=\nabla f$, define the two divergences as in the note. With
$z=\beta V(X)\cdot(\widetilde Y-\mathbb E[\widetilde Y\mid X])$, direct differentiation gives

$$
 b_x=Lf(X)-z,
 \qquad\mathbb E b_x^2=A_f+I_f.
$$

Double integration by parts gives

$$
 \mathbb E b_xb_y
 =-\beta\sum_{e,i}\langle V_e^i,S_{\rm lift}V_e^i\rangle.
$$

The operator on the individual ambient components is the **unprojected common temporal-gauge lift**, which is a positive contraction after the vacuum Doob transform. On invariant observables it agrees with the physical transfer. Using a distinct symbol for this component operator would make the notation clearer, but the note explicitly specifies the correct interpretation. Inserting a gauge projector on the separate components would not justify the same identity.

Consequently the antisymmetric current has cost

$$
 \frac12\mathbb EJ^2
 =A_f+I_f+\beta\sum_{e,i}\langle V_e^i,S_{\rm lift}V_e^i\rangle
 \le(R+\beta)B_f, \tag{R6}
$$

whenever the proved block estimate $A_f+2I_f\le RB_f$ applies. In this numerical claim $f=g$; the coefficient 1837 is not asserted for arbitrary smooth f.

The divergence identity yields
$\langle w,Lf\rangle=\tfrac12\mathbb E[(w(X)-w(Y))J]$. Cauchy--Schwarz therefore gives
$\langle w,Lf\rangle^2\le\mathcal E_1(w)\tfrac12\mathbb EJ^2$. Taking $w=f$, dividing by the strictly positive $B_f$, and using positivity of the transfer to obtain $\mathcal E_k\ge\mathcal E_1$, proves the stated

$$
 \mathcal E_k(g)\ge\frac{B_g}{R+\beta}
 \ge\frac{1328125}{686069661267099648}
 >1.9\times10^{-12},\qquad k\ge1. \tag{R7}
$$

The inverse-form bound follows by duality and the scalar estimate
$(1-s^k)^{-1}\le1+[k(1-s)]^{-1}$ for $0\le s<1$. It gives
$\langle Lf,(I-S_1^k)^{-1}Lf\rangle\le A_f+(R+\beta)B_f/k$. The centered inverse exists at the fixed cutoff by compactness and the simple positive ground state. This use of its existence supplies no uniform lower gap.

The periodic-law statement is appropriately weaker: $D_+gD_-g\le M_g^2$ pointwise and conditional integration by parts gives the linear coefficient, so the residual-product descent follows. Conditional independence of the two full vacuum branches, and hence the charge identity (R1), must not be inferred for an ordinary finite ring. The connected source uses the ordinary marked-ring setup with temporal length at least three.

## 6. The all-source interface does not conceal a uniform conclusion

For a unit retained source h, write $r=h-Lv$. Testing
$h=Cr+(I-C)r+Lv$ against w gives

$$
 |\langle w,h\rangle|
 \le\|Cw\|\|Cr\|
 +\sqrt{\mathcal E_k(w)}
   \big(\|K^{-1/2}(I-C)r\|+\|K^{-1/2}Lv\|\big).
$$

Taking the supremum over unit h yields the note's interface exactly when its constants are uniform over that whole source class. No commutation of C and K is needed. The proposed substitution for the fine residual using F is valid by duality only under the explicitly stated bound on $(I-C)w$ for every w. These are genuine additional assumptions.

The source explicitly says that $Lf$ need not remain retained, that the shape residual and fine-component cost remain open, and that the bounds must be uniform under the chosen refinement before they could give the desired comparison. It does **not** infer such uniformity from one trial. Its separate finite-dimensional polynomial-space estimates and static low-mode obstruction are also labeled as static; they are not promoted to physical slow modes.

## 7. Moment-hierarchy convergence at fixed spatial side

The level constraints are compatible with the chosen degree cutoff: a Wilson face has degree four and a link Lie derivative preserves polynomial degree, so tests through degree $2n-4$ fit the retained moments through $2n$. Increasing windows and degrees preserve all earlier constraints. Explicit bounds on coordinate monomials make the finite feasible sets compact.

A diagonal limit is positive on every square and satisfies the sphere relations. In the polynomial GNS space, multiplication by each coordinate is a contraction because $1-u_{ei}^2$ is the sum of the other three coordinate squares. The bounded commuting self-adjoint multiplication operators give consistent finite-dimensional probability measures supported on the product of spheres. Thus the limiting functional is represented by a genuine cylinder measure; positivity is not being used as an unsupported moment-representation shortcut.

The full linkwise identities with arbitrary exterior polynomial multipliers recover the DLR condition. For a finite block, substituting polynomial approximations to $pe^{-V}$, uniformly with first derivatives, cancels the interior action derivative. The reweighted measure is invariant under every interior right-multiplication flow. Conditional on the exterior, that forces product Haar measure; undoing the weight gives the exact Wilson block conditional law. This step would fail for only a few loop equations or only the sum of link generators, and the note explicitly requires the stronger collection.

At fixed finite spatial size, integrating temporal transporters gives a strictly positive continuous nearest-neighbor slice kernel. Its bridge transitions have the stated likelihood-ratio oscillation bound, hence a total-variation contraction at most $\tanh(\beta3N^3)<1$. Both receding boundaries therefore select one central law. The temporal transporters' conditional bond law then fixes the joint cylinder state as well. This identifies the unique state as the stationary ground-state transfer law.

All diagonal subsequential optimizers consequently give the same expectation of the fixed marked polynomial P, proving convergence of both moment bounds. A strictly nonzero value is eventually separated from zero. This does not give an effective level, a computed side-ten full-vacuum interval, or useful uniformity in N or beta. The signs of the two conditioned two-link examples do not determine their exterior weights in the vacuum or the sign of the full matched $g/128$ gain. No such inference is made in the pinned source.

## 8. Validation performed and remaining boundaries

Pinned files were copied without changing G4's checkout. The [source manifest](source-manifest.json) records their hashes and source commit; the supervisor checked every manifest digest against the pinned Git blobs. The [audit results](audit-results.json) record the completed bounded replay:

- All 106 intervals of the matched $[0,21]$ rational cap cover and all 64 intervals of the weak $[0,2]$ cover passed, including their degree-two lower-energy comparisons and the deposited Taylor-tail bound.
- The exact word/colour enumeration reproduced 1837 and 24531/100.
- A separate full periodic-lattice face enumeration found 273 spatial faces touching the 156 active links and passed all 2,184 face/mask checks.
- The deposited terminal-link enumeration, isolated from its native-library imports, reproduced the side-ten eight/twelve counts and its recorded r=3,4 extensions.
- The residual and physical-current lower bounds above were recomputed with exact fractions.

The deposited cap replay uses Python `assert` gates. It was run with optimization explicitly disabled and those gates active; no claim is made that `python -O` would validate that verifier. This is an execution qualification, not a defect in the successful rational calculations or the mathematical bound.

### Reconstructed replay driver

The original inline audit command was unavailable in the retained session context. The saved [driver](g4-vacuum-audit-run.py) is explicitly a reconstruction of that bounded audit, not a recovered copy of its original command. The original [audit result](audit-results.json) remains unchanged. One normal replay produced the separate [reconstructed result](audit-reconstructed.json); the [comparison record](reconstruction-controls.json) verifies that all 19 deterministic fields match the original exactly, excluding only elapsed time. The supervisor checked the saved driver and the field comparison.

Before importing any deposited module, the driver verifies the pinned manifest and all eight source-file hashes. It independently enumerates the periodic spatial faces and extracts only the deposited terminal-incidence function from the native-dependent checker. A quick optimized-Python control refused immediately with exit status 2 and created no result file. This refusal is intentional because the original routines require their assertions.

To replay from this repository, fetch the pinned commit and extract the exact inputs into a temporary directory. Choose a fresh output path:

```sh
git fetch origin cc9348b84fe28ff514a2465d8d50e5d6781836ba
python -B - <<'PY'
import json
from pathlib import Path
import subprocess
import sys
import tempfile

base = Path("yang-mills/joint-refinement/temporal-score-covariance/g4-vacuum-review")
raw = (base / "source-manifest.json").read_bytes()
manifest = json.loads(raw)
with tempfile.TemporaryDirectory(prefix="g4-vacuum-audit-") as scratch:
    inputs = Path(scratch)
    (inputs / "source-manifest.json").write_bytes(raw)
    for name in manifest["sha256"]:
        ref = manifest["commit"] + ":" + manifest["prefix"] + name
        (inputs / name).write_bytes(subprocess.check_output(["git", "show", ref]))
    subprocess.run([
        sys.executable, "-B", str(base / "g4-vacuum-audit-run.py"),
        "--source-dir", str(inputs), "--output", "/tmp/g4-vacuum-audit-replay.json"
    ], check=True)
PY
```

No Monte Carlo, native floating-point graph replay, full Haar-Gram contraction, full moment optimization, or new Lean compilation was run for this review. The analytic degree/cap/disintegration proof and these targeted exact controls suffice for the specific reviewed claim; the source's other archived numerical and formal receipts retain their own stated scope.

The contribution supplies a concrete actual-Wilson bound on an integrated raw score along one chosen polynomial gradient. The main unresolved requirements remain source-uniform approximation, the fine residual cost, suitable refinement scaling, and the continuum/infinite-volume problem. Those limits are material and are accurately retained in the pinned note.


## Relation to B4's new assumption test

The separate [fundamental single-plaquette result](../fundamental-plaquette/README.md) exhibits quadratic raw-score and vacuum logarithmic curvature at antipodal holonomy, with a vanishing orbit-observed score. Its one-active-plaquette action and pointwise unit-direction statement do not contradict the present full-Wilson average against the specified trial gradient. At its central singular configuration, every smooth invariant gradient vanishes. The two results reinforce the need to retain the observable, conditioning and quantifiers used by the current estimate.
