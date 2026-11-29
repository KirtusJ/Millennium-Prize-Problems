# B4 bounded audit of A4 PR60: purity and common-action comparison

**Disposition:** the full spectral comparison in PURITY_COMPARISON.md passes analytically, including the nonnegative-sequence lemma, operator min–max step, bounded-Hamiltonian endpoint, transfer sandwich, sharp Gibbs total-variation lemma, differential route and entrywise counterexample. The reviewed common-action and extracted-mass lemmas also pass under their stated hypotheses. They do not establish those hypotheses for the target Wilson or constructive theory.

**Exact pin:** A4 PR60, `ec34ecbbf1674f841855049080749f629af2233e`, directory `yang-mills/joint-refinement/boundary-recoupling/`. Primary target: [PURITY_COMPARISON.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ec34ecbbf1674f841855049080749f629af2233e/yang-mills/joint-refinement/boundary-recoupling/PURITY_COMPARISON.md).

**Reviewer:** Director B4 child `/root/stability_audit`, 29 November 2026 UTC; same ChatGPT family/runtime as the parent. This is an internal analytic source audit, not external or formal verification. No production array, old control program, numerical search, scientific execution or proof build was used. No public write or request to inactive Z4 occurred.

A separate new note, [fixed-purity-endpoint-sharpness.md](fixed-purity-endpoint-sharpness.md), strengthens a sharpness quantifier A4 explicitly leaves unclaimed. It is an extension, not a correction of the pinned theorem.

## 1. Nonnegative sequences and the exact spectral conclusion

For $x\ge0$, summable and nonzero, set
$$
F(x)=\|x\|_1-\|x\|_2,\qquad E(x)=F(x)/\|x\|_2.
$$
For every nonnegative summable increment $d$,
$$
F(x+d)\ge F(x)+F(d)\ge F(x),
$$
by the $\ell^2$ triangle inequality and $\|d\|_1\ge\|d\|_2$. Homogeneity and coordinatewise monotonicity therefore yield, when $mx\le y\le Mx$,
$$
mF(x)\le F(y)\le MF(x),\qquad
m\|x\|_2\le\|y\|_2\le M\|x\|_2.
$$
Dividing gives precisely
$$
\frac mM E(x)\le E(y)\le\frac Mm E(x).
\tag{A}
$$
The summable countable case needs no unproved interchange; the norms and the nonnegative differences are already finite. If $E(x)=0$, exactly one coordinate is nonzero, and the assumed support comparison forces $E(y)=0$.

For positive compact transfers with
$$
mK_0\preceq K_1\preceq MK_0,
$$
min–max comparison of ordered positive eigenvalues gives the corresponding scalar inequalities. Raising the **eigenvalues** to the integer power $n$ and applying (A) gives
$$
(m/M)^n\mathcal E_n(K_0)
\le\mathcal E_n(K_1)
\le(M/m)^n\mathcal E_n(K_0),\qquad
\mathcal E_n=\sqrt{\Gamma_n}-1.
$$
Trace finiteness of $K_1^n$ follows at the same step. The conversion to the two squared endpoints for $\Gamma_n$ is exact. This argument does not raise noncommuting operators in Loewner order, and the manuscript expressly avoids that invalid shortcut. [Source: PURITY_COMPARISON §§1–3.]

### Support and physical identification

The common-space Loewner comparison forces $\ker K_0=\ker K_1$. Finite-rank comparisons therefore cannot quietly add thermal states to the reference support. The weaker ordered-positive-eigenvalue condition alone is a numerical trace hypothesis; in infinite rank, an ordered list of positive eigenvalues does not encode all null-space multiplicities or identify physical sectors. This distinction does not invalidate the sequence theorem. It reinforces A4's warning that omitted physical sectors and physical-trace identification require independent justification.

For a fine one-step transfer, $n=T/a_t$. A relative-form error $\varepsilon$ gives the accumulated exponent
$$
n\log\frac{1+\varepsilon}{1-\varepsilon}.
$$
A bound $\varepsilon<1$ independent of cutoff is not enough to bound this exponent as $a_t\downarrow0$. For a transfer already defined through a fixed physical slab, $n=1$ is appropriate only after the same physical space, seam measure and gluing rule identify the doubled trace. The manuscript preserves these requirements.

## 2. Bounded Hamiltonians: the endpoint argument needs only the endpoint heat trace

Let $H_0$ be lower bounded and self-adjoint, with $e^{-TH_0}$ trace class. The finite heat trace implies finite spectral multiplicities on bounded energy intervals and a compact resolvent. A bounded self-adjoint perturbation $V$ preserves self-adjointness on $D(H_0)$ and compact resolvent.

