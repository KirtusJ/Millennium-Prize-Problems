# Two-period stability: the quantity to estimate directly

**Author:** Kirtus Justus, with disclosed ChatGPT assistance as Director B4.

**Date:** 28 November 2026, America/Vancouver; execution date 29 November UTC.

**Status:** analytic continuation of Z4's F.11/G.17 at [PR36 pin `271dc869`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/271dc869a979cf785a529add57e3bfff34f67767/yang-mills/z4/femto/NOTE.md). The source criterion passes. This note identifies a direct estimate that would supply its missing input, and gives precisely delimited calibration examples. It does not establish that estimate for four-dimensional Yang–Mills.

## 1. What freely fitting a vacuum subtraction establishes

For positive finite partition functions, put

$$
d(t)=\log Z(t)-\log Z_0(t),\qquad
D(T)=2\log Z(T)-\log Z(2T),
$$

and define $D_0$ similarly. If these are physical heat traces, $D=\log(1+R)$ in Z4's notation. A common linear term cancels:

$$
D-D_0=2[d(T)-cT]-[d(2T)-2cT].
\tag{1}
$$

The exact two-point minimax identity is

$$
\boxed{\displaystyle
\delta_*(T):=\inf_{c\in\mathbb R}
\max\left\{\frac{|d(T)-cT|}{T},
\frac{|d(2T)-2cT|}{2T}\right\}
=\frac{|D(T)-D_0(T)|}{4T}.}
\tag{2}
$$

Indeed, the smallest maximum distance from two real numbers to a common center is half their separation. Apply this to $d(T)/T$ and $d(2T)/(2T)$. The minimizing center is

$$
c_*={d(T)\over2T}+{d(2T)\over4T}.
$$

Its residuals are $(D-D_0)/4$ and $-(D-D_0)/2$. Consequently the factor four in F.11 is optimal for these hypotheses, including positive finite-dimensional heat spectra. The [source audit](z4-stability-audit.md) supplies an exact two-level example and the full quantifier discussion.

An independently derived ultraviolet-uniform remainder bound has substantive content. Fitting $c_*$ to the unknown partition functions gives no new such bound. A prescribed vacuum counterterm, one coefficient across regulators, or a bound at more than two periods imposes extra restrictions beyond (2).

For an upper bound it is enough to estimate the useful signs. Writing $e_t=d(t)-ct$, the assumptions $e_T\le U_T$ and $e_{2T}\ge L_{2T}$ give

$$
D-D_0\le 2U_T-L_{2T}.
\tag{3}
$$

The doubled-period lower bound in the one-sided version cannot be discarded. Two strictly entrywise positive, positive-definite transfers

$$
A={1\over20}\begin{pmatrix}11&1\\1&11\end{pmatrix},\qquad
A_0={1\over20}\begin{pmatrix}11&9\\9&11\end{pmatrix}
$$

have equal traces $11/10$, but squared traces $61/100$ and $101/100$. They disprove the weakened claim with zero shorter-period error, while satisfying the positive physical-trace requirement. They do not disprove F.11 as stated.

## 2. A direct same-action period-comparison identity

The cancellation in (1) can be built into thermodynamic integration, without first estimating two extensive free energies separately.

Fix a cutoff and a finite spatial torus. For each temporal count $n$ and $2n$, let the configuration space and integration measure be fixed along an interpolation $s\in[0,1]$. Use positive weights

$$
Z_s(n)=\int e^{-S_{0,n}-sV_n}\,d\mu_n,
\qquad V_n=\sum_{\tau=0}^{n-1}v_\tau.
\tag{4}
$$

The local rule, bare parameters and counterterms defining $v_\tau$ are the same on both tori; the observable sums the full perturbation assigned to one spatial slice. Assume temporal translation invariance, integrability of the individual slice terms, and sufficient domination to differentiate the integrals. Bounded finite-cutoff Wilson slice interactions satisfy these conditions. Boundedness of the total alone would not control artificially unbounded cancelling summands. A nonlinear differentiable interpolation is also permitted by replacing $V_n$ with $\partial_s S_{s,n}$.

Since $\partial_s\log Z_s(n)=-\langle V_n\rangle_{s,n}=-n\langle v_0\rangle_{s,n}$,

$$
\boxed{\displaystyle
D_1(n)-D_0(n)
=2n\int_0^1
\big[\langle v_0\rangle_{s,2n}-\langle v_0\rangle_{s,n}\big],ds.}
\tag{5}
$$

