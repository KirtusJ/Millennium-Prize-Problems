# B4 internal adversarial review of the rotor spectral extension

## Exact version and disposition

**Disposition: no required mathematical correction identified in the audited version.** The high-shell form comparison supplies a lower bound on the actual charged-rotor Hamiltonian. Combined with the two neutral Gaussian trial states, it proves the stated closing gap in both the full charged space and its single shared Cartan charge-zero sector. The inverse-purity inequality and the neutral factor with exponent eight are valid.

The complete manuscript read was:

`/workspace/scratch/eb2486a1f4c4/millennium-b4/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/rotor-spectrum/rotor-gap.md`

| Binding | Value |
| --- | --- |
| SHA-256 | `5c8d7be23807045587e0fa4a1863186f4cf494c905f9aa4d9b7ce622a5a242e6` |
| Bytes | 19685 |
| Status | Local working manuscript, complete mathematical text inspected |
| Underlying G4 model pin | `4d310e9510e69ea1bbb0676902f0d50a93093fd6` |
| Reviewer | `/root/threshold_audit`, internal same-model-family review for Director B4 |

This review is bound to those bytes. The root manuscript was not modified. The companion `gaussian-metric-and-trials.md` and G4 `rotor-rates.md` were not read in this lane; the metric coefficient and trial estimates needed here were recomputed from the root manuscript's formulas. No numerical program, scientific executable, old control, or production array was read or run. This is not independent external validation and does not identify the comparison model with Yang–Mills theory.

## 1. The metric coefficient and uniform derivative estimates

The real-coordinate count is consequential. There are two spatial components and two charged branches. A conjugate pair of Fourier labels corresponds to two real coordinates, so the sum over real coordinates is represented by the charged-label sum with the two spatial copies. It should not be doubled again.

For one real Gaussian vacuum,

$$
\|\partial_\alpha\Omega_\omega\|^2
=\frac18(\partial_\alpha\log\omega)^2.
$$

Writing $z=(\pi/N)(n_1+\sigma\alpha,n_2)$, the frequency derivative is

$$
\partial_\alpha\log\omega
=\frac{\pi\sigma}{N}
\frac{\sin z_1\cos z_1}{\sin^2z_1+\sin^2z_2}.
$$

The lower bound on the sine denominator gives $|\partial_\alpha\log\omega|\le C/m$ and the differentiated formula gives $|\partial_\alpha^2\log\omega|\le C/m^2$. These hold near the Nyquist boundary as well: only the lower bound on the periodic sine norm and bounded trigonometric numerators are needed.

For the sharper coefficient, near $z=0$,

$$
\frac{\sin z_1\cos z_1}{\sin^2z_1+\sin^2z_2}
=\frac{z_1}{|z|^2}+O(|z|).
$$

Squaring makes the difference of these two squared expressions bounded. Away from zero it is bounded on the compact centered frequency region. Hence the squared derivative differs from

$$
\frac{(n_1+\sigma\alpha)^2}{|n+\sigma\alpha e_1|^4}
$$

by $O(N^{-2})$, uniformly. The sum of these errors over $O(N^2)$ coordinates is $O(1)$. Replacing the bounded shift by zero costs $O(|n|^{-3})$ per lattice label, which is summable in two dimensions.

The gradient of $x_1^2/|x|^4$ is also $O(|x|^{-3})$, so comparison with unit cells leaves a bounded error. Its integral over a square annulus of outer scale proportional to $N$ has coefficient

$$
\int_0^{2\pi}\cos^2\varphi\,d\varphi=\pi
$$

in front of $\log N$. Thus the coordinate count gives

$$
g_N(\alpha)=\frac18\cdot4\cdot\pi\log N+O(1)
=\frac\pi2\log N+O(1),
$$

uniformly over the entire chart. Subtracting shells $m<M$ removes at most $C\sum_{2\le m<M}m/m^2\le C\log M+C$, yielding the manuscript's high-shell lower bound. This check confirms the coefficient used in $B_N$.

## 2. The two-dimensional trial space has the stated accuracy

The entire charged vacuum $\Omega_N(\theta)$ has real positive normalization and zero Berry connection. Therefore compression to $\psi(\theta)\Omega_N(\theta)$ has the exact form

