# G4 localized Maxwell squares: second independent analytical review

Research author: Kirtus Justus. Analytical assistance: ChatGPT, Director B4 delegated audit lane /root/a4_three_dimensional. Date: 29 November 2026.

## 1. Exact source scope and disposition

**The Gaussian retained-gain proposition passes the independent analytical checks below at the specified pin.** In particular, the antipodal endpoint term and the staggered site/cell reflections are handled correctly. The lower bound is a fixed-j statement. It does not establish a positive standardized response at fixed positive physical time.

The reviewed repository commit is **cd04294c0ba1143093df8ac24147e5aef044acfe** in KirtusJ/Millennium-Prize-Problems. Complete source text was read for:

1. [local-squares/maxwell.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cd04294c0ba1143093df8ac24147e5aef044acfe/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/local-squares/maxwell.md), the primary target.
2. [local-squares/wilson.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cd04294c0ba1143093df8ac24147e5aef044acfe/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/local-squares/wilson.md), used for the tail estimate and exact groups. Its entire interacting argument is not certified by this second lane.
3. [annealed/witness.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cd04294c0ba1143093df8ac24147e5aef044acfe/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/witness.md), needed to fix the original Gaussian source, exact temporal Green difference, b, v, and denominator.

No referenced scientific script was read or executed, and no measurements or scientific programs were run. File copies and hashes were produced solely for provenance. No public write or peer edit was made.

| Source | Verified Git blob SHA-1 | SHA-256 |
|---|---|---|
| local-squares/maxwell.md | 5a87c1a13612bc1c74b0bae1b605de4d6ecb8bcf | 138841dfa7c2520c9e6b017ec6025cd0b012043941bc3086cf4c7b57971ad10d |
| local-squares/wilson.md | 02d20e8253176b7cab935a9db0aa91699791be0a | c435ae232320ab4e7be231e15675c72677ab3dca6a00bd97492928a22d7549cc |
| annealed/witness.md | fad545f847f3331d6b484ea275b323c21cdc605b | 7740f634162085ad2c5bcb666eea2e8a177246de9dafc050273f48dbedcdc552 |

Exact copies are in g4-local-maxwell-second-sources adjacent to this report. The final section independently checks a new B4 physical-time upper bound proposed during review; that upper bound is not attributed to the pinned G4 file.

## 2. Gaussian gain and the actual one-face source

For a fixed colour direction, Gaussian tilting by the declared linear source leaves the covariance unchanged and shifts the mean. A group vector has induced mean b_C times that unit direction. Therefore the change in the expectation of the sum of group squares is exactly Σ_C b_C². The b_C are signed overlaps before they are squared.

Averaging the common unit source direction preserves this gain formula. Rotational symmetry makes the fixed-direction normalization independent of direction. The averaged tilted measure is a mixture; it need not itself remain Gaussian for the gain identity to hold.

The original coherent vector has three independent zero-mean components of variance v, so Var(|X|²)=6v² and its original standard deviation is √6 v. This denominator is correctly retained. It is not asserted to be the standard deviation of the new sum of local squares.

The temporal offset is consistent with the actual omitted outward face. Write the raw source as d(S1_{t=0})−h_out, with h_out=S1_{t=−1} in orientation 01. The induced curvature mean is −d(S1_{t=0})+Π_ex h_out. The spatial part of the exact sheet vanishes on a cut at k>0. The A₁ component of d* h_out is S(1_{t=0}−1_{t=−1}); applying the scalar inverse Laplacian gives precisely g_p(k)−g_p(k+1). Its spatial curl in orientation 1j is δ_j M with the difference convention in the source. Thus both the sign and the k+1 offset follow analytically, without using the cited numerical check.

The time difference annihilates the four-dimensional constant mode. The heat integral is consequently well defined on the orthogonal complement of constants.

For the heat-kernel convention, the primary paper by Chinta, Jorgenson and Karlsson, arXiv:0806.2014v2, Eq. (3), gives the cycle Fourier heat kernel, and §2.1 specifies the positive graph Laplacian and product spectrum. Those limited sections were inspected; no complete-paper-read claim is made. The needed finite-cycle monotonicity is proved directly next. Source: https://arxiv.org/html/0806.2014v2 .

## 3. Heat positivity and unimodality

On an even cycle of length 2M, let h be reflection-even about a central site and define a_i=h(i)−h(i+1), i=0,…,M−1, using distance from that center. Under the heat equation h′=−Lh, the differences satisfy

$$
a_0'=-3a_0+a_1,\qquad
a_i'=a_{i-1}-2a_i+a_{i+1},\qquad
a_{M-1}'=a_{M-2}-3a_{M-1},
$$

