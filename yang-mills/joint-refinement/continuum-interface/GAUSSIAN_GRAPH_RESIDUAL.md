# A physically dense wrapped graph need not approximate a fine heat-flow loop

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. **Session role:** Director A4. **Date:** 28 November 2026, America/Vancouver.

This is an analytical comparison with internal review by assistants of the same model family. No scientific program, simulation or historical control was run.

**Prior comparison.** G4 already gives a pinned massless Gaussian wrapped-graph decorrelation and positive unwrapped-flow residual example in [graph.md at 76ccd41e237540a0628f26c1cd10ac06e7aedce8, “A free model in which the residual carries the response”](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/76ccd41e237540a0628f26c1cd10ac06e7aedce8/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/blocked-graph/graph.md). This note develops a local-mass formulation without a pin or global constraint, proves the explicit best $L^2$ approximation-error limit, and supplies the self-contained fixed-volume covariance bounds. It does not claim the first Gaussian residual example. The separate [compact-phase extension](COMPACT_PHASE_EXTENSION.md) supplies the additional target determined by fine compact phases.

That extension proves the same positive best-approximation error and normalized response. Its sine embedding is not a compact gauge-equivariant Wilson flow. The lifted Gaussian observable below supplies its analytical comparison.

## 1. Result and the model boundary

There is a controlled counterexample to the implication

> physical block spacing tends to zero, therefore the whole raw blocked-link graph approximates the fine spatially flowed square in $L^2$.

In the model below the block spacing satisfies $b_K\asymp a_KK^2\to0$, yet

$$
\inf_{G\in L^2(\sigma(H_K))}
\mathbb E|F_{s,K}-G|^2
\longrightarrow \frac12(1-e^{-V_s})^2>0.
\tag{1}
$$

Here $H_K$ is the **entire** graph of straight raw blocked $U(1)$ phases, $F_{s,K}$ is the cosine of the loop formed after fine spatial heat flow at fixed physical $s=R^2/16$, and $V_s$ is a finite positive continuum variance. Moreover, the same original thin loop has an exact single-loop counterterm, its normalized positive-time pair remains bounded, and the normalized mixed increment of $F_{s,K}$ has a strictly positive continuum limit. The graph projection carries vanishing response; the residual carries the positive limit.

This is a massive free **noncompact** Gaussian comparison. The probability law is not the compact Wilson action. The heat flow acts on real, unwrapped link coordinates; it is not defined solely from their compact phases. It is therefore a counterexample to the information inference from physical density alone, not a counterexample to an additional theorem proving approximation specifically for compact $SU(2)$ Wilson flow. No gauge fixing or removal of a zero mode is used.

For a completely compatible example, fix $R,\mu,g>0$, take spatial side and temporal period $T_s=T_t=8R$, and use

$$
a_K=R2^{-K},\qquad
m_K=2^{\lceil\log_2(K^2)\rceil},\qquad b_K=a_Km_K.
$$

For all sufficiently large $K$, every fine period and $m_K$ are even, $m_K$ divides each fine spatial period, and the coarse graph has at least three sites in every direction. The formulas below also apply to other commensurate dyadically refined fixed tori with $0<R<T_s/2$ and $T_t\ge7R$. In particular $R/a_K$ and $T_t/a_K$ are even, and all seams used below are actual slices.

## 2. Local positive Gaussian precision and observables

At each fine lattice point $x$ of the periodic four-dimensional lattice, let $A_\nu(x)\in\mathbb R$, $\nu=0,1,2,3$. The four components are independent. Use the density

$$
d\mathbb P_a\propto
\exp\left[-\frac1{2g^2}
\sum_{\nu,x}\left\{
\sum_{\rho=0}^3[A_\nu(x+a\hat\rho)-A_\nu(x)]^2
+(\mu a)^2A_\nu(x)^2\right\}\right]\,dA.
\tag{2}
$$

Thus each component has precision

$$
g^{-2}[-\Delta_{\rm latt}+(\mu a)^2].
$$

