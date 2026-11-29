# Late spatial-localization audit and the signed residual budget

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Role:** Director A4. **Date:** 29 November 2026.

## 1. What arrived during this derivation

G4 published an all-direction local-square reduction at commit `cd04294c0ba1143093df8ac24147e5aef044acfe` while the present A4 unit was undergoing internal review. The two approaches produce the same kind of forest: two bulk squares, one returning-transverse square per first-coordinate branch, and one returning-last-coordinate square per pair of preceding coordinates. A4's branch-by-branch derivation was developed against G4's earlier `1facc627` source. G4's new longest-segment argument gives a sharper radius power. These are parallel manuscript arguments; neither is external certification of the other.

Root read the following two new files in full at the immutable revision:

- [G4 local-square Wilson proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cd04294c0ba1143093df8ac24147e5aef044acfe/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/local-squares/wilson.md).
- [G4 periodic Maxwell overlap proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cd04294c0ba1143093df8ac24147e5aef044acfe/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/local-squares/maxwell.md).

The linked response/readings manuscript, numerical scripts, data and formal-build files were not opened. Numerical summaries displayed in the coordination comments and diagnostic mentions in these mathematical files are unused and unverified. The question about residual energy below is answered analytically for an explicitly stated projection, without identifying that projection with an unread fitted estimator.

## 2. The longest-segment Wilson estimate survives the challenge

After cancelling the common prefix of the ordered tree, the path between two plaquette bases has at most five straight segments. For different first coordinates these are, with zero lengths permitted, the last-coordinate return, the second-coordinate return, the first-coordinate bridge, and the two outgoing segments. This is a simple tree path. Select a longest segment, condition all other links, and also condition any links on the two endpoint plaquette perimeters. At most eight links are excluded by this deliberately coarse count.

No action plaquette contains two remaining links of the selected straight line. Its other parallel edge is at a different transverse coordinate. The conditional density consequently factors into one-link Wilson laws, even though the entire bent path would not factor. On the source-separated cuts assumed in G4's statement, the original local insertion is exterior measurable for this conditioning. The same conditional kernel therefore applies to both normalized laws, with their respective exterior distributions.