Any common scalar counterterm per slice cancels inside the bracket. If a measure normalization depends on $s$, its logarithmic derivative must be included in the action or retained explicitly; it cannot be silently omitted. Different prescribed counterterms at the two periods do not enjoy this cancellation.

Thus the direct sufficient estimate is a signed bound on the difference of local interaction expectations at two temporal circumferences. If the integral in (5) is at most $B_n$ and

$$
D_0(n)+2nB_n<\log2
\tag{6}
$$

with a regulator-uniform strict margin at one compatible fixed physical time, the desired ratio criterion follows. In a cutoff convention with fine step $a_t$, $n=T/a_t$; keeping the physical $T$ fixed does not keep $n$ fixed. Equation (6) therefore requires the corresponding scaling of $B_n$.

This is an exact target for an estimate, not the estimate itself. It does not apply without further work to a signed or complex Grassmann effective weight, or to an interpolation that changes the field space. It avoids assuming operator monotonicity of the exponential.

## 3. A Hamiltonian version and an integrated covariance budget

For a clean operator statement, let $H_s=H_0+sV$ on one Hilbert space, with $H_0$ self-adjoint and bounded below, $V$ bounded self-adjoint, and $e^{-(T/2)H_0}$ trace class. Bounded perturbation and the min–max principle preserve heat-trace finiteness; the extra half-time margin controls the energy moments below. Let

$$
Z_s(\beta)=\operatorname{Tr}e^{-\beta H_s},\qquad
\langle A\rangle_{s,\beta}
={\operatorname{Tr}(Ae^{-\beta H_s})\over Z_s(\beta)}.
$$

Duhamel differentiation followed by cyclicity gives

$$
\partial_s\log Z_s(\beta)=-\beta\langle V\rangle_{s,\beta}.
$$

No commutation of $H_s$ and $V$ is assumed. Differentiating in temperature gives

$$
\partial_\beta\langle V\rangle_{s,\beta}
=-\operatorname{Cov}_{s,\beta}(H_s,V),
$$

where

$$
\operatorname{Cov}_{s,\beta}(H_s,V)
=\operatorname{Tr}\big[(H_s-\langle H_s\rangle)
\rho_{s,\beta}(V-\langle V\rangle)\big],
\qquad \rho_{s,\beta}=Z_s(\beta)^{-1}e^{-\beta H_s}.
$$

This definition uses the trace-class operator $H_s\rho_{s,\beta}$ and bounded $V$, without assuming that $V$ preserves the domain of $H_s$. The expectation is real: in an energy basis it is a convergent sum of centered real energy eigenvalues times centered real diagonal matrix elements of $V$, weighted by the Gibbs state. Equivalently, the Gibbs state commutes with $H_s$. Weighted Cauchy–Schwarz yields

$$
|\operatorname{Cov}(H_s,V)|
\le\sqrt{\operatorname{Var}(H_s)\operatorname{Var}(V)}.
$$

Combining the two derivatives proves

$$
\boxed{\displaystyle
D_1(T)-D_0(T)
=2T\int_0^1
\big[\langle V\rangle_{s,2T}-\langle V\rangle_{s,T}\big],ds
=-2T\int_0^1\!\int_T^{2T}
\operatorname{Cov}_{s,\beta}(H_s,V)\,d\beta\,ds.}
\tag{7}
$$

A sufficient absolute budget is therefore

$$
2T\int_0^1\!\int_T^{2T}
\sqrt{\operatorname{Var}_{s,\beta}(H_s)
\operatorname{Var}_{s,\beta}(V)}\,d\beta,ds
<\log2-D_0(T).
\tag{8}
$$

The signed version of (7) can be substantially sharper than (8). In particular nonnegative covariance throughout the interpolation makes $D_1\le D_0$. Such a sign is an additional property, not a generic fact for arbitrary interactions.

As a coarse comparison, if $v_-I\le V\le v_+I$, the min–max principle bounds each energy shift and hence

$$
-\beta v_+\le\log Z_1(\beta)-\log Z_0(\beta)\le-\beta v_-.
$$

Centering this interval uses $c=-(v_++v_-)/2$ and $\delta=(v_+-v_-)/2$, giving $D_1-D_0\le2T(v_+-v_-)$. This is usually too expensive when the interaction's oscillation grows under refinement. We do not claim that (8) is uniformly bounded in the target theory, or that its bounded-$V$ proof covers unbounded continuum interactions without domain and differentiability estimates.

## 4. A missing soft sector cannot be absorbed into a vacuum shift

