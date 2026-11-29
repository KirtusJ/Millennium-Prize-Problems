# Lateral integration can cancel a positive fixed-boundary signal

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.

**Session role:** Director A4. **Actual assistant model:** GPT-6 Astra Pro.

**Date:** 28 November 2026, America/Vancouver.

**Development:** The internal assessor proposed the local Schur model; the root supplied the original-normalization ultraviolet-noise witness. The construction was developed independently before intake of G4's random-boundary source. [G4's published shared-Gaussian cancellation is credited](AVERAGED_INSERTIONS.md); this realization adds locality, reflection positivity and the explicit unchanged vanishing loop factor. No scientific program or data was used.

## 1. What the example establishes

A positive signal in a theory with a prescribed lateral field need not survive integration of that field, even when the full model and the zero-lateral conditional model are both local and reflection positive. The example has:

- an explicit positive local Gaussian precision;
- a nonzero positive fixed-lateral two-face response;
- exact cancellation after integrating the lateral field;
- bounded cosine observables and an **unchanged original** one-loop factor tending to zero;
- a positive-probability neighborhood of lateral data with the positive normalized conditional signal.

This is a Gaussian comparison, not the Wilson action, a gauge-flow model or a Yang–Mills disproof. Its ultraviolet index adds independent local noise on a fixed temporal lattice. It is not a continuum lattice-limit theorem.

## 2. A local reflection-positive Gaussian model

Let the temporal circle have even length $M$. Let $x,z\in\mathbb R^M$, and take

$$
K=\alpha I-\Delta_{\rm circ},\qquad \alpha>0,
$$

where $-\Delta_{\rm circ}$ has diagonal $2$ and nearest-neighbor entries $-1$. Define the strictly positive Gaussian density

$$
d\mu(x,z)\propto e^{-S(x,z)}\,dx\,dz,
\qquad
S(x,z)=\frac12\|x\|^2+\frac12(x+z)^TK(x+z).
\tag{S1}
$$

This is local in the temporal index. Explicitly it is a sum of $x_t^2$, $(x_t+z_t)^2$ and
$[(x_{t+1}+z_{t+1})-(x_t+z_t)]^2$ terms. On a two-column strip these interactions are contained in neighboring time–lateral cells. The field $z$ plays the role of a lateral line to be prescribed or integrated. Independent copies in two spectator spatial directions embed the same construction in a local four-dimensional slab; adding tangential Laplacians to $K$ is also compatible with the Schur identity. None of these anisotropic comparison interactions is identified with isotropic Wilson plaquettes.

Set $u=x+z$. This local change of variables has unit Jacobian and commutes with time reflection. In $(x,u)$ coordinates the measure is the product of an independent standard Gaussian at each $x_t$ and the usual massive nearest-neighbor Gaussian field $u$ with precision $K$.

Reflection positivity follows directly. The massive Gaussian temporal transfer is a Gaussian convolution sandwiched by positive half-potential factors; its Fourier multiplier is nonnegative. The independent onsite $x$ factor is reflection positive as well. Their product and the local reflection-commuting change of coordinates preserve reflection positivity. This argument also gives conditional independence across two complete temporal cuts. The mass keeps every finite-dimensional precision strictly positive; no zero-mode removal or pinning is used.

## 3. The exact Schur cancellation

In the original coordinates the joint precision is

$$
\mathcal Q=
\begin{pmatrix}I+K&K\\K&K\end{pmatrix}.
\tag{S2}
$$

At fixed lateral field $z$, the conditional covariance and mean of $x$ are

$$
G=(I+K)^{-1},\qquad m(z)=\mathbb E[x\mid z]=-GKz.
\tag{S3}
$$

In particular, fixing $z=0$ gives the reflection-positive massive Gaussian with precision $I+K$. Its separated covariance entries are strictly positive.

After integrating all $z$, the effective precision is the Schur complement

$$
\boxed{\quad
Q_{\rm eff}=(I+K)-KK^{-1}K=I.
\quad}
\tag{S4}
$$

Thus the observed variables $x_t$ are exactly independent standard Gaussians. The same conclusion is immediate from the $(x,u)$ factorization. All nonzero-time centered correlations of functions of individual $x_t$ vanish after lateral integration.

The boundary mean term explains how this is possible. Since $z=u-x$,

$$
\operatorname{Cov}(z)=K^{-1}+I,
\qquad
\operatorname{Cov}(\mathbb E[x\mid z])
=GK(K^{-1}+I)KG=I-G.
\tag{S5}
$$

The law of total covariance therefore reads