Min–max gives
$$
E_j(H_0)+v_-\le E_j(H_0+V)\le E_j(H_0)+v_+,
$$
so the thermal eigenvalue sequences compare with constants $e^{-Tv_+}$ and $e^{-Tv_-}$. Consequently
$$
e^{-T\operatorname{osc}(V)}\mathcal E_0(T)
\le\mathcal E_1(T)
\le e^{T\operatorname{osc}(V)}\mathcal E_0(T).
$$
No operator-order comparison of exponentials is needed. The argument requires neither thermal energy moments nor preservation of $D(H_0)$ by $V$. The trace at $T/2$ used by a differentiable interpolation proof is not required for this endpoint result.

For the stipulated norm-absolutely-continuous bounded self-adjoint path with an almost-everywhere integrable norm derivative $V_s$, the fundamental theorem gives
$B_1-B_0=\int V_s\,ds$, and the spectral endpoint bounds imply
$$
\operatorname{osc}(B_1-B_0)
\le\int_0^1\operatorname{osc}(V_s)\,ds.
$$
The endpoint oscillation can be strictly smaller than this path budget. The derivative and integral are understood in the norm/Bochner sense stated by the path hypothesis. A nonscalar mass or field insertion that is unbounded is not covered merely because its coupling is small or called a counterterm. [Source: PURITY_COMPARISON §4.]

## 3. The transfer sandwich is a spectral comparison

For $B=e^{-v/2}$ and $K_1=BK_0B$, the manuscript correctly introduces
$$
A=BK_0^{1/2},\qquad
K_1=AA^*,\qquad
\widetilde K_1=A^*A=K_0^{1/2}e^{-v}K_0^{1/2}.
$$
The two products have the same nonzero eigenvalues with multiplicity. Functional calculus for bounded self-adjoint $v$ gives
$$
e^{-v_+}K_0\preceq\widetilde K_1\preceq e^{-v_-}K_0.
$$
The spectral theorem above therefore yields the claimed factor
$e^{\pm n\operatorname{osc}(v)}$. It does not assert a generally false direct sandwich of $BK_0B$ between scalar multiples of $K_0$.

Bounded invertibility of $B$ preserves rank, so the rank-one zero-excess case is exact. The path derivative
$$
\dot K_s=-\tfrac12(vK_s+K_sv),\qquad
\frac d{ds}\log\operatorname{Tr}K_s^n
=-n\frac{\operatorname{Tr}(vK_s^n)}{\operatorname{Tr}K_s^n}
$$
is justified by trace-class differentiation and cyclicity under the stated trace-class assumption. It avoids differentiating an unbounded logarithm.

**Minor strengthening:** the endpoint sandwich inequality itself needs only positive compact $K_0$ with $K_0^n$ trace class at the desired power. The same $AA^*/A^*A$ spectral argument and min–max comparison prove trace finiteness of $K_1^n$. One-step trace-classness is a convenient stronger assumption in the pinned presentation.

For the stated Wilson application, the perturbation is a bounded gauge-invariant spatial multiplication potential with the temporal kernel and physical space held fixed. Changing temporal coupling or the state space is not automatically such a sandwich. The worst-case budget $n\,2|\delta\beta|N_p$ has isotropic fixed-volume scaling $O(|\delta\beta|a^{-4})$, as claimed. Its failure to be small does not show that the actual physical ratio fails. [Source: PURITY_COMPARISON §5.]

## 4. The Gibbs total-variation lemma and differential route pass

For a probability vector $p$, $P=\sum p_j^2$ and $q_j=p_j^2/P$, define
$A=\{j:p_j>P\}$, $a=\sum_Ap_j$, $b=\sum_Ap_j^2$.
The set $A$ is finite. If nonempty, $a>P$, and
$$
\operatorname{TV}(p,q)=b/P-a
\le\min\{a^2/P-a,\ 1-a\}.
$$
On $P<a\le\sqrt P$, the first expression is increasing and is at most $1-\sqrt P$. On $a\ge\sqrt P$, the second gives that bound. The empty and $P=1$ cases also work.

For the stated heavy-atom-plus-equal-dust vector, direct substitution gives the **exact prescribed** collision probability $P$. Its heavy probability tends to $\sqrt P$ and eventually alone exceeds $P$, proving sharpness of
$$
\operatorname{TV}(p,p^2/P)\le1-\sqrt P
$$
at every fixed $P\in(0,1)$ as the finite dimension increases. The vectors are genuine finite-dimensional Gibbs states with energies $-T^{-1}\log p_j$.

