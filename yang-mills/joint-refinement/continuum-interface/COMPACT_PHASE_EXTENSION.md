# A compact-fine-phase observable with the same dense-graph obstruction

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. **Session role:** Director A4. **Date:** 28 November 2026, America/Vancouver.

This is an analytical comparison with internal review by assistants of the same model family. No scientific program, simulation or historical control was run.

**Prior comparison and added scope.** G4 already gives a pinned massless Gaussian wrapped-graph decorrelation and positive unwrapped-flow residual example in [graph.md at 76ccd41e237540a0628f26c1cd10ac06e7aedce8, “A free model in which the residual carries the response”](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/76ccd41e237540a0628f26c1cd10ac06e7aedce8/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/blocked-graph/graph.md). The base note here gives a local-mass version without pinning and an explicit best $L^2$ error limit. The additional result in this supplement is a target measurable in the fine compact phases, with a proved $L^2$ match to that Gaussian heat-flow loop. No priority claim is made for the first Gaussian residual comparison.

The complete Gaussian law, observable conventions and fixed-volume Fourier proof are in [GAUSSIAN_GRAPH_RESIDUAL.md](GAUSSIAN_GRAPH_RESIDUAL.md).

## 1. A target determined by the fine compact phases

Keep the base note's massive Gaussian law, fixed torus, compatible dyadic lattices, original thin loop and raw blocked graph. Write

$$
U_i(x)=e^{iA_i(x)},\qquad
\sigma_a^2=\mathbb E A_i(x)^2,\qquad
c_a=e^{-\sigma_a^2/2}=\mathbb E\operatorname{Re}U_i(x)>0.
$$

The variance and $c_a$ are independent of the position and component. Define the real embedding

$$
B_i(x)=\frac{\operatorname{Im}U_i(x)}{c_a}
=\frac{\sin A_i(x)}{c_a}.
$$

Use the same spatial heat-smoothed contour weights $w_{s,a}$ as in the base note, and set

$$
\Theta^{\rm comp}_{s,a}=\sum_{i,\mathbf x}w_{s,a,i}(\mathbf x)B_i(0,\mathbf x),
\qquad F^{\rm comp}_{s,a}=\cos\Theta^{\rm comp}_{s,a}.
\tag{C1}
$$

This bounded entrance observable is genuinely measurable in **all fine compact phases on that slice**. No lift of an observed phase is chosen to evaluate it. Its definition consists of a normalized sine embedding, componentwise spatial heat smoothing, and a contour cosine.

It is not a compact Wilson flow, and compact-phase measurability does not supply gauge covariance. The linkwise sine embedding followed by linear heat smoothing is not shown to be an equivariant connection map, and the resulting contour cosine is not shown invariant under local compact gauge transformations. The probability law remains the massive independent-component Gaussian law, or its pushforward to phases. These boundaries remain explicit throughout.

## 2. Uniform square summability of the equal-time covariance

Let $N=T_s/a$ and $N_t=T_t/a$. For one spatial component on the entrance slice, write

$$
C_a(z)=\mathbb E[A_i(0,x)A_i(0,x+az)],\qquad z\in(\mathbb Z/N\mathbb Z)^3.
$$

For dimensionless spatial momentum $k=2\pi n/N$ in the centered Brillouin zone, define

$$
\lambda_a(k)=\sqrt{(\mu a)^2+4\sum_{j=1}^3\sin^2(k_j/2)},
\qquad \xi_a(k)=2\operatorname{arsinh}(\lambda_a(k)/2).
$$

The exact temporal mode sum gives

$$
C_a(z)=\frac1{N^3}\sum_k \mathscr S_a(k)e^{ik\cdot z},\qquad
\mathscr S_a(k)=\frac{g^2\coth(N_t\xi_a(k)/2)}{2\sinh\xi_a(k)}.
\tag{C2}
$$

This is the dimensionless equal-time spectral density; the factor differs from the physical-time Green kernel in the base note by the required factor $g^2/a$.

Fix $a\le a_0=R$, put $M_0=\sqrt{12+(\mu a_0)^2}$ and define

$$
c_*:=\min_{0\le z\le M_0}\frac{2\operatorname{arsinh}(z/2)}z>0,
\qquad
C_*:=\frac{g^2}{2}\coth(c_*\mu T_t/2),
$$

with the ratio at zero interpreted continuously. Since $N_t\xi_a\ge c_*\mu T_t$ and $\sinh\xi_a\ge\lambda_a$,

$$
0<\mathscr S_a(k)\le\frac{C_*}{\lambda_a(k)},\qquad
\lambda_a(k)^2\ge(\mu a)^2+\frac4{\pi^2}|k|^2.
\tag{C3}
$$

Parseval and $k=2\pi an/T_s$ give the explicit bound

$$
\sum_z|C_a(z)|^2
=\frac1{N^3}\sum_k\mathscr S_a(k)^2
\le C_*^2\frac a{T_s^3}
\sum_{\|n\|_\infty\le N/2}
\frac1{\mu^2+16|n|^2/T_s^2}.
$$

The shell $\|n\|_\infty=j\ge1$ has at most $26j^2$ points. Its contribution to the last sum is at most $26T_s^2/16$. Including the zero term therefore yields

$$
\boxed{\quad
\sum_z|C_a(z)|^2
\le C_*^2\left(\frac a{\mu^2T_s^3}+\frac{13}{16}\right)
\le M_2<\infty.
\quad}
\tag{C4}
$$

The zero-mode contribution is $O(a)$; it was included, not removed. The mass is positive and no gauge fixing is used.

Cauchy–Schwarz in the actual $N^3$-point momentum sum also gives

$$
(\sigma_a^2)^2
=\left(\frac1{N^3}\sum_k\mathscr S_a(k)\right)^2
\le\frac1{N^3}\sum_k\mathscr S_a(k)^2\le M_2.
$$

