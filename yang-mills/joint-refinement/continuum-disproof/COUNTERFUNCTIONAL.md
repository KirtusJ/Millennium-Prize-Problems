# A rank-one functional with the eleven-loop witness

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. Director A4; ChatGPT GPT-6 Astra Pro.

## Claim tested and disposition

The following inference is false on the contractible loop test domain:

> Finite-cutoff convergence, nonvanishing renormalized loop values, reflection positivity, and the stated positive eleven-diagram witness imply a nonzero centered reflected sector.

An explicit functional has all these output properties, including the numerical form of the witness lower bound, but its centered reflected form is identically zero. This is a disproof of that implication. It is **not** a counterexample to the theorem that a particular tuned Wilson lattice sequence has a continuum limit. No assertion below identifies the functional with that Wilson sequence.

The source is MathePhysics/4D_Wilson_Loop_RG at commit **7769fdb3d080bc65e392ffd315bf9f4726ec1c7a**. A fresh remote-main observation still returned that commit. This note concerns its finite-torus output statements. It does not retract or re-audit the distinct October existence submissions credited in the earlier survey.

## 1. The exact source distinction

The manuscript's [reflection-positivity corollary](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L211-L221) makes both the raw and centered reflected matrices positive semidefinite. The following paragraph displays
$$
 W(\mathcal D\cup\theta\bar{\mathcal D})
 \geq |W(\mathcal D)|^2\geq\tfrac14.
$$
That is an **uncentered** lower bound. It allows equality in the first inequality and hence zero centered norm.

The [nonvanishing proposition](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L5305-L5322) supplies a lower bound on absolute loop expectations, under a fixed-torus, fixed-representation length condition. The [eleven-diagram theorem](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L223-L240) excludes a precisely defined scalar-charge Gaussian model. The manuscript explicitly limits that exclusion and does not claim that it distinguishes general Lie-algebra-valued Gaussian fields with path-ordered holonomies.

The construction below shows why even those two positive statements together do not establish a nonzero centered reflected state.

## 2. Functional and domain

Fix a positive torus period $T$, a positive parameter $\bar g$, and one nontrivial irreducible representation $\pi$, together with its conjugate. Write $c=C_2(\pi)=C_2(\bar\pi)>0$, using the manuscript's [Casimir normalization](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L5866-L5874).

Use the source's finite ensembles of pairwise disjoint, admissible, contractible, small-diameter rectilinear loops, carrying these characters. This contains the eleven-diagram sector and all positive-half-torus ensembles needed for its reflected form. No extension to winding sectors or simultaneous arbitrary representations is claimed.

For a loop of physical perimeter $P(C)$, define
$$
 a_T(C)=\exp\!\left[-\bar g^2c\left(\frac{P(C)}T\right)^3\right],
 \qquad
 F_T(\mathcal C)=\prod_{C\in\mathcal C}a_T(C),
 \qquad F_T(\varnothing)=1.
 \tag{1}
$$
Reflection, orientation reversal, conjugation and translation do not change $a_T$. The definition is independent of the lattice level used to read the same geometric loop.

For the abstract cutoff-output properties, take the constant sequence $F_{T,K}=F_T$. Its cutoff differences sum to zero. If a structural normalization is desired, take every step factor equal to one: the perimeter and corner coefficients are all zero. These choices **do not supply the actual Wilson-measure origin or the RG construction**.

## 3. Reflection positivity with no centered states

Let $\mathcal D_a$ lie in one open half-torus and put $v_a=F_T(\mathcal D_a)>0$. Since reflected loops lie in the opposite half,
$$
 F_T(\mathcal D_a\cup\theta\bar{\mathcal D}_b)
 =v_a\overline{v_b}.
 \tag{2}
$$
Every reflected Gram matrix is therefore positive semidefinite of rank one. Its centered version is exactly zero:
$$
 F_T(\mathcal D_a\cup\theta\bar{\mathcal D}_b)
 -F_T(\mathcal D_a)\overline{F_T(\mathcal D_b)}=0.
 \tag{3}
$$

On the complex span of positive-half-torus ensemble symbols, the reflected seminorm is
$$
 \left\|\sum_a z_a[\mathcal D_a]\right\|_\theta^2
 =\left|\sum_a z_av_a\right|^2.
$$
The empty ensemble has value one, so the quotient has dimension exactly one. Every centered symbol
$[\mathcal D]-F_T(\mathcal D)[\varnothing]$ is null. This is a statement about the reflected quotient itself; it does not invoke a full local-field reconstruction theorem.

Translation preserves all $v_a$, so it acts as the identity on this quotient. There is no nonzero excited sector here. A spectral-gap statement on the zero-dimensional orthogonal complement of the vacuum would be vacuous.

## 4. Nonvanishing and other matched output properties

Let $\varepsilon_q=uL^{-q}$, so $P(C)=\varepsilon_qP_q(C)$. For
$S=\sum_iP_q(C_i)^2$, positivity and the elementary sequence-norm inequality give
$$
 \sum_iP_q(C_i)^3\leq S^{3/2}.
$$
Consequently $F_T(\mathcal C)\geq\tfrac12$ whenever
$$
 S\leq
 \ell_\pi(\bar g,q,T)
 =\left(\frac T{\varepsilon_q}\right)^2
 \left(\frac{\log2}{\bar g^2c}\right)^{2/3}.
 \tag{4}
$$
The source's stronger shape-and-length premise
$\sum_i(P_q(C_i)^2+P(C_i)/r(C_i))\leq\ell_\pi$
implies this condition. For fixed $T,q,\pi$, $\ell_\pi\to\infty$ as $\bar g\to0$. Restricting to admitted coupling/level pairs preserves the implication.

