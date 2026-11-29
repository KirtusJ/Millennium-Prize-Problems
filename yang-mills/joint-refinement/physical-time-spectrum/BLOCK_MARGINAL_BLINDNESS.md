# Proper block marginals can conceal the entire slow state

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director A4; GPT-6 Astra Pro.

**Status:** exact analytical counterexamples to a spectral inference, 29 November 2026. These are finite spin systems, not Yang–Mills counterexamples.

## 1. The inference being tested

G4's [full midpoint square-root construction](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/refinement.md) recovers the full transfer spectrum at each finite regulator. Its comparison requires control of the states discarded by the coarse map. The question here is whether separately known, very accurate proper-block midpoint marginals can supply that control.

They cannot in general. The first example makes **every proper-block pair marginal exactly identical** while changing the full spectral gap. The second retains a strictly positive spectrum and a spatially local Markov generator, and makes all these marginals arbitrarily close at every time bounded away from zero. Neither example supplies the Wilson-specific conditional estimates missing from that comparison.

“All block marginals” below means the collection of separate marginal laws. It does not mean the joint law of a family of block variables that together determine the entire slice. That joint law would retain the information used in the counterexample.

## 2. An exactly invisible parity state

Let $M\ge2$, $X_M=\{-1,1\}^M$, and let $\pi_M$ be uniform probability measure. For a subset $S\subseteq\{1,\ldots,M\}$ write

$$
\chi_S(x)=\prod_{i\in S}x_i,\qquad \chi(x)=\chi_{\{1,\ldots,M\}}(x).
$$

The Walsh functions $\chi_S$ form an orthonormal basis of $L^2(\pi_M)$. For $0<r<1$ define a transition-kernel density relative to $\pi_M$ by

$$
P_r(x,y)=1+r\chi(x)\chi(y).
\tag{1}
$$

This is pointwise strictly positive, symmetric, and integrates to one in either variable. As an operator it is positive semidefinite and has eigenvalues

$$
1\quad\hbox{on constants},\qquad r\quad\hbox{on }\chi,
\qquad 0\quad\hbox{on all other Walsh functions}.
\tag{2}
$$

The constant vacuum is unique. The nonzero excited eigenvalue at integer lag $k\ge1$ is $v=r^k$, and

$$
P_r^k(x,y)=1+v\chi(x)\chi(y).
\tag{3}
$$

At lattice time spacing $a>0$, the lowest nonzero transfer energy is $-a^{-1}\log r$. The zero eigenvalues in (2) are not assigned finite Hamiltonian energies; Section 6 removes this feature entirely.

## 3. Ordinary periodic midpoint laws

The ordinary periodic law of circumference $2k$ has endpoint midpoint density

$$
p_{r,k}(x,y)
=\frac{P_r^k(x,y)P_r^k(y,x)}{\operatorname{Tr}P_r^{2k}}
=\frac{(1+v\chi(x)\chi(y))^2}{1+v^2}
=1+\frac{2v}{1+v^2}\chi(x)\chi(y)
\tag{4}
$$

relative to $\pi_M\otimes\pi_M$. Its one-endpoint marginals are exactly $\pi_M$.

Let $I,J\subseteq\{1,\ldots,M\}$. If either $I$ or $J$ is proper, integrating over an omitted sign kills the parity term. Thus

$$
(x_I,y_J)_*p_{r,k}=\pi_I\otimes\pi_J
\quad\text{whenever }I\ne\{1,\ldots,M\}
\text{ or }J\ne\{1,\ldots,M\}.
\tag{5}
$$

This holds simultaneously for every such pair, every $r\in(0,1)$, and every positive integer $k$. Even complete knowledge of all these separate marginals leaves $r$ undetermined.

For example take $a_N=N^{-1}$, $M_N=N^3$, $k_N=\lfloor tN\rfloor$ for a fixed $t>0$, and compare

$$
r_N=e^{-a_N/N},\qquad r_N^*=e^{-a_N\Delta_*},\qquad\Delta_*>0.
\tag{6}
$$

