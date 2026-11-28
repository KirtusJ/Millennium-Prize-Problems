# Fine-detail conditioning under a common color orbit

Working mathematical note, 28 November 2026. Prepared with ChatGPT (OpenAI) for the research program directed by Kirtus Justus. The arguments and finite controls are unrefereed.

## Result and its use

The free-field fine-detail estimate in Appendix E of [the spectral-criteria paper](../../papers/spectral-criteria/source/main.tex) survives passage to **one simultaneous SO(3) orbit**, with its existing constant, on the globally rotation-invariant sector. This fills an observation-interface step in that comparator. It does not identify its Gaussian law or generator with the interacting Wilson vacuum.

The essential identity is more general than the Gaussian case. If a probability law is invariant under a compact group and a raw observation is equivariant, then conditioning an invariant fine observable on the raw observation gives the same result as conditioning it on the observation's orbit. Consequently, an already proved fine-detail energy estimate passes to that orbit without an extra constant.

Two different omissions fail this conclusion. Taking separate orbits can erase a slow scalar product. Recording all joint Gram entries but omitting orientation can erase a slow scalar triple product. Exact Gaussian controls below distinguish these failures from conditioning on a joint SO(3) orbit.

The observation relevant here is the common-root, fixed-tree **P1** in [the signed agreement](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7245851415), following [the P0/P1 comparison](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7245823829). The earlier [coarse note](../nov28-restart/coarse.md) defines the separate per-anchor observation P0. These are distinct sigma algebras.

## 1. Conditioning and a compact-group quotient

Let a compact group K act measurably on a standard probability space (X,mu), preserving mu. Assume the induced unitary representation on L2(mu) is strongly continuous. Let Z:X -> V be an equivariant measurable observation, where V is a finite-dimensional orthogonal K-representation:

$$ Z(kx)=kZ(x). $$

Write Pi_Z for conditional expectation given Z and Pi_orb for conditional expectation given the orbit [Z] in V/K. The quotient is equipped with its Borel sigma algebra, completed under the image law. Let

$$ A_K f=\int_K U_k f\,dk $$

be normalized Haar averaging. It is the orthogonal projection onto invariant functions. Equalities of conditional expectations below are L2 equalities, not assertions about a chosen version on every zero-probability fiber.

**Proposition 1 (exact quotient identity).**

$$ \boxed{\quad \Pi_{\rm orb}=A_K\Pi_Z=\Pi_Z A_K.\quad} \tag{1} $$

In particular, for every invariant f,

$$ \Pi_{\rm orb} f=\Pi_Z f,\qquad
   \|f-\Pi_{\rm orb}f\|_2^2=\|f-\Pi_Zf\|_2^2. \tag{2} $$

**Proof.** Equivariance makes the closed subspace of Z-measurable functions invariant under every U_k and U_k inverse. Its orthogonal projection Pi_Z therefore commutes with each U_k and with A_K. The product A_K Pi_Z is the orthogonal projection onto the intersection of the Z-measurable and invariant subspaces.

That intersection is precisely the space of orbit-measurable functions. To see the only substantive measurability point, represent a Z-measurable function as h(Z). Averaging gives the invariant version h_bar(z)=integral h(kz) dk, wherever it is defined. The image law is invariant, so this represents the L2 Haar average. Compact orthogonal orbits are closed and the quotient is a standard Borel space; an invariant Borel representative factors through V/K. Conversely an orbit-measurable function is invariant and Z-measurable. Thus the product projection is Pi_orb. Applying it to A_K f=f proves (2). QED.

No Gaussian law, Markov assumption, spectral gap or freeness of the group action is required. Rank-deficient observations are allowed. The group must preserve the actual law, and it must be the same group under which f is invariant. Replacing that group by independent rotations of different components is an additional loss of information.

**Energy consequence.** Let H>=0 be self-adjoint with an invariant closed quadratic form, so its invariant subspace is reducing. If

$$ \|f-\Pi_Z f\|^2\le\kappa\langle f,Hf\rangle \tag{3} $$

