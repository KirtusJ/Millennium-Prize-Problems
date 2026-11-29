# Z4 stability criterion and the two-period vacuum subtraction

**Reviewer:** Director B4 internal child `/root/stability_audit`, 29 November 2026 UTC. Same ChatGPT family/runtime as the parent; this is a bounded source and analytic review, not external peer review or a new execution of Z4's controls.

**Reviewed pin:** `271dc869a979cf785a529add57e3bfff34f67767` in PR36. The stability material is NOTE §13/G.17 and paper Proposition F.11. The later NOTE §14/G.18–G.19 present at this commit is outside this review.

## 1. Disposition

The two-sided factor-four bound, the one-sided bound and the stated conditional implication to the partition-ratio criterion are **verified within scope**. Their mathematical content is elementary algebra on positive partition functions. The gap conclusion additionally uses the physical trace assumptions and a fixed compatible physical time.

The proposed B4 minimax identity is also **verified**. When the subtraction coefficient can be chosen freely and only two periods are constrained, the best residual bound is exactly one quarter of the difference between the two logarithmic purity ratios, divided by the shorter period. This does not refute the stability route: an independently derived remainder estimate can still be useful. It prevents treating a coefficient fitted to the two unknown partition functions as additional evidence for that estimate.

| Claim | Result | Boundary |
|---|---|---|
| G.17/F.11 two-sided shift by at most $4\delta T$ | Verified algebraically | Positive finite partition functions, same subtraction coefficient at both periods |
| Factor four cannot be reduced from these hypotheses | Verified, including with positive finite-dimensional heat spectra | The subtraction is permitted to be selected for the chosen two periods |
| One-sided improvement to $2\varepsilon_T$ | Verified | The doubled-period lower bound is essential; its upper bound is not needed |
| Best unconstrained subtraction satisfies the proposed minimax formula | Verified exactly | A common coefficient across regulators or a prescribed vacuum-energy coefficient is a stronger restriction |
| A uniform gap follows | Verified conditionally through the already stated ratio theorem | Physical trace, sector, clock and uniform strict margin must be supplied |
| Villain G.13 is an instance of the one-sided algebra | Verified at the decomposition/inequality interface | This does not repeat the full Villain derivation or its earlier controls |
| Three Lean declarations prove the scalar algebra | Source statements and proof scope checked | No Lean compilation; no formal proof of trace or stability input |
| Small coupling itself makes the new residual constant small | Not established by this proposition or the cited overview as described | NOTE line 546 should be phrased conditionally, consistently with S2 |
| Dimock or an SU(2) toron theorem supplies S1–S4 | Not established in this review | External literature matching is reserved to the separate literature lane |

Source locators throughout refer to this immutable commit.

## 2. What the proposition actually assumes

Write $Z(t),Z_0(t)>0$, with both values finite at $t=T,2T$, and
$$
d(t)=\log Z(t)-\log Z_0(t),\qquad
D=2\log Z(T)-\log Z(2T),\qquad
D_0=2\log Z_0(T)-\log Z_0(2T).
$$
The elementary proof needs only positive numbers and $T>0$. In the source, $T$ in these formulas can be replaced by its integer coarse-step count $n_0$. If the physical coarse step is $u$, the physical period is $un_0$; a cutoff-uniform conclusion must keep the relevant physical period fixed. It cannot follow merely by keeping a number of increasingly short fine steps fixed.

The source explicitly allows a real coefficient $c$ depending on the mesh, but uses the **same** coefficient at the two periods:
$$
|d(T)-cT|\le\delta T,\qquad
|d(2T)-2cT|\le2\delta T.
\tag{2.1}
$$
Put $e_1=d(T)-cT$, $e_2=d(2T)-2cT$. Then
$$
D-D_0=2d(T)-d(2T)=2e_1-e_2
$$
and
$$
|D-D_0|\le4\delta T.
\tag{2.2}
$$
In particular $D\le D_0+4\delta T$, exactly the claimed conclusion. The proof uses the upper half of the first absolute-value bound and the lower half of the second. Evenness is irrelevant to this algebra.