The physical gaps are $N^{-1}\to0$ and $\Delta_*$ respectively. Their proper-block midpoint marginals agree exactly, although their full square-root singular-value ratios tend to $1$ and $e^{-t\Delta_*}$.

## 4. Where the missing information resides

Since $P_r^k$ is pointwise positive, the pointwise square root of (4) is

$$
A_{r,k}=\sqrt{p_{r,k}}
=\frac{1+v\chi\otimes\chi}{\sqrt{1+v^2}}.
\tag{7}
$$

Its Hilbert–Schmidt norm is one; its two nonzero singular values are $(1+v^2)^{-1/2}$ and $v(1+v^2)^{-1/2}$. Their ratio is $v$.

For any proper coordinate coarse map, the coarse midpoint density equals one. Its lift with the reference conditional fibre law also equals one, and its square-root operator is the constant projection $\Pi_0$. Therefore

$$
\left\|\frac{A_{r,k}}{s_1(A_{r,k})}-\Pi_0\right\|_{\rm op}=v.
\tag{8}
$$

With the convention $H^2(p,q)=\int(\sqrt p-\sqrt q)^2$, the full Hellinger defect is

$$
H^2(p_{r,k},1)=2\left(1-\frac1{\sqrt{1+v^2}}\right).
\tag{9}
$$

For the closing-gap sequence at fixed physical time, this tends to $2-\sqrt2>0$. In the exact disintegration in G4's refinement note, the coarse-law discrepancy is zero and the entire defect is in the conditional two-fibre law. Marginal accuracy has therefore missed precisely the term that carries the slow state.

There is also a nonvanishing operator obstruction to identifying the two models. After top-eigenvalue normalization, their full square-root operators differ in norm by $|v-v^*|$. At the physical lag in (6) this tends to $1-e^{-t\Delta_*}>0$.

## 5. A total feature family need not have uniform overlap

The bounded positive kernel

$$
K_M(x,y)=\exp\left(\frac1M\sum_{i=1}^M x_i y_i\right)
\tag{10}
$$

has Walsh expansion

$$
K_M=\sum_S w_S\,\chi_S\otimes\chi_S,
\qquad
w_S=\sinh(1/M)^{|S|}\cosh(1/M)^{M-|S|}>0.
\tag{11}
$$

Thus the features span the full finite Hilbert space. Nevertheless the parity weight is

$$
w_{\rm parity}=\sinh(1/M)^M
=M^{-M}\exp(O(M^{-1})).
\tag{12}
$$

Subtract the expectation of $K_M$ on independent endpoint marginals. The vacuum pair law is $1+v\chi\otimes\chi$, while (4) is the ordinary periodic midpoint law. Their connected scores are exactly

$$
D_0(k)=v\,w_{\rm parity},\qquad
D_{2k}(k)=\frac{2v}{1+v^2}\,w_{\rm parity}.
\tag{13}
$$

At each fixed $M$, their long-time rates recover $r$. At a changing regulator and fixed physical time, both scores may be extremely small even when the physical gap closes. Totality of the feature family is a qualitative statement at each regulator; it supplies no uniform lower bound on its overlap with the slowest state. This strengthens the single weakly weighted coordinate example in G4's [singlet note](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/singlet.md).

## 6. A local generator with strictly positive spectrum

The preceding example has zero transfer eigenvalues and a global parity kernel. These features are unnecessary for an arbitrarily accurate version of (5).

Place $M\ge3$ signs on a cycle. Let $F_i$ flip the sign at site $i$. On $L^2(\pi_M)$ each $F_i$ is a self-adjoint involution, and all flips commute. For $\kappa>0$, $\gamma>0$ set

$$
H_{\kappa,\gamma}
=\kappa\sum_{\{i,j\}\text{ cycle edge}}(I-F_iF_j)
 +\gamma\sum_i(I-F_i).
\tag{14}
$$

This is a positive self-adjoint Markov Hamiltonian with interactions of range one. The continuous-time chain flips a neighbouring pair at rate $\kappa$ and a single sign at rate $\gamma$. Single flips make the chain irreducible; for every $t>0$ its heat kernel is pointwise strictly positive. Every transfer eigenvalue is also strictly positive, since the finite matrix exponential is injective.

