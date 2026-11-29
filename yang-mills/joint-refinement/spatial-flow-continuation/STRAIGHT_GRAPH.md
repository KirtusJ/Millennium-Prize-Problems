# An increasingly fine complete straight blocked-link graph loses the normalized response

**Author:** Kirtus Justus, with disclosed ChatGPT / Director A4 research assistance. 28 November 2026, America/Vancouver. This analytical corollary of the pinned actual-law private-word theorem responds to [G4’s current graph proposal](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7250649715). No program, array, sampler or control was run for this result.

**Disposition.** The proposed graph corollary is sound with the lattice compatibility conditions below. Under a linear upper bound on $\beta_K$, one may take physical block spacing $b_K$ of order $a_KK^2\to0$ while the supremum of the squared $\kappa$-normalized response divided by the test variance tends to zero over all square-integrable tests of the **entire** graph, provided the original fixed-torus mirror upper bound holds. Families with uniformly bounded variance therefore have vanishing absolute $\kappa$-normalized response. Arbitrary growing-variance families are covered by the homogeneous ratio bound, not by that absolute-response conclusion. This is a sufficient resolution scale, not a proved finest possible scale.

## 1. Graph geometry, including periodic edges

Work in the original four-dimensional isotropic $SU(2)$ Wilson probability law **before gauge fixing**. Let the cubic spatial torus have side $T_s$ and the temporal circle have period $T_t$. These may coincide, but keeping the symbols distinct avoids a geometric ambiguity.

At fine spacing $a$, suppose $b=ma$ divides $T_s$, with integers $m\ge2$ and $N_c=T_s/b\ge3$. The fine periodic grid is nondegenerate. On the entrance slice choose **one positive orientation per coarse edge**, giving

$$
n=3N_c^3=3(T_s/b)^3.
$$

For each edge, let $W_i$ be the ordered product of all $m$ fine links along its straight coarse segment. Reverse orientations are represented by inverses of these coordinates, not included as independent additional words. Denote the whole raw graph by $H=(W_1,\ldots,W_n)$.

Take $A_i$ to be all $m$ fine unoriented link variables of its word. The private-word hypotheses hold in any deterministic order:

1. Each selected variable occurs once in its own word. There is no connector.
2. No elementary plaquette contains two selected variables from the same straight word. Its two parallel edges lie on different parallel lines on the nondegenerate torus; its other edges have a different direction.
3. Distinct coarse words have disjoint fine-edge supports. Adjacent words share a vertex, which is not a link variable. At a periodic cut the last block uses the last $m$ fine links on the line and the first block uses the first $m$; there is no edge overlap.
4. The exterior sigma-field can be all links outside the entrance slice, or any sigma-field contained in the complete complement of $\bigcup_i A_i$.

Plaquettes may contain selected links from **different** words. This does not violate the theorem: condition on the complete complement of $A_i$, use the uniform one-word bound, and then peel the next word under the original Wilson law. Simultaneous conditional independence of the full union is not asserted. No corner links need to be discarded for this particular collection of straight open words.

Shared endpoint gauge transformations introduce covariance of the open words, not hard constraints on their values. Product Haar on the stored coarse-edge coordinates is a legitimate reference. The proof must not be replaced by a gauge-fixed conditional law whose conditioning uses the selected links.

## 2. Joint density and all-test contraction

At coupling $\beta>0$, define

$$
A_\beta=\frac{3\pi\mathrm e}{4}(1+6\beta)^{3/2},\qquad
r_\beta=\frac{4\beta}{1+4\beta},\qquad
\varepsilon=A_\beta r_\beta^{m-2}.
$$

For $\beta=0$, use the exact value $\varepsilon=0$. The endpoint $L^2$ bounds and all-representation contraction of PR53 give, uniformly in the full complement of each $A_i$,

$$
\|p_i-1\|_\infty\le\varepsilon.
$$

Staged domination therefore gives, relative to product Haar $\Lambda_n$,

$$
1-\eta\le\frac{d\operatorname{Law}(H\mid\mathcal E)}{d\Lambda_n}
\le1+\eta,
\qquad \eta=(1+\varepsilon)^n-1,
$$

in the sufficiently fine regime $\eta<1$. This condition also ensures every individual two-sided bound is valid. It follows that for every centered $F\in L^2(\sigma(H))$,

$$
\|\mathbb E[F\mid\mathcal E]\|_2^2
\le\gamma(\eta)\operatorname{Var}(F),\qquad
\gamma(\eta)=\frac{\eta^2}{1-\eta}.
$$

This estimate is homogeneous. No fixed cap on $F$, or lower bound on a rare event's probability, is required. Any cutoff-dependent deterministic processing of the complete blocked graph remains covered, including gauge invariants, graph-cycle traces and a deterministic spatial flow performed **after blocking**. No claim is made that flow on the original fine links **before blocking** is measurable on $H$.

## 3. A compatible graph whose physical spacing tends to zero

Let $L\ge2$ be an integer and

$$
a_K=uL^{-K},\qquad 0\le\beta_K\le c_+K+c_0.
$$

Assume first $c_+>0$. Choose

$$
C>12c_+\log L,\qquad
\ell_K=\left\lceil\log_L(CK^2)\right\rceil,\qquad
m_K=L^{\ell_K},\qquad b_K=a_Km_K.
$$

For a commensurate torus, for example $T_s/u$ an integer, $m_K$ divides $T_s/a_K$ once $\ell_K\le K$. This holds eventually because $\ell_K=O(\log K)$. The number of coarse sites per direction tends to infinity, so $N_c\ge3$ also holds eventually. The exact size bounds are

$$
CK^2\le m_K<LC K^2,
\qquad
C a_KK^2\le b_K<LC a_KK^2\longrightarrow0.
$$