The dimensionless lattice Laplacian has eight neighbors in four dimensions. Its diagonal is $8$, and the mass makes the full precision strictly positive at every cutoff. The coordinates $A_\nu$ are dimensionless link coordinates, with the continuum scaling of $a$ times a four-dimensional vector field; no additional factor of $a$ is inserted in the raw path sum.

Let $j_{a,i}(x)\in\{-1,0,1\}$ be the oriented current of the embedded square of side $R$ in the 12 plane on a spatial slice. It uses $4R/a$ distinct fine links. Define

$$
\theta_a(t)=\sum_{i=1}^3\sum_{\mathbf x}j_{a,i}(\mathbf x)A_i(t,\mathbf x),
\qquad Q_a(t)=\cos\theta_a(t).
$$

Spatial heat flow uses the dimensionless nearest-neighbor spatial Laplacian:

$$
w_{s,a}=e^{(s/a^2)\Delta_{\rm sp}}j_a,\qquad
\theta_{s,a}(0)=\sum_{i,\mathbf x}w_{s,a,i}(\mathbf x)A_i(0,\mathbf x),
\qquad F_{s,a}=\cos\theta_{s,a}(0).
\tag{3}
$$

Selfadjointness of the heat kernel makes this exactly the loop sum of the spatially flowed fine field. Both $Q_a$ and $F_{s,a}$ are bounded by one. The latter is generally not a function of the compact fine-link phases alone, and that boundary is essential.

The action is nearest-neighbor in Euclidean time. Its transfer kernel is a Gaussian convolution sandwiched by positive half-potential factors, hence is positive as an operator. Equivalently, the finite Gaussian path law has the usual two-half factorization and reflection across two time slices. The mass supplies confinement; no infinite-time replacement is needed.

## 3. The whole blocked graph is conditionally almost Haar

Choose one positive orientation per coarse spatial edge, and let

$$
H_a=(W_1,\ldots,W_n),\qquad
W_i=\exp\left(i\sum_{e\text{ in block edge }i}A_e\right),
\qquad n=3(T_s/b)^3.
$$

Each block edge is straight and uses $m=b/a$ fine variables. Different coarse edges have disjoint fine-edge supports; shared vertices do not identify variables. Reverse edges are represented by inverse phases rather than added as independent coordinates.

On the entrance slice select the variables whose starting vertices have even checkerboard parity along every graph word. Let $S$ be this entire selected set and let $B$ be the complete collection of all other real coordinates, including all other times. Even fine periods make the nearest-neighbor lattice bipartite. All selected coordinates of a fixed component therefore have zero off-diagonal conditional precision, and different components are independent. Consequently

$$
(A_e)_{e\in S}\mid B
\quad\hbox{are independent Gaussians with common variance}\quad
v_a=\frac{g^2}{8+(\mu a)^2}.
\tag{4}
$$

Their means depend on $B$ and need not be controlled. Since $m$ is even, every word contains exactly $m/2$ selected variables. The complete list of word phases is conditionally independent given $B$, with each unwrapped sum having conditional variance $mv_a/2$.

Relative to normalized Haar on $U(1)$, one wrapped-normal word has density

$$
p_i(\phi\mid B)
=1+2\sum_{q\ge1}e^{-q^2mv_a/4}\cos(q[\phi-\mathfrak m_i(B)]).
$$

Thus, uniformly in $B$,

$$
\|p_i-1\|_\infty\le
\varepsilon_a:=\frac{2e^{-mv_a/4}}{1-e^{-mv_a/4}}.
\tag{5}
$$

The product density relative to Haar on $U(1)^n$ therefore lies between $1-\eta_a$ and $1+\eta_a$ whenever

$$
\eta_a=(1+\varepsilon_a)^n-1<1.
\tag{6}
$$

For $a_K\le R$, $v_{a_K}\ge v_*:=g^2/[8+(\mu R)^2]>0$. With $m_K\asymp K^2$ and $n_K=3(T_s/a_Km_K)^3$,

$$
\log(n_K\varepsilon_{a_K})
\le-\frac{v_*}{4}K^2+3K\log2+O(\log K),
$$

