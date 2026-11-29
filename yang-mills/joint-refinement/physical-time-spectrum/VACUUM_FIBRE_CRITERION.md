# A spectral criterion that includes discarded fine states

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director A4; GPT-6 Astra Pro.

**Status:** elementary conditional operator criterion, 29 November 2026. No Wilson uniform bound is asserted.

## 1. Put the coarse map in the actual vacuum measure

Let $(X,\pi)$ be a probability space and let $H\ge0$ be a self-adjoint Markov Hamiltonian on $L^2(\pi)$, with unique normalized vacuum $1$ and $H1=0$. Fix a positive physical time $t$, and put

$$
K=e^{-tH},\qquad 0\le K\le I,\qquad K1=1.
\tag{1}
$$

Let $B:X\to Z$ be a measurable coarse map. Let $P=\mathbb E_\pi[\,\cdot\mid B]$ be the orthogonal conditional-expectation projection and $Q=I-P$. In particular $P1=1$, so $Q$ contains no vacuum component. On $\mathcal H_0=1^\perp$ there is an orthogonal splitting

$$
\mathcal H_0=(P\mathcal H\cap1^\perp)\oplus Q\mathcal H.
\tag{2}
$$

Define, on these indicated subspaces,

$$
q_c=\|PKP|_{P\mathcal H\cap1^\perp}\|,\qquad
q_f=\|QKQ|_{Q\mathcal H}\|,\qquad
c=\|QKP|_{P\mathcal H\cap1^\perp}\|.
\tag{3}
$$

The coarse compression in (3) is defined using the **actual fine vacuum**. It is not automatically the transfer operator of a Wilson action at a preceding cutoff. That further comparison requires a separate estimate.

## 2. A two-subspace bound

For $f=u+v\in\mathcal H_0$ with $u=Pf$, $v=Qf$, self-adjointness and (3) give

$$
\langle f,Kf\rangle
\le q_c\|u\|^2+2c\|u\|\|v\|+q_f\|v\|^2.
\tag{4}
$$

The largest eigenvalue of the real matrix with entries $q_c,c,c,q_f$ is

$$
\rho_*=
\frac{q_c+q_f+\sqrt{(q_c-q_f)^2+4c^2}}2.
\tag{5}
$$

Since $K$ is positive, its norm on $\mathcal H_0$ is the supremum of the Rayleigh quotient. Therefore

$$
\|K|_{\mathcal H_0}\|\le\min(1,\rho_*).
\tag{6}
$$

If

$$
q_c<1,\qquad q_f<1,\qquad
c^2<(1-q_c)(1-q_f),
\tag{7}
$$

then $\rho_*<1$. Indeed (7) is exactly positive definiteness of $I-\begin{pmatrix}q_c&c\\c&q_f\end{pmatrix}$. The spectral theorem yields

$$
\inf\operatorname{spec}(H|_{\mathcal H_0})
\ge -\frac1t\log\rho_*>0.
\tag{8}
$$

A family of regulators and volumes has a uniform physical gap under uniform upper bounds in (3) whose matrix satisfies (7) with a fixed strict margin, at a fixed physical $t$. Merely having strict inequalities separately at each regulator is insufficient. If the mean-zero space is trivial, there is no excited spectrum and (8) is unnecessary.

This criterion uses upper bounds on all three blocks, so it can be conservative. Failure of (7) does not establish a closing gap. Conversely, a small coarse compression alone establishes nothing about $q_f$.

## 3. The parity test identifies the missing term exactly

In the rank-two model in [the block-marginal note](BLOCK_MARGINAL_BLINDNESS.md), take any proper coordinate coarse map and a physical-time transfer with parity eigenvalue $v\in(0,1)$. Every mean-zero coarse function is annihilated by $K$, while the parity lies in $Q\mathcal H$. Hence

$$
q_c=0,\qquad c=0,\qquad q_f=v,
\qquad\rho_*=v.
\tag{9}
$$

The coarse laws are independent even as $v\to1$. All the slow memory resides in the fine compression. For the local, injective variant the same obstruction survives with an exponentially small proper-mode remainder. This is why a separate fine-state bound is necessary.

## 4. An analytical route to disproof requires surviving states