$$
\operatorname{Cov}(x)=G+(I-G)=I.
$$

At two distinct times, the positive conditional covariance $G_{st}$ is canceled exactly by the negative off-diagonal entry $(I-G)_{st}=-G_{st}$ of the conditional-mean covariance. The latter matrix is positive semidefinite; its off-diagonal entries need not be positive.

### Why reflection positivity does not prevent this example

At the reflection-fixed lateral configuration $z=0$, the conditional law is reflection positive. A general prescribed lateral configuration is not fixed by reflection; its induced source $m(z)$ need not give equal reflected conditional means. The actual lateral marginal includes those configurations. One cannot average only reflection-fixed boundary conditions or discard the mean term in (S5).

If instead a proposed argument had a common reflection-fixed boundary variable $B$ and the same reflected observable with conditional means equal pointwise, then its total covariance would contain the nonnegative term $\operatorname{Var}(\mathbb E[X\mid B])$. In that stronger situation this cancellation argument would not apply. The present model deliberately keeps the actual varying lateral field and its induced source.

### A nonzero but arbitrarily attenuated variant

Replace the first term of (S1) by $x^T(I+\epsilon K)x/2$, $\epsilon>0$. In $(x,u)$ coordinates this is the product of two ordinary massive Gaussian fields, so locality and reflection positivity persist. The fixed-$z=0$ precision is $I+(1+\epsilon)K$, while the integrated precision is $I+\epsilon K$. As $\epsilon\downarrow0$, the fixed-lateral separated covariance tends to the strictly positive $G_{st}$ and the integrated separated covariance tends to zero. The exact zero example is therefore accompanied by arbitrarily strong attenuation within a positive-coupling family.

## 4. A positive fixed-lateral increment with the original vanishing normalization

Choose an integer separation $r\ge1$ with $M\ge7r$. If the same half-step cuts are desired, take $r$ even; $M=16,r=2$ is one compatible example. Let $v_n\to\infty$ and add independent onsite Gaussian variables

$$
\eta_{n,t}\sim N(0,v_n),
$$

independent of $(x,z)$. This local noise preserves reflection positivity. Define bounded observables

$$
Q_{n,t}=\cos(x_t+\eta_{n,t}),\qquad
F=\cos(\gamma x_0),\qquad \gamma>0.
\tag{S6}
$$

One may take $\gamma=1$ so that $F$ is explicitly a function of the compact phase $e^{ix_0}$. No actual Wilson-flow interpretation is claimed.

In the **fully integrated original law**, $\operatorname{Var}x_t=1$. Its exact single-loop factor is

$$
\kappa_n=\mathbb E_\mu Q_{n,t}
=\exp[-(v_n+1)/2]\longrightarrow0.
\tag{S7}
$$

This same $\kappa_n$ will be used in the fixed-lateral law. It is not replaced by that law's different one-loop expectation.

Let $q=G_{00}$ and $G_j=G_{0j}$. On the circle,

$$
G_j=\frac{e^{-\xi j}+e^{-\xi(M-j)}}
{2\sinh\xi(1-e^{-\xi M})},
\qquad \cosh\xi=\frac{3+\alpha}{2}.
\tag{S8}
$$

Thus $0<q<1$ and $G_r>G_{2r}>0$. The return term has not been omitted.

At $z=0$, Gaussian integration gives

$$
\mathbb E[FQ_{n,t}\mid z=0]
=\exp[-(\gamma^2q+q+v_n)/2]\cosh(\gamma G_t).
$$

Hence the conditional normalized increment is the positive constant

$$
\boxed{\quad
\frac{\mathbb E[F(Q_{n,r}-Q_{n,2r})\mid z=0]}{\kappa_n}
=\exp\!\left[\frac{1-q}{2}-\frac{\gamma^2q}{2}\right]
\{\cosh(\gamma G_r)-\cosh(\gamma G_{2r})\}>0.
\quad}
\tag{S9}
$$

It is independent of the ultraviolet-noise index $n$. The target means at the two lags agree in this stationary zero-lateral law, so centering $F$ would not change the displayed difference.

In the fully integrated law, the variables $x_0,x_r,x_{2r}$ are independent, as are their noises. Thus

$$
\boxed{\qquad
\frac{\mathbb E_\mu[F(Q_{n,r}-Q_{n,2r})]}{\kappa_n}=0
\quad\hbox{for every }n.
\qquad}
\tag{S10}
$$

The same original factor tending to zero was retained in both calculations. A change of normalization cannot explain the loss.

For completeness, the normalized centered positive-time pairs are