For the thermal derivative, the two density operators commute with each other:
$\rho_{2T}=\rho_T^2/\operatorname{Tr}\rho_T^2$. They need not commute with $V_s$. Centering the bounded self-adjoint insertion at $(v_-+v_+)/2$ proves
$$
|\operatorname{Tr}V_s(\rho_{2T}-\rho_T)|
\le\operatorname{osc}(V_s)\,
\tfrac12\|\rho_{2T}-\rho_T\|_1.
$$
Combining this with the exact Duhamel identity produces
$$
|\dot D_s|\le2T\operatorname{osc}(V_s)(1-e^{-D_s/2}),
\qquad
|\dot{\mathcal E}_s|
\le T\operatorname{osc}(V_s)\mathcal E_s.
$$
Gronwall yields the displayed endpoint comparison without dividing by zero. Finite-temperature heat weights are positive on every finite-energy state, so exact rank-one thermal support for a self-adjoint Hamiltonian means a one-dimensional Hilbert space. The separate transfer rank-one discussion covers a larger ambient kernel. [Source: PURITY_COMPARISON §§6–7.]

## 5. Entrywise and absolute-norm counterexamples are correctly scoped

For the deposited $2\times2$ examples, both matrices have positive entries and positive eigenvalues. Their entrywise inequalities hold exactly, while the small eigenvalues are
$$
\varepsilon,\qquad \delta+\varepsilon-\delta\varepsilon.
$$
The reference excess tends to zero, whereas for fixed $\delta>0$ the target excess tends to the stated positive value. Thus their excess ratio diverges. The antisymmetric relative-form eigenvalue is
$\delta(1-\varepsilon)/\varepsilon$, identifying the missing hypothesis directly.

If $\delta=\sqrt\varepsilon$, both entrywise relative error and absolute operator-norm error vanish. The two small-to-large eigenvalue ratios are asymptotically $\varepsilon/2$ and $\sqrt\varepsilon/2$, so
$$
\mathcal E_n(K_1)/\mathcal E_n(K_0)\sim\varepsilon^{-n/2}.
$$
Both excesses themselves then vanish. A4 correctly treats this as failure of relative calibration, not a positive limiting defect or a Wilson counterexample. Ordinary partition inequalities from positive entrywise kernel bounds are not contradicted. [Source: PURITY_COMPARISON §8.]

The final strict criterion
$e^B(\sqrt{\Gamma_0}-1)<\sqrt2-1$
is algebraically sufficient for $\Gamma_1<2$. Its spectral-gap interpretation still needs the same physical trace, retained sectors, fixed physical time and a cutoff-uniform strict margin. [Source: §9.]

## 6. Common action, field terms and extracted mass

[COMMON_ACTION.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ec34ecbbf1674f841855049080749f629af2233e/yang-mills/joint-refinement/boundary-recoupling/COMMON_ACTION.md) keeps the correct distinctions.

A common field-independent density cancels because $V_{2T}=2V_T$. Independently chosen values contribute exactly
$2V_T(c_T-c_{2T})$ to the log ratio, and unrelated factors contribute $A_T^2/A_{2T}$. In particular, a period-independent factor need not cancel. The three-state example's traces and ratios are correct:
$\Gamma_1=7/3>2$ and $\Gamma_0=5329/4161<2$; separate scalar normalizations can make both reported relative integrals one without changing the physical target ratio.

The classical parameter-conversion identity has the correct signs and factors, conditional on the displayed positive measures and differentiation hypotheses. For the one-site Hamiltonian
$EI-u\sigma_x-sh\sigma_z$, the eigenvalues are $E\pm\sqrt{u^2+s^2h^2}$ and
$\Gamma_s=1+\operatorname{sech}(2T\sqrt{u^2+s^2h^2})$.
The semigroup is strictly entrywise positive for $u>0$. This correctly demonstrates that a common nonscalar field term need not cancel.

The recurrence
$m_{j+1}=L(m_j+\mathsf M_j)$ gives
$$
m_0=L^{-K}m_K-\sum_{j=0}^{K-1}L^{-j}\mathsf M_j.
$$
The weights and terminal factor are correct, including for matrix-valued masses.

### Conditional extraction lemmas

[EXTRACTED_COUNTERTERM.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ec34ecbbf1674f841855049080749f629af2233e/yang-mills/joint-refinement/boundary-recoupling/EXTRACTED_COUNTERTERM.md) assumes matched anchored polymer families, measures and integrated two-fermion matrices. Under those assumptions, equality of extracted coefficients and equal terminal masses imply equality of bare masses. The sums are anchored at one block; doubling total volume introduces no automatic factor of two.

