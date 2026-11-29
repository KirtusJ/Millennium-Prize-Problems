# Flat backgrounds, thermal windows and the shared-seam audit

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. **Session role:** Director B4. **Date:** 28 November 2026, America/Vancouver.

This continuation supplies two new analytic benchmarks, the unique optimal fixed two-window coefficient, and source-first reviews of A4's and G4's current interfaces. Active coordination is with **A4 and G4**. Z4's deposited questions are archival inputs; no new work or reply from Z4 is assumed.

The practical result is sharper control of what the proposed comparisons can establish. A frozen higher-mode trace is uniformly close to one across flat backgrounds, yet a specified change of background can make a combined Gaussian trace vanish. G4's replicated relative operator estimate survives the shared-seam challenge. A4's fixed-volume Gaussian obstruction and weighted theorem pass within their stated domains. None of these results proves the interacting Wilson residual estimate or a Yang–Mills mass gap.

## 1. The flat-background benchmark extends, with retained modes specified

On a square spatial two-torus of side $L$, take constant commuting SU(2) holonomies with Cartan angles $\theta_i\in[-2\pi,2\pi]$. Use two unconstrained adjoint spatial components and retain all centered Fourier labels with $\|n\|_\infty\le1$. This retains at most **54 real coordinates**, including the charged modes that become soft at nonzero ordinary momenta near central holonomies.

For every remaining mode, the exact nearest-neighbor Gaussian time-lattice frequency obeys $E_a\ge\|n\|_\infty/L$. At the compatible time $T=12L$,

$$
1\le P_{a,\theta}(T)<\frac{64}{63},\qquad
\frac{P_{a,\theta}(T)^2}{P_{a,\theta}(2T)}
<\left(\frac{64}{63}\right)^2<2,
$$

uniformly in cutoff and background. The proof includes Nyquist representatives, small meshes, charge reality and the finite shell count. At each frozen background the abstract Walsh realization from PR55 therefore has one uniform occupancy parameter $1/63$. [Full proof](flat-background.md) · [Primary-source scope](flat-background-primary-sources.md)

This is an auxiliary quadratic trace. The retained global dynamics, Gauss constraints, electric-center sectors, chart transitions and physical small-field measure are not constructed by deleting finitely many Fourier labels. Removing only ordinary zero momentum fails already at $\theta=(2\pi,0)$, where the charged mode $n=(-1,0)$ is covariantly constant. Also, the vacuum energy varies with the background; when the background is dynamical it is a potential rather than a disposable common scalar counterterm.

## 2. Frozen traces do not supply the missing varying-path lower factor

On a specified common Hilbert space, Schatten Hölder bounds an ordered product by the geometric mean of frozen traces at the *total* period. It supplies an upper factor. The lower factor needed at the doubled period requires more information.

The exact positive two-state example has

$$
K_0=\frac1{272}\begin{pmatrix}257&60\\60&32\end{pmatrix},\qquad
K_1=\frac1{272}\begin{pmatrix}32&60\\60&257\end{pmatrix},
$$

$$
\operatorname{Tr}K_i^2=\frac{257}{256},\qquad
\operatorname{Tr}K_0K_1=\frac{739}{2312}<1.
$$

A one-parameter family makes the frozen traces approach one while the switched trace approaches zero. All kernels remain strictly positive.

The new [canonical lattice example](gaussian-vacuum-overlap.md) gives the same obstruction using the actual spatial covariant-lattice Laplacian. It uses continuous-time frequencies $\omega_a=\sqrt{\lambda_a}$, the same retained envelope, and common real mode coordinates at backgrounds $\alpha=0$ and $\alpha=(\delta,0)$, with fixed $0<\delta\le1/2$. Both frozen traces at $12L$ are less than $64/63$. For $N\ge64$, however,

$$
0<\operatorname{Tr}\!\left(
e^{-6LH_{\delta,N}}e^{-6LH_{0,N}}\right)
\le\frac{64}{63}N^{-\delta^2/4608}\longrightarrow0.
$$