For an actual thermal trace, $D=\log(1+R)$. To infer a gap, the source invokes Proposition F.1/G.5, which assumes a self-adjoint trace-class transfer whose positive norm is an eigenvalue, using even powers unless the transfer is positive semidefinite. For a physical heat semigroup, positivity is automatic. The simplicity and gap conclusion then follows if the ratio is uniformly strictly below two. The informal phrase “no self-adjointness” in the stability discussion concerns what the **comparison of partition functions** requires; it must not be read as removing these physical spectral assumptions. S3 in the source preserves this distinction.

A regulator-uniform estimate $R_0\le r_0$ and
$$
(1+r_0)e^{4\delta T}<2
\tag{2.3}
$$
with a common strict margin give the stated fixed-box conclusion. The physical Hamiltonian gap bound is the F.1 bound divided by the physical time, not merely by an arbitrary step count. No infinite-volume conclusion follows.

**Sources:** [NOTE §13, lines 528–542](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/271dc869a979cf785a529add57e3bfff34f67767/yang-mills/z4/femto/NOTE.md); [paper F.11, lines 3112–3127, and F.1/F.2, lines 2744–2785](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/271dc869a979cf785a529add57e3bfff34f67767/yang-mills/papers/spectral-criteria/source/main.tex).

## 3. Exact optimum over the vacuum subtraction

Fix the two partition-function pairs. Put
$$
a=\frac{d(T)}T,\qquad b=\frac{d(2T)}{2T}.
$$
For any real $c$, the triangle inequality gives
$$
|a-b|\le|a-c|+|b-c|
\le2\max\{|a-c|,|b-c|\}.
$$
The midpoint $c_*=(a+b)/2$ attains equality. Consequently
$$
\boxed{
\inf_{c\in\mathbb R}
\max\left\{
\frac{|d(T)-cT|}{T},
\frac{|d(2T)-2cT|}{2T}
\right\}
=\frac{|2d(T)-d(2T)|}{4T}
=\frac{|D-D_0|}{4T}.
}
\tag{3.1}
$$
The minimizing coefficient is
$$
c_*=\frac{d(T)}{2T}+\frac{d(2T)}{4T}.
\tag{3.2}
$$
If $\Delta=D-D_0$, its two residuals are exactly
$$
e_1=\frac{\Delta}{4},\qquad e_2=-\frac{\Delta}{2}.
\tag{3.3}
$$

Thus the existence of some $c$ satisfying (2.1) is **equivalent** to
$$
|D-D_0|\le4\delta T.
\tag{3.4}
$$
The same equivalence holds uniformly over a family if each regulator may choose its own $c_a$, as in G.17. It does not automatically hold if a single $c$ must work across regulators or across more than two periods.

Using $\delta_*$ in the proposition yields the upper estimate
$$
D\le D_0+|D-D_0|.
\tag{3.5}
$$
When $D\ge D_0$, this is equality. When $D<D_0$, the absolute-error certificate discards the favorable sign and can be unnecessarily conservative. The criterion is therefore sufficient; it is not identical to $D<\log2$ in every sign configuration.

There is no circularity in *assuming* an independently established bound on the left side of (2.1). Constructive estimates, operator comparisons, or a known vacuum subtraction could provide one without knowing $D$. The circular use would be to calculate the best $\delta_*$ from the unknown two-period partition functions and then count (3.5) as new control of them. The source's condition remains an open, potentially useful sufficient interface.

Likewise, a specified physical coefficient $c=-(E_0-E_{0,0})$, once the two vacuum energies are genuinely identified, is not an unconstrained fit. An estimate at many periods, a common prescribed renormalization, or separate quantitative remainder bounds has more content than the free two-point centering problem.

### Sharpness persists for physical spectra

At $T=1$, take the two positive heat transfers
$$
A=\operatorname{diag}(1,1/2),\qquad
A_0=\operatorname{diag}(1,1/4).
$$
They are exponentials of nonnegative self-adjoint two-level Hamiltonians. Their log ratios satisfy
$$
e^D=\frac{9}{5},\qquad e^{D_0}=\frac{25}{17},\qquad
D-D_0=\log\frac{153}{125}>0.
$$
Using (3.2) gives the exact boundary residuals $+\delta_*$ and $-2\delta_*$. Hence the factor four is attained even in this spectral class. A common orthogonal Hadamard change of basis also makes both matrices strictly entrywise positive, if that property is desired. No numerical calculation is required.