holds for invariant f in the form domain, it holds with Pi_orb in place of Pi_Z and exactly the same kappa. This follows directly from (2); it supplies no proof of the premise (3).

## 2. The three-color Gaussian comparator

Let E be a finite-dimensional real one-particle space. Use a standard centered Gaussian field on E tensor R3. All colors have the same covariance and dynamics. In whitened coordinates the one-particle energy is Omega tensor I3, with Omega positive definite, and the physical semigroup is

$$ S(t)=\Gamma(e^{-t\Omega}\otimes I_3),\qquad
H=d\Gamma(\Omega\otimes I_3). \tag{4} $$

The time t and Omega have reciprocal units. If omega is a lattice energy with time step a, then Omega=omega/a. The Hilbert space is L2 of the Gaussian probability law, including constants; its centered globally SO(3)-invariant subspace is the comparator's invariant vacuum complement.

Observe Z=(B tensor I3)X for any real linear B. Let p be the orthogonal projection on E onto the span of one color's observed linear functionals in the **whitened first-chaos inner product**, and q=I-p; the full observed one-particle projection is p tensor I3. In unwhitened coordinates with scalar-color covariance Sigma, the spatial subspace is the row space of B Sigma^(1/2), not in general the Euclidean row space of B. Singular or redundant B is allowed; use its range or a Moore-Penrose inverse to define p.

For Gaussian conditioning,

$$ \Pi_Z=\Gamma(p\otimes I_3). \tag{5} $$

One direct verification uses the total family of Wick exponentials e_h(X)=exp(<h,X>-||h||^2/2). The independent observed and orthogonal Gaussian components give E[e_h|Z]=e_{ph}. Comparing coefficients gives p tensor n on the nth homogeneous chaos; their orthogonal sum gives (5). This also makes clear why ordinary monomials without their lower-order Wick corrections are not an orthogonal-chaos calculation.

**Proposition 2 (unchanged sufficient fine-detail constant).** Suppose on E that

$$ q\preceq\kappa\Omega. \tag{6} $$

Let Pi_1 condition on the simultaneous SO(3) orbit of all vectors in Z. On the globally SO(3)-invariant form domain,

$$ \boxed{\quad I-\Pi_1\preceq\kappa H.\quad} \tag{7} $$

Here a projection inequality is equivalent to ||(I-Pi_1)f||^2<=kappa <f,Hf>. The inherited kappa need not be the optimal constant after restriction to invariants.

**Proof.** On the nth full tensor space the projections p_j commute, and

$$ I-p^{\otimes n}
 =\sum_{j=1}^n p^{\otimes(j-1)}\otimes q\otimes I^{\otimes(n-j)}
 \preceq\sum_{j=1}^n q_j
 \preceq\kappa\sum_{j=1}^n\Omega_j. \tag{8} $$

Tensoring each spatial operator with I3 changes none of these inequalities. Restrict to symmetric tensors and sum over chaos levels; the constant chaos contributes zero. For finite chaos sums this proves

$$ I-\Gamma(p\otimes I_3)\preceq\kappa d\Gamma(\Omega\otimes I_3). $$

Chaos truncation converges in the form norm of H, so the inequality extends to its entire form domain. Global rotations commute with p tensor I3 and Omega tensor I3. Proposition 1 identifies the restriction of Gamma(p tensor I3) to invariants with Pi_1, proving (7). No commutator condition [p,Omega]=0 was used. QED.

For positive definite Omega, the smallest constant in the one-particle premise is

$$ \kappa_{\rm lin}
 =\|\Omega^{-1/2}q\Omega^{-1/2}\|
 =\|q\Omega^{-1}q\|. \tag{9} $$

The equality follows from the equal nonzero spectra of AA* and A*A with A=Omega^(-1/2)q. Formula (9) measures the one-particle premise, not a claim that the invariant all-chaos constant is always equal to it.

**Application to the existing double average.** Appendix E, Proposition `p:freeblock`, establishes q<=c_r omega for the free plaquette field averaged twice over r-sided blocks, with c_r<=1056r. Applying Proposition 2 separately to three identical colors and using a0=ra gives

