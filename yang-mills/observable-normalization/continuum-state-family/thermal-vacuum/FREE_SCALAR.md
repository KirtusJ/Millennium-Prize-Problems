# A fixed local Gram entry with thermal agreement and nonunit global trace

Director A4 · 29 November 2026 · ChatGPT-assisted research for Kirtus Justus.

This calculation tests the [energy-block comparison](README.md) on the same two-time filter used for the continuum state family. It is a free scalar control with an explicit zero-mode convention, not a Yang–Mills approximation. The broader observation that local vacuum agreement need not imply global trace purity is prior work in v2 Propositions 6–7.

## Model and fixed observable

Take a massless scalar on a spatial three-torus of side $L$. Remove the spatial zero oscillator. The retained momenta and frequencies are

$$
k_n=\frac{2\pi n}{L},\qquad
\omega_n=\frac{2\pi|n|}{L},\qquad n\in\mathbb Z^3\setminus\{0\}.
$$

The Hilbert space is the bosonic Fock space of these oscillators, with vacuum-normalized Hamiltonian $H_L=\sum_n\omega_n a_n^*a_n$. The zero mode is omitted because a zero-frequency oscillator does not have the normalized thermal trace used here. No statement about gauge harmonic, flux or holonomy sectors follows.

Let the physical time circumference be $T=\kappa L$, for fixed $\kappa>0$. Then

$$
q_n=e^{-2\pi\kappa|n|},\qquad
n_n=\frac{q_n}{1-q_n},\qquad
z_L=\prod_{n\ne0}(1-q_n)^{-1}=z(\kappa)>1.
$$

The product converges, since its logarithm is bounded by an exponentially decaying lattice sum. It is independent of $L$. Global trace purity therefore does not approach one.

Choose real nonnegative $f\in C_c^\infty(\mathbb R^3)$ with $\int f=1$, and nonnegative $h\in C_c^\infty((a,b))$ with $0<a<b$ and $\int h=1$. Once chosen, both are fixed as $L$ and the ultraviolet cutoff vary. Put $\widehat f(k)=\int f(x)e^{ik\cdot x}\,dx$, so $|\widehat f|\le1$. Let

$$
\widetilde h(t)=h(t-\tau)-h(t-2\tau),\qquad
b_\pm(\omega)=\int h(t)e^{\pm\omega t}\,dt
                  \left(e^{\pm\tau\omega}-e^{\pm2\tau\omega}\right)
$$

for a fixed $\tau>0$. Write $\widetilde F=\phi(\widetilde h\otimes f)$. It is the same forward time difference as the main state construction. Let $U=b+2\tau$ bound its positive-time support.

The Gram-entry insertion is $G_0=(\Theta\widetilde F)\widetilde F$. Translate the **entire pair** by a fixed integer $\sigma>U$, and contain the resulting support in a larger fixed padded slab. Denote that insertion by $G_\sigma$. Its ordinary expectation is translation invariant. Its second reflected product is contact-free because $G_\sigma$ is strictly in positive time.

Start with finite mode and occupation cutoffs. Apply the finite-transfer identities there; then remove those cutoffs at fixed sufficiently large $L,T$. Positive-time padding and separation from the thermal seam make the required Gaussian moments finite. In particular, $b_+$ grows exponentially, so it must not be treated as defining an arbitrary bounded continuum operator by itself.

## Exact thermal difference

Use the canonical normalization

$$
\phi(x)=L^{-3/2}\sum_{n\ne0}
\frac{a_ne^{ik_n\cdot x}+a_n^*e^{-ik_n\cdot x}}{\sqrt{2\omega_n}}.
$$

The vacuum Gram entry and its thermal discrepancy are

$$
K_L^0=\frac1{2L^3}\sum_{n\ne0}
\frac{|\widehat f(k_n)|^2}{\omega_n}\,b_-(\omega_n)^2,
$$

$$
\delta_L=K_L^{\rm th}-K_L^0
=\frac1{2L^3}\sum_{n\ne0}
\frac{|\widehat f(k_n)|^2}{\omega_n}\,
n_n\left[b_-(\omega_n)^2+b_+(\omega_n)^2\right].
$$

These follow by expanding the two field insertions and using
$\langle a_n^*a_m\rangle_T=\delta_{nm}n_n$ and
$\langle a_na_m^*\rangle_T=\delta_{nm}(1+n_n)$. The vacuum norm has a finite strictly positive infinite-volume limit: its Riemann sum converges to

$$
\frac1{2(2\pi)^3}\int_{\mathbb R^3}
\frac{|\widehat f(k)|^2}{|k|}\,b_-(|k|)^2\,d^3k.
$$

At small frequency $b_-(\omega)=\tau\omega+O(\omega^2)$ and
$b_+(\omega)=-\tau\omega+O(\omega^2)$. Consequently