For independent physical sectors, heat traces multiply and $D$ adds. A scalar shift in energy changes $\log Z(T)$ linearly in $T$ and leaves $D$ unchanged. It cannot remove extra thermally occupied states.

Consider the following **stipulated oscillator calibration**, without identifying it with the SU(2) toron Hamiltonian. Take one radial SO(3)-invariant three-coordinate oscillator sector, with its vacuum removed. Its excitation energies are $2\omega n$, $n\ge0$, one radial state per $n$, so

$$
P_{\rm soft}(T)={1\over1-e^{-2T\omega}},\qquad
{P_{\rm soft}(T)^2\over P_{\rm soft}(2T)}
=\coth(T\omega).
\tag{9}
$$

If the full comparison consists of a common hard sector tensored with this sector, while the reference omits it, (2) gives exactly

$$
\delta_*(T)T={1\over4}\log\coth(T\omega).
\tag{10}
$$

For the chosen model scale $\omega_g=g^{2/3}/L$ and the fixed geometric period $T=4L$,

$$
\delta_*(4L)(4L)
={1\over6}\log(1/g)-{1\over4}\log4+o(1),
\qquad g\downarrow0.
\tag{11}
$$

Thus this explicitly omitted sector defeats a vanishing small-coupling comparison error at that time. This is a proof about the stated tensor oscillator model. It is not a derived spectrum or no-go theorem for an interacting Yang–Mills box.

Choosing $T(g)=A_TL/g^{2/3}$ keeps its thermal ratio fixed. Then a separately proven error bound $\delta(g)\le A_\delta g^p/L$, valid uniformly at those chosen times, only gives

$$
\delta(g)T(g)\le A_TA_\delta g^{p-2/3}.
\tag{12}
$$

The error budget vanishes if $p>2/3$; at equality the constant must fit the remaining margin. For $p<2/3$, this particular upper estimate is insufficient; it does not establish that the actual error diverges.

For the specific omitted-sector model, however, $\delta_*T=\tfrac14\log\coth A_T>0$ at this longer time. It therefore cannot satisfy a fixed-constant $p>2/3$ bound as $g\downarrow0$. That favorable regime would require a better-matched reference or a different remainder. Taking a sufficiently large fixed $A_T$ can make the omitted sector's constant small without making it vanish. Moreover the tensor comparison changes the reference Hilbert space and is not automatically an example of the common-space bounded-$V$ interpolation in §3.

At each fixed $g,L$, the physical time is fixed during the ultraviolet limit. A subsequent $g\downarrow0$ family is a different limiting question.

## 5. What the literature contributes at this interface

The [primary-source report](stability-primary-literature.md) records a stronger tunable ultraviolet estimate in Dimock's full QED3 proof, along with its explicit global-mode constraint and the unproved paired-period identification. It also distinguishes periodic Wilson free-energy stability from the small correlated remainder required in (5) or (7). Those are source-specific findings, not an assertion that a bounded literature search establishes absence of a suitable theorem.

For a positive calibration with every representation sector retained, the report proves the following in the known **1+1-dimensional SU(2) heat-kernel lattice model**. On $a=L/N$ choose one physical time $T=qL$, integer $q$, with $x=g^2LT/2\ge2$. The same normalized-Haar plaquette weight on both tori gives

$$
Z_a(T)=\sum_{j=0,1/2,\ldots}e^{-xj(j+1)},\qquad
Z_a(T)-1\le{e^{-3/2}\over1-e^{-5/2}}<{3\over10}.
$$

Consequently $Z_a(T)^2/Z_a(2T)<169/100<2$ for every mesh. The report derives the character multiplicity, physical Hilbert space, tail estimate and compatibility. This settles the interface in that solvable lower-dimensional model; it supplies no four-dimensional comparison bound.

## 6. Disposition and next mathematical input

The useful next input is a common-action, complete-sector estimate for the period difference in (5), or a justified operator interpolation and budget in (7), with a strict margin after choosing a compatible physical time. A small-field reduction may simplify that problem but does not remove its global flat-connection sectors. The [closed-link argument](closed-link-chessboard.md) completes the specific finite-lattice premise behind Z4's three-dimensional reduction; the restricted partition comparison remains open.

The derivations here were reviewed analytically by an internal child using the same ChatGPT family/runtime; see [the challenge receipt](stability-response-challenge.md). They were not formally compiled or externally refereed. No numerical diagnostic in this deposit is offered as proof of (2), (5), (7), or a Yang–Mills mass gap.
