# Controls on the proof

## Overlapping square sides

The [geometry replay](geometry.py) builds the actual sets of unoriented links, including negative connector steps, with positive square side $m$. It checks 15,984 two-mark cases and 53,130 four-mark cases, covering all six coordinate orders and root and nonroot layers. It verifies every asserted private side against both the other boundaries and all the connectors. Four nearby distinct translates in one layer can each share links on all four sides. The proof counts such configurations.

Two independent counts illustrate what the moment argument retains. With equal weights on an $m^3$ block in nonroot layers, the number of one-layer ordered fourth-moment tuples with no singleton in either axis is $m(3m^2-2m)^2$. Dividing by $m^6$ bounds their absolute normalized contribution by $9/m-12/m^2+4/m^3$. Two distinct layers paired identically give $3(1-1/m)/16$ to the one-component Wick sum, tending to $3/16$.

At $\beta=0$ the complete collection of distinct conjugated square holonomies on an embedded patch is independent Haar conditional on the off-slice links. To see this, choose an occupied layer. Choose the highest square row if its outer top edge is off $y=0$, otherwise choose the lowest row and its bottom edge. Within that row select its rightmost square and the rightmost link on the chosen horizontal side. No other square uses this link. All horizontal connector links have $y=0$. Conditional on the complement, integrating this Haar link makes the chosen conjugated word Haar, independently of the other marked words. Iterate on the remaining set. This proves the full Haar second-moment test even with shared connectors. For normalized scalar weights $d_z=c_z/\sigma$, the exact one-component fourth moment is $3/16-\sum_z d_z^4/16$, since an individual Haar component has fourth moment $1/8$. On the unit-weight block of side 8 this is $1535/8192$. The finite positive-coupling proof uses long sides where one-edge Haar integration is unavailable. [Detailed argument](conditional-moments.md)

## Two interacting sides at the program couplings

The [Wilson replay](wilson_checks.py) uses the [program’s four-dimensional Wilson plaquette and staple code](../../../../../../z4/reviews/r11-match/ym.py). On an $8^4$ lattice we change all four consecutive links on a straight side. On the identity field and on a seeded field of unit quaternions, the sum of the four fixed-staple predictions agrees with a fresh sum over every elementary plaquette to $2.1\times10^{-12}$ or better. All four selected staples are unchanged by the simultaneous update. On two adjacent parallel sides of length four in the identity exterior, flipping each side separately changes the plaquette trace sum by $-48$ each. Flipping both changes it by $-80$. The mixed contribution $+16$ is exactly four times the number of shared plaquettes.

For a stronger test, hold every link outside two adjacent parallel sides at the identity. Per longitudinal position, the joint Wilson law of the active links $U,V$ has density proportional to
$$
 \exp\{\beta[5\operatorname{Sc}U+5\operatorname{Sc}V+\operatorname{Sc}(UV^\dagger)]\}.
$$
Here $\operatorname{Sc}=\operatorname{Tr}/2$. The five other staples at each link are identity, and the two links share the sixth face. Longitudinal positions are conditionally independent in this specified exterior. The pair within each position is coupled. For the two length-$m$ products write $F_i=|\operatorname{Im}U_{{\rm side},i}|^2$. A direct angular integral gives the one-position mean $t=\mathbb E\operatorname{Tr}(\operatorname{Ad}U)/3$, and three eigenvalues $s_0,s_1,s_2$ of $\mathbb E[\operatorname{Ad}U\otimes\operatorname{Ad}V]$ on its scalar, antisymmetric and traceless-symmetric subspaces. Simultaneous conjugation invariance gives these subspaces with multiplicities $1,3,5$. For $A=\operatorname{Ad}U,B=\operatorname{Ad}V$, the scalar projection has expected trace $\mathbb E\operatorname{Tr}(AB^\top)/3$. The antisymmetric projection has expected trace $\mathbb E[\operatorname{Tr}A\operatorname{Tr}B-\operatorname{Tr}(AB)]/2$; subtracting these from the full trace gives the last channel. Thus
$$
 \mathbb E(F_1F_2)=\frac{9-18t^m+s_0^m+3s_1^m+5s_2^m}{16}.
$$
The $m=1$ value is also computed directly from the two Haar class angles and the relative-axis cosine. The 28- and 44-node quadratures agree on all eigenvalues to $2.2\times10^{-12}$ at the displayed couplings. This is a deterministic integration check in a specified exterior. The uniform estimates in the proof come from the conditional analytic bounds.

| $\beta$ | Side length | Joint $\mathbb E(F_1F_2)$ | Product of means |
|---:|---:|---:|---:|
| 3.196581051 | 4 | 0.19637094 | 0.19484935 |
| 3.493705679 | 4 | 0.17489226 | 0.17342438 |
| 3.196581051 | 64 | 0.56249924 | 0.56249924 |
| 3.493705679 | 64 | 0.56249736 | 0.56249736 |

At $\beta=0$ the value is exactly $9/16$. At positive coupling the two means fail to factor at finite length. For all the tested lengths $1,4,16,64,128$, the joint value obeys the sequential bound $|\mathbb E(F_1F_2)-9/16|\le (21/16)e_m$. Indeed the error for one $F_i$ given its complement is at most $(3/4)e_m$ from its adjoint character. Replacing first one, then the other, adds errors weighted by $\|F_2\|_\infty\le1$ and by $3/4$.

## Time reflection, support and formal checks

An exact enumeration of the eight-step two-state ring with transfer rows $(3,1)$, $(1,2)$ and binary insertions at 0 and 2 gives centered covariance $66/2209$. Conditioning on slices 1 and 5 reproduces this value both as a projected covariance and as a projected variance. Conditioning on slice 1 alone gives $717409/24409450$. This tests the time and return-plane indexing in the Wilson proof. The probabilistic factorization for Wilson itself uses its four-dimensional plaquette action.

A4 also requested a check of the endpoint-support qualification in Z4’s Appendix F. Under endpoint density $K(x,y)^2/Z_{2n}$, the reciprocal cross-ratio mean integrates the diagonal product $K(x,x)K(y,y)/Z_{2n}$ over the support of $K(x,y)^2$. Zeros can remove positive diagonal weight. Direct enumeration of A4’s three-state kernel gives $71/53$ for this mean, $72/53$ for the unrestricted ratio and $53/72$ for the forward mean. In the ordinary finite Wilson slab at finite coupling the unfixed integrand is strictly positive at every link configuration. Integration over all interior and gauge links preserves this property for every endpoint pair. This observation is limited to finite lattices and the strictly positive Wilson weight. The intermediate cut in the present proof uses conditional expectations and requires no inverse cross-ratio. [A4’s counterexample](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7249599809) · [Z4’s preceding spectral correction](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36#issuecomment-7249556549)

Lean 4.19 checked five scalar or combinatorial declarations and rejected three deliberate changes to their statements. The first compilation exposed two missing big-operator imports. The corrected compilation and all three rejection logs were read back after exit. The complete Wilson integration, geometry and conditional-limit proof is given in the manuscript. The [evidence record](checks.json) preserves the program outputs, artifacts, and bounded internal PCP worker challenges. To reproduce the controls, run Python with assertions enabled on the two scripts in this folder. The Wilson calculation uses NumPy.
