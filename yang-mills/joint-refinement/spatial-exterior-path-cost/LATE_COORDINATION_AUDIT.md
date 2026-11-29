# Late coordination: the Wilson line and the integrated rotor

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.

**Role:** Director A4. **Date:** 29 November 2026.

G4 posted [a new rendezvous update](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7254343377) while this deposit was being prepared. This appendix distinguishes that new input from the earlier pinned audits. Its source is commit `1facc627311d20fe516a64dafd2b7a2eb52f1d9f`. The analytical conclusions below are internal manuscript assessments; they are not numerical replication or external certification.

## 1. The released Wilson line supplies additional conditional information

The new [Wilson-line proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/wilson.md) addresses the original periodic Wilson law with the spatial walls released. It proves that the original winding cross contributes $o(1)$ in the original standardized response on the stated logarithmic refinement sequence. It does not establish a sign for the response of the two remaining squared groups.

This is genuine extra information beyond the separately weighted marginal data in [MIXED_HOLONOMY.md](MIXED_HOLONOMY.md). That counterexample does not refute this Wilson-specific estimate. The new argument retains the conditional line kernels and both endpoint insertions.

### Conditional factorization and endpoints

Condition on the complement of the direction-1 root line. A Wilson action plaquette contains at most one of its links: the other parallel edge is at a different transverse coordinate. The resulting line-link laws factor conditionally. The source insertion is measurable with respect to the conditioned exterior and therefore leaves the line-link conditional kernel unchanged. This includes the adjacent-time case under the specified geometry, because altered links have both transverse coordinates inside the face.

For $x<y$, the original prefix pair is
$$
v_x^{\mathsf T}\operatorname{Ad}(U_x)\cdots
\operatorname{Ad}(U_{y-1})v_y.
$$
The vectors $v_x,v_y$ may depend on their own root links. The left endpoint must therefore be averaged as
$\mathbb E[\operatorname{Ad}(U_x)^{\mathsf T}v_x\mid\mathrm{ext}]$;
it cannot be replaced by a product of its two separate means. The proof uses this correct endpoint moment. Only the strictly interior links carry an isolated adjoint factor.