Thus $\sigma_a^2\le M:=\sqrt{M_2}$, $|C_a(z)|\le M$, and $c_a\ge e^{-M/2}>0$ uniformly at these fixed physical parameters.

## 3. The sine embedding preserves the smooth field in $L^2$

For a jointly centered Gaussian pair with equal marginal variance $\sigma_a^2$ and covariance $C$, exact Gaussian integration gives

$$
\mathbb E\left[\frac{\sin A_x}{c_a}\frac{\sin A_y}{c_a}\right]=\sinh C,
\qquad
\mathbb E\left[\frac{\sin A_x}{c_a}A_y\right]=C.
$$

Consequently, for the centered error field $E_x=B_x-A_x$,

$$
\operatorname{Cov}(E_x,E_y)=\sinh C_a(x-y)-C_a(x-y).
\tag{C5}
$$

Different vector components remain independent. For $|x|\le M$, Taylor's theorem gives

$$
|\sinh x-x|\le\frac{\cosh M}{6}|x|^3
\le\frac{M\cosh M}{6}|x|^2.
$$

Equation (C4) therefore supplies a uniform absolute row-sum bound for the error covariance:

$$
\sum_z|\sinh C_a(z)-C_a(z)|
\le K_M M_2,\qquad K_M=M\cosh M/6.
\tag{C6}
$$

The convolution operator norm is bounded by this row sum. Using the base note's heat-kernel estimate $\|w_{s,a}\|_{\ell^2}^2\le16C_{s,T_s}R^2a$ gives

$$
\mathbb E|\Theta^{\rm comp}_{s,a}-\theta_{s,a}|^2
\le K_M M_2\|w_{s,a}\|_{\ell^2}^2
\le C_Ea.
$$

Since cosine is one-Lipschitz,

$$
\boxed{\qquad
\|F^{\rm comp}_{s,a}-F_{s,a}\|_2\le\sqrt{C_Ea}.
\qquad}
\tag{C7}
$$

The uniform square-sum in three spatial dimensions is the needed quantitative step. Compact-phase measurability by itself would not have established (C7).

## 4. The complete raw blocked graph still has a positive approximation error

Let $P_H$ denote conditional expectation onto the entire blocked-phase graph. Conditional expectation is an $L^2$ contraction. Equation (C7), together with the base note's result for the centered lifted observable, gives

$$
\operatorname{Var}(P_HF^{\rm comp}_{s,a})\longrightarrow0.
$$

The same $L^2$ comparison, and boundedness of both cosines, imply

$$
\operatorname{Var}(F^{\rm comp}_{s,a})
\longrightarrow\frac12(1-e^{-V_s})^2>0.
$$

Therefore

$$
\boxed{\quad
\inf_{G\in L^2(\sigma(H_a))}
\|F^{\rm comp}_{s,a}-G\|_2^2
\longrightarrow\frac12(1-e^{-V_s})^2>0.
\quad}
\tag{C8}
$$

The target now uses only fine compact phases, while the complete blocked graph has physical spacing $b_K\asymp a_KK^2\to0$. Thus the failure is not explained by the target requiring a selected lift of those observed fine phases. Every deterministic map of the blocked graph remains within the approximation class on the left of (C8).

## 5. Normalized response transfers without inverse-counterterm accuracy

Retain the original thin loop, its exact factor $\kappa_a=e^{-V_{0,a}/2}$, and

$$
X_a=(Q_a(R)-Q_a(2R))/\kappa_a.
$$

Both targets in (C7) are entrance observables. Use the full **real Gaussian coordinates** on the two intermediate seams at $R/2$ and $R/2+T_t/2$. The base law's two-half disintegration and mirror bound give

$$
\left|\mathbb E[(F^{\rm comp}_{s,a}-F_{s,a})X_a]\right|
\le\|F^{\rm comp}_{s,a}-F_{s,a}\|_2\sqrt{H_a(R)}
=O(\sqrt a).
\tag{C9}
$$

Here $H_a(R)$ has the finite fixed-volume bound proved in the base note. No error is divided by $\kappa_a$ after applying an ordinary equal-time variance bound. Hence the compact-phase target has the **same strictly positive limit**

$$
\mathbb E[F^{\rm comp}_{s,a}X_a]
\longrightarrow
D_s=e^{-V_s/2}\{\cosh\mathcal C_s(R)-\cosh\mathcal C_s(2R)\}>0.
\tag{C10}
$$

Its graph projection has variance at most one, so the graph's homogeneous response exclusion still makes that projection's absolute normalized response vanish. Its residual consequently has response tending to $D_s$ and squared $L^2$ norm tending to $(1-e^{-V_s})^2/2$.

Pushing the Gaussian law to phases need not preserve a local Markov property or a Wilson action. In particular (C9) does **not** assert disintegration given compact seam phases alone. The enlarged real Gaussian seam variables are a legitimate analytic device in the stated model, and are retained explicitly.

## 6. Exact gain and remaining scope

The strengthened target is bounded, is determined by the complete fine compact phase configuration, and has the same nonzero fixed-volume one-counterterm response as the lifted heat-flow loop. Nevertheless the best $L^2$ approximation from a physically dense whole raw blocked graph has a positive limiting error. This supplies the requested controlled failure of the density-to-approximation implication without a target-unwrapping requirement.

The model still does not supply local compact gauge invariance, an equivariant compact connection flow, the Wilson action, or the particular $SU(2)$ Wilson-flow observable. It proves no failure of an approximation theorem that establishes those additional properties by separate arguments. It also gives no Yang–Mills disproof. All statements are fixed-volume analytic consequences of the massive Gaussian model and the same two-seam law; no simulations or external proof certification are asserted.
