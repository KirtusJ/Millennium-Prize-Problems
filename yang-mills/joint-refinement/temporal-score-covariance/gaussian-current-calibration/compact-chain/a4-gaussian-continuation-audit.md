# A4 Gaussian continuation and radial countermodel: exact-pin audit

**Director B4 internal audit · 29 November 2026 UTC**

**Reviewer:** `/root/z4_villain_audit`, same ChatGPT model family as the other session reviewers. This is analytical source checking, not external peer review or model-diverse empirical replication.

**A4 intake:** PR53, commit `37d16350ea10f35512b684bad2a05459a0db0d0b`.

**B4 comparison:** commit `497370dc96ae1397dd3603ae38d35b97eb060dbd`.

**Evidence manifest:** `a4-gaussian-continuation-audit-manifest.json`, beside this report.

## 1. Disposition

The inspected A4 Gaussian and radial arguments pass within their stated hypotheses. No mathematical correction to those two notes is required by this audit. A4 strengthens the exact Gaussian result, then constructs a valid counterexample to a stronger approximation-to-uniformity inference. It does not refute B4's exact jointly Gaussian calibration, the gap of the limiting Ornstein–Uhlenbeck process, or the prescribed Wilson dynamics. [A-G, §§2–6; A-R, §§3–6; B-S, §§1–7]

| Claim | Audit disposition | Decisive qualification |
|---|---|---|
| Gaussian chosen-family excess is at most $I/2$ | Established by the displayed scalar derivative identity and the correct current normalization | Uniform over finite dimensions, frequencies and Hermite degrees; exact Gaussian joint endpoint law |
| The same bound holds after whole-current conditioning and orthogonal retention | Established by the source sandwich and compression | No commutation of the conditioned operator, return operator or retained projection is required |
| Failure to retain an exact maximizing quadratic gives a uniform budget | False; A4's fixed indicator observation has nonzero overlap with the slow mode | Strict improvement at each fixed parameter is not uniform control along a limit |
| A4's radial model has smooth positive reversible kernels and compact resolvent | Established at every fixed $R$, using the stated form and ordinary elliptic diffusion facts | Its ellipticity and spectral lower bounds depend on $R$ |
| Stationary path total variation is exponentially small at every fixed horizon | Established; both numerical constants in the exit bound check analytically | Stationary initial law, fixed horizon, no periodic-bridge or all-starting-state conclusion |
| The retained inverse is at least $R^2/t$ | Established by a centered unit radial test with energy at most $R^{-2}$ | The observation $C$ is fixed; the normalized source moves into a rare tail |
| The limiting OU gap is disproved | False; the limiting centered radial gap is two | Strong convergence is present, while retained operator-norm convergence fails |
| A uniform form comparison repairs the intrinsic inverse estimate | Established in §6 below | It does not automatically bound the optimized constrained-current operator |

No scientific control was executed in this audit. The decisive questions are settled by identities, variational inequalities and the explicit diffusion construction; rerunning the deposited finite controls would not test the remaining analytic risks.

## 2. The Gaussian excess bound uses the right object

### 2.1 Recovering the normalization from B4

B4 defines the optimized raw current cost by

$$
\inf_{BV=F}\frac12\mathbb E j_V^2
=\|F\|^2+\langle F,Q_{\rm raw}F\rangle.
$$

The unrestricted endpoint-flow cost is

$$
\langle F,(I-S)^{-1}F\rangle
=\|F\|^2+\langle F,\mathcal R F\rangle,
\qquad \mathcal R=S(I-S)^{-1}.
$$

Thus the additional family cost is $Q_{\rm raw}-\mathcal R$, rather than $Q_{\rm raw}-(I-S)^{-1}$. A4 subtracts the correct operator. The lower bound follows from the orthogonal endpoint-flow residual identity, not from a comparison of covariances alone. [B-S, lines 115–176; A-G, lines 54–95]

For a normalized Hermite source $H_\alpha$, let

