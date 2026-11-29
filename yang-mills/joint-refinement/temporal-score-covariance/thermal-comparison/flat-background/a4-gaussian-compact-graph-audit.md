# B4 source audit: the massive Gaussian graph residual and compact-phase extension

**Verdict: no required mathematical correction was found in the three audited manuscripts at A4 PR58 pin 18fdb4f9ca89d257a190f554e08d38d0f901660b.** The entire aligned entrance graph loses the centered prediction of the specified flowed observable despite its physical spacing tending to zero. The positive best-approximation error, the compact-phase matching estimate, and the positive normalized residual response follow in the stated fixed-volume massive Gaussian model. The new scalar density constant is correct and sharp under its interval assumptions.

The scope matters: this is one complete aligned coarse spatial graph on the entrance slice, with one positive orientation per edge. It is not the union of all translated blockings or all possible paths. The compact target removes the need to lift an observed fine phase, but neither its sine embedding nor the pushforward probability law supplies compact gauge-equivariant Wilson flow. No signed interacting Wilson estimate is proved.

## 1. Exact sources, dependencies and evidence

The proof audit covers the full texts of:

- [GAUSSIAN_GRAPH_RESIDUAL.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/18fdb4f9ca89d257a190f554e08d38d0f901660b/yang-mills/joint-refinement/continuum-interface/GAUSSIAN_GRAPH_RESIDUAL.md): the local Gaussian law, whole-graph conditioning, best approximation, Fourier limits, thin normalization and response.
- [COMPACT_PHASE_EXTENSION.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/18fdb4f9ca89d257a190f554e08d38d0f901660b/yang-mills/joint-refinement/continuum-interface/COMPACT_PHASE_EXTENSION.md): the equal-time square-sum estimate, normalized sine embedding, projection limit and response transfer.
- [G4_GRAPH_REVIEW.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/18fdb4f9ca89d257a190f554e08d38d0f901660b/yang-mills/joint-refinement/continuum-interface/G4_GRAPH_REVIEW.md): sequential density bounds, the new sharp scalar factor, the $C=6c_+\log L$ endpoint and the original pair ceiling for offset seams.

The new directory README, VERIFICATION, sources and checks records were also read. Their weighted-window, stability and runtime claims are outside this lane. The Gaussian and compact proofs were checked from their precision, Fourier formulas and Gaussian identities, rather than accepted from review receipts.

The Wilson private-word geometry and all-representation one-word bound were already audited at A4 pins b1c41264e6f88d9b02ce04ff5e1dfaf5c5014e9a and 37d16350ea10f35512b684bad2a05459a0db0d0b. The late G4 sequential argument was already audited at 76ccd41e237540a0628f26c1cd10ac06e7aedce8. Those exact prior dependencies are reused, not relabeled as fresh control executions.

All seven acquired files match the Git blob identifiers and byte counts in the exact-pin GitHub directory. All six available companion pre-publication SHA256 values match checks.json; checks.json has no self-hash there. These are identity checks, not proof certification. No old Wilson pilot, production array, scientific control, numerical comparison, proof build or runtime worker was executed or reopened in this audit. This is same-family internal review.

## 2. Local mass, checkerboard conditioning and the entire graph

The Gaussian precision for each component is

$$
P_a=g^{-2}\bigl[-\Delta_{\rm latt}+(\mu a)^2\bigr],
\qquad g,\mu>0.
$$

Its eigenvalues are $g^{-2}a^2(\mu^2+\widehat p_a^2)>0$, including at zero momentum. The independent components and local mass are defining features of this comparison, not a gauge fixing of the Wilson law. No pin, global mean constraint or omitted zero mode is needed.

The selected graph variables have checkerboard-even starting vertices. Even fine periods make this parity compatible with all periodic cuts. For a fixed component no two selected variables are nearest neighbors, so the selected principal precision matrix is diagonal. Different components have no cross precision. Conditioning on the complete real complement $B$ therefore gives simultaneous independence with

$$
v_a=\frac{g^2}{8+(\mu a)^2}.
$$

This checks the whole selected set, not merely one path at a time. Each even-length word contains exactly $m/2$ selected variables. Different coarse edges have disjoint fine-edge supports; shared vertices do not merge distinct component coordinates. Inverse edges add no new independent variables.

Every conditional unwrapped word sum thus has variance $mv_a/2$, with arbitrary complement-dependent mean. Its nonconstant wrapped Fourier coefficients have modulus $e^{-q^2mv_a/4}$, giving the source’s uniform bound

$$
\varepsilon_a
=\frac{2e^{-mv_a/4}}{1-e^{-mv_a/4}}.
$$

