# Wilson plaquette variance and coupling-averaged physical spectral weight

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director B4; analytical continuation, 29 November 2026.

**Status:** finite-volume SU(2) Wilson theorems and a selected-coupling consequence. The isotropic endpoint and the full vacuum-complement gap remain open.

## 1. Statement and normalization

Let the periodic spatial lattice have even side $N\ge4$, write $V=N^3$, and fix one spatial plaquette orientation $i,j$. Use the Wilson action

$$
X_p=1-\tfrac12\operatorname{Tr}U_p,\qquad
S(x)=\sum_{p\parallel ij\text{ in the slice}}X_p.
\tag{1}
$$

The trace is real for SU(2). There are $V$ terms in $S$. Set every orientation's coupling to $\beta$ except the chosen spatial orientation, whose coupling is $s$ at **every** time slice. Denote the actual finite-spatial-volume vacuum law by $\nu_s$, and its positive normalized raw-Haar wavefunction by $\Omega_s$. The transfer across one temporal spacing $a>0$ is $T_s$, with top eigenvalue $\lambda_s$. On the physical Hilbert space put

$$
U_s=T_s/\lambda_s,\qquad H_s=-a^{-1}\log U_s,\qquad
m_s=\mathbb E_{\nu_s}S,\qquad
\sigma_s^2=\operatorname{Var}_{\nu_s}S.
\tag{2}
$$

The finite-volume Wilson transfer is compact, positive and has a simple strictly positive vacuum. It is injective on the physical Hilbert space: the one-link temporal weight is proportional to $\exp[(\beta/2)\chi_{1/2}]$, whose character expansion has strictly positive coefficient in every SU(2) irreducible representation. Indeed all tensor-power character coefficients are nonnegative, and representation $n/2$ occurs in $\chi_{1/2}^n$. The product temporal convolution is therefore strictly positive as a quadratic form, as is its conjugation by the invertible positive spatial half-weight and its restriction to the physical subspace. Thus $H_s\ge0$ is defined on the full physical spectral space, without assigning a finite energy to a zero transfer eigenvalue.

No bound uniform in $N,\beta$ on its gap is assumed. All zero-temperature statements below take the even temporal circumference to infinity first at fixed $N,\beta,s$. A continuous spectral time $t$ is permitted in functional calculus; the probability interpretation as a Wilson slab uses $t=ka$, $k$ a positive integer. We do not assert pointwise positivity of arbitrary fractional transfer powers.

There are constants $\beta_0,c,C>0$, independent of even $N$, $\beta\ge\beta_0$ and $s\in[\beta,2\beta]$, such that

$$
\boxed{\quad \sigma_s^2\ge c\,V/\beta^2. \quad}
\tag{3}
$$

Thus the following normalized physical vector is well defined:

$$
v_s=\frac{(S-m_s)\Omega_s}{\sigma_s},\qquad
\|v_s\|=1,\quad v_s\perp\Omega_s.
\tag{4}
$$

For $0<\epsilon\le1$, define its dimensionless static temporal susceptibility

$$
\mathcal R_s
=\left\langle v_s,\coth(aH_s/2)v_s\right\rangle.
\tag{5}
$$

The functional calculus in (5) is on the vacuum complement; its norm can depend on the regulator. Then

$$
\boxed{\quad
\frac{1}{\epsilon\beta}
\int_\beta^{(1+\epsilon)\beta}\mathcal R_s\,ds
\le \frac{C}{\epsilon}.
\quad}
\tag{6}
$$

For its spectral probability measure
$\mu_s(A)=\langle v_s,\mathbf1_A(H_s)v_s\rangle$, this implies

$$
\frac{1}{\epsilon\beta}\int_\beta^{(1+\epsilon)\beta}
 \mu_s((0,\Lambda])\,ds
\le \frac{Ca\Lambda}{2\epsilon},
\qquad \Lambda>0,
\tag{7}
$$

and, at every $t>0$,

$$
\frac{1}{\epsilon\beta}\int_\beta^{(1+\epsilon)\beta}
\langle v_s,e^{-tH_s}v_s\rangle\,ds
\le \frac{Ca}{2e\epsilon t}.
\tag{8}
$$

Bounds may of course be replaced by their minimum with one. These are statements about one fully specified observable and its physical spectral weight, averaged over a coupling interval. They are not upper bounds on the full transfer norm.

