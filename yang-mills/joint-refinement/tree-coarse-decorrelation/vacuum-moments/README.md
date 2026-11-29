# Vacuum descent and a physical time-step bound for the retained Wilson shape

At spatial side ten and matched $\beta=3.493705679$, the trial $v=g/1024$ reduces the squared vacuum Poisson residual by **more than $5.0\times10^{-13}$** in the program's original normalization. The same lower bound remains after charging the trial twice its raw temporal-score variance. At side ten the larger trial $g/128$ has a proved reduction **greater than $3.8\times10^{-10}$ throughout $0\le\beta\le1/3$**. Its sign at the matched coupling remains open.

Here $g$ is the difference of the squared lengths of the two twice-averaged $xy$ plaquette vectors at anchors $0$ and $2\hat z$. The numerical lower bounds are conservative. They use the exact Wilson distribution, including its temporal gauge transports. [Source and metric conventions](../shape-trial/README.md) · [Previous multi-link tests](../multi-link/README.md)

| Side-ten setting | Result for the squared vacuum residual |
|---|---|
| $\beta=0$, $v=g/128$ | Exact fractional reduction $30418337/46472704$, approximately 65.45% |
| $0\le\beta\le1/3$, $v=g/128$ | Strict descent for the entire coupling interval |
| Matched $\beta$, $0<c\le1/950$, $v=cg$ | Strict descent, with an explicit absolute margin at $c=1/1024$ |
| Matched $\beta$, $v=g/128$ | Open. The interacting-pair calculation below gives both conditional signs |

## The same estimate controls a temporal current

Use the positive slice generator $L=-\mathrm{div}_\nu\nabla$ for the physical vacuum law $\nu=\Omega^2\,dx$. For a real invariant trial direction $f$ set $B_f=\mathbb E_\nu|\nabla f|^2$, $A_f=\|Lf\|_\nu^2$. Let $D_+f,D_-f$ be the forward and backward marked drifts, both differentiated at the centre, and $M_f=(D_+f+D_-f)/2$. For the **raw** temporal-score variance write
$$
I_f=\mathbb E\,\operatorname{Var}(\beta\nabla f(X)\cdot\widetilde Y\mid X),
$$
where $\widetilde Y$ is the next slice transported into the frame at $X$. Given $X$, the two physical vacuum branches are independent with common mean $-Lf$ and conditional variance $4\operatorname{Var}(\beta\nabla f\cdot\widetilde Y\mid X)$. Thus
$$
\mathbb E M_f^2=A_f+2I_f.
$$
On the middle slice, condition instead on the spacetime exterior of the entire spatial support of $f$. Then $M_f=\Delta f+\beta\nabla S\cdot\nabla f$ is its conditional Gibbs generator, with $S$ the sum of touching normalized Wilson faces. All gradients of $f$ outside the support vanish. The finite-block estimate below gives $\mathbb E M_g^2\le R B_g$ after either disintegration. For $b(c)=\|g-cLg\|^2$ this yields the stronger comparison
$$
b(c)+2c^2 I_g\ \le\ b(0)-c(2-cR)B_g.
$$
For the ordinary finite-period marked product the same descent bound holds without the vacuum variance charge, since $D_+gD_-g\le M_g^2$ and conditional integration by parts gives $\mathbb E[g M_g]= -B_g$ in that law.