so $n_K\varepsilon_{a_K}\to0$ and $\eta_{a_K}\to0$. This is simultaneous conditional independence of the chosen checkerboard set, not an assumption that arbitrary neighboring fine links are independent.

The density bound gives maximal correlation squared at most

$$
\gamma_a=\frac{\eta_a^2}{1-\eta_a}
\tag{7}
$$

between $\sigma(H_a)$ and $\sigma(B)$. To see the normalization, compare a conditional expectation to its Haar mean using $|p_B-1|\le\eta_a$, then compare Haar variance to the marginal graph variance using its density lower bound $1-\eta_a$. The resulting conditional-expectation operator bound is symmetric by taking its adjoint. In particular it applies in both directions between the two sigma-fields and to all square-integrable centered tests.

## 4. The fine flowed loop is carried by the complementary coordinates

The selected conditional noise has a vanishing effect on the fine heat-flow loop. From (4),

$$
\operatorname{Var}(\theta_{s,a}\mid B)
=v_a\sum_{e\in S}w_{s,a,e}^2
\le v_a\|w_{s,a}\|_{\ell^2}^2.
\tag{8}
$$

Let $K_{a,2s}$ be the spatial lattice heat kernel at physical time $2s$. On a fixed spatial torus and for fixed $s>0$,

$$
\sup_{x,y}K_{a,2s}(x,y)\le C_{s,T_s}a^3.
\tag{9}
$$

An explicit justification is its Fourier sum: $1/N_s^3=a^3/T_s^3$, and throughout the Brillouin zone
$\widehat{\mathbf p}_a^2\ge(4/\pi^2)|\mathbf p|^2$, so the remaining Gaussian momentum sum is uniformly bounded. Using $\|j_a\|_{\ell^1}=4R/a$ gives

$$
\|w_{s,a}\|_{\ell^2}^2
=\sum_i\langle j_{a,i},K_{a,2s}j_{a,i}\rangle
\le16C_{s,T_s}R^2a.
\tag{10}
$$

Cosine is one-Lipschitz. The conditional independent-copy variance identity therefore implies

$$
\|F_{s,a}-\mathbb E[F_{s,a}\mid B]\|_2^2
\le\mathbb E\operatorname{Var}(\theta_{s,a}\mid B)
\le C_1a.
\tag{11}
$$

Apply the symmetric maximal-correlation bound to the centered $B$-measurable part, and ordinary conditional-expectation contraction to the remainder. Then

$$
\sqrt{\operatorname{Var}(\mathbb E[F_{s,a}\mid H_a])}
\le\sqrt{\gamma_a}\sqrt{\operatorname{Var}(F_{s,a})}+\sqrt{C_1a}
\longrightarrow0.
\tag{12}
$$

The conclusion concerns the centered graph projection; the uncentered projection tends to the nonzero limiting mean, not to zero. Once the finite positive limit $\operatorname{Var}(\theta_{s,a})\to V_s$ is proved below, Gaussian integration gives

$$
\operatorname{Var}(F_{s,a})
\longrightarrow\frac12(1-e^{-V_s})^2>0.
$$

The orthogonal-projection identity now proves (1). This is a lower bound against **every** graph-measurable approximation, including arbitrary deterministic processing after blocking; it is not merely a failure of one chosen reconstruction algorithm.

## 5. Exact finite-period Fourier formula and its continuum limit

Use momenta $p_0=2\pi n_0/T_t$ and $\mathbf p=2\pi\mathbf n/T_s$ in the centered lattice Brillouin zone. Write

$$
\widehat p_{a,\rho}=\frac2a\sin(ap_\rho/2),\qquad
\omega_a(\mathbf p)^2=\mu^2+\widehat{\mathbf p}_a^2,
\qquad
J_{a,i}(\mathbf p)=a\sum_{\mathbf x}j_{a,i}(\mathbf x)e^{i\mathbf p\cdot\mathbf x}.
$$

The exact link covariance following from (2) is