The external input is G4's sharp isotropic Wilson mean estimate
$m_\beta\le C_0V/\beta$, proved using the pressure and closed-link chessboard bounds in [pressure.md at 137bc0f](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/pressure.md). The companion [susceptibility.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/susceptibility.md) supplies the coupling-averaged variance argument, and [response-spectrum.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/137bc0f20c0860b6eb8dc7cacc5c1b10e5528d3e/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/response-spectrum.md) already derives the exact vacuum response multiplier used below. The new steps here are the actual variance floor and the quantified spectral and all-source consequences after normalization by that variance. The resolvent identity is rederived to fix the normalization; no separate priority is claimed for it. Neither a Gaussian replacement nor a single-link independence assumption in the unconditioned vacuum is used.

## 2. A uniform covariance floor for a conditional SU(2) link

Write an SU(2) variable as a unit quaternion $u\in S^3\subset\mathbb R^4$, with normalized Haar measure. For any $b\in\mathbb R^4$, let

$$
d\eta_b(u)=Z_b^{-1}e^{b\cdot u}\,du.
$$

There is an absolute $c_1>0$ such that

$$
\operatorname{Cov}_{\eta_b}(u)
\succeq \frac{c_1}{(1+|b|)^2}I_4.
\tag{9}
$$

Here the matrix inequality covers every real linear functional, including the longitudinal one. To prove it, rotate $b$ to $re_0$, $r=|b|$. Axial symmetry makes the covariance diagonal: the longitudinal eigenvalue is $\operatorname{Var}(u_0)$ and each transverse eigenvalue is $\mathbb E(1-u_0^2)/3$.

For $0\le r\le4$, the density relative to Haar is at least $e^{-8}$. The variational identity $\operatorname{Var}(f)=\inf_c\mathbb E(f-c)^2$ and the Haar covariance $I_4/4$ give a uniform positive lower bound.

For $r\ge4$, set $z=1-u_0$. Its normalized density on $[0,2]$ is proportional to

$$
e^{-rz}\sqrt{z(2-z)}.
\tag{10}
$$

The normalizing integral is at most $C_1r^{-3/2}$. Each of the intervals

$$
A_r=[1/(4r),1/(2r)],\qquad B_r=[2/r,3/r]
$$