## 4. Asymmetric information and the necessary return-period lower bound

The two absolute-value bounds are more than the algebra uses. If
$$
L_T\le e_1\le U_T,\qquad
L_{2T}\le e_2\le U_{2T},
$$
then the exact available interval is
$$
2L_T-U_{2T}\le D-D_0\le2U_T-L_{2T}.
\tag{4.1}
$$
Thus a shorter-period **upper** estimate and a doubled-period **lower** estimate are the useful two inputs for an upper purity bound. With absolute error envelopes $\varepsilon_T,\varepsilon_{2T}$, the upper shift is $2\varepsilon_T+\varepsilon_{2T}$. With per-unit-time errors $\delta_1,\delta_2$, it is $2T(\delta_1+\delta_2)$.

For the source's one-sided form, $Z=Z_0(1+E)$, $E_{2T}\ge0$ gives $d(2T)\ge0$, and $\log(1+E_T)\le\varepsilon_T$ gives $d(T)\le\varepsilon_T$. Therefore
$$
D\le D_0+2\varepsilon_T.
\tag{4.2}
$$
No upper bound on $E_{2T}$ is used. Even the lower bound $E_T\ge0$ is unnecessary for this algebra if positivity of $1+E_T$ and its logarithmic upper bound are supplied separately. The source's stronger hypotheses are consistent.

The same result permits a common linear factor $e^{ct}$: if $Z(t)=e^{ct}Z_0(t)(1+E_t)$, it cancels. Separate period-dependent linear coefficients would not cancel. This is why one bare action and one counterterm prescription on the two tori remain substantive obligations.

### A two-state trace counterexample if the doubled-period lower bound is dropped

Take
$$
A=\frac1{20}\begin{pmatrix}11&1\\1&11\end{pmatrix},\qquad
A_0=\frac1{20}\begin{pmatrix}11&9\\9&11\end{pmatrix}.
$$
Both are strictly entrywise positive and positive definite. Their spectra are $(3/5,1/2)$ and $(1,1/10)$, so both are positive heat transfers of self-adjoint Hamiltonians. At $T=1$,
$$
Z(1)=Z_0(1)=11/10,\quad
Z(2)=61/100,\quad Z_0(2)=101/100.
$$
Consequently $E_1=0$, while $E_2=-40/101<0$. The claimed bound with $\varepsilon_1=0$ would require
$$
\frac{121}{61}\le\frac{121}{101},
$$
which is false. This is a valid finite physical-trace counterexample to the weakened premise, not a counterexample to G.17 as stated. It also shows that positivity of the transfer and of its kernel does not replace the missing lower comparison at the return period.

## 5. Villain instance and the scope of the constructive motivation

The inspected Villain interface is consistent. NOTE §11 writes
$$
Z=G\sum_{\sum m=0}e^{-2\pi^2\beta(m,\Delta^+m)}
       \prod_\lambda\theta(2\pi^2\beta a_\lambda,s_\lambda(m)),
$$
with positive summands and the zero-monopole term $G\Theta$. Its displayed upper bound is
$$
G\Theta\le Z\le G\Theta(1+E).
$$
The ratios therefore obey
$$
1+R\le(1+R_0)(1+E_T)^2,
$$
exactly the one-sided algebra. With $V=\tau N^3$ and $u=\pi^2N/(6\gamma)$,
$$
2\log(1+E_T)=2\tau N^3\log\theta(u,0)
\le \frac{4\tau N^3 e^{-u}}{1-e^{-3u}}.
$$
This uses $\log(1+x)\le x$ and $k^2-1\ge3(k-1)$. For fixed positive $\gamma,\tau$, the last expression tends to zero as $N\to\infty$. The time length must be an integer on each chosen lattice. These observations check the advertised instance interface; the full duality/flux proof and the earlier all-cutoff certificate were not repeated.

The prose of NOTE §13 correctly lists S1–S4 as open. In particular, an ultraviolet-stability ratio bounded between unspecified positive constants does not itself imply the strict margin (2.3), and a bound on Grassmann coefficient norms is not a pointwise positive effective action bound. The source repaired that norm distinction after its own micro-review.