For the edge boundary $\partial S$ of a subset $S$, direct application of the flips gives

$$
H_{\kappa,\gamma}\chi_S
=\bigl(2\kappa|\partial S|+2\gamma|S|\bigr)\chi_S.
\tag{15}
$$

The vacuum has energy zero. The full parity has energy $2\gamma M$. Every proper nonempty subset on the cycle has at least two boundary edges, hence energy at least $4\kappa$.

Choose any bounded positive sequence $\Delta_M$, and put

$$
\kappa_M=M^2,\qquad \gamma_M=\frac{\Delta_M}{2M}.
\tag{16}
$$

For all sufficiently large $M$, the gap is **exactly** $\Delta_M$. At a fixed physical time $t>0$ write $B_M(t)=e^{-tH_{\kappa_M,\gamma_M}}$ and

$$
C_M(t)=\Pi_0+e^{-t\Delta_M}\Pi_{\rm parity}.
$$

The common Walsh diagonalization proves

$$
\|B_M(t)-C_M(t)\|_{\rm HS}
\le \sqrt{2^M-2}\,e^{-4M^2t}
\le 2^{M/2}e^{-4M^2t}.
\tag{17}
$$

Both kernels are pointwise positive. Their ordinary periodic midpoint densities at circumference $2t$ are the squares of the respective kernels divided by their Hilbert–Schmidt norms squared. Because both norms are at least one,

$$
\left\|\frac{B_M}{\|B_M\|_{\rm HS}}
 -\frac{C_M}{\|C_M\|_{\rm HS}}\right\|_{\rm HS}
\le2\|B_M-C_M\|_{\rm HS}.
\tag{18}
$$

The left side is precisely the Hellinger distance of those midpoint laws. Total variation, with convention $\mathrm{TV}=\tfrac12\|p-q\|_1$, is bounded by this Hellinger distance; marginalization contracts total variation. By (5), every proper endpoint block-pair marginal of the $B_M$ law is consequently within

$$
2^{1+M/2}e^{-4M^2t}
\tag{19}
$$

of independent uniform endpoints. The estimate holds for every proper pair at once and uniformly for $t\ge t_0>0$.

Compare $\Delta_M=M^{-1}$ with $\Delta_M=\Delta_*>0$, keeping $\kappa_M=M^2$. All such proper-block marginal distances between the two models are bounded by

$$
2^{2+M/2}e^{-4M^2t},
\tag{20}
$$

which tends to zero faster than any inverse power, uniformly for $t\ge t_0$. The full physical-time spectral gaps remain respectively $M^{-1}\to0$ and $\Delta_*$. A discrete transfer $T_M=e^{-a_MH}$ at any prescribed positive spacing $a_M$ has exactly these physical gaps, and the same estimates apply at times $t_M=a_Mk_M\ge t_0$.

This removes any reliance on zero eigenvalues or a nonlocal spatial generator. It does **not** impose uniform interaction rates: $\kappa_M$ diverges, and the nearly conserved parity is supported on the whole growing cycle. The model is anisotropic, is not a Wilson gauge theory, and has no demonstrated relativistic continuum limit. In particular the disappearing finite-volume gap is not itself evidence of a gapless continuum vacuum generated by local observables; the responsible state may disappear from that local representation.

## 7. Consequence for the next Yang–Mills step

The full midpoint method survives these tests: its square-root operator detects the hidden parity exactly. What fails is replacing its fine-state comparison by a list of accurate proper-block marginals or by a bounded total-feature score without quantitative overlap control.

A Wilson-specific argument must additionally control the fine conditional memory, or provide an operator estimate covering the vacuum complement. The companion [vacuum fibre criterion](VACUUM_FIBRE_CRITERION.md) gives one explicit sufficient estimate. Establishing that estimate uniformly at physical time, along the intended ultraviolet and volume limits, remains open here. These counterexamples close a proposed inference route; they do not decide the Millennium problem.