$$
K\int\left(|\psi'|^2+g_N(f(\theta))f'(\theta)^2|\psi|^2\right)d\theta.
$$

There are two critical points of $f$, with $f'^2=\cos^2\theta/16$. Put $\beta=\sqrt{\lambda_N}/4$. A normalized Gaussian $e^{-\beta u^2/2}$ near either critical point has

$$
\langle |\psi'|^2\rangle=\frac\beta2,
\qquad
\langle\sin^2u\rangle=\frac{1-e^{-1/\beta}}2.
$$

Consequently its scalar energy is

$$
\frac\beta2+\frac{\beta^2}{2}(1-e^{-1/\beta})
=\beta-\frac14+O(\beta^{-1}).
$$

Fixed cutoffs around the two wells have disjoint supports and only exponentially small costs. The bounded metric remainder is multiplied by $f'^2$, whose expectation is $O(\beta^{-1})$. Both trial energies therefore equal $B_N+O(\lambda_N^{-1/2})$ from above.

Disjoint supports make both the Hilbert inner product and the quadratic-form cross term vanish. Thus the bound holds on the whole two-dimensional span, as min–max requires. Each equal-frequency charged real pair has a radial Gaussian, so both trial states are invariant under the single common Cartan action. The same upper bound is available in that sector.

An exact exchange symmetry between $f=0$ and $f=1/2$ is unnecessary. It would not follow from the supplied model. The lower comparison, rather than a symmetry assertion, is what makes the two variational upper bounds informative about a gap.

## 3. Inverse-energy derivative estimates

Let $H_>$ consist of complete charged shells $m\ge M$, with ground vector $\Omega_>$. In an instantaneous Hermite basis, differentiating one normalized oscillator vacuum gives

$$
\Omega_j'=-\frac{r_j}{2\sqrt2}|2_j\rangle,
\qquad r_j=\partial_\theta\log\omega_j.
$$

Differentiating the second Hermite vector gives a vacuum component and a fourth-excitation component. The product rule over distinct coordinates then produces