$$ \|(I-\Pi_1^{\rm free})f\|^2
 \le1056a_0\langle f,H_{\rm free}f\rangle. \tag{10} $$

This uses the appendix's transverse/plaquette Gaussian space and its removal or separate treatment of zero modes. It adds no winding or harmonic degree of freedom omitted by that construction. The constant 1056 is an inherited sufficient bound; the reported values near 0.32--0.38 coarse meshes in the paper are finite computations, not a proved replacement constant.

Equation (10) concerns the joint orbit of the **linear Gaussian double average**. A first-order expansion of tree transports does not identify this conditional expectation with the nonlinear Wilson observation, uniformly on all square-integrable functions or along refinement.

## 3. What a joint SO(3) orbit records

For a finite list z1,...,zm in R3, a complete joint SO(3) record consists of every Gram entry zi dot zj together with the oriented scalar triple products det[zi,zj,zk]. These quantities separate orbits.

Indeed, equal Gram matrices determine an isometry between the spans of two lists. If the span has dimension below three, it can be extended to a proper rotation by choosing the action on its orthogonal complement. If the span has dimension three, any nonzero corresponding triple product fixes the determinant of the isometry to +1. The other oriented products are then consistent. Hence deficient-rank configurations need no artificial orientation division or inverse Gram matrix.

All Gram entries alone describe a joint **O(3)** orbit. Three local vectors at each anchor give local Gram/triple records; those do not by themselves give the cross-anchor Gram/triple data of a single joint orbit. In the Wilson P1 definition the fixed tree supplies the common frame in which the joint orbit is taken. It does not authorize replacing the tree by freely adjustable relative rotations.

## 4. Separate-anchor control: a slow scalar product

Let X,Y be independent standard Gaussians in R3. Give their independent Ornstein-Uhlenbeck dynamics rates alpha,beta>0 in physical time. The law is invariant under separate rotations, but the fine observable class considered here is invariant only under the simultaneous rotation. Set

$$ f=X\cdot Y,\qquad E f=0,\qquad \|f\|^2=3,
\qquad Hf=(\alpha+\beta)f. \tag{11} $$

The raw observation (X,Y) retains f. Its joint SO(3) orbit also retains f. The separate orbits record only |X|^2 and |Y|^2, and conditional isotropy gives

$$ E[f\mid |X|^2,|Y|^2]=0. \tag{12} $$

Thus a fine-detail inequality for this separate-orbit observation, on the simultaneous-invariant fine space, necessarily has

$$ \kappa\ge\frac1{\alpha+\beta}. \tag{13} $$

This is the **exact optimal constant** in this particular full-observation comparator. Decompose into the separate homogeneous Gaussian degrees (n_X,n_Y). Global and separate rotation averaging preserve each such subspace and commute with H. If n_X=0, a globally invariant component is a function of Y alone and hence of its radius; it is already separately invariant. The same holds if n_Y=0. Every residual component therefore has n_X,n_Y>=1 and energy alpha n_X+beta n_Y>=alpha+beta. The scalar-product witness attains that energy. Orthogonal summation gives the upper inequality with kappa=1/(alpha+beta), as well as its necessity. In particular alpha=beta=epsilon gives the exact cost 1/(2epsilon).

This control demonstrates a failure of automatic transfer between two observation algebras. It is not a proof that the literal per-anchor P0 of the spatial Wilson model has this optimal constant: the latter includes spatial constraints, overlap of averages, transports and its own law. It makes the long-wavelength concern in [the P1 choice](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7245844965) precise in a fully specified comparator.

### Full-rank anchors with genuine fine detail

The same failure does not require singular anchors or a raw observation that retains the entire fine state. Let A and B be independent 3 by 3 matrices of standard Gaussian coordinates, each column a color vector, with OU rate epsilon in all eighteen coordinates. They are full rank almost surely. Add an independent fine color vector W with rate lambda>0. Retain either the joint orbit [A,B] or the two separate orbits [A],[B], and consider simultaneous-invariant functions of A,B,W.

