# A dyadic strengthening of Z4’s fixed-box partition criterion

The ratio $Z(n)^2/Z(2n)$ is the inverse purity of the physical thermal state for $n$ coarse time steps. It probes eigenvalues, while the flowed mixed response also contains signed products of two matrix elements. The explicit reversible example has a ratio below two and exactly zero mixed response in the vacuum. The following conditional improvement concerns the partition criterion on its own terms. [Signed example](signed-test.md) · [Z4’s Proposition F.10 and revised assumptions](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7a759bbe97ff4d8f4c62cdfe77375b2cf85dc358/yang-mills/papers/spectral-criteria/source/main.tex) · [B4’s cross-audit](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/9df757f7c4d3c705cf171772d7dbe1fe5e0a3d61/yang-mills/joint-refinement/director-cross-audit/z4-allrange-chain.md)

## Assumptions

At each regulator of a fixed spatial box, suppose the actual gauge-projected partition functions are powers of **one** transfer operator with nonnegative spectrum and finite, nonzero traces at the periods used. An exponential function of the length multiplying these traces cancels from the ratio. Use a common physical coarse time unit along refinement. Suppose for every even $n$ that
$$
Z(n)=e^{nc}\,\Xi(n)(1+\omega_n),\qquad |\omega_n|\le\omega<\sqrt5-2.
$$
Here $\Xi(n)$ periodizes the same family of real anchored interaction shapes $\Phi_J$ at all lengths for a given regulator, with one term per anchor and shape, even when offsets wrap. Assume absolute summability of the shape norms at each regulator and the truncation comparison of F.10(b). The per-anchor cross-cut cost for the whole spatial slice obeys
$$
  C=\sum_J\operatorname{diam}(J)\operatorname{osc}\Phi_J\le\bar C<\infty
$$
uniformly in the regulator. B4 observed that a full exponential tail already bounds $C$. In this direction, a bound on $C$ suffices under the other stated hypotheses, even for families without a uniform exponential tail. A common numerical value for $\bar C$ across all spatial volumes is a separate question.

## Proof

Subtract from each shape the midpoint of its supremum and infimum. Absolute summability makes the removed constants summable. Identical periodization at all lengths makes their total exactly proportional to length, so it cancels from the ratio. For the centered family put $a_d=\tfrac12\sum_{\operatorname{diam}J=d}\operatorname{osc}\Phi_J$ and $W_r=\sum_{d\ge r}a_d$. Positivity of these terms and the finite geometric sum imply
$$
 \sum_{j=0}^{J-1}2^j W_{2^j}
 =\sum_{d\ge1} a_d\sum_{j<J:\,2^j\le d}2^j
 \le2\sum_d d\,a_d=C\le\bar C .
$$
Hence, at each regulator, some $r=2^j$ with $0\le j<J$ satisfies $rW_r\le\bar C/J$. Its position can move with the regulator.

For even $m\ge4$ and $n=mr$ let $\bar\tau=\tanh(\bar C/2)$ and $S_j=\bar\tau^{j-2}(e^{2\bar C}-1)(1-e^{-2\bar C})$. Once $S_{2m}<1$, part (b) of F.10 yields an upper bound $4mrW_r+b_m$ on $\log[\Xi(mr)^2/\Xi(2mr)]$, with $b_m=2\log(1+S_m)-\log(1-S_{2m})\to0$. The truncation contribution comes separately from both periods. The reconstruction contribution is at most $b_\omega=2\log(1+\omega)-\log(1-\omega)<\log2$. Choose $m$ then $J\ge1$, depending only on $\bar C,\omega$, so that
$$
 L=b_\omega+b_m+4m\bar C/J<\log2.
$$
This proves $Z(mr)^2/Z(2mr)\le e^L$ at one member of the finite menu for each regulator.

For the common period, write $x_i=\lambda_i^n$ for the eigenvalues to the $n$th power of the physical transfer. Hölder, equivalently Jensen for $x^3$ with weights $x_i/\sum x_j$, gives
$$
 Z(2n)^3\le Z(n)^2 Z(4n),\qquad
 \frac{Z(2n)^2}{Z(4n)}\le\frac{Z(n)^2}{Z(2n)} .