$$
\boxed{
L^4\delta_L\longrightarrow
2\pi\tau^2\sum_{n\ne0}|n|\frac{q_n}{1-q_n}>0.}
$$

This is agreement of a fixed filtered Gram entry, with an explicit fourth-power rate, despite $z_L-1$ staying positive.

## The pinched covariance

Let $r_3(s)$ count integer triples of squared length $s$, and put
$n_s=(e^{2\pi\kappa\sqrt s}-1)^{-1}$. Energy pinching removes pair creation and annihilation, and retains $a_n^*a_m$ exactly when $\omega_n=\omega_m$. The remaining coefficient matrix on each one-particle energy shell has rank one. Centering by the thermal expectation gives

$$
D_L=\sum_{s\ge1}
\left[
\frac{b_-(\omega_s)^2+b_+(\omega_s)^2}{2L^3\omega_s}
\right]^2
\left[\sum_{|n|^2=s}|\widehat f(k_n)|^2\right]^2
n_s(1+n_s),
\qquad \omega_s=\frac{2\pi\sqrt s}{L}.
$$

Whole energy blocks are essential; replacing them by the diagonal in a selected momentum basis would lose the shell cross terms. Wick's rule, or the variance formula for a quadratic number-conserving bosonic observable, gives the displayed square of the shell sum.

The exact comparison is

$$
|\delta_L|^2\le (z(\kappa)-1)D_L.
$$

The asymptotic pinched covariance is

$$
\boxed{
L^8D_L\longrightarrow
4\pi^2\tau^4
\sum_{s\ge1}s\,r_3(s)^2 n_s(1+n_s)>0.}
$$

The powers are not inferred from dimensional notation. For $L\ge8U/\kappa$,
$|b_\pm(\omega)|\le\tau\omega e^{U\omega}$, while the thermal occupation supplies an exponential decay in $|n|$ independent of $L$. The resulting polynomial times exponential majorant is summable, including shell degeneracies. Dominated convergence applies, using $\widehat f(2\pi n/L)\to1$. The mode cutoff has already been removed at fixed $L$.

## Why the unshifted bound does not give this convergence

Let $C_L(0)$ be the full centered reflected covariance of the padded $G_\sigma$. Its vacuum variance has a strictly positive limit. More explicitly define

$$
K_{ab}^{\sigma}=
\int\frac{d^3k}{(2\pi)^3}
\frac{|\widehat f(k)|^2}{2|k|}
e^{-2\sigma|k|}b_a(|k|)b_b(|k|),
\qquad a,b\in\{+,-\}.
$$

Padding $\sigma>U$ makes all integrals finite. Wick contraction gives the connected vacuum variance

$$
V_\infty=K_{++}^{\sigma}K_{--}^{\sigma}
                +(K_{+-}^{\sigma})^2>0.
$$

For the thermally centered slab insertion, the vacuum contribution to its reflected thermal Gram is nonnegative and gives $C_L(0)\ge V_L/z(\kappa)$, where $V_L\to V_\infty$. Hence

$$
\liminf_{L\to\infty}(z_L-1)C_L(0)
\ge\frac{z(\kappa)-1}{z(\kappa)}V_\infty>0.
$$

The original full-covariance bound therefore does not certify the convergence just computed. Retaining the energy blocks does.

## A directly Euclidean long-separation bound

The main note also gives $D_L\le C_L(s)$ for admissible slab separations. Choose the two padded clusters near the opposite sides of the time circle, so their separation is $T/2+O(1)$. The thermal scalar two-point function obeys

$$
C_\phi''(T/2)=
\frac{2\pi}{L^4}\sum_{n\ne0}|n|
|\widehat f(k_n)|^2\frac{\sqrt{q_n}}{1-q_n}.
$$

Each time-difference test contributes its fixed first moment. The two connected Wick pairings then give

$$
\boxed{
L^8C_L(s)\longrightarrow
8\pi^2\tau^4
\left[\sum_{n\ne0}|n|\frac{\sqrt{q_n}}{1-q_n}\right]^2.}
$$

Fixed recentering and padding shift the separation only by $O(1)$ and do not change this leading constant. Thus the directly Euclidean bound also decays at eighth power here. Its proof uses the explicit free-field kernel; fixed-test convergence alone would not establish it for interacting Wilson fields.

## Verification and limits

The formulas and both asymptotic constants were independently rederived by the mathematical reviewer. [The finite Fock check](oscillator_check.py) uses two degenerate modes and twelve occupation levels at three box sizes; it checks the coefficients and whole-energy-block covariance against the closed forms. Its outputs are [recorded separately](oscillator_results.json). That finite check is not the infinite-mode or large-volume proof.

The control shows a concrete benefit of the refined comparison for fixed observables. It neither establishes the required estimate for Yang–Mills nor creates a spectral gap: the retained scalar modes have lowest frequency $2\pi/L$, tending to zero.