with the evident adjustment for the smallest cycle. The generator has nonnegative off-diagonal entries. Therefore initial a_i≥0 remain nonnegative. The endpoint diagonal −3 is exactly the contribution described in G4 as the missing neighbor being the negative endpoint difference.

Applying this to a central point mass proves K_τ(k)−K_τ(k+1)≥0 for 0≤k<P/2. Applying it to f proves that H_τf remains nonnegative and decreases with cycle distance from c=ℓ/2. Eventually ℓ<N, so the supported sine profile has precisely this initial unimodality. For fixed j and P/ℓ→∞, k=jℓ/2 lies below P/2 as required.

No global positivity of the spectrally projected profile Df outside its support is assumed or needed.

## 4. The antipodal site and the staggered cell reflection

Let s=(N+ℓ)/2 and J={0,…,s−1}. Even N and even ℓ make c and s actual sites.

### Undifferentiated transverse factor

For h(y)=(Df)(y)(H_τf)(y), reflection y↦ℓ−y preserves h. The complement of J consists of the antipodal fixed site s plus the reflected sites ℓ+1,…,s−1. Therefore

$$
2\sum_J h-\sum_{\rm cycle}h
=\sum_{y=0}^{\ell}h(y)-h(s).
$$

The minus sign and single occurrence of the antipodal term are correct.

The centered Fourier coefficient of f is

$$
\sum_{y=0}^{\ell}f(y)\cos(p(y-c)).
$$

On the retained band and the support, |p(y−c)|≤1/2, so all these coefficients are nonnegative. Reconstructing from paired positive frequencies shows Df≥0 on [0,ℓ] and |Df(s)|≤Df(c). Heat unimodality gives 0≤H_τf(s)≤H_τf(c). Hence h(s)≤h(c), while every other term in the support sum is nonnegative. The center therefore covers the entire possible antipodal subtraction.

The full inner product is nonnegative by Fourier diagonalization, so the restricted sum is at least half a nonnegative full value.

### Differentiated transverse factor

For h(y)=(δDf)(y)(δH_τf)(y), each difference changes sign under y↦ℓ−1−y. Their product is invariant. This reflection has no fixed integer site when N and ℓ are even. The correct identity is

$$
2\sum_Jh-\sum_{\rm cycle}h
=\sum_{y=0}^{\ell-1}h(y).
$$

For 0≤y≤ℓ−1, the Fourier identity

$$
\cos u-\cos(u+p)
=2\sin(p/2)\sin(u+p/2)
$$

makes δDf have the sign of y+1/2−c: the sine argument remains strictly within (−1/2,1/2) on each retained positive frequency. Heat unimodality supplies the same weak sign for δH_τf. The interior sum is therefore nonnegative.

Using a site-centered reflection for this differentiated factor would be wrong. The pinned proof uses the required cell-centered reflection.

## 5. The quarter-amplitude bound

At each heat time the x factor is the full inner product ⟨Du,H_τu⟩≥0. Each orientation contributes a product of that x factor, one ordinary transverse inner product, and one differentiated transverse inner product. All full factors are nonnegative because D, H_τ, and the differences commute and have the stated Fourier multipliers.

Restricting both transverse coordinates to J retains at least half of each full factor. Their product retains at least one quarter. The temporal heat weight is also nonnegative, so integrating preserves the inequality:

$$
b_{\text{all }x,\;y,z\in J}\ge b/4.
$$

This uses the signed response density before the group squares. It does not assume that the entire density is pointwise positive or that the induced mean is spatially concentrated.

The preliminary two-group identity also checks: reflection x↦ℓ−1−x maps the original high group onto the low-group sites ℓ,…,s−1. Thus b_L−b_H equals the contribution from 0≤x<ℓ, and b_L²+b_H²=(b²+b_in²)/2.

## 6. Tail estimate and the constant 1/32

The Fourier projection kernel is bounded by C min(ℓ⁻¹,(1+d)⁻¹), using the band size and the two geometric-series sums. Convolution with profiles supported within one site of [0,ℓ] gives the full and tail bounds used in wilson.md:

- Ordinary profile squared norm O(ℓ), squared tail O(ℓ²/R).
- Differentiated profile squared norm O(ℓ⁻¹), squared tail O(R⁻¹).

A curl coefficient is (2/ℓ) times two ordinary factors and one differentiated factor. Separating the three coordinate sums gives ||q||²≤C/ℓ. A union over which coordinate lies outside W gives ||q_tail||²≤C/R. This checks the tail estimate without using the interacting Wilson row bound.