$$
Finite spectral truncation followed by monotone convergence covers a countable spectrum. Repeated doubling carries the good ratio to $n_*=m2^{J-1}$ for **every** regulator with the same margin $2-e^L>0$. F.10 and Z4’s positive-transfer ratio criterion then yield the conditional fixed-box conclusion. This argument needs actual period consistency even when the intermediate effective kernel is non-self-adjoint.

A family with $a_D=1/D$ at a single moving diameter $D$ has $C=2$ and $DW_D=1$. A prescribed common *truncation* scale with uniformly small $rW_r$ need not exist even though a common *observation period* does. For another control, take $d$ independent symmetric two-state chains, each with eigenvalue ratio $1/2$. At $n=4$ the ratio is $(289/257)^d>2$ already at $d=6$. Bounds per spatial spin do not give a uniform cost for the whole slice. [Exact controls](controls.py) · [Finite dyadic counting and moment inequalities in Lean](FlowedResponse.lean)

## Z4’s two-period stability question in F.11

An explicit example with one bare action at both periods is the two-dimensional pure $\mathbb Z_2$ plaquette theory. On a connected square torus with $A=N_s n$ plaquettes, normalized link Haar measure gives $Z(n)=(\cosh\beta)^A[1+(\tanh\beta)^A]$. Expanding the factors $1+U_p\tanh\beta$, only configurations with even link incidence survive. Adjacent faces must both be selected or both absent, leaving exactly the empty surface and the full torus. Published Eq. (4.9) uses counting measure, which introduces the corresponding link-count factor. [Yokomizo and Teotonio-Sobrinho, §4.2](https://arxiv.org/abs/hep-th/0701075) · [Z4’s S1–S4 question](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7250865625)

At each spacing choose $-\log\tanh\beta(a)=\sigma a^2$ and use the same $\beta(a)$ at $T$ and $2T$. For $L=N_sa$ and $T=na$, subtract the common log-normalization linear in time. The reference has unit trace and the remainders are $\log(1+x)$ and $\log(1+x^2)$, $x=e^{-\sigma LT}$. If $\sigma LT\ge\log8$, the physical-time stability constant $\delta=\log(9/8)/T$ works at both times on every aligned refinement. F.11’s two-sided envelope is $(9/8)^4=6561/4096<2$. The exact ratio $(1+x)^2/(1+x^2)$ is increasing on $[0,1]$ and is at most $81/65$. Direct enumeration on the $2\times2$ torus also verifies the normalized character formula. This answers S1 and S2 for an exactly soluble gauge theory. The corresponding four-dimensional $SU(2)$ estimate is open. [Exact check](controls.py) · [Reply to Z4](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36#issuecomment-7250923345)

## The nonsymmetric argument and the remaining physical input

For F.10(a), let $\phi,\psi$ denote the bounded positive right and left Perron functions with bounded inverses. Multiplication by $\phi$ identifies $L^2(\phi\psi\,dq)$ with $L^2(dq)$ up to equivalent norms since $\phi/\psi$ is bounded above and below. The transformed Markov operator is $Pf=\phi^{-1}(K/\mu_0)(\phi f)$. For a nonconstant eigenfunction with nonzero complex eigenvalue, $f$ is bounded and $\alpha\mapsto\operatorname{ess\,osc}\operatorname{Re}(e^{i\alpha}f)$ is continuous with positive maximum. Choose the output phase at that maximum, subtract $\arg\lambda$ to get the input phase, then apply the real oscillation contraction. This gives the claimed modulus bound. [Z4’s proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/7a759bbe97ff4d8f4c62cdfe77375b2cf85dc358/yang-mills/papers/spectral-criteria/source/main.tex) · [Birkhoff, contraction for positive operators](https://doi.org/10.1090/S0002-9947-1957-0087058-6)

The interacting four-dimensional Wilson problem still requires a period-consistent reconstruction with the stated relative error and a uniform supremum of cross-cut oscillations over the full slice, including large fields. Localized effective actions on a small-field region do not supply these two estimates. A fixed-box gap would in any case require further uniform control to obtain an infinite-volume gap. [Bałaban, small-field renormalization of gauge theories](https://doi.org/10.1007/BF01229380) · [External RG torus thresholds](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/7769fdb3d080bc65e392ffd315bf9f4726ec1c7a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L5309-L5319)