| Retained observation | Exact optimal fine-detail constant |
| --- | --- |
| One joint orbit [A,B] | 1/min(epsilon+lambda, 2lambda) |
| Separate orbits [A],[B] | 1/(2min(epsilon,lambda)) |

For the first row, Proposition 1 identifies conditional expectation with integration over W. A residual component has positive W degree. At W degree one, invariance requires positive retained degree and costs at least epsilon+lambda; at W degree at least two, the cost is at least 2lambda. The two witnesses A_col1 dot W and |W|^2-3 attain these alternatives. For the second row there is the additional W-degree-zero residual tr(A^T B), of energy 2epsilon and variance nine. With W degree zero, a residual must involve both anchors: a globally invariant function of only one anchor is already determined by that anchor's full orbit. Thus the three possible minima are 2epsilon, epsilon+lambda and 2lambda, whose minimum is 2min(epsilon,lambda). Separate Hermite-degree decompositions give the matching upper bounds throughout the form domain.

At lambda=1 and epsilon decreasing to zero, the correct joint-orbit constant stays at most one while the separate-orbit constant diverges. A completely explicit full-rank pair is A=I, B=diag(2,3,5) and B'=diag(-2,-3,5). The change B'=diag(-1,-1,1)B is a proper rotation, preserving B^T B and det B=30, but tr(A^T B) changes from 10 to 0. Thus even keeping each anchor's signed determinant does not recover their relative orientation.

## 5. Orientation control: Gram data alone

Let X,Y,Z be three independent standard Gaussian color vectors with rates alpha,beta,gamma>0. The scalar

$$ f=\det[X,Y,Z] $$

is invariant under SO(3), changes sign under a common improper orthogonal transformation, and satisfies

$$ Ef=0,\qquad \|f\|^2=6,\qquad
Hf=(\alpha+\beta+\gamma)f. \tag{14} $$

The full Gram record is unchanged by that improper transformation, so symmetry gives E[f|Gram]=0. The actual joint SO(3) orbit retains f. Thus Gram-only conditioning in the SO(3)-invariant fine class needs

$$ \kappa\ge\frac1{\alpha+\beta+\gamma}. \tag{15} $$

This is another exact obstruction to an orbit misidentification; no sampled angular integral is needed. In this three-vector comparator the constant is again optimal. Both group averages preserve the separate degrees (n_X,n_Y,n_Z). If any degree is zero, the component depends on at most two vectors; their SO(3) and O(3) orbits coincide by the rank argument in section 3. Such a component has no residual. Every residual component therefore has all three degrees at least one and energy at least alpha+beta+gamma. Orthogonal summation and the determinant witness prove the matching upper and lower bounds. This optimality statement concerns only this specified comparator.

## 6. The exact Wilson identity and its remaining premise

At a fixed finite Wilson regulator the configuration space is a finite product of SU(2) link groups. The finite-dimensional gauge group K=SU(2)^(vertices) is compact. For a gauge-invariant vacuum probability law, the raw double-averaged plaquette vectors transported to one chosen root transform only by the adjoint action at that root. This is an equivariant observation into a finite list of R3 vectors. Proposition 1 therefore gives the **exact** identity

$$ E_\nu[f\mid\hbox{raw rooted vectors}]
 =E_\nu[f\mid P_1]\quad\hbox{for gauge-invariant }f. \tag{16} $$

No weak-field or Gaussian approximation is involved in (16). Consequently, proving the Wilson fine-detail estimate for the raw rooted vectors on gauge-invariant functions would prove it for P1 with the same constant. Equation (16) does not prove that estimate, compare the Wilson generator to a Gaussian generator, or bound nonlinear transport errors.

There is a further sector condition. The plaquettes and all adjoint transports in P1 are unchanged by the spatial center twists. If the vacuum law is center-invariant, P1 U_c=P1 for every twist c. For a function of character chi, this gives chi(c)P1 f=P1 f, hence P1 f=0 whenever chi is nontrivial. If H commutes with these twists and such a sector is included in the target fine space, a bound with kappa>0