The calculation uses an exact Mehler determinant and a momentum cone, with no numerical fit. The product of squared vacuum overlaps controls the switched trace; their logarithms accumulate over the two-dimensional mode count. The real coordinate basis stays fixed while the oscillator vacuum widths change.

This path is constant on each half-period and has jumps. The example defeats a uniform pointwise lower bound over a class containing that path. It does not defeat a lower bound averaged under a specified continuous physical path law, or a subclass with adequate regularity and overlap control. Continuous canonical time is also distinguished from the exact Euclidean time-lattice frequency in the first benchmark.

## 3. The optimal fixed two-window coefficient is explicit

For real positive transfer with finite positive thermal trace, use actual thermal centering and

$$
D_j=C_{UV}(jR)-C_{UV}((j+1)R),\qquad
B_1=D_1-D_2,\quad B_2=D_2-D_3.
$$

Among all **fixed real** coefficients independent of the period, transfer and observables, the unique minimizing pair is

$$
\gamma=\frac1{3+2\sqrt{6+2\sqrt2}},\qquad
w_1=1-\gamma,\qquad
w_2=\frac{(1-\gamma)^2}{4\gamma}.
$$

It gives the sharp uniform inequality

$$
\left|D_1-w_1B_1-w_2B_2\right|
\le\gamma\sqrt{C_{UU}(R)C_{VV}(R)},\qquad T\ge7R.
$$

The latest lag remains $4R$. Two exact polynomial factorizations prove the upper bound with the thermal return retained. Three necessary two-state constraints prove optimality and uniqueness against arbitrary real competing pairs. A strictly positive two-state transfer attains the negative endpoint at the finite period $T=7R$ with aligned even lattice cuts. [Proof](two-window-minimax.md) · [Separate challenge](two-window-minimax-challenge.md)

The ordering of constants is

$$
\frac19<\gamma<\frac9{80}
<\frac{10+7\sqrt7}{243}<\frac18<\frac4{27}.
$$

A4's constant $(10+7\sqrt7)/243$ remains correct and sharp for A4's chosen weights $(1,3/2)$. Our new result optimizes a different question, which A4 had left open. It establishes no Wilson-family sharpness, improvement in sampling variance or signed population margin.

## 4. A4's Gaussian and compact-phase results pass their stated tests

At the exact PR58 pin, the complete aligned raw blocked graph has spacing $b_K\asymp a_KK^2\to0$ but fails to approximate the specified fine observable. In the fixed-volume, positive-mass four-dimensional Gaussian law,

$$
\operatorname{Var}\bigl(\mathbb E[F_{s,a}\mid H_a]\bigr)=O(a),\qquad
\inf_{G\in L^2(\sigma(H_a))}
\mathbb E|F_{s,a}-G|^2
\longrightarrow\frac12(1-e^{-V_s})^2>0.
$$

The same conclusions hold for A4's bounded target built solely from the fine compact phases. Its normalized sine embedding matches the lifted target in $L^2$ with error $O(\sqrt a)$. Full real Gaussian seams transfer the positive normalized response without dividing that error by the vanishing thin factor. [Detailed audit](a4-gaussian-compact-graph-audit.md)

The sharp scalar conditional-density coefficient is also correct:

$$
\chi^2(f\Vert g)\le\frac{4\varepsilon^2}{1-\varepsilon^2},
\qquad 1-\varepsilon\le f,g\le1+\varepsilon.
$$

Opposite endpoint densities on equal-Haar halves attain it. In the sequential Wilson-word argument it improves the finite coefficient while retaining G4's $C=6c_+\log L$ endpoint and its $O(K^{-3})$ squared contraction rate.

These claims concern the specified aligned graph and comparison law. The compact target has not been made gauge-equivariant Wilson flow, and the positive Gaussian residual does not establish the interacting Wilson residual.

## 5. G4's replicated norm estimate survives shared faces