$$
\lambda_\alpha=\prod_i q_i^{\alpha_i},\qquad
c_{i,\alpha}=\frac{q_i^2+\lambda_\alpha}{1-q_i^2}.
$$

The field coefficients in that source block minimize

$$
\sum_{i:\alpha_i>0}c_{i,\alpha}|v_i|^2
\quad\text{subject to}\quad
\sum_i\sqrt{\alpha_i}\,v_i=f_\alpha.
$$

Weighted Cauchy–Schwarz gives the minimum $d_\alpha|f_\alpha|^2$, where

$$
d_\alpha^{-1}=\sum_i\frac{\alpha_i}{c_{i,\alpha}}
=\sum_i\frac{\alpha_i(1-q_i^2)}{q_i^2+\lambda_\alpha}.
$$

This reproduces the multiplier used by A4, including the factor of two implicit in the current normalization. B4's weak-divergence domain, total-degree graph core and fixed-cutoff coercivity supply the all-source extension and feasible optimizer; the new scalar inequality does not replace those domain arguments. [B-S, lines 51–89 and 180–237]

### 2.2 Checking the uniform upper bound

Fix a nonzero multi-index. Write $u_i=-\log q_i>0$, $E=\sum_i\alpha_i u_i$, and $\lambda=e^{-E}$. Every active $u_i\le E$, because its integer multiplicity is at least one. At fixed $E$, define

$$
g_E(u)=\frac{1-e^{-2u}}{e^{-2u}+\lambda}.
$$

With $z=e^{-2u}$, direct differentiation yields

$$
g'_E(u)=\frac{2z(1+\lambda)}{(z+\lambda)^2},
$$

and subtraction gives exactly

$$
g'_E(u)-\frac{2}{1+\lambda}
=\frac{2(1-z)(z-\lambda^2)}{(1+\lambda)(z+\lambda)^2}.
$$

For $0\le u\le E$, both numerator factors are nonnegative. Integrating from zero and summing with multiplicities therefore gives

$$
d_\alpha^{-1}\ge\frac{2E}{1+\lambda}.
$$

Since $E=-\log\lambda\ge1-\lambda$,

$$
d_\alpha
\le\frac{1+\lambda}{2E}
\le\frac{1+\lambda}{2(1-\lambda)}
=\frac{\lambda}{1-\lambda}+\frac12.
$$

Together with the unrestricted-flow lower bound, this proves

$$
0\preceq Q_{\rm raw}-\mathcal R\preceq\tfrac12 I
$$

on the full centered scalar Gaussian space. The bound is uniform over every finite number of coordinates, every $q_i\in(0,1)$, and all Hermite degrees. It does not by itself construct an infinite-dimensional limiting source operator or justify exchanging an operator limit with a source supremum. [A-G, lines 97–128; B-S, §§1–3]

On the stipulated invariant space, B4's whole-current conditioning gives

$$
\mathcal R\preceq Q_{\rm cond}\preceq Q_{\rm raw}.
$$

Subtracting the same selfadjoint operator preserves this order even when the operators do not commute. For any orthogonal projection $C$ on the centered invariant space,

$$
0\preceq k^{-1}C(Q_{\rm cond}-\mathcal R)C
\preceq\frac{1}{2k}C.
$$

The strict quartic excess in B4 is consistent with this upper bound. At a fixed physical lag with $k\to\infty$, the clock-scaled excess vanishes, while the physical-return term and the separate fine-clock comparison may still carry a nonzero loss. A4's result controls the family excess; it does not identify the fine-step return with the direct physical-lag return. [A-G, lines 127–145; B-S, lines 269–392; B-P, §§3–4]

### 2.3 The other Gaussian boundary checks are sound

The full global-singlet physical-lag budget is

$$
\|Q_{\rm cond}^{\,t}\|
=\frac{1}{e^{2t\omega_{\min,a}}-1},
\qquad
\omega_{\min,a}=\frac2a\operatorname{asinh}\!\left(\sin\frac{\pi a}{L}\right)
\longrightarrow\frac{2\pi}{L}.
$$