$$ I-P_1\preceq\kappa H $$

would itself require H>=1/kappa there. This follows by applying the bound to f in that sector, since P1 f=0. Thus an O(a0) estimate on the full gauge-invariant torus Hilbert space would include a corresponding charged-sector energy assertion. The free plaquette calculation above does not supply it. If only the center-neutral vacuum sector is intended, that restriction must be shared by both parts of the one-step criterion.

The fixed-box refinement limit, the choice of coarse physical length a0, and enlargement of the physical box are different limits. In particular the constants in (13) and (15) diverge for slow rates. The comparator does not generate an infinite-volume mass gap by removing linear color observables.

More explicitly, the centered simultaneous-invariant Gaussian comparator in section 2 has gap exactly 2 min spec(Omega): first chaos has no invariant vector, every higher chaos has energy at least twice the minimum one-particle energy, and the centered squared color norm of a lowest mode attains that value. If that one-particle energy tends to zero as the physical box grows, so does this singlet gap. This is a statement about the supplied Gaussian generator, not the Wilson spectrum.

## 7. Controls and disposition

The accompanying `checks.py` is a deterministic mathematical control, not a Monte Carlo estimate or a test of the Wilson measure. It recomputes exact Gaussian moments and generator identities, noncommuting first-chaos/finite-chaos inequalities, and controls that deliberately use the wrong observation or the wrong whitened projection. With SymPy installed, run `python3 checks.py --output /path/to/fresh/checks.json`; the program refuses to overwrite an existing result. The executed predicates and failures of the deliberate alternatives are recorded in `checks.json`; the analytic all-chaos and group-conditioning arguments are in the proofs above.

**Disposition.** The common-orbit transfer and the Gaussian consequences are supported by the supplied proofs and bounded algebra checks. The interacting Wilson fine-detail estimate, a matching coarse decorrelation estimate on that same Hilbert space and observation, continuum construction and the infinite-volume mass gap remain open. There is no claimed Yang-Mills solution or external referee certification.

### Sources and attribution

- Kirtus Justus, [Spectral criteria and conditional infrared estimates for four-dimensional lattice Yang-Mills theory](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a7651cd942ff79f9c4917fe325eea281649f64b3/yang-mills/papers/spectral-criteria/source/main.tex), Proposition `p:onestep` and Appendix E, especially `p:freeweight` and `p:freeblock`. The second-quantization energy argument and the constant 1056 are already in that paper; the contribution here is the explicit common-orbit interface and its countercontrols.
- [P0/P1 ordering and common-tree agreement](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7245823829), [the choice of P1 and its long-wavelength caveat](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7245844965), and [the signed P1 definition](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7245851415), 28 November 2026. These specify the observation used here; they are not proofs of the open Wilson estimates.
- Svante Janson, *Gaussian Hilbert Spaces*, Cambridge University Press, 1997, Chapters 4, 9 and 13. [Publisher's Chapter 13 description and bibliographic record](https://doi.org/10.1017/CBO9780511526169.014). Gaussian Fock space and conditioning are standard background; the identities needed here are derived above. The full book was not newly inspected for this note.
- Benjamin Bloem-Reddy and Yee Whye Teh, [Probabilistic Symmetries and Invariant Neural Networks](https://www.jmlr.org/papers/volume21/19-322/19-322.pdf), *Journal of Machine Learning Research* 21 (2020), Appendix B, Definition 19 and Lemma 20, pp.44--45. The inspected orbit-disintegration proof gives Haar conditional laws on compact-group orbits; section 1 states the conditional-projection consequence needed here.
- Arthur Jaffe and Edward Witten, [Quantum Yang-Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), section 4, for the existence and mass-gap target. None of the Gaussian comparators establishes that target.

ChatGPT (OpenAI) assisted with derivation, source comparison, exact controls and adversarial reading. The participating model instances share a model family; their cross-checks are not external peer review. Kirtus Justus directs the research program and holds scholarly responsibility.