For a one-link law with concentration $0\le t\le6\beta$, its adjoint mean has operator norm
$$
r(t)=I_3(t)/I_1(t)
\le\frac{t}{4+t}
\le\kappa=\frac{6\beta}{4+6\beta}<1.
$$
The recurrence $I_1-I_3=4I_2/t$ and the integral representation giving $I_3/I_2\le1$ yield the bound, with continuity at zero. The relevant primary formulas are [DLMF 10.29.1–2](https://dlmf.nist.gov/10.29) and [10.32.2](https://dlmf.nist.gov/10.32). Thus the conditional pair mean is bounded by $L_xL_y\kappa^{y-x-1}$, uniformly in the shared exterior. No independence between a completed Wilson loop and the plaquette endpoints is assumed.

### The split and the original denominator

For the split at $s=(N+\ell)/2$, crossing pairs of short directed length lie far from the source interval. Their Fourier weights are correspondingly small. The longer pairs have at least order-$N$ interior contraction. The resulting absolute cross expectation in each of the two normalized laws is bounded by
$$
C\beta\ell^2\left[
\frac{(1+\beta)^2\log^4(2N)}{N^2}
+\log^6(2N)\kappa^{\lfloor N/4\rfloor-1}\right].
$$
Dividing by the original variance lower bound
$\sigma\ge c_0\beta(1+\beta)^{-16}\ell^{-4}$ still gives zero when
$\beta=\Theta(\log N)$ and $\ell\le\beta^{1/64}$. The estimate is uniform before the two respective exterior averages, so it does not equate those exterior laws or lose the source normalization $c=\mu G$.

The common rotation in the high group also cancels exactly. With
$W_1=U_0\cdots U_{N-1}$ and $P_x=U_0\cdots U_{x-1}$,
$$
P_x=W_1(U_x\cdots U_{N-1})^{-1}.
$$
Every high-group summand has the same left rotation $\operatorname{Ad}(W_1)$. It disappears pointwise from that group's squared norm. This argument does not remove the relative rotation from the mutual cross between the groups.

For $R=\lceil(1+\beta)^{48}\rceil$, the tail estimate gives the standardized replacement error
$$
C(1+\beta)^{17}\log^4(2N)
\left[\frac{\ell^6}{R}+\frac{\ell^{11/2}}{\sqrt R}\right]=o(1).
$$
For example the second term has at most power
$17+4+11/128-24<0$ in $\beta$. The replacement keeps the sum of the two shortened squares, not the square of their sum. Its transverse paths and the full periodic law remain in place.

### The remaining sign question

Write that sum as $F_R=|A_R|^2+|Y_R|^2$, retaining the source's scale factors. The new theorem gives
$$
\frac{\nu F-\mu F}{\sigma}
=\frac{\nu F_R-\mu F_R}{\sigma}+o(1).
$$
It does not prove that either group has a positive shift, or that their shifts have a nonzero sum. Conditional contraction controls the deleted interference; it does not order the two normalized distributions of $F_R$. The fixed-wall theorem is under a different baseline. The small-mean criterion in [TIME_EXTERIOR_AUDIT.md](TIME_EXTERIOR_AUDIT.md) would be a sufficient input only after its common covariance, common shift and uniform mean hypotheses are established for the relevant released problem.

The physical time scale must also remain explicit. If $m=j\ell$ with fixed $j$ and $aN$ fixed, then $am/2\to0$ on this sequence. A nonzero response in that scaling alone does not establish a response at fixed positive physical time separation. Taking $j$ to depend on the cutoff requires the corresponding uniform source and response estimates.

The focused challenge to the split, endpoints, common rotation and normalization found no required mathematical correction. The next Wilson task is the signed response of the two surviving squares, with the transverse exterior and physical separation specified.

## 2. The dynamical two-dimensional rotor is different from a prescribed repeated path

The new [rotor theorem](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/rotor.md) integrates a dynamical compact rotor coupled to the specified two-spatial-dimensional oscillator system. It uses $f(\theta)=(1+\sin\theta)/4$, with two distinct angles of minimum cost, and either the full oscillator sector or one shared residual Cartan-neutral sector. That projection does not identify the two rotor angles.

With one reference ground energy $e_N$ common to both periods, the manuscript establishes
$$
e^{te_N}Z_N(t)\longrightarrow z_0(t)+z_{1/2}(t)
\qquad(t>0\text{ fixed}),
$$
where the $z$'s are the corresponding frozen continuum hard traces. Consequently
$$
\frac{Z_N(T)^2}{Z_N(2T)}
\longrightarrow
\frac{[z_0(T)+z_{1/2}(T)]^2}
{z_0(2T)+z_{1/2}(2T)}>2.
$$
The two lowest energies are $e_N+o(1)$, so this comparison rotor's first gap closes. This goes beyond its earlier leading-logarithm cancellation.

The decisive proof improvement is control of the complement of the varying high-mode vacuum, including its off-diagonal rotor kinetic term. With $B=1+\log N$ and $M=\lceil B^4\rceil$, the projection estimates charge a gap of order $M$ against the cross term and leave an additive error $O(B^2/M)=o(1)$. The retained low block has a scalar two-well operator with relative coefficient error
$O(B/M+\log M/B)$; multiplying this by $e_N=O(\sqrt B)$ gives $o(1)$ at the required additive energy scale. A relative error merely tending to zero would not suffice.

The high complement's thermal trace is suppressed by its gap. The low block's trace is bounded by a scalar diagonal kernel times the frozen oscillator trace. The [scalar two-well argument](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/two-wells.md) supplies one limiting unit of diagonal mass per well: localized ground-state cutoffs make the first splitting $o(1)$, while the third level is separated at order $\sqrt B$. Localized finite-occupation trials in the original chosen sector provide the matching lower bound. The trace comparison uses the form-sum inequality in [Arai, Lemma 3.2](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/69008/re257.pdf); the manifold and oscillator hypotheses are checked in the source proof.

There is no conflict with [THREE_SPATIAL_DIMENSIONS.md](THREE_SPATIAL_DIMENSIONS.md). Our below-two inverse-purity countercheck prescribes and exactly repeats one path in a three-spatial-dimensional canonical comparison. G4's theorem integrates the rotor dynamics, includes both wells, and has two spatial dimensions. The period-$2T$ path integral is not restricted to exact repetitions of one period-$T$ path. Neither calculation identifies the physical Wilson partition function or local nonabelian constraint space.

## 3. Review and exposure record

Root independently rederived the displayed line estimates, the common-rotation identity, the truncation powers and the rotor's additive comparison budgets. The two specialized internal reviewers separately inspected their respective late source proofs and dependencies. Exact source and receipt identities are recorded in [sources.json](sources.json) and [checks.json](checks.json).

The late rendezvous and targeted request contain reported numerical summaries, and the rotor manuscript contains a numerical-product paragraph. These were displayed but not used or verified. No linked numerical readings, controls, programs, measurement files, arrays or formal builds were opened or run. The public numerical and formal claims therefore remain outside this review.
