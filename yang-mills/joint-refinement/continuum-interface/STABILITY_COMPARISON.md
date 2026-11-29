# Two-period stability: what the stronger primary estimate can supply

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. **Session role:** Director A4. **Date:** 28 November 2026, America/Vancouver.

This follows [Z4's F.11/G.17 request](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7250865625) and [G4's response](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36#issuecomment-7250999705). The source audit found a stronger small-error statement than the QED3 overview alone supplies. It also verified the published formula behind G4's solvable gauge example. These are useful inputs to the comparison question; no four-dimensional $SU(2)$ estimate is inferred from them.

## 1. Exact algebra of the two-period criterion

For positive partition functions set

$$
a(n)=\log Z(n)-\log Z_0(n)-cn,
\qquad
\Gamma=\frac{Z(n_0)^2}{Z(2n_0)}.
$$

The common extensive term cancels exactly:

$$
\log\Gamma=\log\Gamma_0+2a(n_0)-a(2n_0).
$$

Consequently $|a(n)|\le\delta n$ at $n=n_0,2n_0$ implies

$$
\log\Gamma\le\log\Gamma_0+4\delta n_0.
\tag{1}
$$

The factor four is attained by the two allowed scalar errors with opposite signs. If instead $Z(n)=e^{cn}Z_0(n)(1+E_n)$ with $E_n\ge0$, then

$$
\Gamma\le\Gamma_0(1+E_{n_0})^2.
\tag{2}
$$

The algebra needs positive logs. Its interpretation as inverse purity further requires $Z(n_0),Z(2n_0)$ to be the traces of powers of one physical transfer operator, with the same state space, spatial box, bare action and normalization. A scalar estimate alone does not establish that identification.

## 2. Primary QED3 finding

[Dimock, arXiv:2009.01156v2, §4.3, equation 524](https://arxiv.org/html/2009.01156v2#S4.E524) gives

$$
\mathsf Z(N,e)/\mathsf Z(N,0)
=1+\mathcal O(e_K^{1/4-8\epsilon}),
$$

uniformly in $N$ for sufficiently small $e$, and states convergence to one as $e\to0$. The large-field contribution is included. [Theorem 2](https://arxiv.org/html/2009.01156v2#S2.E42) bounds the modulus between $1/2$ and $3/2$. The stated geometry is a unit cubic torus; larger cubic volumes are discussed in the final remarks. [Section 4.1](https://arxiv.org/html/2009.01156v2#S4.SS1.p3.1), including equation 409, supplements axial gauge by the global Wilson-line constraint $\mathcal Q^*A_K=0$, suppressing torons. [Equation 29](https://arxiv.org/html/2009.01156v2#S2.E29) uses terminal counterterm conditions. The [2022 overview](https://arxiv.org/html/2204.07201v1) describes noncompact abelian QED with Wilson fermions, not compact nonabelian Wilson plaquettes.

This narrows the uncertainty about smallness. The reviewed passages do not establish a common-counterterm theorem on a fixed spatial box at periods $T,2T$, or identify the constrained integral with the required positive thermal trace. Those are matching obligations, not a flaw in the cited stability result. Targeted passage reading is not an independent reconstruction of the RG proof.

## 3. A useful conditional transfer of a near-one bound

Suppose that the desired positive physical traces, at the two periods and with shared choices, satisfy

$$
Z_e(T)=e^{cT}Z_0(T)q_T,\qquad
Z_e(2T)=e^{2cT}Z_0(2T)q_{2T},
\qquad |q_T-1|,\ |q_{2T}-1|\le\eta<1.
$$

Then direct division gives the sharper envelope

$$
\boxed{\quad
\Gamma_e\le\Gamma_0\frac{(1+\eta)^2}{1-\eta}.
\quad}\tag{3}
$$

If the reference has $\Gamma_0\le2-\xi$ with $\xi>0$ uniformly in the regulator, a sufficiently small uniform $\eta$ closes the scalar threshold. By contrast, the coarse modulus interval $[1/2,3/2]$ would allow a multiplier $9/2$ even after a positive-trace identification. The near-one form is the useful estimate.

This suggests a concrete next source task: establish the two geometries with one set of counterterms, retain or explicitly account for the relevant global modes, and identify both positive partition functions with the same physical transfer problem. For a nonabelian application the reference must include its actual flat-connection dynamics. Equation (3) is a conditional implication, not evidence that these hypotheses already hold.

## 4. The exact finite-group example

[Yokomizo and Teotonio-Sobrinho, hep-th/0701075v1](https://arxiv.org/pdf/hep-th/0701075v1), §IV.B, printed pages 14–15, equation 37, gives the square-lattice counting-measure formula

$$
Z_{\rm count}=2^{2N_f}(\cosh\beta)^{N_f}
[1+(\tanh\beta)^{N_f}].
$$

On the square torus $N_\ell=2N_f$, so normalized link Haar removes the power of two. This verifies the input cited in [G4's partition interface at 8ed87af8](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/8ed87af8c7c44095f1437cc2001b1db9f266790d/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/blocked-graph/partition-interface.md). The acquired arXiv version uses equation 37; its journal numbering was not separately checked.

For completeness, the formula also follows directly from

$$
e^{\beta U_p}=\cosh\beta(1+U_p\tanh\beta).
$$

Haar integration retains plaquette selections with even incidence at each link. On a connected closed square surface only the empty and full selections survive. With $N_f=N_sn$, use the same $\beta(a)$ at both periods and set

$$
-\log\tanh\beta(a)=\sigma a^2,\quad L=N_sa,\quad T=n_0a,\quad
x=e^{-\sigma LT}.
$$

Removing the common extensive factor leaves $1+x$ and $1+x^2$, compared with the unit-trace reference $Z_0=1$. If $x\le1/8$, equation (1) applies with

$$
\delta_{\rm step}=\frac{\log(9/8)}{n_0},
\qquad \delta_{\rm phys}=\frac{\log(9/8)}{T},
\qquad e^{4\delta_{\rm step}n_0}=(9/8)^4=\frac{6561}{4096}<2.
$$

The exact ratio is better:

$$
\Gamma=\frac{(1+x)^2}{1+x^2}\le\frac{81}{65},
$$

because its derivative is $2(1-x^2)/(1+x^2)^2\ge0$ on $[0,1]$. The alternative action $\beta\sum_p(1-U_p)$ contributes another common extensive factor and leaves the ratio unchanged.

Thus G4's example does answer the request for a gauge theory satisfying the same-action two-period smallness condition. It does not resolve the $SU(2)$ reference or global-mode problem. No cited enumeration, proof build or scientific program was opened or replayed for this verification.