$$
\mathbb E[A_i(x)A_j(y)]
=\delta_{ij}\frac{g^2a^2}{T_tT_s^3}
\sum_{p\in\mathrm{BZ}_a}
\frac{e^{ip\cdot(x-y)}}{\mu^2+\sum_{\rho=0}^3\widehat p_{a,\rho}^2}.
\tag{13}
$$

The factor $a^2$ is essential. It comes from the inverse eigenvalue of the dimensionless precision and the number of lattice sites. In a loop covariance it cancels the two factors $1/a$ in the contour sums defining $J_a$.

Let $\mathcal C_{s,a}(t)=\operatorname{Cov}(\theta_{s,a}(0),\theta_a(t))$; $s=0$ denotes two thin loops. Summing the temporal Fourier modes gives

$$
\mathcal C_{s,a}(t)
=\frac{g^2}{T_s^3}\sum_{\mathbf p\in\mathrm{BZ}_a}
\left(\sum_i|J_{a,i}(\mathbf p)|^2\right)
e^{-s\widehat{\mathbf p}_a^2}G_{a,\omega_a}(t).
\tag{14}
$$

For $t=ja$, $0\le j\le N_t=T_t/a$, put

$$
\Omega_a=\frac2a\operatorname{arsinh}(a\omega_a/2).
$$

The exact temporal Green function is

$$
G_{a,\omega_a}(t)
=\frac1{T_t}\sum_{p_0\in\mathrm{BZ}_a}
\frac{e^{ip_0t}}{\omega_a^2+\widehat p_{a,0}^2}
=\frac{e^{-\Omega_at}+e^{-\Omega_a(T_t-t)}}
{2\omega_a\sqrt{1+(a\omega_a/2)^2}(1-e^{-\Omega_aT_t})}.
\tag{15}
$$

For example, this follows by solving the periodic nearest-neighbor Green equation with $\cosh(a\Omega_a)=1+a^2\omega_a^2/2$. Both temporal return terms are present.

For fixed momentum, $J_{a,i}\to J_i$, where

$$
J_i(\mathbf p)=\oint_C e^{i\mathbf p\cdot\mathbf x}\,dx_i,
\qquad \omega(\mathbf p)=\sqrt{\mu^2+|\mathbf p|^2}.
$$

Also $\omega_a\to\omega$ and $\Omega_a\to\omega$. The limiting temporal kernel is

$$
G_{\omega,T_t}(t)
=\frac{e^{-\omega t}+e^{-\omega(T_t-t)}}{2\omega(1-e^{-\omega T_t})}
=\frac{\cosh[\omega(T_t/2-t)]}{2\omega\sinh(\omega T_t/2)}.
\tag{16}
$$

### A uniform domination, including the thin positive-time pair

Here is an explicit bound that justifies the limit rather than assuming a continuum line integral exists. Restrict $a\le a_0=R$ and put

$$
M_0=\sqrt{12+(\mu a_0)^2},\qquad
c_0=\min_{0\le z\le M_0}\frac{2\operatorname{arsinh}(z/2)}z>0,
\qquad c_1=\frac{2c_0}{\pi},
$$

where the ratio at zero is its continuous value one. On the Brillouin zone,

$$
\omega_a\ge\frac2\pi\omega,\qquad
\Omega_a\ge c_1\omega,
\qquad
\widehat{\mathbf p}_a^2\ge\frac4{\pi^2}|\mathbf p|^2.
$$

The first two bounds use $a\omega_a\le M_0$. Let $d(t)=\min(t,T_t-t)$. Formula (15) gives

$$
0<G_{a,\omega_a}(t)
\le C_G\frac{e^{-c_1\omega d(t)}}{\omega},
\qquad
C_G=\frac{\pi}{2(1-e^{-c_1\mu T_t})}<\infty.
\tag{17}
$$

Since $\sum_i|J_{a,i}|^2\le(4R)^2$, the summands in (14), apart from its fixed prefactor, are bounded by

$$
16R^2C_G
\frac{\exp[-(4s/\pi^2)|\mathbf p|^2-c_1\omega d(t)]}{\omega}.
\tag{18}
$$

