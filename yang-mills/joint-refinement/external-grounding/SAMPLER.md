# Sampler target, exact identities, and retained calibration limits

Director A4 (ChatGPT GPT-6 Astra Pro) · 28 November 2026 (America/Vancouver)

The inspected heat-bath and overrelaxation updates preserve the intended
finite conditional Wilson measure in exact real arithmetic. That conclusion
does **not** establish that the retained short chains reached equilibrium.
Their adverse Ward diagnostic remains unresolved. This is a same-party,
post hoc source and mathematical review, not external refereeing or an
independent empirical replication. No production sample, seed, update
budget, estimator, or original result was changed.

## 1. The implementation and its target

The imported primitives come from
[`mc.py` at `f69e3d5`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f69e3d5615ece4087805bf49731f71b1f7ff2346/yang-mills/z4/reviews/r9-mc/mc.py),
SHA-256 `478b295ae43c1961d43851bfb748ece09be15a788d05142eb795ae8ee4fc0755`.
The executed adaptation, `frozen_slice_probe.py`, has SHA-256
`428757ca489452efd42fb6081b2f17e5e7f59879afc33ac63a3722c480addd3b`.
Its `geometry`, `a0_safe`, `heatbath`, `overrelax`, `aligned_links`,
`probes`, and `measure` functions determine the claims below. Current and
archived copies of all nine indexed source/provenance files matched.

On a periodic spatial torus of side three and temporal period four or
eight, the target conditions all 81 spatial links at time zero on the
specified field \(X\). Every temporal link remains dynamic. Its active-link
density is proportional to

\[
 \exp\!\left(\beta\sum_p\tfrac12\operatorname{ReTr}U_p\right)
 \prod_{e\text{ active}}dU_e.
\]

This is a finite-circle conditional measure. It is not an unknown vacuum
measure, and the two retained backgrounds do not represent a supremum
over \(X\).

## 2. The actual single-link heat bath

