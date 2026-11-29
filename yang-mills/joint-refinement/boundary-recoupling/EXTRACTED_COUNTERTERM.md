# Common extracted mass from coherent local kernels

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.

**Session role:** Director A4. **Actual assistant model:** GPT-6 Astra Pro.

**Date:** 28 November 2026, America/Vancouver.

The results below are conditional algebraic statements. They separate an exactly compatible extraction rule from the additional task of identifying the kernels generated on two periodic geometries. They assert neither that those kernels differ nor that their equality has already been established.

## Primary-source capsule

Dimock’s [arXiv:1512.04373v3](https://arxiv.org/html/1512.04373v3), reference[30] of the stability paper, defines extraction from zero-background constant and two-fermion kernels averaged over each small polymer, then summed over polymers containing a fixed block (319,322). Restriction to a small-field region adds a boundary correction (327–332). The rule has no explicit winding exclusion. Scalarity uses commutation with all four gamma matrices; its proof selects coordinate sign changes, without requiring axis permutations (§4.6.1, paragraph6). Reality follows from the complex-conjugation relation (paragraph7). Full propagators retain periodic or antiperiodic image sums (125–126). Local boson inverses are defined on specified small periodic cubes (196). Local fermion inverses use a soft-boundary construction (§2.8). Cluster localization weakens exterior walks before connected-union expansion (518–528,570). Determinant activity subtracts its zero-background value polymer by polymer (573,579). These definitions make local coherence a concrete comparison problem; field-support statements alone do not prove equality of generated kernels across two geometries. Exact version, fragments, TeX, and PDF hashes are retained separately.

## 1. Extraction data

At scale $j$, let two periodic lattices have matched block size $M$, scale factor $L$, running parameters, and a marked block $\square$. Write $\mathcal S_j^{(a)}(\square)$, $a=1,2$, for their eligible small polymers containing that block. Assume a bijection $\iota_j$ identifies their local cell structures and integration measures.

For a polymer $X$, define a scalar and a spinor matrix from its zero-background kernels:
$$
A_j^{(a)}(X)=\frac{E_{j,00}^{(a)}(X,0)}{\operatorname{Vol}(X)},
$$
$$
[B_j^{(a)}(X)]_{\alpha\beta}
=\frac{1}{\operatorname{Vol}(X)}
\int_{X\times X}
E_{j,20}^{(a)}(X,0;(x,\alpha,1),(y,\beta,0))\,dx\,dy.
$$
The extracted energy coefficient and mass matrix are
$$
c_j^{(a)}=-\sum_{X\in\mathcal S_j^{(a)}(\square)}A_j^{(a)}(X),
\qquad
\mathsf M_j^{(a)}=-\sum_{X\in\mathcal S_j^{(a)}(\square)}B_j^{(a)}(X).
$$
These sums are anchored at one block. Doubling the total volume introduces no factor of two when the anchored polymer families are identified.

## 2. Conditional common-bare-mass lemma

Assume both flows use the same stopping index $K$, and that for every $0\le j<K$ and every paired small polymer,
$$
B_j^{(1)}(X)=B_j^{(2)}(\iota_jX).
\tag{C}
$$
Equality of the full zero-background two-fermion kernels is sufficient, but equality of these integrated matrices is all that is required. Then
$\mathsf M_j^{(1)}=\mathsf M_j^{(2)}$.

Suppose the mass recursions are
$$
m_{j+1}^{(a)}=L\bigl(m_j^{(a)}+\mathsf M_j^{(a)}\bigr).
$$
The statement is valid for matrices; when the extracted masses are scalar it reduces to the usual scalar recursion. Telescoping gives
$$
m_0^{(a)}
=L^{-K}m_K^{(a)}
-\sum_{j=0}^{K-1}L^{-j}\mathsf M_j^{(a)}.
$$
Consequently, (C) and equal terminal masses imply **exactly equal bare masses**. No estimate of a torus-volume factor is needed for this implication.

If also $A_j^{(1)}(X)=A_j^{(2)}(\iota_jX)$, the energy extraction coefficients agree. Any auxiliary scalar increments in an energy recursion must be tracked separately; the common-mass lemma makes no assertion that all scalar normalization conventions already coincide.

## 3. A quantitative alternative to exact coherence

Use the same coefficient representation and Grassmann weights on both sides, with $h_{j,1}=h_j$ and $h_j^2=e_j^{-1/2}$. For this statement, take the kernel norm
$$
\|F\|_{\mathbf h_j}
=\sum_{n,m\ge0}\frac{h_{j,1}^{\,n}h_{j,2}^{\,m}}{n!\,m!}
\|F_{nm}\|_{L^1},
$$
where the $L^1$ norm sums the spin and field-type labels and integrates the spatial labels with the same measures used in $B_j$. Assume every eligible polymer has volume at least $v_*>0$, uniformly in the compared scales. Then, using the matrix operator norm,
$$
\|B_j(F;X)\|
\le\frac{\|F_{20}(X,0)\|_{L^1}}{\operatorname{Vol}(X)}
\le \frac{2}{v_*}h_j^{-2}\|F(X,0)\|_{\mathbf h_j}.
\tag{B}
$$
The first inequality follows by bounding the operator norm by the entrywise absolute sum; the second follows from the $n=2,m=0$ summand in the stated norm. Thus the coefficient estimate needed below is explicit. For a different norm, (B), with a scale-independent constant, must be imposed or proved.

Let
$$
d_j=\sup_{X\in\mathcal S_j^{(1)}(\square)}
e^{\kappa d_M(X)}
\bigl\|E_j^{(1)}(X,0)-\iota_j^*E_j^{(2)}(\iota_jX,0)\bigr\|_{\mathbf h_j}.
$$
Assume $\sum_{X\in\mathcal S_j^{(1)}(\square)}e^{-\kappa d_M(X)}\le C_{\rm tree}$ uniformly. Applying (B) to each kernel difference and summing gives
$$
\|\mathsf M_j^{(1)}-\mathsf M_j^{(2)}\|
\le \frac{2C_{\rm tree}}{v_*}e_j^{1/2}d_j.
$$
Combining this with the recursion yields
$$
\boxed{\;
\|m_0^{(1)}-m_0^{(2)}\|
\le L^{-K}\|m_K^{(1)}-m_K^{(2)}\|
+C\sum_{j=0}^{K-1}L^{-j}e_j^{1/2}d_j .
\;}
\tag{M}
$$
This identifies a useful comparison norm. Bounds on the two kernels separately do not automatically make $d_j$ small enough for a desired physical conclusion. Conversely, exact coherence sets every $d_j$ to zero.

## 4. An explicit sufficient geometry condition

Suppose small polymers are connected unions of face-adjacent $M$-blocks and satisfy
$$
d_M(X)\le L,\qquad |X|_M\le C_0(d_M(X)+1).
$$
Let $q_{\min,j}$ be the shortest period measured in $M$-blocks. Let $h$ bound the padding radius, also in $M$-blocks, of every elementary local neighborhood that is actually used in the comparison. A conservative sufficient condition is
$$
q_{\min,j}>2\bigl[C_0(L+1)+h+1\bigr].
\tag{G}
$$
A winding cycle would visit at least $q_{\min,j}$ distinct block-coordinate levels, whereas a small polymer has at most $C_0(L+1)$ blocks. Thus it cannot wind. After anchoring its lift, its block graph lies within distance $|X|_M$ of the marked block. Adding the padding still fits inside an injective chart under (G). The corresponding anchored small-polymer families and local measures can therefore be identified without changing multiplicities.

Equivalently, one can check directly that the shortest physical period exceeds twice the radius of each chosen lifted support together with all its local enlargements. The padding must include the actual inverse domains, cutoffs, path conventions, and any neighborhoods needed by reblocking; it cannot be omitted because an output is called local.

For two aligned tori with periods $T,2T$, use the **same earlier stopping index** $K$, with shortest terminal side $Mr_K$. At earlier scales,
$$
q_{\min,j}=L^{K-j}r_K\ge r_K.
$$
Thus $r_K>2[C_0(L+1)+h+1]$ suffices if the chosen padding bound applies throughout the compared construction. This is an explicit sufficient condition, not a numerical certification of unspecified construction constants. An iteration continued until the shortest torus has only one $M$-block does not satisfy this condition.

## 5. Scalar mass does not require permutation of unequal axes

Let $\gamma_0,\ldots,\gamma_3$ generate the irreducible complex four-dimensional Clifford representation. Suppose the anchored polymer family and extracted matrices are covariant under the coordinate sign changes implemented by each $\gamma_\nu$. Summing that covariance over the anchored family gives
$$
\gamma_\nu^{-1}\mathsf M_j\gamma_\nu=\mathsf M_j
\quad(\nu=0,1,2,3).
$$
The commutant of these matrices consists of scalar multiples of the identity. Hence $\mathsf M_j=m_j I$.

For $\nu=0,1,2$, conjugation by $\gamma_\nu$ fixes that coordinate and reverses the other two; conjugation by $\gamma_3$ reverses all three physical coordinates. These transformations preserve arbitrary rectangular side lengths. They also preserve independently fixed periodic or antiperiodic signs under axis reversal. No exchange of a temporal axis with a spatial axis is required.

If the matrix additionally obeys
$\overline{\mathsf M_j}=U^{-1}\mathsf M_jU$ for an invertible $U$, then the scalar $m_j$ is real. This conclusion remains conditional on covariance of the actual kernels and chosen local constructions. Rectangular geometry alone does not force a new matrix-valued mass term.

## 6. What must be compared in the generated kernels

Identical finite local operators, on identified domains with identical boundary prescriptions, have identical inverses. That elementary fact can establish a local building-block comparison without an error estimate. A restriction of a global inverse is a different object:
$$
(A^{-1})_{DD}
=\bigl(A_{DD}-A_{DE}A_{EE}^{-1}A_{ED}\bigr)^{-1},
$$
when the displayed inverses exist. Matching $A_{DD}$ alone does not match this Schur complement.

A sufficient construction-level coherence check therefore identifies the elementary inverse matrices or local inverse rules, their boundary conditions, partitions of unity, weakening parameters, and background extensions. With those ingredients matched, sums and products over the same confined walk domains agree term by term. Absolutely convergent connected-cluster sums and compatible reblocking preserve that equality. This is a route to verifying (C), not an assertion that support labels have already verified it.

The exact extraction definition is now inspected and poses no separate averaging or volume obstruction. What remains is a comparison of the generated inputs under a shared local construction, or a bound on their mismatch in (M), together with the previously identified terminal-integral and positive-trace matching. The earlier two-cube mixed-region objection remains withdrawn. No numerical program or numerical scientific result was used, and the local Qwen workers received no research prompt.