**A physical change at a fixed cutoff.** Let $S_1$ be the positive vacuum-normalized transfer, $\mathcal E_k(w)=\langle w,(I-S_1^k)w\rangle$. For $f=g$ the antisymmetric endpoint current $J=b_x-b_y$ has conditional divergence $Lf$. In the aligned joint endpoint density $p(x,y)$, set $b_x=-p^{-1}\operatorname{div}_x(p\nabla f(x))$ and define $b_y$ at the other endpoint by time reversal. Its cost is
$$
\tfrac12\mathbb E J^2=A_f+I_f+
\beta\sum_{e,i}\langle(\nabla f)_e^i,S_1(\nabla f)_e^i\rangle
\le (R+\beta) B_f .
$$
The individual ambient components use the positive contraction in the common temporal-gauge lift. The identity follows by integration by parts in both endpoints, including the mixed Hessian of the temporal dot product. Reversibility gives $\langle w,Lf\rangle=\tfrac12\mathbb E[(w(X)-w(Y))J]$. Taking $w=f$, then using positivity of $S_1$, proves
$$
\mathcal E_k(g)\ge B_g/(R+\beta)\quad(k\ge1).
$$
At the matched side ten this is **greater than $1.9\times10^{-12}$** for half the mean squared change of this specific observable. More generally the dual bound on $Lf$ and the scalar inequality $(1-s^k)^{-1}\le1+[k(1-s)]^{-1}$ give $\langle Lf,(I-S_1^k)^{-1}Lf\rangle\le A_f+(R+\beta)B_f/k$. Extending this control to a prescribed source requires an estimate for its Poisson solution. The projection onto the retained shapes need not preserve $Lf$. [Endpoint-current construction](../one-step-current.md) · [Cost identity](../temporal-score.md) · [Lüscher's physical transfer](https://doi.org/10.1007/BF01614090)

**What would bridge the estimate to all retained sources?** Let $C$ be conditional expectation onto the retained shapes and $K=I-S_1^k$ on centered observables. For each unit retained source $h$ suppose one can choose a trial $v$ with residual $r=h-Lv$ and bounds $\|Cr\|\le\rho<1$, $\|K^{-1/2}(I-C)r\|\le d$, and $\|K^{-1/2}Lv\|\le a$. Testing $h=Cr+(I-C)r+Lv$ against any centered $w$ and taking the supremum over $h$ gives
$$
(1-\rho)\|Cw\|\le(a+d)\sqrt{\mathcal E_k(w)}.
$$
If a separate fine-space bound $\|(I-C)w\|\le F\sqrt{\mathcal E_k(w)}$ is proved for every $w$, duality permits $d=F\sup_h\|(I-C)r\|$. These hypotheses must hold across the whole unit sphere of retained sources with constants uniform under the chosen refinement. The single-shape descent above supplies one finite-cutoff trial. The shape-space residual and the cost of its fine component are open.

**Z4's Fisher identity.** In Z4's notation let $W=-\beta S_{\rm spatial}$ up to an additive constant, and $Z=\lambda e^{W/2}\Omega$. At fixed $x$ take a product geodesic of initial tangent $v$. Differentiating the partition integral of the *joint* next endpoint and temporal transporter gives
$$
\operatorname{Var}(\beta v\cdot\widetilde Y\mid x)=
\nabla^2\log Z(v,v)+\beta\sum_e |v_e|^2\,\mathbb E[x_e\cdot\widetilde Y_e\mid x].
$$
Differentiating the gauge-integrated kernel $\Lambda$ gives the variance of the conditional mean mark given the unaligned endpoint. Total variance adds $\mathbb E[\operatorname{Var}(\beta v\cdot\widetilde Y\mid x,Y)\mid x]$ to recover the raw variance above. The upper bound from an upper Hessian bound on $\log\Omega$ therefore also holds for the raw current by differentiating the joint law directly. The present trial estimate controls the integrated quantity along $\nabla g$. A uniform upper Hessian bound on the Wilson vacuum remains open. [Z4's derivation](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248202471) · [A4's orbit conditioning and pilot](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248000623) · [B4's countermodel and scoped review](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248001138)

## A computable bound on the entire central block

Each of the 156 links has unit-round $SU(2)$ metric. Write $X_i$ for the orthonormal invariant vector fields on their product and $h_j=X_j g$. The integrated weighted Bochner identity gives
$$
\mathbb E_\mu M_g^2
=\sum_{i,j}\mathbb E_\mu |X_i h_j|^2-
  \beta\mathbb E_\mu\nabla^2 S(\nabla g,\nabla g)
\le\sum_{i,j}\mathbb E_\mu |X_i h_j|^2+18\beta B_\mu .
$$
Here $B_\mu=\mathbb E_\mu|\nabla g|^2$. Pointwise the invariant-frame sum equals $\|\nabla^2g\|^2+2|\nabla g|^2$, since the connection on each unit three-sphere is half the Lie bracket. Its antisymmetric part is orthogonal to the covariant Hessian and contributes the Ricci term $2|\nabla g|^2$. A spatial face has absolute second derivative at most four times the sum of squared speeds of its moving edges, by differentiating its factors on product geodesics. Each active link belongs to four spatial faces and two temporal faces. Each fixed temporal neighbour contributes at most one squared speed. This proves the factor 18 for every exterior. [Bochner and Wilson normalization](../vacuum-128/README.md) · [Shen, Zhu and Zhu, lattice curvature estimates](https://doi.org/10.1007/s00220-022-04609-1)

To estimate the first term, expand $2\cdot64^2g$ in normalized scalar traces. For two transported unit plaquette quaternions $u,v$, twice their imaginary dot product is $\mathrm{Sc}(uv^{-1})-\mathrm{Sc}(uv)$. Enumerate the $64^2$ ordered pairs at each anchor, freely and cyclically reduce the words, identify reversed inverses, then add the integer coefficients. There are 5,231 surviving words. Their maximum length is 30. If $n_e$ is the multiplicity of link $e$ in a word, then $\max_e n_e\le4$, and the maximum of $\sum_e n_e(n_e+2)$ over the words is 128. The latter bounds the Haar spectrum seen by $g$, since link harmonics of degree $\ell$ have eigenvalue $\ell(\ell+2)$. The native quaternion graph checks the trace sum and its Laplacian on independent noncommuting configurations. [Trace enumeration](haar_words.py) · [Numerical and geometry controls](checks.json)

For a given $h_j$ retain words containing its link. A Lie derivative preserves each link degree. Split spatial links at the central time into six colours by direction and spatial parity. In each direction one may also toggle parity by any function of that link's axial coordinate. No two links of a colour share a face. In a spatial plaquette the opposite parallel links differ by a transverse step and share their axial coordinate. Every touching temporal face contains just one central spatial link. At side ten the checker tests all 273 touching spatial faces for each of eight offsets. Condition on the other links. Within a colour the measures are independent spherical tilts of strengths at most $6\beta$.

Decompose $h_j$ orthogonally by exact coordinate subsets $R$ of this conditional product measure, centering in each coordinate of $R$. A word contributes only if its support contains $R$. The degree at $e\in R$ is bounded by the greatest multiplicity $d_e(R)$ among the surviving words containing both $R$ and the differentiated link. In the energy of a derivative at $e$, two different contributing subsets are still orthogonal because they differ on a different, centred coordinate. The one-link upper Dirichlet bounds $C_d$ in the table below therefore bound the energy for this colour by $\max_R\sum_{e\in R}C_{d_e(R)}$ times $\mathbb E_\mu h_j^2$. This allows a different maximizing word for each $e$. Minimize the sum of the two parity budgets over the axial offsets separately in each orientation and separately for each $j$, then sum orientations and maximize over $j$. These are deterministic choices depending only on the graph. [Budget enumeration](colour_budget.py)

| Tilt range | $C_1,C_2,C_3,C_4$ | Six-colour budget | $R$ including spatial and temporal Hessians |
|---|---|---:|---:|
| $0\le k\le2$ | $4.07,\ 9.3,\ 16.7,\ 26.2$ | 245.31 | $\le251.31$ at $\beta\le1/3$ |
| $0\le k\le21$ | $42,\ 79,\ 113,\ 146$ | 1837 | $1837+18\beta<1900$ at the match |

The single-link constants and the lower gradient floors $B_g\ge68/(3\cdot64^4)$ and $B_g\ge68/(1100\cdot64^4)$, respectively, are proved in the [spherical polynomial and terminal-link calculation](spherical-polynomials.md). The [Lean file](Moments.lean) checks the stated scalar gain implications from these inequalities. The Wilson geometry and the conditional Bochner argument are manuscript proofs with exact finite arithmetic for their constants.

## Refinement and the outstanding matched sign

For the twice-averaged block of side $r\ge2$ on $N=5r$, define
$$
R_r=[24(r-1)+16](24+48\beta)+18\beta .
$$
The same proof gives $A_g+2I_g\le R_r B_g$. Indeed each of the two ordered paths in a trace has at most $2(r-1)$ different links per direction. Two plaquettes add at most four per horizontal direction. Thus the sum of the six individual colour bounds on the count of occupied links is at most $24(r-1)+16$. A link appears at most twice on a transported plaquette path and its return. The terminal plaquette lies in the positive quadrant beyond that path and uses none of its transport links. Two such transported loops give one-link degree at most four. The block is unwrapped even when the full spatial period is odd. The analytic single-link bound $C_4\le24+48\beta$ then proves the estimate. In particular $c=1/R_r$ gives a positive residual reduction even after charging twice the raw score. The trial coefficient and its guaranteed margin deteriorate with refinement.

There is also a consequence for the previous static low-mode test. For any centered polynomial of degree at most $q$ in one retained squared shape, one may take $D=4q$, $m_q=q[12(r-1)+8]$. The conditional colour argument for its first gradient energy gives $R_q\le6m_q[D(D+2)+12\beta D]$. The estimate holds throughout the entire $q$-dimensional test space. The earlier min–max argument for $s=(\beta+3\beta^2N^3)/k$ therefore gives $\lambda_q(sM)\ge c_q N\beta^2/(1+\beta)-1$ when $k/N$ stays bounded above and the number of coarse blocks per side is fixed. This strengthens the obstruction to the proposed scaled **static** comparison along growing couplings. A low mode of the physical time transfer would require further evidence. [Definitions and min–max argument](../low-mode-overlap.md)

For the matched $1/128$ sign the needed threshold is $A_g<256 B_g$. The available full-support estimate gives $A_g+2I_g<1900B_g$. An alternative is a convergent finite-window moment calculation at this fixed spatial side. We give a proof that its intervals select the physical vacuum and execute small signed certificates on two genuinely interacting Wilson links. The full matched-vacuum interval has yet to exclude zero. [Moment hierarchy and interacting tests](moment-hierarchy.md) · [PCP reviews and compiler receipts](receipts.json) · [Jaffe and Witten, continuum problem statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