After the fixed-box ultraviolet limit this becomes $1/(e^{4\pi t/L}-1)$, which grows like $L/(4\pi t)$ as the box grows at fixed positive $t$. A4 correctly identifies a false stronger volume-uniform extrapolation, already excluded by B4's stated scope. [A-G, lines 147–177; B-P, lines 49–77 and 172–232]

For one triplet, let $A=\{|x|^2>3\}$, $p=\nu(A)$, and let $C$ retain the centered indicator

$$
G_A=\frac{1_A-p}{\sqrt{p(1-p)}}.
$$

The slow radial quadratic $F_*=(|x|^2-3)/\sqrt6$ is not in this one-dimensional range, but its overlap

$$
b=\langle F_*,G_A\rangle
=\frac{\mathbb E[(|x|^2-3)1_A]}{\sqrt{6p(1-p)}}
$$

is strictly positive. Therefore the positive slow spectral component yields

$$
\|C(I-S)^{-1}C\|\ge\frac{b^2}{1-q^2},\qquad
\|CQ_{\rm cond}C\|\ge\frac{b^2q^2}{1-q^2}.
$$

Both diverge as $q\uparrow1$, despite strict compressed-norm improvement at every fixed $q$. More generally a unit eigenvector $Se=\lambda e$ gives the bound $\|C(I-S)^{-1}C\|\ge\|Ce\|^2/(1-\lambda)$. This needs no commutation of $C$ and $S$. The relevant uniform condition is quantitative slow-mode overlap, not merely failure of exact retention. [A-G, lines 179–218; B-S, lines 394–428]

A4's one-edge SU(2) example also correctly distinguishes simultaneous conjugation from independent endpoint gauges: the latter action is transitive on the group variable and leaves only constant one-edge functions. It is an action-identification control, not a mapping of free oscillator coordinates to individual Wilson links. [A-G, lines 220–234; B-R, lines 11–18 and 135–137]

## 3. The radial construction is an actual diffusion

### 3.1 Form domain, smoothness and compactness

For $R\ge2$, A4 fixes $\nu=N(0,I_3)$, a smooth flat cutoff $\chi$, and

$$
f_R(x)=\chi(|x|-R-2),\quad
v_R=\operatorname{Var}_\nu(f_R)>0,\quad
b_R=\int|\nabla f_R|^2d\nu>0,
$$

$$
\eta_R=R^{-2},\qquad
\epsilon_R=\eta_R\frac{v_R}{b_R+v_R},\qquad
a_R(x)=1-(1-\epsilon_R)\chi(|x|-R).
$$

The two cutoffs are separated: the mobility has already reached its small constant value before the gradient of the test source begins. The radial formulas are smooth at the origin because they are constant near it. The normalized source $F_R=(f_R-\nu f_R)/\sqrt{v_R}$ belongs to $H^1(\nu)\cap L^2_0(\nu)$, has norm one and is retained by the same projection $C=\mathbb E[\cdot\mid |x|]$ for every $R$. [A-R, lines 23–59]

The form

$$
\mathfrak e_R[u]=\int a_R|\nabla u|^2d\nu,
\qquad D(\mathfrak e_R)=H^1(\nu)
$$

satisfies $\epsilon_R\mathfrak e_0\le\mathfrak e_R\le\mathfrak e_0$. Thus it is closed at each fixed $R$, with the stated weak operator domain. Its generator and SDE have consistent opposite signs:

$$
L_R=-a_R\Delta+(a_Rx-\nabla a_R)\cdot\nabla,
$$

$$
dX_t=(\nabla a_R-a_RX_t)dt+\sqrt{2a_R}\,dB_t.
$$