Conditional word independence is justified here by the Gaussian diagonal-precision calculation. It is distinct from the dependent Wilson-word recursion in the third manuscript.

For $m_K=2^{\lceil\log_2K^2\rceil}$, $a_K=R2^{-K}$, and fixed $g,\mu,R,T_s,T_t$, the complete graph has
$n_K=3(T_s/(a_Km_K))^3$. Since $v_a\ge v_*>0$,

$$
\log(n_K\varepsilon_{a_K})
\le-\frac{v_*}{4}K^2+3K\log2+O(\log K).
$$

Hence $\eta_K=(1+\varepsilon_{a_K})^{n_K}-1\to0$. The joint conditional density is within $\eta_K$ of product Haar. Comparing centered conditional means to their Haar mean, and Haar variance to the actual marginal variance using its lower density bound, gives

$$
\operatorname{Var}(\mathbb E[G\mid B])
\le\gamma_K\operatorname{Var}(G),
\qquad
\gamma_K=\frac{\eta_K^2}{1-\eta_K}
$$

for every square-integrable graph test, once $\eta_K<1$. The adjoint gives the reverse conditional-operator bound. No replacement of actual graph variance by Haar variance is made. The coefficient may be capped at one, but its displayed value already tends to zero faster than any fixed power of $a_K$.

The stated divisibility and coarse-period hypotheses hold eventually in the $8R$-torus example. All these estimates keep the mass, coupling, physical volume and positive flow time fixed; they do not establish a simultaneous limit in those parameters.

## 3. Conditional projection and the best approximation error

For the fine contour current $j_a$ and heat-smoothed weights
$w_{s,a}=e^{(s/a^2)\Delta_{\rm sp}}j_a$, the source proves

$$
\|w_{s,a}\|_{\ell^2}^2
=\sum_i\langle j_{a,i},K_{a,2s}j_{a,i}\rangle
\le16C_{s,T_s}R^2a.
$$

The factor $a$ is correct: the fixed-time spatial heat kernel is bounded by $C a^3$, while $\|j_a\|_{\ell^1}=4R/a$. The Fourier lower bound
$\widehat{\mathbf p}_a^2\ge(4/\pi^2)|\mathbf p|^2$
provides a uniform summable heat-kernel bound on the fixed three-dimensional momentum lattice.

Conditional on $B$, the flowed angle has variance
$v_a\sum_{e\in S}w_{s,a,e}^2$. Cosine is one-Lipschitz, so

$$
\|F_{s,a}-\mathbb E[F_{s,a}\mid B]\|_2^2\le C_1a.
$$

For the entire-graph conditional projection $P_H$, the symmetric correlation bound and ordinary conditional-expectation contraction then give

$$
\sqrt{\operatorname{Var}(P_HF_{s,a})}
\le\sqrt{\gamma_a}\sqrt{\operatorname{Var}(F_{s,a})}
+\sqrt{C_1a}.
\tag{1}
$$

This is a bound on the centered projection. The uncentered projection tends to the limiting mean rather than to zero. On this sequence (1) also yields the useful quantitative consequence
$\operatorname{Var}(P_HF_{s,a})=O(a)$.

Once $V_{s,a}=\operatorname{Var}(\theta_{s,a})\to V_s>0$, Gaussian integration gives

$$
\operatorname{Var}(F_{s,a})
\longrightarrow\frac12(1-e^{-V_s})^2.
$$

Orthogonality of conditional expectation proves the full infimum statement:

$$
\inf_{G\in L^2(\sigma(H_a))}
\mathbb E|F_{s,a}-G|^2
=\operatorname{Var}(F_{s,a})
-\operatorname{Var}(P_HF_{s,a})
\longrightarrow\frac12(1-e^{-V_s})^2>0.
\tag{2}
$$

This does not depend on choosing a particular reconstruction algorithm or on a common coupling between different lattice cutoffs.

## 4. The fixed-volume covariance and normalization are proved within the model

The inverse dimensionless precision contributes $a^{-2}$, while the reciprocal number of lattice sites contributes $a^4/(T_tT_s^3)$. The exact link covariance therefore has the source’s factor
$g^2a^2/(T_tT_s^3)$. The two contour sums cancel the remaining $a^2$ when written using $J_{a,i}=a\sum_xj_{a,i}(x)e^{i\mathbf p\cdot x}$.

The periodic temporal Green function is

$$
G_{a,\omega_a}(t)=
\frac{e^{-\Omega_at}+e^{-\Omega_a(T_t-t)}}
{2\omega_a\sqrt{1+(a\omega_a/2)^2}\,(1-e^{-\Omega_aT_t})},
\quad
\Omega_a=\frac2a\operatorname{arsinh}(a\omega_a/2).
\tag{3}
$$