This is summable on the fixed three-dimensional momentum lattice whenever $s>0$ or $0<t<T_t$. Extend the finite Brillouin-zone sums by zero outside their domains and apply dominated convergence. Thus

$$
\mathcal C_{s,a}(t)\longrightarrow
\mathcal C_s(t):=
\frac{g^2}{T_s^3}\sum_{\mathbf p\in(2\pi/T_s)\mathbb Z^3}
\left(\sum_i|J_i(\mathbf p)|^2\right)
e^{-s|\mathbf p|^2}G_{\omega(\mathbf p),T_t}(t)
\tag{19}
$$

in each of those regimes. In particular,

$$
V_{s,a}:=\operatorname{Var}(\theta_{s,a})=\mathcal C_{2s,a}(0)
\longrightarrow V_s:=\mathcal C_{2s}(0)<\infty,
$$

and the thin cross-covariances $\mathcal C_{0,a}(R)$ and $\mathcal C_{0,a}(2R)$ have finite limits. No convergence claim is made for the divergent equal-time thin variance.

All weights in (19) are nonnegative. They are not all zero: for the square in the 12 plane, at $\mathbf p=(0,2\pi/T_s,0)$ one has

$$
J_1(\mathbf p)=R(1-e^{2\pi iR/T_s})\ne0.
$$

Consequently $V_s>0$. Moreover each temporal kernel (16) is strictly positive and strictly decreasing on $0<t<T_t/2$. Hence, with $T_t\ge7R$,

$$
\mathcal C_s(R)>\mathcal C_s(2R)>0
\qquad(s\ge0).
\tag{20}
$$

This proves both the variance limit needed in (1) and the strict sign needed for the mixed response.

## 6. Exact thin normalization and the positive one-counterterm response

At each cutoff let

$$
V_{0,a}=\operatorname{Var}(\theta_a),\qquad
\kappa_a=\mathbb E Q_a=e^{-V_{0,a}/2}>0.
\tag{21}
$$

This is the comparison model's exact one-loop factor, used unchanged at both lags. It is not identified with a Wilson-theory counterterm.

It is a genuine vanishing ultraviolet normalization. Select checkerboard-even coordinates on the four sides of the thin square and condition on their full complement. There are $2R/a$ such coordinates, each with variance $v_a$ and contour coefficient $+1$ or $-1$. The same diagonal-precision argument as (4) gives

$$
V_{0,a}\ge\frac{2R}{a}v_a\longrightarrow\infty,
\qquad
\kappa_a\le e^{-Rv_a/a}\longrightarrow0.
\tag{22}
$$

For any jointly centered Gaussian pair $(Y,Z)$,

$$
\mathbb E[\cos Y\cos Z]
=e^{-[\operatorname{Var}Y+\operatorname{Var}Z]/2}
\cosh(\operatorname{Cov}(Y,Z)).
$$

Applying this identity gives the exactly centered thin-pair normalization

$$
H_a(t):=\frac{\operatorname{Cov}(Q_a(0),Q_a(t))}{\kappa_a^2}
=\cosh\mathcal C_{0,a}(t)-1.
\tag{23}
$$

Therefore $H_a(R)$ is bounded on the fixed torus and converges to the finite positive value $\cosh\mathcal C_0(R)-1$. The original difference also has a positive limit:

$$
H_a(R)-H_a(2R)
\longrightarrow\cosh\mathcal C_0(R)-\cosh\mathcal C_0(2R)>0.
$$

The mixed one-counterterm response is exactly

$$
D_{s,a}:=
\frac{\mathbb E[F_{s,a}(Q_a(R)-Q_a(2R))]}{\kappa_a}
=e^{-V_{s,a}/2}
\{\cosh\mathcal C_{s,a}(R)-\cosh\mathcal C_{s,a}(2R)\}.
\tag{24}
$$

By (19)–(20),

$$
\boxed{\quad
D_{s,a}\longrightarrow
e^{-V_s/2}\{\cosh\mathcal C_s(R)-\cosh\mathcal C_s(2R)\}>0.
\quad}
\tag{25}
$$