The source norm is exact:

$$
\|S\|_2^2
=\frac4{\ell^2}\,\ell\left(\frac\ell2\right)^2
=\ell.
$$

The full induced curvature is an orthogonal exact-curl projection of the outward sheet, and restriction to the spatial cut cannot increase its norm. Thus the cut mean h satisfies ||h||₂≤√ℓ. Cauchy–Schwarz gives

$$
|\text{removed signed overlap}|
\le C\sqrt{\ell/R}.
$$

Since b≥c_j/ℓ at fixed j, the relative error is at most C_j√(ℓ³/R), which tends to zero under the stated radius assumption.

For large N, R<s<N−R. Intersecting all x and the forward transverse quadrant with W³ leaves exactly the two bulk groups in the Wilson table: low y,z and either side of x. Their signed amplitudes add to at least b/4−o(b). Therefore

$$
b_{C_1}^2+b_{C_2}^2
\ge\frac12(b_{C_1}+b_{C_2})^2
\ge\frac{b^2}{32}-o(b^2).
$$

Every other group's squared amplitude is nonnegative. The claimed liminf follows. The constant is exactly (1/2)(1/4)²; there is no lost colour or orientation factor.

## 7. Fixed j is not fixed positive physical time

The lower bound is valid for each fixed j. Its conversion to a nonzero standardized response uses b≍_jℓ⁻¹. The lower constant is not uniform as j increases: on the retained band, the factor exp(−ωk) decreases exponentially in j.

At aN fixed and fixed j,

$$
ak=\frac j2\,a\ell\longrightarrow0
$$

in the stated Wilson scaling. Keeping ak bounded below by a positive physical time instead requires j of order N/ℓ. That is outside the fixed-j lower-bound regime.

The original coherent overlap's decay does not by itself upper-bound masked group gains: masking mixes spatial Fourier modes, and Σ_C b_C² is not bounded by (Σ_C b_C)². A valid upper bound must control the entire induced mean before grouping. The next section does exactly that.

## 8. Independent check of the new B4 physical-time upper bound

This is a new deduction proposed during review, separate from G4's pinned lower bound.

Assume N/ℓ→∞, k≥ηN with fixed η>0, and P≥4k+2. Let h be the full induced spatial cut curl before filtering or masking. For principal spatial momentum p=2πn/N,

$$
\widehat h_j(p)
=(1-e^{ip_j})\widehat S(p)
[g_p(k)-g_p(k+1)],\qquad j=2,3.
$$

The zero spatial mode vanishes exactly because of the curl factor. No estimate on the singular scalar zero-mode Green function is needed.

For p≠0, let λ=Σ_i4sin²(p_i/2) and ω=2arsinh(√λ/2). On the full principal cube, ω is uniformly comparable to |p|. Since |n|≥1 and P≥4ηN, ωP is bounded below by a positive constant depending on η. The exact Green difference is

$$
g_p(k)-g_p(k+1)
=
\frac{e^{-\omega k}-e^{-\omega(P-k-1)}}
{(e^\omega+1)(1-e^{-\omega P})}.
$$

Here the identity (1−e^{−ω})/(2sinhω)=1/(e^ω+1) removes any apparent low-frequency singularity. The time-wrap condition gives P−k−1≥k, so the numerator is nonnegative and at most e^{−ωk}. Consequently

$$
|g_p(k)-g_p(k+1)|
\le C_\eta e^{-c\eta|n|}.
$$

The source satisfies |S_hat(p)|≤||S||₁≤Cℓ² at every momentum, including frequencies outside the retained band. Also λ_perp≤C|n|²/N². Parseval therefore gives

$$
\|h\|_2^2
\le \frac{C_\eta\ell^4}{N^5}
\sum_{n\ne0}|n|^2e^{-c\eta|n|}
\le C_\eta\frac{\ell^4}{N^5}.
$$

The sum is bounded by the corresponding full integer-lattice sum, independently of N.

For any deterministic disjoint grouping of any subset of the original plaquette coefficients, let Q_C=Σ_Cq² and H_C=Σ_Ch². Then

$$
\sum_C b_C^2
\le\sum_C Q_CH_C
\le\left(\sum_CQ_C\right)\left(\sum_CH_C\right)
\le\|q\|_2^2\|h\|_2^2
\le C_\eta\frac{\ell^3}{N^5}.
$$

There is no factor counting groups. This includes the localized groups and arbitrary deterministic disjoint masks of this form. It does not cover overlapping amplification masks or field-dependent partitions.