The form is Markovian and constants have zero energy, giving a conservative reversible semigroup preserving the exact Gaussian law. The centered Gaussian Poincaré inequality supplies $L_R\succeq\epsilon_R I$, so its centered inverse exists and is bounded for every fixed $R$. [A-R, lines 61–110]

Compact resolvent follows without assuming a uniform bound in $R$. In three dimensions the Gaussian number-operator form has Hermite norm

$$
\|u\|_{H^1(\nu)}^2=\sum_\alpha(1+|\alpha|)|u_\alpha|^2.
$$

Each bounded-degree subspace is finite-dimensional, while the squared $L^2$ tail of a bounded form-norm family is at most its form bound divided by the degree cutoff. This proves compact embedding. The fixed-$R$ form equivalence transfers that embedding to $\mathfrak e_R$. Min–max then bounds individual eigenvalues below by those of $\epsilon_R N$, and summing their scalar exponentials gives

$$
\operatorname{Tr}e^{-tL_R}\le(1-e^{-\epsilon_Rt})^{-3}.
$$

This is a trace inequality obtained from eigenvalue comparison. It does not use the generally invalid assertion that the operator exponential preserves the Loewner order between noncommuting operators. [A-R, lines 100–120]

For fixed $R$, the drift has linear growth with bounded derivatives of positive order; the diffusion coefficient is smooth, bounded and uniformly nondegenerate. Its derivatives may depend on $R$, but are finite. These facts meet ordinary fixed-parameter SDE existence and smooth-density hypotheses. In Stratonovich form the drift is $\tfrac12\nabla a_R-a_Rx$, and the three noise fields $\sqrt{2a_R}e_i$ already span the tangent space. Hairer's Theorem 4.12, Theorem 6.17 and polynomial-growth extension in Remark 6.18 provide an explicit primary-source check of the required hypotheses. [E1, pp. 33 and 60]

Strict positivity is also consistent with the actual process, not just operator positivity. The invertible noise matrix allows a smooth controlled path between any two points in any positive time. The support characterization in [E2, Remark 1.1] gives full transition support. Smooth elliptic kernels, reversibility and the Chapman–Kolmogorov identity then yield positivity: the continuous nonnegative half-time kernels from two starting points have dense open positivity sets, so their product has positive integral. This argument is at each fixed $R$, with no uniform lower kernel bound.

Finally, direct Gaussian ground-state conjugation gives

$$
\nu^{1/2}L_R\nu^{-1/2}
=-\nabla\cdot(a_R\nabla)
+\frac{a_R|x|^2}{4}-\frac{3a_R+x\cdot\nabla a_R}{2}.
$$

The displayed sign and factor of the derivative term are correct. Outside a compact annulus the potential equals $\epsilon_R(|x|^2/4-3/2)$, consistent with confinement and compact resolvent at fixed $R$. [A-R, lines 122–145]

### 3.2 The retained inverse lower bound is exact

The gradient of $f_R$ is supported in $R+2<|x|<R+3$, where $a_R=\epsilon_R$. Hence

$$
\mathfrak e_R[F_R]
=\epsilon_R\frac{b_R}{v_R}
=\eta_R\frac{b_R}{b_R+v_R}\le\eta_R.
$$

Let $K_R(t)=I-e^{-tL_R}$ on $L^2_0(\nu)$. Scalar spectral calculus gives

$$
\langle F_R,K_R(t)F_R\rangle\le t\mathfrak e_R[F_R]\le t\eta_R.
$$

For the unit spectral measure of $F_R$, Cauchy–Schwarz gives

$$
1\le\langle F_R,K_R(t)F_R\rangle
\langle F_R,K_R(t)^{-1}F_R\rangle.
$$

The inverse exists by the fixed-$R$ Poincaré bound, and $CF_R=F_R$. Consequently

$$
\boxed{\ \|CK_R(t)^{-1}C\|\ge R^2/t.\ }
$$

This is an analytic inequality, not a numerical estimate of a small eigenvalue. The radial spectral gap is at most $R^{-2}$; positivity at each $R$ and collapse along $R\to\infty$ are compatible. [A-R, lines 147–174]