| Output property and source locator | Exact behavior of $F_T$ |
|---|---|
| Uniform bound and summable cutoff differences, lines 160–175 | $|F_{T,K}|\leq1$; every cutoff difference is zero. |
| Translation/reflection/conjugation and ordering, lines 198–207 | Preserved because physical perimeters are preserved. |
| Raw and centered reflection positivity, lines 213–218 | Raw matrix $vv^*$; centered matrix zero. |
| Nonvanishing in the restricted representation sector, lines 5309–5319 | Equation (4) gives the same stated lower floor $1/2$. |
| Growth upper bound, lines 5387–5392 | $|F_T|\leq1$, hence below the displayed $21/20$ times positive exponentials. |
| Products generated by reflection, lines 5403–5412 | The product inequality holds with equality; a base value at least $1/2$ gives $2^{-N}$. |
| Level-independent normalized ratios, lines 178–182 | Level independence is exact with the unit normalization. |
| Eleven-diagram translation equalities and positive witness, lines 225–236 | Verified explicitly below, including the source's displayed coefficient. |

The table matches conclusions on the stated restricted domain. It does not assert the analytic construction hypotheses or a genuine Wilson-lattice realization.

## 5. The exact eleven-diagram calculation

Use precisely the source's rectangles: $R_n$ has width $nt$ and height $s$, for $n=1,2,3,4$, and $I_a$ are translated copies of $R_1$. The pairs are $P_k=(I_0,I_k)$, $k=2,3$. Their separation and shape conditions are those of the source; in particular
$$
 3\max(4t,s)<T.
$$
Translations preserve the functional, and
$$
 P(R_n)=2(nt+s),\qquad
 F_T(P_k)=F_T(R_1)^2.
$$
Thus both pair logarithms in the witness are zero. The shape term is
$$
\begin{aligned}
 \mathfrak Y(F_T)
 &=-\frac{8\bar g^2c}{T^3}
 \big[(t+s)^3-3(2t+s)^3+3(3t+s)^3-(4t+s)^3\big]\\
 &=48\bar g^2c\,\frac{t^3}{T^3}>0.
\end{aligned}
\tag{5}
$$
The bracket equals $-6t^3$; all terms of degree at most two in the width cancel.

The source's [symmetric eleven weights](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L5425-L5465) reduce to this same witness when translated rectangles have equal values, as they do here. Its [Gaussian-charge cancellation](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L5467-L5489) therefore excludes every Gaussian-charge model and every nonzero pointwise limit of such models from matching these eleven values.

Moreover, the displayed theorem floor is
$$
 \tfrac12c_O\bar g^2
 =\frac{c\bar g^2s^2t^3}{1344e^2T^5}.
$$
Equation (5) exceeds it: after cancellation this requires
$48\geq (s/T)^2/(1344e^2)$, and $s/T<1/3$.
For the eleven values themselves to be at least $1/2$, it suffices to choose
$$
 \bar g^2c\,
 \max\!\left\{\left(\frac{2(4t+s)}T\right)^3,
                2\left(\frac{2(t+s)}T\right)^3\right\}
 \leq\log2.
$$
This is a positive small-coupling threshold for the fixed diagram.

Permitted finite perimeter/corner renormalizations do not remove the witness. On these rectangles their logarithms are affine in $n$, and the weights $1,-3,3,-1$ annihilate both constant and linear terms. Each pair contains two translated unit rectangles, so its normalization cancels in its ratio as well. Thus the positive witness cannot be dismissed as a permitted normalization artifact. Nevertheless equation (3) remains zero.

## 6. The volume limit makes the distinction stronger

For every fixed geometric ensemble,
$$
 \lim_{T\to\infty}F_T(\mathcal C)=1,\qquad
 \lim_{T\to\infty}\mathfrak Y(F_T)=0.
$$
The limiting raw functional does not vanish on any ensemble, yet its centered reflected form is still identically zero. The positive finite-torus witness is not a volume-uniform separation from the scalar-Gaussian class.

This is consistent with the external [infinite-volume draft's express non-assertion](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/drafts/INFINITE_VOLUME.tex#L295-L301): its nonvanishing and non-Gaussian thresholds do not pass to the volume limit. The counterfunctional proves a stronger logical point: even retaining nonzero raw values in that limit would not establish a nonzero centered sector.

## 7. What has not been supplied, and the useful target

This functional supplies no Wilson finite-cutoff origin, no matched bare-coupling trajectory, no RG induction, no simultaneous arbitrary-representation or winding-sector extension, and no coincident-loop character/fusion or path-concatenation identities. Its positive-half-space test domain is not the full local-field algebra. It supplies neither local field distributions nor the full Osterwalder–Schrader/Wightman axioms, continuum rotational regularity, or identification with Yang–Mills dynamics.

These missing structures prevent using the counterfunctional to refute the external continuum theorem. They also prevent using the matched output properties alone to certify physical nontriviality.

A direct strengthening that excludes it is a strictly positive **centered** reflected norm for an identified test observable. For an infinite-volume conclusion, that positivity must survive the stated UV-first, volume-second limits with the same observable and normalization. A lower bound on the raw reflected pair, or the eleven-diagram witness by itself, does not do that.

This was a targeted source reading and analytic counterconstruction. No source build, Wilson array, model prompt, or empirical replication was used. A separate exact polynomial control checks the cubic coefficient and perimeter/corner cancellations; the rank-one conclusion is the analytic calculation above.