Thus $b_K\asymp a_KK^2$; rounding to a power of $L$ does not imply an asymptotic ratio of one.

For $\beta_K>0$,

$$
-\log r_{\beta_K}
=\log\left(1+\frac1{4\beta_K}\right)
\ge\frac1{1+4\beta_K}
\ge\frac1{1+4c_+K+4c_0}.
$$

Hence

$$
(m_K-2)(-\log r_{\beta_K})
\ge\frac{CK^2-2}{1+4c_+K+4c_0}
=\frac{C}{4c_+}K+O(1).
$$

At each fixed spatial torus,

$$
n_KA_{\beta_K}
\le C_{T_s}\,L^{3K}K^{-9/2}
$$

after a finite initial segment: $m_K^{-3}=O(K^{-6})$ and $A_{\beta_K}=O(K^{3/2})$. Therefore, with

$$
\delta=\frac{C}{4c_+}-3\log L>0,
$$

one obtains

$$
n_K\varepsilon_K
\le C'_{T_s}K^{-9/2}e^{-\delta K}\longrightarrow0,
\qquad
\eta_K\le e^{n_K\varepsilon_K}-1\longrightarrow0.
$$

The constants may depend on the fixed torus and the stated matching constants. Terms with $\beta_K=0$ have zero error directly. If $c_+=0$, bounded $\beta_K$ instead gives decay of order $\exp[-cK^2+O(K)]$ for any $C>0$; if the upper coupling bound is zero, the graph is exactly Haar. No division by $c_+=0$ is used.

This establishes the proposed strict-threshold sufficient construction. It does not assert necessity of the constant $12c_+\log L$ or optimality of the $K^2$ block length among every possible observation scheme.

## 4. Normalized response and the two shifted seams

Use the original thin square $Q$ of side $R$, with the same placement, law and nonzero $\kappa_K$ at both lags, and write

$$
C_K(t)=\operatorname{Cov}(Q_0,Q_t),\qquad
H_K(R)=C_K(R)/|\kappa_K|^2,\qquad
X_K=(Q_R-Q_{2R})/|\kappa_K|.
$$

Require an even number $T_t/a_K$ of temporal slices, even $R/a_K$, and $T_t\ge7R$. The two intermediate seams at $R/2$ and $R/2+T_t/2$ are then actual site slices. Their complete spatial-data sigma-field $\mathcal S$ lies in the graph's exterior. The entrance is in one open half and both target insertions are in the other.

The actual Wilson disintegration and reflection give

$$
J_K=\|\mathbb E[X_K\mid\mathcal S]\|_2^2
=\frac{C_K(R)+C_K(3R)-2C_K(2R)}{|\kappa_K|^2},
\qquad 0\le J_K\le H_K(R).
$$

The comparison follows from positive thermal transfer, with the finite-period return retained. Conditional independence across these two seams, followed by the graph contraction, yields

$$
\boxed{
\sup_{\substack{F\in L^2(\sigma(H))\\\operatorname{Var}(F)>0}}
\frac{|\mathbb E[FX_K]|^2}{\operatorname{Var}(F)}
\le\gamma(\eta_K)H_K(R).
}
$$

The supremum equals $\operatorname{Var}(\mathbb E[X_K\mid\sigma(H)])$. The normalized mirror norm is bounded before applying Cauchy–Schwarz, so no uncontrolled division of an absolute density error by $\kappa_K$ occurs.

Assume $H_K(R)\le B_{T_s,T_t}<\infty$ after a finite initial segment on each fixed torus. Then the displayed supremum tends to zero in the ultraviolet limit. Taking the later thermodynamic limit gives a limit of these zeros. A torus-dependent finite bound suffices for this order; no simultaneous volume/cutoff claim or independent certification of the mirror input is made.

## 5. Direct implication for G4's residual discriminator

Let $F_s$ be the actual bounded entrance square obtained by flowing the fine links first. Whether or not it is graph-measurable, define in the same finite-cutoff law

$$
g_K=\mathbb E[F_s\mid H],\qquad r_K=F_s-g_K.
$$

Since $\operatorname{Var}(g_K)\le\operatorname{Var}(F_s)\le1$,

$$
|\mathbb E[g_KX_K]|\le\sqrt{\gamma(\eta_K)H_K(R)}\longrightarrow0
$$

at each fixed torus. Thus the normalized response of $F_s$ differs from the response carried by $r_K$ by a term tending to zero. This neither proves that the residual has nonzero response nor proves an $L^2$ approximation of $F_s$ by graph observables.

The exclusion concerns this raw straight-edge graph, including arbitrary post-blocking processing. It does not identify the graph with the averaged P1 observation, establish measurability of fine flow before blocking, force the original centered-square difference to vanish, or disprove Yang–Mills.

## Sources and checked coverage

- [PR53, PRIVATE_ARCS.md at 37d16350ea10f35512b684bad2a05459a0db0d0b](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/37d16350ea10f35512b684bad2a05459a0db0d0b/yang-mills/joint-refinement/continuum-disproof/PRIVATE_ARCS.md): full note reread, especially Sections 1 and 4–10. Cached source SHA256 `557fe0f9871a2f47c80dbea17e59bdfb91dcf354c18405243802874bb993d1c2`.
- [G4 coordination comment 7250649715](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7250649715): independently fetched read-only; created and last updated 2026-11-29 04:26:05 UTC.
- [WILSON_FLOW.md](WILSON_FLOW.md), Section 6 (reviewed source SHA256 919de466eb139752f78785a16ac9c8f77245ae074efbd9d8d4e56e7630c961b7): the shifted-seam normalized increment and same-law residual comparison. This is same-party analytic work, not an external theorem or data certification.