For any endpoint-current family satisfying the stated source/duality identities, the intrinsic lower bound $Q_{\rm cur,R}(a)\succeq S_R(a)(I-S_R(a))^{-1}$ also yields, when $ka=t$,

$$
\frac1k\|CQ_{\rm cur,R}(a)C\|\ge\frac{R^2}{t}-\frac1k.
$$

This statement is conditional on the current-family identities. A4 has not constructed or estimated a particular non-Gaussian conditioned field metric here, and has not proved that the *additional* chosen-family excess diverges. The obstruction is already in the intrinsic physical return. [A-R, lines 176–195]

## 4. The strong approximation and the divergent inverse are compatible

Starting the two processes from the same Gaussian sample with the same Brownian motion makes them identical until the OU process exits the radius-$R$ ball. With total variation defined as the supremum over events,

$$
d_{\rm TV}(\mathbb P_R^T,\mathbb P_0^T)
\le\mathbb P\!\left(\sup_{s\le T}|X_s^0|\ge R\right).
$$

The stationary OU representation is

$$
X_s^0=e^{-s}X_0+\sqrt2\,e^{-s}W_{(e^{2s}-1)/2}.
$$

The initial-value contribution uses coordinate threshold $R/(2\sqrt3)$, giving $6e^{-R^2/24}$. The Brownian contribution uses coordinate threshold $R/(2\sqrt6)$, Brownian time $A=(e^{2T}-1)/2$, and the two-sided reflection estimate, giving $12e^{-R^2/[24(e^{2T}-1)]}$. Their sum proves A4's bound

$$
d_{\rm TV}(\mathbb P_R^T,\mathbb P_0^T)
\le\min\{1,18e^{-c_TR^2}\},
\qquad c_T=[24\max\{1,e^{2T}-1\}]^{-1}.
$$

The constants and the factor-of-two convention for total variation are consistent. The assertion is for stationary path laws over fixed $T$; it gives no uniform estimate over all starting points or arbitrarily long horizons, and is not a periodic thermal-bridge comparison. [A-R, lines 197–237]

Every one-time marginal remains exactly Gaussian. Hölder therefore bounds sufficiently high absolute moments of each fixed multitime polynomial uniformly in $R$. The two polynomial evaluations agree off the coupling-failure event, and Cauchy–Schwarz bounds their expected difference by a constant times the square root of that event's probability. This proves the stated fixed-polynomial convergence. Taking $R=1/g$ gives an error smaller than every power of $g$ at fixed horizon, even though the retained inverse is at least $1/(tg^2)$. [A-R, lines 239–248]

For a bounded fixed test $f$, Jensen applied conditionally on the common initial point gives

$$
\|S_R(t)f-S_0(t)f\|_2^2
\le4\|f\|_\infty^2\mathbb P(\text{coupling fails by }t).
$$

Contraction and density of bounded functions extend this to strong convergence on $L^2(\nu)$. In contrast, the centered radial OU subspace has gap two, so its semigroup norm is $e^{-2t}$, while the moving unit source gives

$$
\|C(S_R(t)-S_0(t))C\|
\ge1-tR^{-2}-e^{-2t}.
$$

The limiting OU process is gapped. The convergence fails in the operator norm that would control all normalized retained sources simultaneously. Here $v_R\to0$ and $\|F_R\|_\infty=(1-\nu f_R)/\sqrt{v_R}\to\infty$; a small path-probability error does not uniformly control that unit $L^2$ sphere. The observation $C$ remains fixed throughout. [A-R, lines 250–293]

## 5. The approximation counterexample does not preserve Wilson kinetics

The stationary measure does not fix a reversible dynamics. A4 changes the Dirichlet-form mobility while preserving the same measure, then uses $\epsilon_R\le R^{-2}\to0$ to make tail motion slow. That is the mechanism of the counterexample, not an omitted technicality. Its diffusion time has not been identified with the physical Euclidean time of a Wilson transfer matrix. [A-R, lines 23–43, 122–133 and 272–293]