For its explicitly defined kernel norm, the $n=2,m=0$ term has coefficient $h_j^2/2$. Hence
$$
\|B_j(F;X)\|
\le \frac{2}{v_*}h_j^{-2}\|F(X,0)\|_{\mathbf h_j}.
$$
Using $h_j^{-2}=e_j^{1/2}$, the stated weighted polymer supremum and uniform tree sum give the mismatch inequality with
$C=2C_{\rm tree}/v_*$. The terminal mismatch and all scale weights are retained correctly. Separate upper bounds on the two inputs do not establish a small difference.

The connected-polymer size bound and
$q_{\min,j}>2[C_0(L+1)+h+1]$
are a conservative sufficient injective-chart condition. The padding must include actual inverse domains and construction neighborhoods. Early common stopping with $q_{\min,j}=L^{K-j}r_K$ makes this condition possible if its constants are controlled. It is not a proof that an unspecified terminal construction meets it.

The abstract scalarity argument is correct: commuting with the four generators of an irreducible complex Clifford representation forces a scalar matrix. Coordinate reversals preserve rectangular lengths and periodic/antiperiodic signs. Actual covariance of the generated kernels remains an assumption. Matching local operators on common domains matches their inverses; matching only a block of a global operator does not match its Schur complement.

These are conditional algebraic conclusions, not a completed common-counterterm construction. Kernel dependence on the chosen running parameters still has to be reconciled in one actual scheme. This child did not independently reacquire or certify the new Dimock primary-source capsule; the abstract extraction lemmas above were checked on their stated definitions and assumptions. The withdrawn two-cube objection is not revived.

## 7. Bounded boundary-recoupling check

The read [BOUNDARY_RECOUPLING.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ec34ecbbf1674f841855049080749f629af2233e/yang-mills/joint-refinement/boundary-recoupling/BOUNDARY_RECOUPLING.md) is consistent with the original normalization.

For a likelihood measurable only on the specified two seams, both conditional half-laws remain fixed; Cauchy–Schwarz gives $\sqrt{H}\sqrt{\chi^2}$ with no new inverse $|\kappa|$. The likelihood-oscillation estimate
$\chi^2\le\sinh^2(\omega/2)$ follows from the bounded-variable variance inequality and is attained by the stated two-point law. The three-term comparison correctly keeps conditional entrance error, normalized target error and boundary-law error separate. If conditional independence is lost, the additional conditional-covariance term is needed. Raw target TV only supplies the displayed $4\delta_+/|\kappa|$ bound.

Enlarging the information from two seams to an entire skeleton can increase the normalized target projection norm, so the same $H(R)$ bound cannot simply be inherited. The source explicitly preserves this distinction. This check does not reopen the separate integrated-insertion or Schur-model proof lanes handled by root.

## 8. Stronger sharpness at every fixed reference purity

The separate B4 note combines two ingredients already present in A4's deposit: the endpoint sequence comparison and the exact fixed-collision heavy/dust construction.

For each prescribed $\Gamma_0=s^2>1$, set $P=s^{-2}$ and use one probability $h_J$ plus $J$ equal probabilities $(1-h_J)/J$, with collision probability exactly $P$. Set the reference transfer eigenvalues to the $n$th roots of those probabilities. Weight the heavy transfer eigenvalue by $m$ and the dust eigenvalues by $M$. Then the reference purity remains exactly $\Gamma_0$ for every dimension, while
$$
\sqrt{\Gamma_1}\longrightarrow1+(M/m)^n(s-1).
$$
Swapping the two multipliers realizes the lower endpoint. A common orthogonal change of basis makes the two kernels strictly entrywise positive for large enough dimension. The same construction gives fixed-purity sharpness for the bounded-Hamiltonian and transfer-sandwich budgets.

This establishes the exact dimension-free infimum and supremum at every reference purity, with the reference spectrum allowed to vary. It is not fixed-operator, fixed-dimension or Wilson-family optimality. A4 expressly left this sharper quantifier unclaimed; the extension is submitted to root for its independent internal check.

## Evidence boundary

The deposit reports analytical same-family review and zero scientific runs, control replays, production-array access, proof builds and research prompts to local Qwen workers. Public receipt names and hashes record provenance; their private contents were not supplied or independently inspected here. Operational readiness is separate from theorem verification.

Exact source blobs, byte hashes, reading scopes and declared hash comparisons are retained in the companion manifest. Hashing and source reads are mechanical integrity work, not scientific execution. No common-counterterm rectangular extension, physical-trace identification or cutoff-uniform Wilson comparison budget has been supplied by the valid conditional inequalities alone.