has unnormalized mass at least $c_2r^{-3/2}$, since both lie below $3/4$, and rescaling $y=rz$ leaves a fixed positive integral. Each therefore has probability at least a positive constant. Their separation is at least $3/(2r)$. For two independent copies of $z$, the identity
$\operatorname{Var}(z)=\tfrac12\mathbb E(z-z')^2$ now gives
$\operatorname{Var}(u_0)\ge c_3r^{-2}$.
On $A_r$, $1-u_0^2=2z-z^2\ge z\ge1/(4r)$, so each transverse eigenvalue is at least $c_4r^{-1}$. These bounds prove (9). In particular no favorable orientation between the tested staple and the conditional action field is required.

## 3. The true spatial-sum variance has a uniform lower bound

First work on a periodic temporal lattice of even length $K\ge4$. At time zero select all positively oriented $i$-links whose two transverse spatial coordinates $x_j,x_k$ are even. There are $V/4$ selected links. No elementary action plaquette contains two of them: an $i,j$ or $i,k$ plaquette has its two $i$-links on opposite transverse parities, while an $i,0$ plaquette has its other $i$-link at another time. Plaquettes of other orientations contain no selected link.

Condition on every unselected spacetime link. The selected links are then independent. For a selected edge $e$, write its unit quaternion as $u_e$. The conditional action density has the form

$$
Z_e^{-1}e^{b_e\cdot u_e},\qquad
|b_e|\le4\beta+2s\le8\beta.
\tag{11}
$$

The six incident plaquettes contribute unit staple vectors, two with coefficient $s$ and four with coefficient $\beta$. Reversed occurrences can also be expressed as a real linear functional of $u_e$ by quaternion conjugation.

Exactly two plaquettes contributing to $S$ contain $e$. Their combined action is

$$
S_e=2-u_e\cdot w_e,\qquad w_e=w_{e,1}+w_{e,2},
\qquad |w_{e,l}|=1.
\tag{12}
$$

Every affected plaquette contains just one selected link, so, conditional on the exterior, $S$ is an exterior constant plus the sum of the $S_e$. Conditional independence, total variance and (9) imply

$$
\operatorname{Var}_{K,s}S
\ge \frac{c_5}{\beta^2}
\sum_{e\ {\rm selected}}\mathbb E_{K,s}|w_e|^2.
\tag{13}
$$

Translation invariance gives

$$
\mathbb E_{K,s}(u_e\cdot w_e)=2-2m_{K,s}/V,
\qquad
\mathbb E_{K,s}|w_e|^2
\ge (2-2m_{K,s}/V)^2.
\tag{14}
$$

The second inequality is Cauchy–Schwarz applied to the joint variables $u_e,w_e$; it does not replace an exterior-dependent staple by its mean.

Varying $s$ on the chosen orientation at every time yields

$$
-\frac{d}{ds}m_{K,s}
=\sum_{\tau=0}^{K-1}
\operatorname{Cov}_{K,s}(S(0),S(\tau))\ge0.
\tag{15}
$$

Every summand is nonnegative. Indeed, center the same real slice multiplication operator $F=S-m_{K,s}$ and insert it twice in the transfer trace. In an eigenbasis the numerator is a sum of
$\lambda_l^{K-\tau}\lambda_j^\tau|F_{lj}|^2\ge0$. This is the positivity used in G4's susceptibility argument; no sign assertion for arbitrary different observables is needed.

At fixed $N,\beta,s$, pass to the zero-temperature limit. The bounded slice variable $S$ has convergent first and second moments. Equation (15) gives $m_s\le m_\beta$, and the sharp pressure estimate gives $m_s/V\le C_0/\beta$. For sufficiently large $\beta$, (14) has limiting right-hand side at least one. Passing (13) to the same limit proves (3), because the number of selected edges is $V/4$.

This proof uses the entire Euclidean exterior only as an intermediate conditioning device. It does not assert that spatial links are conditionally independent under a naively truncated one-slice action. The variance floor holds pointwise throughout $s\in[\beta,2\beta]$. A matching pointwise upper bound at the exactly isotropic coupling is not proved here.

## 4. The exact vacuum derivative is a temporal resolvent

On the fixed physical Hilbert space the spatial half-weights give

$$
\frac{dT_s}{ds}=-\tfrac12(ST_s+T_sS).
\tag{16}
$$

At each finite spatial lattice, bounded multiplication by $S$ makes this an analytic compact-operator family. Simplicity and isolation of the leading eigenvalue allow a differentiable positive normalized vacuum. Choose its real phase so that $\langle\Omega_s,\Omega_s'\rangle=0$. The eigenvalue derivative and the differentiated eigenvector equation yield

$$
\frac{\lambda_s'}{\lambda_s}=-m_s,\qquad
(I-U_s)\Omega_s'
=-\tfrac12(I+U_s)(S-m_s)\Omega_s.
\tag{17}
$$

On the vacuum complement $I-U_s$ has a bounded inverse at this fixed regulator. Since $S$ does not itself depend on $s$,

$$
\begin{aligned}
-m_s'
&=\left\langle (S-m_s)\Omega_s,\,
\frac{I+U_s}{I-U_s}(S-m_s)\Omega_s\right\rangle\\
&=\sigma_s^2
\left\langle v_s,\coth(aH_s/2)v_s\right\rangle
=\sigma_s^2\mathcal R_s.
\end{aligned}
\tag{18}
$$

Equivalently, the resolvent multiplier is
$I+2\sum_{k\ge1}U_s^k$ on this complement. Thus (18) is the full two-sided integer-time covariance sum, with the actual vacuum centering and normalization. Its use does not assume a uniform gap; convergence at each individual finite lattice suffices.

Integrating (18), using (3), $m_{(1+\epsilon)\beta}\ge0$, and the initial mean estimate gives

$$
\frac{cV}{\beta^2}
\int_\beta^{(1+\epsilon)\beta}\mathcal R_s\,ds
\le m_\beta-m_{(1+\epsilon)\beta}
\le C_0V/\beta.
\tag{19}
$$

This proves (6). The weaker elementary mean estimate
$m_\beta/V\le C(1+\log\beta)/\beta$ from G4's preceding fibre note would instead put a factor $1+\log\beta$ on the right sides of (6)–(8). The sharper audited pressure input removes that factor.

## 5. Physical-energy and physical-time consequences

For $E>0$, $\coth(aE/2)\ge2/(aE)$. Therefore

$$
\langle v_s,H_s^{-1}v_s\rangle\le \tfrac a2\mathcal R_s,
\qquad
\mu_s((0,\Lambda])\le\tfrac{a\Lambda}{2}\mathcal R_s.
\tag{20}
$$

For every $t>0$,

$$
e^{-tE}\le\frac{a}{2et}\coth(aE/2).
\tag{21}
$$

Indeed $e^{-tE}\tanh(aE/2)\le (a/2)E e^{-tE}\le a/(2et)$.
Equations (20), (21), and (6) give (7), (8), and the inverse-energy average

$$
\frac{1}{\epsilon\beta}\int
\langle v_s,H_s^{-1}v_s\rangle\,ds\le Ca/(2\epsilon).
\tag{22}
$$

The sharp scalar comparison factor in (21), if desired, is

$$
c_a(t)=
\exp[-(t/a)\operatorname{arsinh}(a/t)]\,
\tanh\!\left(\tfrac12\operatorname{arsinh}(a/t)\right)
\sim\frac{a}{2et}.
\tag{23}
$$

It follows by maximizing $e^{-tE}\tanh(aE/2)$; the unique critical point satisfies $\sinh(aE)=a/t$. No numerical maximization is used.

Equation (6) also implies a common-coupling selection statement. For every interval there exists an $s_*\in[\beta,(1+\epsilon)\beta]$ with $\mathcal R_{s_*}\le C/\epsilon$. That single choice simultaneously gives (20), (21) for **all** $\Lambda,t$, not a different coupling for each test. More quantitatively,

$$
\frac{|\{s:\mathcal R_s>M/\epsilon\}|}{\epsilon\beta}
\le C/M.
\tag{24}
$$

Take a prescribed spacing sequence $a_N\to0$, even $N\to\infty$, and $\beta_N\ge\beta_0$. Choose relative windows $\epsilon_N\to0$ with $a_N/\epsilon_N\to0$ in any fixed unit of time. For example, with a fixed reference time $t_*>0$, take $\epsilon_N=\sqrt{a_N/t_*}$ eventually. There are selected couplings $s_N/\beta_N\to1$ for which the unit vectors $v_{s_N}$ have vanishing weight in every fixed bounded physical-energy window and vanishing autocorrelation at every fixed positive physical time.

This is ultraviolet escape of this cutoff-dependent normalized observable along a selected near-isotropic family. It supplies no conclusion about the value at $s=\beta$, no matching of the continuum theories at those two coupling sequences, and no upper bound on the spectral weight of other states. Arbitrarily narrow susceptibility peaks at the isotropic endpoint remain compatible with the argument.

## 6. All source shapes with controlled second moment

At an integer Wilson lag $t=ka>0$, let $g\ge0$ be any physical slice source density with $\mathbb E_{\nu_s}g=1$ and
$M_s(g)=\mathbb E_{\nu_s}g^2<\infty$. Its shift in the original, actual standardization of $S$ is

$$
d_s(g;t)=
\mathbb E_{\nu_s}\!\left[
\frac{S(X_t)-m_s}{\sigma_s}\,g(X_0)\right]
=\langle v_s,e^{-tH_s}(g-1)\Omega_s\rangle.
\tag{25}
$$

Cauchy–Schwarz and (21) at time $2t$ give

$$
|d_s(g;t)|^2
\le (M_s(g)-1)\langle v_s,e^{-2tH_s}v_s\rangle
\le (M_s(g)-1)\frac{a}{4et}\mathcal R_s.
\tag{26}
$$

The estimate holds for every source shape on the full slice and remains true for every centered square-integrable source vector. Positivity of $g$ is only needed for its interpretation as a changed probability weight. The supremum over centered unit source vectors is exactly the square root of the first correlation on the right; a finite list of sources would only provide lower bounds on that supremum.

Consequently, if a measurable family of sources has $M_s(g_s)-1\le L^2$ throughout the interval, then

$$
\frac{1}{\epsilon\beta}\int |d_s(g_s;t)|^2\,ds
\le \frac{CaL^2}{4e\epsilon t}.
\tag{27}
$$

At the common selected $s_*$ above, a nonzero target $|d_s|\ge d_*$ requires

$$
M_{s_*}(g)-1\ge c'\,\frac{\epsilon t}{a}d_*^2.
\tag{28}
$$

This is a necessary cost, not an attainable optimum. It concerns the actual Wilson sum (1) and its actual variance. B4's earlier exponential optimal cost in a three-component Gaussian channel concerns a different observable and source family; no replacement of that model by Wilson dynamics is asserted.

## 7. What this settles and what remains

The colored conditional-link argument closes a normalization gap: the unfiltered spatial energy sum cannot acquire an arbitrarily small variance relative to $V/\beta^2$ throughout the chosen weak-coupling family. The full static temporal susceptibility then controls its physical low-energy spectral weight, with coupling averaging as an explicit and essential qualifier.

This does not produce the uniform upper estimate on all of the vacuum complement required by the [B4 vacuum-block criterion](../vacuum-blocks/vacuum-blocks.md). Nor does it construct a surviving slow Yang–Mills state. It explains why one apparently natural unit-variance energy probe can lose all fixed-energy overlap even in the actual compact Wilson theory along selected couplings. The isotropic susceptibility ceiling, vacuum-matched fine-state contraction, and nontrivial continuum construction remain separate open tasks.

All derivations here are analytical. No scientific program, numerical-control run, lattice array, formal build or external model prompt was used. Mechanical file and source-identity checks do not certify these proofs.