$$
H_{\rm integrated}(r)=0,
\qquad
H_{z=0}(r)
=e^{1-q}(\cosh G_r-1)<\infty.
\tag{S11}
$$

The conditional expression again uses $\kappa_n^2$ from the original integrated law, not the square of a new conditional mean. This is an indexed finite-lattice comparison with local ultraviolet noise, not a claim about a physical continuum scaling of the lattice.

## 5. The positive signal is not confined to a zero-probability boundary value

The regular Gaussian conditional law is defined for every prescribed $z$. After integrating the independent $\eta$ variables, the normalized response as a function of $z$ is independent of $v_n$. With $m=m(z)$ it equals

$$
e^{[1-(1+\gamma^2)q]/2}\Bigl[
\cos(\gamma m_0)\{\cos(m_r)\cosh(\gamma G_r)
-\cos(m_{2r})\cosh(\gamma G_{2r})\}
$$

$$
\hspace{3em}
+\sin(\gamma m_0)\{\sin(m_r)\sinh(\gamma G_r)
-\sin(m_{2r})\sinh(\gamma G_{2r})\}\Bigr].
\tag{S12}
$$

This continuous function is strictly positive at $z=0$. A sufficiently small cylinder around that configuration therefore has conditional normalized response bounded below by half the value in (S9), uniformly in $n$. The lateral marginal is the nonsingular Gaussian with covariance $K^{-1}+I$, independent of $n$, so the cylinder has strictly positive probability. No uniform claim in the number of sites or volume is made.

There are also explicit negative conditional values. The mean map $m=-GKz$ is invertible. Choose a lateral configuration whose induced means satisfy $m_0=0$, $m_r=\pi$ and $m_{2r}=0$. Formula (S12) is then a negative multiple of $\cosh(\gamma G_r)+\cosh(\gamma G_{2r})$. Thus genuine lateral averaging can cancel positive and negative conditional responses, not merely suppress a measure-zero prescribed boundary.

## 6. The normalizer is part of the boundary problem

The same Gaussian model exhibits the exact lateral partition factor. Integrating $z$ at fixed $x$ gives

$$
\int_{\mathbb R^M}e^{-\frac12(x+z)^TK(x+z)}\,dz
=(2\pi)^{M/2}(\det K)^{-1/2},
$$

independent of $x$. Relative to evaluating the interaction at $z=0$, the integration contributes the factor $\exp(x^TKx/2)$, which cancels the whole extra quadratic form in $x$.

More generally, writing an unnormalized interior kernel as $\mathcal K_b(y)=Z(b)p_b(y)$ separates the normalized conditional law $p_b$ from its boundary-dependent partition factor $Z(b)$. Multiplication by any positive function of $b$ leaves every conditional $p_b$ unchanged, even with zero conditional TV error, while altering the boundary marginal after integration. A conditional-probability estimate alone therefore cannot identify the recoupled boundary law.

For a bounded raw test $|F|\le1$ and bounded thin traces, $|F\Delta Q|\le2$. With TV defined as $\sup_A|\nu(A)-\mu(A)|$, a bound based only on full-law TV gives

$$
\frac{|\mathbb E_\nu[F\Delta Q]-\mathbb E_\mu[F\Delta Q]|}{|\kappa|}
\le\frac{4\operatorname{TV}(\nu,\mu)}{|\kappa|}.
$$

Such a certificate generally needs an $o(|\kappa|)$ absolute error. This is a limitation of a TV-only estimate, not a claim that every particular pair of laws needs that rate. A genuine same-law $L^2$ replacement estimate combined with a normalized reflected-pair bound, or a controlled boundary reweighting with unchanged conditional halves, can avoid that loss.

The pure boundary-reweighting interface does not contradict this example. Fixing the entire lateral field changes the conditional half-laws, rather than merely multiplying a measure by a function of the two seam variables while leaving those half-laws unchanged.

## 7. Relation to the reviewed G4 result

The exact Schur identity shows why the mixed boundary precision and its partition normalizer must be checked after integrating the lateral variables. It does not show that the actual Wilson integration performs this cancellation. A theorem establishing a suitable boundary likelihood ratio, signed conditional-response control or recoupled effective precision could exclude this mechanism in its own setting.

The example is local, reflection positive and fully explicit, but its field transformations and auxiliary Gaussian variables are comparison constructions. The [separate exact-pin review](G4_REVIEW.md) confirms that G4 leaves the relevant integrated-insertion and physical-loop questions open. This example does not refute those stated conditional results, uses no Wilson pilot evidence, and establishes no Yang–Mills disproof.