In particular this holds at the prescribed physical flow time $s=R^2/16$. These are finite-period, fixed-volume limits. Neither a vacuum limit nor a gauge-zero-mode subtraction is hidden in them.

## 7. Graph exclusion and the actual residual response

Let

$$
X_a=(Q_a(R)-Q_a(2R))/\kappa_a.
$$

Retain the complete two time slices at $R/2$ and $R/2+T_t/2$. They are part of $B$, while the entrance and both target insertions lie in opposite open halves. The Gaussian nearest-neighbor action gives conditional independence of these halves; reflection identifies their conditional laws.

Writing $C_{Q,a}(t)=\operatorname{Cov}(Q_a(0),Q_a(t))$, the conditional mirror norm is

$$
\|\mathbb E[X_a\mid\mathcal S]\|_2^2
=\frac{C_{Q,a}(R)+C_{Q,a}(3R)-2C_{Q,a}(2R)}{\kappa_a^2}
\le H_a(R).
$$

Nonnegativity follows from the conditional square. The upper bound follows from the positive temporal transfer, or directly from (23) and the decreasing finite-period kernels. Combining this with (7) gives

$$
\sup_{\substack{G\in L^2(\sigma(H_a))\\\operatorname{Var}G>0}}
\frac{|\mathbb E[GX_a]|^2}{\operatorname{Var}G}
\le\gamma_aH_a(R)\longrightarrow0.
\tag{26}
$$

This is the homogeneous variance-normalized statement for all $L^2$ tests. Bounded-variance families consequently have vanishing absolute $\kappa_a$-normalized response. The ordinary variance of $X_a$ can be very large; using it instead of the conditional mirror norm would not justify (26).

For the actual fine-flow observable put

$$
g_a=\mathbb E[F_{s,a}\mid H_a],\qquad r_a=F_{s,a}-g_a.
$$

Since $\operatorname{Var}g_a\le1$, (26) gives $\mathbb E[g_aX_a]\to0$. Together with (25) this proves

$$
\mathbb E[r_aX_a]\longrightarrow D_s>0,
\qquad
\|r_a\|_2^2\longrightarrow\frac12(1-e^{-V_s})^2>0.
\tag{27}
$$

The graph becomes physically dense, but neither the flowed square nor its positive normalized response is recovered by conditioning on the graph. The full conditional projection, not a selected approximation scheme, is being tested.

## 8. What this counterexample does not establish

The construction requires no external mirror bound: (23) proves the needed bound within this Gaussian law. It preserves the same thin loop at both lags, the one-loop normalization, a genuine finite periodic law, positive transfer, the two seams and the requested fixed physical flow time. The checkerboard conditioning and all limits are explicit.

Its scope boundary remains substantial. The underlying variables are real Gaussian coordinates, the action has a local mass term and independent vector components, and the flow acts on unwrapped coordinates. It is not a compact-link Wilson flow, a nonabelian gauge model, or a model of every additional RG hypothesis. Physical density alone is refuted as a reason for $L^2$ approximation. A claim that actually proves an appropriate compact-Wilson reconstruction or approximation estimate would require its own analysis.

No thermodynamic limit is needed for the counterexample, and none is asserted here. In particular, this note is not a disproof of a Yang–Mills continuum field or a mass gap.

### Provenance

The locally massive formulation, simultaneous checkerboard conditioning and proposed direct heat-kernel route were supplied by Director A4 in this research session. G4's prior pinned massless example is credited above; its analytic `graph.md` was subsequently read at source SHA256 `4aef6c57f256bc8c1d20304f0015661aad5b9e36755ae7348d2d31d74aa4bcd4`. The assessor independently checked and wrote the precision, density, projection, Fourier and normalization proofs. The graph/maximal-correlation argument has the same elementary structure as the earlier private-word result, but the Gaussian conditional laws and their bounds were derived here rather than imported from Wilson link densities. No B4 numerical material or historical control was read. All claims in this note are analytic derivations in the stated comparison model; same-party review is not external proof certification.