Solving the periodic nearest-neighbor Green equation verifies (3), including the square-root factor and both return terms.

The source’s bounds $\omega_a\ge(2/\pi)\omega$,
$\Omega_a\ge c_1\omega$, and $\sum_i|J_{a,i}|^2\le16R^2$ produce a summable majorant

$$
A\,
\frac{\exp[-(4s/\pi^2)|\mathbf p|^2
-c_1\omega\min(t,T_t-t)]}{\omega}.
$$

It applies whenever $s>0$ or $0<t<T_t$. Thus both the flowed equal-time variance and the thin positive-time covariances have the asserted limits. No finite limit is assumed for the thin equal-time variance. A nonzero contour Fourier mode, for example
$J_1(0,2\pi/T_s,0)=R(1-e^{2\pi iR/T_s})$, proves $V_s>0$.

The temporal continuum kernel is strictly positive and decreases for $0<t<T_t/2$. Since the contour spectral weights are nonnegative and not all zero,
$\mathcal C_s(R)>\mathcal C_s(2R)>0$ at the stated periods.

The thin normalization is the exact positive mean
$\kappa_a=e^{-V_{0,a}/2}$. Selecting the checkerboard thin-contour coordinates gives
$V_{0,a}\ge(2R/a)v_a\to\infty$, so this normalization genuinely vanishes. The Gaussian cosine identities then prove, without an external ceiling,

$$
H_a(t)
=\frac{\operatorname{Cov}(Q_a(0),Q_a(t))}{\kappa_a^2}
=\cosh\mathcal C_{0,a}(t)-1
$$

and

$$
\frac{\mathbb E[F_{s,a}(Q_a(R)-Q_a(2R))]}{\kappa_a}
\longrightarrow
D_s=e^{-V_s/2}
\{\cosh\mathcal C_s(R)-\cosh\mathcal C_s(2R)\}>0.
\tag{4}
$$

The same $\kappa_a$ is used at both lags. It is the comparison model’s exact loop factor, with no identification as an interacting Wilson counterterm.

## 5. The compact-phase sine embedding passes its quantitative test

Write $U=e^{iA}$, $c_a=e^{-\sigma_a^2/2}$, and $B_x^{\sin}=\sin A_x/c_a$. This is an observable function of the fine phase; no branch of its argument is chosen. The superscript distinguishes this embedding from the complete real complement $B$.

The equal-time spectral density is

$$
\mathscr S_a(k)
=\frac{g^2\coth(N_t\xi_a(k)/2)}
{2\sinh\xi_a(k)},
\qquad
\xi_a=2\operatorname{arsinh}(\lambda_a/2).
$$

Its conversion from the physical temporal kernel carries $g^2/a$, consistent with the covariance scaling above. The mass gives $N_t\xi_a\ge c_*\mu T_t>0$. With
$\lambda_a(k)^2\ge(\mu a)^2+(4/\pi^2)|k|^2$, Parseval reduces the covariance square-sum to

$$
\sum_z|C_a(z)|^2
\le C_*^2\frac a{T_s^3}
\sum_{\|n\|_\infty\le N/2}
\frac1{\mu^2+16|n|^2/T_s^2}.
$$

A shell of index $j$ has at most $26j^2$ points. Summing through $N/2$ gives exactly the stated bound

$$
\sum_z|C_a(z)|^2
\le C_*^2\left(\frac a{\mu^2T_s^3}+\frac{13}{16}\right).
\tag{5}
$$

The zero spatial-momentum term is included. Cauchy–Schwarz consequently bounds $\sigma_a^2$ uniformly and keeps $c_a$ bounded away from zero at the fixed physical parameters.

For the error $E_x=B_x^{\sin}-A_x$, direct Gaussian integration gives

$$
\mathbb E[B_x^{\sin}B_y^{\sin}]=\sinh C_a(x-y),\qquad
\mathbb E[B_x^{\sin}A_y]=C_a(x-y),
$$

and hence

$$
\operatorname{Cov}(E_x,E_y)
=\sinh C_a(x-y)-C_a(x-y).
\tag{6}
$$

The subtraction of the first Gaussian component is exact because the normalization is $c_a$. For $|C_a|\le M$,
$|\sinh C_a-C_a|\le(M\cosh M/6)|C_a|^2$.
Equation (5) therefore bounds the absolute covariance row sum uniformly. Its convolution-operator bound, combined with $\|w_{s,a}\|_{\ell^2}^2=O(a)$, proves

$$
\|\Theta^{\rm comp}_{s,a}-\theta_{s,a}\|_2^2=O(a),
\qquad
\|F^{\rm comp}_{s,a}-F_{s,a}\|_2=O(\sqrt a).
\tag{7}
$$