Finally v≥cℓ⁻² uniformly in k. The variance does not depend on the observation time, and the retained band has |S_hat|≥cℓ², λ and λ_perp comparable to ℓ⁻², and g_p(0)=coth(ωP/2)/(2sinhω)≥cℓ. The band count is comparable to (N/ℓ)³. Hence

$$
\boxed{
\frac{\sum_Cb_C^2}{\sqrt6\,v}
\le C_\eta\left(\frac{\ell}{N}\right)^5
\longrightarrow0.
}
$$

All frequencies of h were controlled before applying masks. This is why the estimate legitimately handles local squares, while decay of the coherent overlap alone would not.

## 9. Final scope

The pinned G4 proposition gives a sound positive Gaussian calibration at fixed j with the original denominator. The new physical-time estimate gives a different, compatible regime in which every deterministic disjoint grouped gain of the stated form vanishes on that original scale.

Neither result transfers the Gaussian conditional mean to the fluctuating Wilson exterior, proves an interacting signed response, or supplies the variance of the new local observable required for a new self-normalized witness inequality. Those remain separate questions. The broader G4 Wilson delta is being audited in its own lane and is not certified by this second review.

## 10. Final standalone artifact challenge: wrapped time and square-summable masks

The complete standalone B4 file was read at:

- Path: /workspace/scratch/eb2486a1f4c4/millennium-b4/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/renormalized-paths/maxwell-physical-time.md
- Exact reviewed SHA-256: **c2229b40d326640ee8174dbfaad23f2a2cbe754c0a9188d20fa1309bb1ea9929**
- Bytes: **7,572**
- Disposition: **Analytically verified within the stated Maxwell model and original variance scale; no mathematical fix identified.**

This final file generalizes the sufficient placement and disjoint-mask assumptions of §8. Both generalizations are valid.

### Wrapped temporal placement

The final assumption is

$$
\delta_P(k)=\min\{k,P-k-1\}\ge\eta N,
\qquad 0\le k\le P-1.
$$

Thus both exponents in the exact Green numerator are at least ωδ_P(k), while P≥2δ_P(k)+1≥2ηN+1. For every nonzero principal spatial mode, ω≥c|n|/N and |n|≥1. Consequently the denominator stays above a positive number depending only on η.

The absolute numerator obeys

$$
\left|e^{-\omega k}-e^{-\omega(P-k-1)}\right|
\le e^{-\omega\delta_P(k)}.
$$

This inequality is valid on either side of the temporal midpoint; positivity of the difference is unnecessary. It yields the same all-frequency exponential bound as before. At an exact equality of the two exponents the numerator vanishes, which only strengthens the estimate.

The old assumptions k≥ηN and P≥4k+2 are correctly identified as sufficient, rather than necessary. The spatial zero mode is still removed exactly by the curl multiplier. No temporal or spatial zero-mode singularity has been reintroduced by the general placement.

### Deterministic square-summable masks

For real deterministic masks with pointwise budget

$$
\sum_C|m_C(p)|^2\le1
$$

at each measured plaquette p, define b_C=⟨m_Cq,h⟩. Then

$$
\sum_C b_C^2
\le\|h\|_2^2\sum_C\|m_Cq\|_2^2
=\|h\|_2^2\sum_p|q(p)|^2\sum_C|m_C(p)|^2
\le\|h\|_2^2\|q\|_2^2.
$$

This handles overlap as well as disjoint supports. The normalization budget prevents unrestricted repeated amplification of the same coefficient. There is no group-count factor. A countable square-summable family follows by monotone convergence of the nonnegative finite partial sums.

The Gaussian gain formula remains valid for these linear masked observations. The original coherent variance remains the denominator; the file explicitly does not replace it by the variance of the masked observable.

### Remaining artifact checks

The exact source norm, band norm of q, full-frequency estimate for h, and uniform lower bound for v have the same correct powers as in §8. In particular the lower bound for v is independent of k and does not introduce a hidden fixed-j constant. The final \((\ell/N)^5\) bound follows after division by √6 v.

The final file cites the original witness at commit 1facc627311d20fe516a64dafd2b7a2eb52f1d9f. That exact cited file was fetched separately and has Git blob fad545f847f3331d6b484ea275b323c21cdc605b, byte-identical to the witness already read at cd04294c0ba1143093df8ac24147e5aef044acfe. Thus the provenance change does not alter the underlying formulas.

The final scope is appropriate: the theorem concerns these deterministic Maxwell masks and the original shrinking source/variance scale. It gives no upper bound on the full reflection ratio, no interacting Wilson bound, and no exclusion of observables with different scaling. This exact-byte review does not automatically apply to a later edited file.