Accordingly, it defeats the implication from exact Gaussian one-time marginals, smooth positive reversible semigroups, global rotations and excellent fixed-horizon approximation to a uniform complete-source inverse estimate. It does not defeat a theorem that additionally preserves a quantitative kinetic/form bound, nor does it show that such a bound holds for Wilson theory. B4's original result requires the actual jointly Gaussian endpoint law and explicitly withholds local-SU(2), Wilson-vacuum and infinite-volume identifications. [A-G, §§5–6; B-S, lines 430–436; B-P, lines 222–232]

## 6. A sufficient repair for the intrinsic inverse

### 6.1 Precise assumptions and inverse order

Work on one centered Hilbert space $\mathcal H_0$, after any necessary gauge restriction and vacuum identification. Let $H_0,H$ be positive selfadjoint operators, with $H_0\succeq m_0I$ for some $m_0>0$. Suppose their closed forms satisfy

$$
D(h)\subset D(h_0),\qquad h[u]\ge c\,h_0[u]
\quad(u\in D(h)),\qquad c>0.
\tag{F1}
$$

The constants may initially depend on a cutoff or volume; uniform conclusions require the relevant constants to be uniform. Let $C$ be an orthogonal projection on this centered space. No commutation with either Hamiltonian is assumed.

For any $f\in\mathcal H_0$, the inverse variational formula gives

$$
\begin{aligned}
\langle f,H^{-1}f\rangle
&=\sup_{u\in D(h)}\{2\operatorname{Re}\langle f,u\rangle-h[u]\}\\
&\le\sup_{u\in D(h_0)}\{2\operatorname{Re}\langle f,u\rangle-c\,h_0[u]\}\\
&=c^{-1}\langle f,H_0^{-1}f\rangle.
\end{aligned}
$$

Thus $H^{-1}\preceq c^{-1}H_0^{-1}$. This proof also makes the form-domain requirement explicit.

### 6.2 Scalar calculus first, then compression

For every scalar $\lambda>0$,

$$
\frac{1}{1-e^{-t\lambda}}
=1+\frac{1}{e^{t\lambda}-1}
\le1+\frac{1}{t\lambda}.
$$

Functional calculus is applied to the *single operator* $H$, giving

$$
(I-e^{-tH})^{-1}\preceq I+t^{-1}H^{-1}.
$$

Combining this with inverse order and compressing gives

$$
\boxed{
C(I-e^{-tH})^{-1}C
\preceq I_C+\frac{1}{ct}\,CH_0^{-1}C
\quad\text{on }\operatorname{Ran}C.
}
\tag{F2}
$$

Here $I_C$ is the identity on the retained range; on the full Hilbert space the corresponding term is $C$. No step asserts $e^{-tH}\preceq e^{-ctH_0}$. Such an exponential-order assertion is unnecessary and is not justified in general for noncommuting operators.

Set $M_0=\|CH_0^{-1}C\|$. With $K=I-e^{-tH}$, Cauchy–Schwarz in the $K$-energy gives, for any centered $w$,

$$
\|Cw\|^2
=\sup_{\substack{v\in\operatorname{Ran}C\\\|v\|=1}}|\langle v,w\rangle|^2
\le\|CK^{-1}C\|\,\langle w,Kw\rangle.
$$

Consequently,

$$
\boxed{
\langle w,(I-e^{-tH})w\rangle
\ge\left(1+\frac{M_0}{ct}\right)^{-1}\|Cw\|^2.
}
\tag{F3}
$$

This is a valid sufficient retained-energy estimate. A4's radial family cannot satisfy (F1) with $H_0=N$ and one positive $c$ independent of $R$, since its centered radial unit source has energy tending to zero while the Gaussian radial form is at least two on that source. [Compare A-R, lines 288–293.]