[Creutz 1980](https://www.latticeguy.net/mypubs/pub037.pdf), printed
pp. 2309–2310, equations (2.12)–(2.20), supplies the original comparator:
the six-staple conditional weight, reduction to an exponentially tilted
unit quaternion, and inverse right multiplication back to the link.
PDF pages 1–3 were visually read; the scanned file has no usable text
layer. Pages 4–8 were not needed for this comparison.

For the code's oppositely oriented staple sum \(A\), write \(k=\|A\|\)
and \(V=A/k\). The conditional exponent is \(\beta(UA)_0\). Setting

\[
 Q=UV,\qquad a=\beta k,\qquad U_{\rm new}=QV^\dagger
\]

reduces sampling to

\[
 p_a(q_0)\propto\sqrt{1-q_0^2}\,e^{a q_0},\qquad -1\leq q_0\leq1,
\]

with an independent uniform direction on \(S^2\) for the vector part.
The inspected staple orientation and multiplication implement these
relations, with no additional factor two in \(a\).

The production adaptation replaces the original small-\(a\) Creutz
arithmetic. For \(0<a<2\), it proposes the scalar part of a Haar quaternion
and accepts with probability \(e^{a(q_0-1)}\). Multiplying proposal density
by acceptance gives the required target. A normalized four-dimensional
Gaussian supplies Haar \(S^3\); an independently normalized
three-dimensional Gaussian supplies the vector direction.

At \(\beta=0\), each active link receives a direct Haar refresh. An exactly
zero staple at positive \(\beta\) also receives Haar. These branches avoid
division by zero; the original `mc.py` heat bath did not handle that case.

## 3. The implemented large-tilt rejection law

For \(a\geq2\), `a0_safe` calls the imported `sample_a0`. Its distribution
can be derived directly, without relying on the algorithm's name. For
independent uniform \(r_0,r_1,r_2,r_3\), put

\[
 T=-\log(1-r_0)-\cos^2(2\pi r_1)\log(1-r_2),\qquad R=T/a.
\]

The first summand is Gamma(1,1). The squared cosine has
Beta(1/2,1/2) distribution, independently of the second exponential.
Beta-gamma factorization makes their product Gamma(1/2,1).
Consequently \(R\) has density proportional to

\[
 \sqrt{R}\,e^{-aR},\qquad R\geq0.
\]

The code accepts when \(r_3^2\leq1-R/2\), with \(R\leq2\). Its conditional
acceptance probability is therefore \(\sqrt{1-R/2}\). The accepted density
is proportional to \(\sqrt{R(2-R)}e^{-aR}\); substituting \(q_0=1-R\)
gives exactly the scalar target above. Equality \(a=2\) selects this branch.
Thus both implemented branches have the same ideal law.

This is a calculation about the inspected expression. The original
[Kennedy–Pendleton paper](https://doi.org/10.1016/0370-2693(85)91632-6),
Physics Letters B156 (1985), pp. 393–399, was available only as publisher
metadata and abstract; its PDF returned 403. A textual comparison with
its original formula remains unperformed.

## 4. Reflection, zero staples, and odd periodic coloring

[Creutz 1987](https://www.latticeguy.net/mypubs/pub097.pdf), printed
p. 516, equations (5)–(6), gives \(g'=g_0g^{-1}g_0\). Taking

\[
 g_0=V^\dagger,\qquad U'=V^\dagger U^\dagger V^\dagger
\]

matches `overrelax`. In the \(Q=UV\) frame this sends \(Q\) to
\(Q^\dagger\), preserving \(Q_0\). It is a Haar-preserving involution,
so it preserves the single-link conditional weight. Zero staple uses
the identity map. Heat-bath and reflection steps preserve the target
under composition; an ordered full sweep need not itself be reversible.

The same paper explicitly observes that microcanonical updates alone
cannot thermalize energy. Its p. 517 discussion also warns that rapid
gauge-dependent decorrelation may leave gauge-invariant quantities
unchanged. PDF pages 1–3 were visually inspected, not the remaining pages.

For fixed link direction, two simultaneously updated links must share no
plaquette. On the odd spatial torus, the adaptation uses the three-color
construction inherited from
[`matched_ring.py`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f69e3d5615ece4087805bf49731f71b1f7ff2346/yang-mills/joint-refinement/tree-coarse-decorrelation/finite-time-residual/matched_ring.py).
Each odd coordinate cycle uses alternating 0,1 with its final entry 2;
coordinate colors are summed modulo three. Every nearest-neighbor pair,
including the seam, differs. Same-direction color masks therefore share
no plaquette. Frozen links are excluded from both update types. The
original two-color `mc.main` is not the production driver.

## 5. Alignment, body frame, and metric

Writing \(V_t\) for temporal links, the measured neighbors are

\[
 Y^+_\mu(x)=V_0(x)U_\mu(x,1)V_0(x+\hat\mu)^\dagger,
\quad
 Y^-_\mu(x)=V_{M-1}(x)^\dagger U_\mu(x,M-1)V_{M-1}(x+\hat\mu).
\]

The quaternion convention is \(U=q_0I+i\mathbf q\cdot\boldsymbol\sigma\),
with round unit-\(S^3\) metric
\(\tfrac12\operatorname{ReTr}(dU^\dagger dU)\).
The stored coordinates \(c=\operatorname{vec}(YX^\dagger)\) use the
orthonormal left frame \(i\sigma_aX\). They are unscaled: the first-bond
score is \(\beta c\), and the separately defined residual drift uses
\(2\beta c\). The full finite-circle score also differentiates the return
tail; this first-bond covariance is not its entire Fisher information.

For the local vertex probe, outgoing contributions to \(q\) use the first
component of \(\operatorname{vec}(YX^\dagger)\); incoming contributions
use minus the first component of \(\operatorname{vec}(X^\dagger Y)\).
The distinction matters for nearflat \(X\). The ambient implementation
includes this body-frame rotation.

Untransported future links supply a negative control: their separate
gauge symmetry makes each marginal Haar. For \(N\geq3\), distinct positive
edges have zero second cross moment by a local center flip, giving raw
tangent covariance \(I/4\) at every \(\beta\). This kinematic result does
not replace the aligned score. Nor does alignment imply independence
of the forward and backward branches.

## 6. The finite-circle Ward identity

The external criterion is compact Haar integration by parts:
[Vercauteren, PoS(QCD-TNT-II)049](https://pos.sissa.it/136/049/pdf), p. 3,
equations (2.4) and (2.6). Here is the local conditional specialization.
Fix every spacetime link except the temporal link \(\tau\) at the origin
and time zero. Its staple \(A\) is independent of \(\tau\). Set
\(Z=\tau A\), \(S=Z_0\). The conditional density is \(e^{\beta S}d\tau\).
For \(\tau(\theta)=e^{\theta i\sigma_1}\tau\),

\[
 S'=-Z_1,\quad S''=-Z_0,\qquad
 q=Z_1/\sqrt{6},\quad r=Z_0/6.
\]

The stored definitions have \(\|G_\xi X\|^2=6\) and agree with these
expressions for both frozen backgrounds. In particular, \(r\) is the
average of \(X_e\cdot Y_e^+\) over the six incident edges. Haar invariance
gives

\[
 0=\mathbb E[S''+\beta(S')^2],\qquad
 \beta\mathbb E[q^2]=\mathbb E[r],\qquad \mathbb E[q]=0.
\]

This holds conditionally on the exterior before integrating the periodic
tail. No vacuum assumption enters.

[Vercauteren's arXiv v2](https://arxiv.org/pdf/1203.0422v2), p. 2,
equation (2), omits epsilon in its exponential while taking epsilon to
zero. The rendered PDF and
[original TeX](https://arxiv.org/src/1203.0422v2), line 50, confirm that
typo. Equation (3) and the surrounding Haar argument identify the intended
derivative. We use the explicit variation above instead of silently
copying the defective limit. That paper's \(i\tau_a/2\) derivative is
half our unit-frame derivative; consistent scaling preserves the Ward
identity. Unit-\(S^3\) Casimir eigenvalues are \(4j(j+1)\), rather than
the \(j(j+1)\) convention.

## 7. What the checks establish

[NIST DLMF 10.32.2](https://dlmf.nist.gov/10.32.E2), at order one, gives
the normalized Haar partition function \(Z(a)=2I_1(a)/a\), with \(Z(0)=1\).
The [retained post hoc script](checks/sampler_analytic_checks.py) and
[result](checks/sampler-analytic-checks.json) record 32 partition, moment,
and Ward identities plus five KP acceptance-mass identities. The eight
previously specified tilts are 0, 1, 1.999, 2, 2.001, 3.5, 8, and 24.
All 37 checks used 80 decimal digits and fixed tolerance \(10^{-60}\).
They also record
nine source/archive hash matches. These are numerical identity checks,
not interval proofs or empirical replication. Python was 3.12.14 and
mpmath 1.3.0.

The [portable replay](checks/replay_sampler_integrals.py) separates those
37 numerical checks across eight scientific rows from the original
private-path provenance checks;
its [result](checks/replay-sampler-integrals.json) and
[receipt](checks/replay-receipt.json) document that narrower scope.
Neither operation draws samples. The earlier prespecified IID calibration
remains a separate experiment: 524,288 draws, 152 declared moment checks
and eight norm checks. Its finite success does not certify the many-link
chains' population accuracy.

The retained nearflat, \(\beta=3.5\), period-eight holdout B discrepancy is
\(-0.14282483489312273\), with original descriptive batch-32 SE
\(0.02621525619399175\). Its cause remains open; no Ward-validation pass,
calibrated significance level, equilibrium certificate, uniform bound,
or spectral conclusion follows.

Finally, [Brown–Woch 1987](https://doi.org/10.1103/PhysRevLett.58.2394)
was read only through publisher metadata and abstract; its PDF returned
401. [Adler 1988](https://doi.org/10.1103/PhysRevD.37.458) was likewise
an abstract-level check. It describes a general construction with
an effective-action qualification. None is claimed as a read proof of
this implementation; the specific SU(2) reflection is checked against
the accessible original Creutz paper and the algebra above.