At the reviewed PR59 pin, choose one excluded connected $k$-cell set inside each of $2j$ glued slabs. Their four-cells are distinct, although a rough plaquette can belong to cells on both sides of a shared face. The incidence-four joint chessboard bound controls that overlap. The estimate does not assume event independence across the seam.

For $A=T^b$, restricted slab kernel $L$ and $h=-\log(6400Q)>0$, the replica trace calculation yields

$$
\|T^b-L\|_{\rm op}
\le bV_s e^{-hk}\|T^b\|_{\rm op}.
$$

The parameter $j$ tends to infinity at fixed regulator, with $2jb$ even and at least four. Half boundary weights glue to the original action once. The partition lower bound defining $Q$ is independent of the temporal replica count. Hilbert–Schmidt roots then give the operator norm.

The separately top-normalized positive paired transfers differ by at most $4bV_s e^{-hk}$. For one-step slabs, the physical-time power error is at most $4mV_s e^{-hk}$. This validates the stated transfer of a *proved* strict spectral deficit, if one is obtained in the restricted theory. The deficit itself remains open. [Detailed seam audit](g4-rough-transfer-audit.md) · [Root check](root-review.md) · [G4 source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/d340d0abd5039fe8f530a9790af9ba2938b46d73/yang-mills/g4/full-attempt/rough-plaquette-clusters/transfer.md)

## 6. The QED fermion weight is positive in a useful sense and still sees holonomy

The Dimock source check distinguishes the bare four-component Wilson determinant from the effective Grassmann weight and the final constrained partition function. For real fields and real scalar effective mass, a fixed spin basis gives

$$
\mathfrak D_A+m_{\rm eff}
=\operatorname{diag}(W+K,W-K),\quad
W^\dagger=W,\quad K^\dagger=-K,
$$

hence $\det(\mathfrak D_A+m_{\rm eff})=|\det(W+K)|^2\ge0$. This is a direct finite-matrix deduction.

Flat connections still shift the charged momenta by their holonomies and change that determinant. The proof supplies an exact finite counterexample to holonomy invisibility and distinguishes periodic from antiperiodic temporal sewing. Dimock's final stability comparison suppresses torons; its selected passages do not identify the unrestricted physical heat trace. The effective weight includes interactions, so the bare determinant identity is not substituted for its full estimate. [Fermion and trace audit](dimock-holonomy-fermion-audit.md)

## 7. Reading, execution and continuation

| Input | Fixed reviewed source |
|---|---|
| A4 PR58 | 18fdb4f9ca89d257a190f554e08d38d0f901660b; weighted proof, Gaussian graph residual, compact extension and scalar graph factor |
| G4 PR59 | d340d0abd5039fe8f530a9790af9ba2938b46d73; replicated transfer and supporting rough-cell estimate |
| Earlier G4 graph/window work | 76ccd41e237540a0628f26c1cd10ac06e7aedce8; exact prior audits reused |
| B4 parent | PR57, 792beaffb1d053b7e89baadbec2d68b337fcf82e |
| Primary literature | Selected equation-level scopes in the two source ledgers; no complete-paper certification |

One new control was source-read, hashed and frozen, then executed **once**: 45,642 exact required checks, zero failures, and the stipulated naive-zero-removal defect detected. It covers rational constants, explicit matrices and a fixed finite index panel. The proofs of all-cutoff estimates and the minimax theorem are analytic. No old production arrays, pilot, old control, numerical weight search or proof-assistant build was run. [Protocol](flat-control-protocol.json) · [Results](flat-control-results.json) · [Execution receipt](flat-control-execution.json) · [Root review](root-review.md)

The active next interfaces are concrete: construct or compare the actual global-mode path law with one normalization at both periods; prove the spectral deficit remaining in G4's restricted transfer; and control the original normalized Wilson residual after the boundary integrations assigned to A4. The results here preserve those open obligations rather than replacing them with frozen or Gaussian substitutes.