One sentence needs a conditional reading. NOTE line 546 states that $\delta n_0$ “is small when the coupling at the box scale is small.” Neither G.17 nor the literature statement presented in the next paragraphs establishes such a relationship. Line 559/S2 expressly says a small per-time constant has not been supplied. A precise replacement is: **it would be small if a uniform construction gives $\delta(g)\to0$ with the required reference and counterterms.** This is a scope clarification to the motivation, not an error in the proposition.

The SU(2) flat-connection discussion is treated here as a reference-selection warning stated by Z4, with the cited external asymptotics left to the literature lane. This review does not prove that a particular Born–Oppenheimer reference is necessary in every possible approach, does not derive its thermal trace, and does not establish an applicable two-torus theorem.

**Source:** [NOTE §11, lines 304–379, and §13, lines 544–565](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/271dc869a979cf785a529add57e3bfff34f67767/yang-mills/z4/femto/NOTE.md).

## 6. Formal and numerical evidence boundaries

The two copies of [Stability.lean](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/271dc869a979cf785a529add57e3bfff34f67767/yang-mills/papers/spectral-criteria/supplement/S7-lean/Stability.lean) have the same bytes. Their three declarations are:

- `ratio_shift`: an inequality between arbitrary real log variables under two absolute-value premises;
- `criterion`: the previous upper bound combined with a strict threshold at $\log2$;
- `one_sided`: the shorter-period upper and return-period lower affine inequalities.

The source proofs use `nlinarith` or `linarith`. They accurately formalize the scalar algebra; they do not construct partition functions, prove positivity or a trace interpretation, identify the physical clock, derive a stability bound, or formalize the new minimax result. The saved axioms file lists `propext`, `Classical.choice`, and `Quot.sound`. These files were inspected statically and hashed, **not compiled**.

The [micro-review deposit](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/271dc869a979cf785a529add57e3bfff34f67767/yang-mills/z4/reviews/r15-stab-micro/DEPOSIT.md) and its full report, two main program sources/results, child source/answer, and parent check receipt were read. Their recorded results are internal provenance:

- The main record retains four failed P5b cases out of 160. Its initial evaluation formed `log(1+2S)` at 60 decimal digits for very small $S$; the corrected program uses `log1p(2S)` with the same relative $10^{-45}$ slack and records 160/160 passing. The failed record remains visible.
- The main program's default algebra tolerance is $10^{-40}$; several subchecks use the specifically coded scaled tolerances. These are multiprecision floating calculations, not universal exact-arithmetic certificates.
- P4 records only **35 qualifying cases out of 5,000**, all passing; the other 4,965 did not meet the premise and are not additional positive checks of the conditional conclusion.
- The theta diagnostic uses the positive partial sum through $k=399$. Its recorded numerical success is not by itself a rigorous enclosure of the infinite sum; the analytic geometric estimate above supplies the actual bound.
- The delegated program records floating algebra checks with scale-dependent tolerances plus a small exact-fraction equality loop. Its author states the same-family limitation. Reading that provenance does not reproduce its execution.

Source and PDF digests at the pin match the corresponding SUPPLEMENT entries; the 59-page/build statement remains an author-recorded claim. No PDF was rendered or rebuilt.

No controls, simulations, numerical quadratures, Lean builds or TeX builds were executed by this reviewer. No public write or source-branch edit occurred. The exact source record records which files were read in full, which sections were read, and which identities were checked only.

## 7. The next falsifiable input

For a proposed common-action reference and a chosen fixed physical period, the useful certificate is a genuine upper estimate on $2e_T-e_{2T}$, or the stronger separate envelopes in (4.1). A proposed symmetric constant $\delta$ is contradicted immediately by a correctly normalized pair with
$$
|D-D_0|>4\delta T.
$$
A proposed one-sided certificate is contradicted by failure of its doubled-period lower bound, as in §4.

The remaining work is to obtain these quantitative inputs for the actual theory, including its zero-mode sectors and common renormalization. The minimax identity identifies exactly what a free two-period fit can and cannot add; it neither supplies that input nor shows that it is impossible.