Conditional projection is an $L^2$ contraction, so the compact target has the same positive limit (2). Its centered graph-projection variance is also $O(a)$ on this sequence. This establishes the stated stronger information counterexample with a target measurable in the fine phases.

## 6. The normalized response uses two full real seams

The Gaussian action is local in time and has a positive transfer: its time-link Gaussian convolution is sandwiched by positive half-potential factors. At the aligned slices $R/2$ and $R/2+T_t/2$, conditioning on the complete real fields separates entrance and target halves.

For $X_a=(Q_a(R)-Q_a(2R))/\kappa_a$, reflection gives

$$
\|\mathbb E[X_a\mid\mathcal S]\|_2^2
=\frac{C_{Q,a}(R)+C_{Q,a}(3R)-2C_{Q,a}(2R)}
{\kappa_a^2}
\le H_a(R).
$$

All return terms are retained. Because $\mathcal S\subset\sigma(B)$, graph contraction yields the homogeneous all-$L^2$ response exclusion. Bounded graph-projection variances then imply that the lifted target’s positive limit (4) is carried by its residual.

The compact target comparison uses the same real Gaussian law. The two-half identity and contraction of conditional expectation give

$$
\left|\mathbb E[(F^{\rm comp}_{s,a}-F_{s,a})X_a]\right|
\le \|F^{\rm comp}_{s,a}-F_{s,a}\|_2\sqrt{H_a(R)}
=O(\sqrt a).
\tag{8}
$$

Thus its normalized response has the same positive limit. There is no inverse-$\kappa_a$ amplification of (7) in this argument. Substituting the ordinary variance of $X_a$ would not justify (8).

For the compact target, both the target and the thin-loop observables are functions of phases, so their expectations also define statements under the Gaussian phase pushforward. The real seams are legitimate auxiliary variables in that proof. They do not imply conditional independence given compact seam phases, a local compact action, or compact gauge covariance.

## 7. Sharp scalar density factor and inherited Wilson conclusion

For normalized $f,g\in[1-\varepsilon,1+\varepsilon]$, let $h=1-\varepsilon^2>0$. The two chord inequalities

$$
f^2\le2f-h,\qquad g^{-1}\le(2-g)/h
$$

have nonnegative right factors. Integrating their product and using
$\int fg\ge h$ gives

$$
\int f^2/g
\le\frac{4-2\int fg-h}{h}
\le1+\frac{4\varepsilon^2}{1-\varepsilon^2}.
$$

Taking $f=1+\varepsilon,g=1-\varepsilon$ on one Haar-half and the opposite values on the other attains equality. The sharpness claim is therefore correct for the scalar density assumptions.

Each sequential conditional step may use this factor, giving
$K_{\rm sharp}=\prod_i(1+4\varepsilon_i^2/(1-\varepsilon_i^2))$ and
$\delta_{\rm sharp}=\min(1,K_{\rm sharp}-1)\le\delta$.
The backward integration and actual-marginal denominator remain valid. Neither independence of neighboring Wilson words nor a graph-size-independent lower joint density is required.

The leading small-error term remains $4\sum_i\varepsilon_i^2$. Consequently the already audited $C=6c_+\log L$ endpoint and rates $\delta_K=O_T(K^{-3})$, standardized ceiling $O_T(K^{-3/2})$, are unchanged. The odd-side statement in the manuscript uses the original $H(R)$ ceiling and checks out under its even temporal period and $T\ge5R+2a$; no new $\Delta$-normalized offset-seam assertion is imported.

## 8. Negative records and final disposition

The public verification record preserves a genuine draft error: the comparison direction between the named $\delta$ and its smaller sharp replacement was originally reversed. The final manuscript uses the correct direction and replaces the contraction coefficient explicitly. No current defect remains from that error. The listed original-draft hash and private receipt hashes are provenance claims; those private files were not supplied or independently authenticated here.

The source also preserves the earlier unresolved population-calibration failure and source-display exceptions. This audit does not convert the Gaussian positive response, a source review receipt, or a runtime startup observation into successful interacting Wilson calibration. Earlier session exposure to G4’s numerical README is not erased or presented as complete blinding; it was not reopened or used to choose this audit’s analysis.

No change to the three audited mathematical manuscripts is required on the reviewed scope. Their justified gain is a controlled fixed-volume obstruction to inferring reconstruction from physical density alone, including a fine-phase-measurable target, plus the sharp scalar conditional-density factor. A gauge-equivariant compact Wilson-flow approximation or a signed Wilson residual estimate remains a separate problem.