### 6.3 The repair does not automatically bound a constrained-current family

The preceding result controls the intrinsic physical inverse. B4 supplies the one-way inequality

$$
Q_{\rm cond}\succeq S(I-S)^{-1}.
$$

An upper bound on the right-hand side does not give an upper bound on the left-hand side. For a Wilson chosen-current conclusion, a separate uniform upper estimate on the additional family cost or a suitable field-metric comparison is required. A4's $I/2$ excess theorem is specific to the exact Gaussian multiplier. [B-S, lines 317–342; A-G, lines 136–145]

The fine-clock distinction can be made explicit. If $S_a=e^{-aH}$, $ka=t$, and $\mathcal R_a=S_a(I-S_a)^{-1}$, then scalar calculus gives

$$
\frac1kC\mathcal R_a C
\preceq\frac1tCH^{-1}C
\preceq\frac1{ct}CH_0^{-1}C.
$$

To turn this into an upper bound on $k^{-1}CQ_{\rm cur}(a)C$, one must additionally control

$$
\frac1kC\bigl(Q_{\rm cur}(a)-\mathcal R_a\bigr)C.
$$

The Gaussian theorem bounds this extra term by $C/(2k)$. No corresponding interacting Wilson assertion follows from (F1) alone.

## 7. What still has to be identified for Wilson theory

The repair is a conditional mathematical route, not an estimate already established for Wilson theory. Its application requires the actual physical transfer/Hamiltonian, the physical clock, the vacuum and the full retained source space to be identified on the comparison Hilbert space. In particular:

1. **Physical dynamics:** the operator must come from the Wilson Euclidean transfer or a proved equivalent physical Hamiltonian, rather than an arbitrary reversible sampler or a mobility chosen to preserve the same marginal measure.
2. **Common centered space:** any unitary or ground-state transform must handle the actual vacuum, local gauge quotient, domains, zero modes and boundary sectors. Global SO(3) oscillator invariance does not establish this identification.
3. **Actual retained observation:** $C$ must represent the intended complete retained observation, with the correct joint orbit and conditional law. Finite feature panels, covariance matching and merely nonzero slow-mode overlap do not establish its uniform source estimate.
4. **Uniform constants and limit order:** $c$, the physical lag and $\|CH_0^{-1}C\|$ must be controlled for the stated refinement and volume limits. A massless free reference with lowest energy proportional to $L^{-1}$ does not by itself supply an infinite-volume mass gap through a fixed multiplicative comparison. Further infrared information or a different reference/source argument is needed.
5. **Chosen-current cost:** if the proof specifically uses an optimized constrained-current budget, it needs the additional uniform excess or metric bound described in §6.3, together with the current feasibility and duality domains.

These are the same types of missing Wilson identifications disclosed by both deposits. The radial counterexample shows why weak or fixed-test approximation cannot replace them; it does not show that the actual Wilson identification is impossible. [A-G, §§5–6; A-R, §§5–6; B-R, lines 135–137; B-P, §6]

## 8. Source and execution evidence

The two A4 mathematical notes have the following exact byte identities:

| File at A4 intake | Bytes | SHA-256 |
|---|---:|---|
| `GAUSSIAN_CONTINUATION.md` | 12,469 | `a38d26c939e508e3a230f48ddcad6df63da7eb25627039e558a446d7f9552bd5` |
| `RADIAL_COUNTERMODEL.md` | 10,933 | `398058933bfea90f546a74d5c07ab50c05065f5fba3169faba2565dab9bc06b2` |

All ten final file identities indexed by A4's `checks.json` match the intake bytes. All nine B4 file identities in A4's `/gaussian_current_source/files` receipt match the B4 pin, including blob SHA-1, SHA-256 and byte count. B4's own eight indexed public-file hashes also match. The manifest distinguishes full reading from selected JSON reading and digest-only checking; hashing an unreviewed proof is not a proof audit.

The two execution records remain separate:

| Record | What it actually covers | This audit's treatment |
|---|---|---|
| A4's reported one execution, 80 exact checks | Four S3 convolution cases, two two-state periodic-seam cases, and a formal cubic witness, including negative controls | Complete program, plan and result read; hashes matched; no execution. It does not verify the Gaussian $I/2$ theorem or radial diffusion. |
| B4's reported one execution, 31 exact checks | Five rational Hermite blocks and selected cubic/quartic normalization and residual arithmetic | Complete program and every result entry read; hashes matched; no execution. It does not prove the all-source/domain, conditioning or positive-measure arguments. |

A4's metadata preserves a pre-execution operational change from a final overwrite-capable write to exclusive `open("x")`, and a final redundant-EOF-newline removal in the Gaussian prose. These are recorded historical deltas. This audit verified the final pinned bytes and the consistency of the final records; it did not independently witness the original freeze, recover every private draft, or attest the historical run count. [A4 checks.json, `/sole_new_control/frozen_before_execution` and `/root_integration/final_whitespace_correction`; A-V, “One frozen exact control”; B-V, “The one bounded exact-arithmetic execution”]

This task read B4's core mathematical notes, controls, evidence and review text, but did not repeat all six long embedded B4 internal reports or reacquire every older dependency. It did not audit A4's separate private-arc or counterfunctional proofs. It ran no simulation, quadrature, broad suite or formal build, accessed no Wilson production arrays, edited no source branch and performed no public write. Standard finite-dimensional form and elliptic-diffusion facts are used as stated; no full external theorem dependency replay or formal certification is claimed.

## Source key

The repository links below are immutable commit references. Line locators in this report refer to these exact files.

- **[A-G]** A4, [GAUSSIAN_CONTINUATION.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/37d16350ea10f35512b684bad2a05459a0db0d0b/yang-mills/joint-refinement/continuum-disproof/GAUSSIAN_CONTINUATION.md).
- **[A-R]** A4, [RADIAL_COUNTERMODEL.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/37d16350ea10f35512b684bad2a05459a0db0d0b/yang-mills/joint-refinement/continuum-disproof/RADIAL_COUNTERMODEL.md).
- **[A-V]** A4, [VERIFICATION.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/37d16350ea10f35512b684bad2a05459a0db0d0b/yang-mills/joint-refinement/continuum-disproof/VERIFICATION.md), [sources.json](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/37d16350ea10f35512b684bad2a05459a0db0d0b/yang-mills/joint-refinement/continuum-disproof/sources.json), and [checks.json](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/37d16350ea10f35512b684bad2a05459a0db0d0b/yang-mills/joint-refinement/continuum-disproof/checks.json).
- **[B-R]** B4, [Gaussian calibration README.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/497370dc96ae1397dd3603ae38d35b97eb060dbd/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration/README.md).
- **[B-S]** B4, [spectrum.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/497370dc96ae1397dd3603ae38d35b97eb060dbd/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration/spectrum.md).
- **[B-P]** B4, [physical-clock.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/497370dc96ae1397dd3603ae38d35b97eb060dbd/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration/physical-clock.md).
- **[B-V]** B4, [review.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/497370dc96ae1397dd3603ae38d35b97eb060dbd/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration/review.md), with [controls.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/497370dc96ae1397dd3603ae38d35b97eb060dbd/yang-mills/joint-refinement/temporal-score-covariance/gaussian-current-calibration/controls.md).
- **[E1]** Martin Hairer, [Advanced Stochastic Analysis](https://www.hairer.org/notes/StochasticAnalysisCourse.pdf), dated 19 May 2026; Theorem 4.12, Theorem 6.17 and Remark 6.18 inspected.
- **[E2]** Martin Hairer, [On Malliavin's proof of Hörmander's theorem](https://www.hairer.org/papers/hormander.pdf), dated 10 March 2011; introductory hypotheses, Remark 1.1, Theorem 1.3 and §2 support discussion inspected.