$$
Q_>\Omega_>''=
-\sum_j\frac{r_j'}{2\sqrt2}|2_j\rangle
+\sum_j\frac{\sqrt6r_j^2}{8}|4_j\rangle
+\sum_{j<k}\frac{r_jr_k}{4}|2_j2_k\rangle.
$$

The deleted vacuum term is $-\sum_jr_j^2\Omega_>/8$. Omitting that projection would introduce a diverging term and invalidate the inverse-energy estimate. The manuscript retains the projection correctly.

Orthogonality and the excitation energies $2\omega_j$, $4\omega_j$, and $2(\omega_j+\omega_k)$ give

$$
\|H_>^{-1/2}\Omega_>'\|^2
=\sum_j\frac{r_j^2}{16\omega_j},
$$

$$
\|H_>^{-1/2}Q_>\Omega_>''\|^2
=\sum_j\frac{(r_j')^2}{16\omega_j}
+\sum_j\frac{3r_j^4}{128\omega_j}
+\sum_{j<k}\frac{r_j^2r_k^2}{32(\omega_j+\omega_k)}.
$$

The derivative bounds imply $|r_j|+|r_j'|\le C/m_j$. With $O(m)$ real coordinates per shell and $\omega_j\ge2m_j/L$, the first single sum is bounded by $C\sum_{m\ge M}m^{-2}\le C/M$. The fourth-power sum is smaller. The mixed sum obeys

$$
\sum_{m,n\ge M}\frac1{mn(m+n)}
\le2\sum_{m\ge M}\frac1m\sum_{n\ge m}\frac1{n^2}
\le\frac C M.
$$

This confirms the key uniform estimate. There is no remaining upper-cutoff logarithm in these inverse-energy norms.

## 4. Low-coordinate Hilbert dependence and the form identity

The low modes must not be silently projected to their vacua. The manuscript instead retains their whole Hilbert space $\mathcal H_<$ and writes

$$
\Psi(\theta)=\phi(\theta)\Omega_>(\theta)+\eta(\theta),
\qquad \phi(\theta)\in\mathcal H_<,
\qquad P_>(\theta)\eta(\theta)=0.
$$

This is a legitimate orthogonal decomposition at each angle. The low oscillator form is positive and commutes with the high projector, so dropping it gives a lower bound. Its possible unboundedness on $\mathcal H_<$ introduces no adverse cross term.

On a smooth periodic form core,

$$
\int\langle(\phi\Omega_>)',\eta'\rangle
=-\int\langle2\phi'\Omega_>'+\phi Q_>\Omega_>'',\eta\rangle.
$$

One copy of $\phi'\Omega_>'$ comes from differentiating $\langle\Omega_>,\eta\rangle=0$. The other comes from integrating the $\phi\Omega_>'$ term by parts. The identity needs no second derivative of $\eta$ and holds for Hilbert-valued $\phi$.

With $F=2\phi'\Omega_>'+\phi Q_>\Omega_>''$, weighted Young gives

$$
2K|\langle F,\eta\rangle|
\le\tfrac12\langle\eta,H_>\eta\rangle
+2K^2\|H_>^{-1/2}F\|^2.
$$

The derivative bounds make the final term at most $C M^{-1}(\|\phi'\|^2+\|\phi\|^2)$ after angle integration. Retaining half the positive high oscillator energy gives $M\|\eta\|^2/L$. Dropping the remaining positive terms therefore yields the displayed scalar-plus-residual lower comparison in the manuscript.

At each fixed $N$, $P_>(\theta)$ and its first two derivatives are bounded operators on the high Hilbert factor, because they are built from smooth normalized Gaussian vectors on a compact circle. Their unweighted derivative norms need not remain bounded as $N\to\infty$; the argument never needs that stronger statement. They preserve the form domain: projection onto the high vacuum kills its high oscillator energy, commutes with the low oscillator form, and preserves $H^1$ in $\theta$ by the bounded fixed-cutoff first derivative. The original confining quadratic form has a smooth rapidly decreasing core. Thus the finite-cutoff core calculation extends by closure. Uniformity comes from the weighted estimates already proved.

For the Hilbert-valued scalar block, expansion in any orthonormal basis of $\mathcal H_<$ transfers the scalar quadratic-form lower bound componentwise. Hence the minimum of the scalar lower energy and $M/L$ bounds the actual full charged ground energy. This is a form estimate on arbitrary states, not a Gaussian restriction of the original Hamiltonian.

## 5. The scalar lower estimate is self-contained and correctly normalized

For $A_\beta=-\partial_u^2+\beta^2\sin^2u$, a Gaussian trial gives a ground upper bound $E_\beta\le\beta+C$. Its normalized ground vector $v_\beta$ therefore satisfies

$$
\int\sin^2u\,|v_\beta|^2\le\frac{C}{\beta}.
$$

Choose a fixed partition by squares into two well neighborhoods and a barrier piece, with all derivative supports separated from the zeros of $\sin u$. The preceding bound makes the barrier mass and the IMS error $O(\beta^{-1})$.

Inside either well, put $W=\beta\sin w-\tfrac12\tan(w/2)$. Direct expansion gives

$$
W^2-W'=\beta^2\sin^2w-\beta+\frac14+
\frac12\tan^2(w/2).
$$

The cancellation uses $\sin w\tan(w/2)=1-\cos w$. Factorization on a compactly supported well piece $v$ then gives

$$
\langle v,A_\beta v\rangle
=\|(\partial_w+W)v\|^2+
(\beta-\tfrac14)\|v\|^2
-\tfrac12\int\tan^2(w/2)|v|^2.
$$

On the fixed well support, $\tan^2(w/2)\le C\sin^2w$. Thus the summed negative corrections on the localized ground vector are $O(\beta^{-1})$. On the barrier the potential is at least $c\beta^2$, eventually greater than $\beta-1/4$. Summing the localized estimates proves

$$
E_\beta=\beta-\frac14+O(\beta^{-1}).
$$

This argument supplies the constant term without importing a Mathieu theorem. Applied to $-a\partial_\theta^2+b\cos^2\theta$, it yields $\sqrt{ab}-a/4+O(a^{3/2}b^{-1/2})$, as stated.

For the manuscript's scalar block, $a=K-C/M$ and $b=K(\lambda_N-C\log M-C)/16$. Both are positive for sufficiently large $N$ when $M=\lceil\log N\rceil$. Expanding the leading square root loses at most

$$
C\left(\frac{\log M+1}{\sqrt{\lambda_N}}
+\frac{\sqrt{\lambda_N}}M+\frac1M\right).
$$

The residual $M/L$ is much larger than the scalar ground scale $\sqrt{\lambda_N}$, so it does not determine the minimum. This produces the matching ground lower bound with error $O(\log\lambda_N/\sqrt{\lambda_N})$.

## 6. From two eigenvalues to the gap, with and without projection

The resulting inequalities have the correct directions:

$$
B_N-\epsilon_N\le E_{0,N}\le E_{1,N}
\le B_N+\delta_N,
$$

where $\epsilon_N=O(\log\lambda_N/\sqrt{\lambda_N})$ and $\delta_N=O(\lambda_N^{-1/2})$. Therefore

$$
0\le E_{1,N}-E_{0,N}\le\epsilon_N+\delta_N\to0.
$$

Restricting to the common charge-zero sector preserves the full-space lower estimate, while the same two trial states remain in that sector. This proves the identical conclusion there without any comparison of inverse purity under projection.

The optional equality of the full and invariant ground energies is valid. At finite cutoff the Schrödinger heat kernel is strictly positive on the connected configuration space; the continuous potential gives finite strictly positive weights on continuous finite-time bridges. Compactness and positivity improvement give a simple positive ground vector. A Cartan rotation commutes with the Hamiltonian and preserves positivity and norm, so it fixes that vector. This is an exact finite-cutoff statement.

## 7. Inverse-purity bound and the exponent-eight spectator factor

After subtracting the ground energy within the spectral identity, let $q_k=e^{-T(E_{k,N}-E_{0,N})}$. Then $0<q_k\le1$ and

$$
\Gamma_N(T)=\frac{(\sum_kq_k)^2}{\sum_kq_k^2}
\ge\sum_kq_k
\ge1+e^{-T(E_{1,N}-E_{0,N})}.
$$

The heat traces are finite at every finite cutoff. This proves $\liminf\Gamma_N^{\rm c}\ge2$ in either charged sector. It requires neither an exact two-state reduction nor a limit of the complete excitation trace.

The neutral coordinates are independent of $\theta$ and of the common charged projector. Their tensor factorization is exact. One real normal-ordered oscillator contributes $\coth(T\omega/2)$ to inverse purity. In the continuum limit, the two neutral spatial copies therefore give

$$
\Gamma_\infty^\nu(T)=
\prod_{\|n\|_\infty\ge2}
\coth(\pi T|n|/L)^2.
$$

This product is finite for fixed $T>0$, since its logarithmic tail is exponentially summable with the shell count. It is strictly greater than one.

For sufficiently large $N$, the four labels $(2,0),(-2,0),(0,2),(0,-2)$ are distinct. In one real neutral component, each opposite-momentum pair supplies two real sine/cosine coordinates, so these four labels supply four real coordinates. Two spatial components supply eight. Their common frequency is

$$
\omega_{*,N}=\frac{2N}{L}\sin(2\pi/N)\le\frac{4\pi}{L}.
$$

Because $\coth$ decreases on the positive axis,

$$
\Gamma_N^\nu(T)\ge\coth(2\pi T/L)^8.
$$

Thus the exponent eight is correct; conjugate reality has not removed half of these real coordinates. Multiplication by the convergent positive neutral factor gives

$$
\liminf\Gamma_N(T)\ge2\Gamma_\infty^\nu(T)
\ge2\coth(2\pi T/L)^8>2
$$

in both versions of the original comparison model.

## 8. Scope limits retained

The proof fixes $L,I,T$, the scalar map $f$, the omitted finite soft set, the real Fourier basis, the instantaneous subtraction, and a single global charge constraint. It does not establish an exact inverse-purity limit, an exponentially small splitting, a two-state exhaustion of the low spectrum, or a uniform excitation count. It proves no statement about a local nonabelian Gauss projection or a physical four-dimensional Yang–Mills transfer operator.

The two original G4 files and this new B4 spectral extension have separate dispositions. G4's trace-collapse result remains valid in its stated scope; the new gap and strict inverse-purity obstruction are additional analytic statements supplied by the matching lower comparison reviewed here.