For a fixed candidate continuum Hamiltonian $H$, any sequence of unit vectors $f_n\in1^\perp$ with

$$
\langle f_n,e^{-tH}f_n\rangle\longrightarrow1
\tag{10}
$$

at one fixed $t>0$ implies $\inf\operatorname{spec}(H|_{1^\perp})=0$. If that infimum were $\delta>0$, every quotient in (10) would be at most $e^{-t\delta}<1$. The vectors can lie in the fine subspace; a coarse correlation test need not see them.

For varying finite-regulator Hamiltonians, however, the analogous sequence proves only that those finite-regulator gaps have no uniform positive lower bound. Passing to a continuum vacuum requires a construction and a nonvanishing state or spectral-weight correspondence. States whose support, normalization, or energy content escapes the local continuum representation do not supply (10) for a common $H$. The global parity example deliberately illustrates that distinction.

Equivalently, a state $f$ with a certified Rayleigh lower bound $\langle f,Kf\rangle\ge r\|f\|^2$, $f\perp1$, gives the finite-regulator upper bound $\Delta\le-t^{-1}\log r$. A sequence $r\to1$ is a useful finite-regulator obstruction; a continuum disproof still needs the surviving-state step. No such interacting Yang–Mills sequence is constructed here.

## 5. Translation from Haar variables and the vacuum weight

Suppose a finite-regulator transfer is initially represented on $L^2(\mu)$ for a reference measure $\mu$, with strictly positive normalized vacuum $\Omega$ and leading eigenvalue $\lambda_0$. Then

$$
\pi(dx)=\Omega(x)^2\mu(dx),\qquad
(U f)(x)=\Omega(x)f(x)
\tag{11}
$$

defines a unitary map from $L^2(\pi)$ to $L^2(\mu)$. The vacuum Markov transfer is $U^{-1}(T/\lambda_0)U$. This change of representation fixes centering and keeps the constant vacuum exact.

Let $\mu_c=B_*\mu$ and set

$$
\Omega_c(z)^2=\mathbb E_\mu[\Omega^2\mid B=z],\qquad
\pi_c=B_*\pi=\Omega_c^2\mu_c.
\tag{12}
$$

On the sets of full measure where the denominator is positive, the isometry that embeds coarse raw wavefunctions into the fine raw space is

$$
(J\psi)(x)=\frac{\Omega(x)}{\Omega_c(Bx)}\psi(Bx).
\tag{13}
$$

Its norm is preserved by conditioning in (12). It maps $\Omega_c$ to $\Omega$, and its range projection is the raw representation of $P$. Thus its squared fibre weight is

$$
w(x)=\frac{\Omega(x)^2}{\mathbb E_\mu[\Omega^2\mid B](x)},
\qquad\mathbb E_\mu[w\mid B]=1.
\tag{14}
$$

This is an admissible weight in G4's [coarse-to-fine square-root comparison](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/refinement.md). In this vacuum-matched identification, setting $w=1$ is justified only when the fine vacuum density is already measurable in the coarse variables. G4's more general isometric comparison permits $w=1$ for compatible reference measures, but then its operator defect must also cover any vacuum mismatch. Replacing $\Omega_c$ by the vacuum of an independently chosen coarse regulator likewise needs justification; (12) defines the induced vacuum, not that independent model.

At finite regulator, the full ordinary midpoint density determines the normalized positive transfer power through its pointwise square root, so its leading eigenfunction determines $\Omega$. Proper-block midpoint marginals generally do not determine that leading eigenfunction or the conditional weight (14).

## 6. What remains to be supplied in the Wilson theory

For the positive direction, one must control the fine vacuum conditional expectation, the full fine compression $q_f$, and the coarse–fine coupling $c$, together with $q_c$, at a fixed physical time uniformly along the intended limits. A comparison to a separately specified coarse Wilson transfer needs its own matching bound.

For the requested disproof direction, one can instead seek a sequence with fine-state persistence approaching one and prove that its normalized spectral weight survives in the constructed continuum vacuum. Neither a vanishing bounded correlation score nor a scalar off-shell determinant instability supplies this sequence. The current notes identify the precise missing state-control claim; they leave that Yang–Mills estimate open.