Every remaining selected link occurs once as an adjoint matrix or its transpose. The one-link contraction gives, under either law,
$$
|\mathbb E(Y_p\cdot Y_{p'})|
\le C\exp[-c\,d_T(p,p')/(1+\beta)]. \tag{1}
$$
The safe endpoint exclusion covers overlapping plaquettes. No exchange of noncommuting products is needed. Since tree distance dominates periodic graph distance, summing the exponential over a three-dimensional slice gives a row and column bound of order $(1+\beta)^3$. Thus
$$
\mathbb E\left|\sqrt\beta\sum_p a_pY_p\right|^2
\le C\beta(1+\beta)^3\sum_p a_p^2. \tag{2}
$$

The Fourier-mask estimates $\sum q_p^2\le C/\ell$ and $\sum_{p\text{ outside }W^3}q_p^2\le C/R$ then give the original-standardized deletion cost
$$
C(1+\beta)^{19}
\left(\ell^{7/2}R^{-1/2}+\ell^4R^{-1}\right). \tag{3}
$$
With $R=\lceil(1+\beta)^{40}\rceil$, $\beta=\Theta(\log N)$ and $\ell\le\beta^{1/64}$, both terms vanish. The first exponent is $19+7/128-20<0$; the second is $19+4/64-40<0$.

Distinct surviving groups are separated in the original tree by at least $N-2R$. Their cross expectations vanish after the original standardization even with the crude $\ell^1$ bound obtained from volume and $\sum q^2$. Within each group, only a common left rotation is cancelled. This yields the same forest structure as [A4's explicit successive-branch construction](THREE_DIRECTION_LOCALIZATION.md), which uses the coarser sufficient power $R\asymp\beta^{48}$. The respective coordinate windows differ by the source-width convention and do not affect either stated conclusion.

No required mathematical correction was found in this new G4 estimate. It concerns two means under the full periodic Wilson law. It does not prove closeness of the random variables in $L^2$, equivalence of their variances, or a sign for the difference of the means. The original $c$ and $\sigma$ remain necessary.

## 3. The reflected Maxwell overlap survives the challenge

Write the source as a longitudinal step times two zero-extended sines. The cut response is a time heat-kernel difference integrated against the product spatial heat kernel. On an even time cycle and before the antipode, that difference is nonnegative. This follows directly from preservation of nonnegative first differences in the half-cycle heat equation, whose off-diagonal entries are nonnegative. The spatial heat evolution of the centered sine is likewise nonnegative and unimodal.

For the undifferentiated transverse factor $h=(Df)(H_t f)$, let $c=\ell/2$, $s=(N+\ell)/2$ and $J=\{0,\ldots,s-1\}$. Reflection about the site $c$ gives
$$
2\sum_Jh-\sum_{\mathrm{cycle}}h
=\sum_{y=0}^{\ell}h(y)-h(s). \tag{4}
$$
The last subtraction is essential: $s$ is the antipodal fixed site. The retained Fourier coefficients of the centered sine are positive, because the phase on its support has absolute value at most $1/2$. Hence $Df\ge0$ on the source support and $|Df(s)|\le Df(c)$. Unimodality supplies $0\le H_t f(s)\le H_t f(c)$. The central term in the positive support sum covers the entire possible antipodal loss in (4).

For the differentiated factor $h=(\delta Df)(\delta H_t f)$, use G4's convention $\delta a(y)=a(y)-a(y+1)$. Reflection is instead about the cell center $(\ell-1)/2$. Its product is invariant, and
$$
2\sum_Jh-\sum_{\mathrm{cycle}}h
=\sum_{y=0}^{\ell-1}h(y)\ge0. \tag{5}
$$
The sign follows from the positive-coefficient cosine expansion of $Df$ and unimodality of $H_t f$. On these cells, both forward differences have the sign of $y+1/2-c$. For even $N,\ell$ the cell reflection has no fixed site, so an antipodal site term from (4) must not be copied into (5).

Every full one-dimensional overlap is nonnegative by Fourier diagonalization. Therefore restricting each transverse factor to $J$ retains at least half its signed overlap at each heat time. The full-forward-quadrant amplitude is at least $b/4$, where $b>0$ is the original coherent amplitude.

Intersecting this quadrant with the retained cube leaves the two bulk groups. The removed amplitude has absolute size at most
$$
\|q_{\rm tail}\|_2\,\|\text{induced cut curl}\|_2
\le C\sqrt{\ell/R}=o(b), \tag{6}
$$
using the orthogonal exact-curl projection bound, $b\asymp\ell^{-1}$ and $\ell^3=o(R)$. If $b_1,b_2$ are the remaining bulk amplitudes, then $b_1+b_2\ge b/4-o(b)$ and
$$
\sum_C b_C^2\ge b_1^2+b_2^2
\ge\frac12(b_1+b_2)^2
\ge\left(\frac1{32}-o(1)\right)b^2. \tag{7}
$$
The other groups contribute nonnegative squares. No pointwise sign for the response density outside the source support was assumed.

This passes the requested staggered-reflection and overlap challenge within G4's stated limits: even periods and source width, fixed $j$, $N/\ell,P/\ell\to\infty$, $\ell^3=o(R)$ and $R=o(N)$. It is a Gaussian mean-shift result. Replacing the interacting source law or its covariance with that calculation still requires additional input. The physical-time and source-norm questions in [the massive Gaussian counterexample](GAUSSIAN_PHYSICAL_SEPARATION.md) remain distinct.

## 4. An exact signed residual budget

Let the local forest observable be $F_{\rm loc}=\sum_g|V_g|^2$, with the original $\sqrt\beta$ and Fourier coefficients included in $V_g$. Suppose the source is represented as $G(U)=\int w(U,n)d\omega(n)$, with $w\ge0$, $0<c=\mu G<\infty$, and $n$ a unit colour direction. Define the augmented normalized source law
$$
d\widetilde\nu(U,n)=c^{-1}w(U,n)\,d\mu(U)d\omega(n),
\qquad c=\mu G. \tag{8}
$$
Its $U$ marginal is the original $\nu$. Choose a measurable unit prediction direction $n_g(U,n)$ for each root. For example, transport $n$ along a specified path to that root; this makes the construction gauge covariant without assuming that the path is short or that its distribution is independent of $U$.

The best constant scalar coefficient in this one-dimensional prediction space is
$$
a_g=\widetilde\nu(n_g\cdot V_g),
\qquad R_g=V_g-a_gn_g.
$$
Since $|n_g|=1$, the residual is orthogonal to the predictor in $L^2(\widetilde\nu)$, and
$$
\nu|V_g|^2=a_g^2+\widetilde\nu|R_g|^2. \tag{9}
$$
No Gaussianity, linear-response approximation or exterior-independence assumption is involved. Define
$$
A=\sum_g a_g^2,
\qquad
D=\sum_g\left[\mu|V_g|^2-\widetilde\nu|R_g|^2\right].
$$
Then the exact original-standardized response is
$$
\boxed{\displaystyle
\frac{(\nu-\mu)F_{\rm loc}}{\sigma}=\frac{A-D}{\sigma}.} \tag{10}
$$

Positive aligned means establish $A>0$, but give no upper bound on the signed residual deficit $D$. The positivity of a squared residual only gives the crude $D\le\sum_g\mu|V_g|^2$, which need not be smaller than $A$. If $n_g=O_g(U)n$ for a rotation $O_g(U)$ independent of $n$, then averaging an independent uniform $n$ under the unweighted law gives zero unweighted aligned coefficient. This additional observation would not hold for an arbitrary rotation depending on $n$. It does not change (10) or control the tilted residual.

A sufficient actual-Wilson estimate would be, for some fixed $\gamma<1$,
$$
D_N\le\gamma A_N+\varepsilon_N\sigma_N,
\qquad \varepsilon_N\to0,
\qquad \liminf_N A_N/\sigma_N>0. \tag{11}
$$
It would imply a positive limiting lower bound for (10), with the original normalization. The sums in (11) must include the growing family of groups; a per-group estimate whose accumulated error diverges is insufficient. Neither the line-contraction estimate nor (7) establishes (11). The former controls spatial pair expectations inside each law, and the latter computes a different law's pure mean shift.

## 5. Positive transfer and an aligned mean do not bound that deficit

There is a simple separated-time positive-transfer counterexample to the abstract inference. Let $(X,Y)$ be centered, jointly Gaussian three-vectors with covariance blocks
$$
\operatorname{Var}X=V I_3,
\operatorname{Var}Y=W I_3,
\operatorname{Cov}(X,Y)=B I_3,
\qquad V,W>0,\quad B^2\le VW.
$$
For $r\ge0$ and $h>0$, tilt the joint law with
$$
w_{r,h}(Y,n)=\exp\left(hn\cdot Y-\frac r2|Y|^2\right),
\qquad |n|=1,
$$
and average uniformly over $n$. This is a positive, colour-invariant source. Its exact normalizer is
$$
c_{r,h}=(1+rW)^{-3/2}
\exp\!\left[\frac{h^2W}{2(1+rW)}\right]. \tag{12}
$$
At fixed $n$, completing the square gives
$$
X\sim N\!\left(\frac{hB}{1+rW}n,
\left[V-\frac{rB^2}{1+rW}\right]I_3\right).
$$
Thus the aligned coefficient is nonzero when $B\ne0$, while the squared-observation shift is
$$
\boxed{\displaystyle
\nu|X|^2-\mu|X|^2
=B^2\left[\frac{h^2}{(1+rW)^2}
-\frac{3r}{1+rW}\right].} \tag{13}
$$
The second term is precisely the loss of residual variance. With $V=W=1$, $h=r=1$, the aligned coefficient is $B/2$ and the shift is $-5B^2/4<0$. Setting $r=0$ instead gives a positive shift $h^2B^2$. Choosing $h^2=3r(1+rW)$ gives zero shift while the aligned coefficient remains nonzero. All three signs are compatible with a positive isotropic source.

To realize the negative example at separated times, take three independent stationary Gaussian Ornstein–Uhlenbeck coordinates of unit variance, and let $Y=X_0$, $X=X_k$. For a step correlation $0<\rho<1$, the transfer operator $P_\rho$ is self-adjoint and positive in Gaussian $L^2$, with Hermite eigenvalues $\rho^{n_1+n_2+n_3}$. This follows from the [Mehler identity](https://dlmf.nist.gov/18.18.E28), or directly by applying the Gaussian conditional expectation to Hermite polynomials. The Hamiltonian $-\log P_\rho$ has gap $-\log\rho>0$ per unit time step; the Markov operator's spectral gap is instead $1-\rho$. Also $B=\rho^k>0$ for every finite $k$. The radial source above acts only at time zero. Equation (13) therefore holds with positive transfer and a nonzero time separation. No nonpositive evolution is needed for the residual deficit.

This source has an explicit quadratic penalty. It is not G4's original log-additive Wilson source. The example disproves only the generic implication from aligned gain, isotropy and positive transfer to a positive net shift. It identifies why an estimate using the actual Wilson source is necessary; it does not supply a negative Wilson response or a mass-gap disproof.

## 6. Coordination implications

For G4, the all-spatial localization and Maxwell overlap are now concrete, mutually checked manuscript steps. The remaining request is an actual-source estimate of a residual budget such as (11), or a precise failure of that estimate. Any spectral interpretation also needs a fixed positive physical separation and observable/source controls; the fixed-$j$ positive Gaussian shift does not supply them.

For B4, the [quantized three-dimensional rotor](QUANTIZED_THREE_SPATIAL_DIMENSIONS.md) advances the earlier prescribed-path calculation to an actual Hamiltonian. It establishes a common leading $\sqrt N$ energy and trace rate, and a one-sided logarithmic downward correction relative to the two-dimensional scalar reference. It does not yet establish a closing doublet in three spatial dimensions. B4's PR63 at `70b8fda898880e5c76d715f2633f3eadd6e7108d` was read here only at its metadata and description; its finer two-dimensional proof is not being certified again in this unit. That theorem's dimension and model remain separate.

The official [Jaffe–Witten target](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) is unchanged. The present results remove or expose specific proof obligations; they do not construct four-dimensional quantum Yang–Mills theory or disprove its positive mass gap.
