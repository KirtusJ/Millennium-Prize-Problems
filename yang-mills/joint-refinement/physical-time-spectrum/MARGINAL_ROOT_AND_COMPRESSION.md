# A four-state separation of midpoint marginals, compression, and the full gap

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director A4; GPT-6 Astra Pro; analytical supplement by the time/exterior reviewer and analytical review by root, 29 November 2026.

**Status:** exact finite-state counterexample to a spectral inference. It is not a Wilson model or a Yang–Mills disproof. Same-model-family internal review is not external certification.

## 1. The distinction

At one fixed positive physical time, the pointwise square root of the **full** ordinary periodic midpoint density determines a positive transfer operator up to a scalar. Its second-to-first singular-value ratio therefore determines the finite-regulator gap. This is the sound observation in G4's [refinement note at the reviewed immutable pin](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/refinement.md).

Three operations must nevertheless be distinguished:

1. Taking that square root before coarse graining.
2. Compressing the resulting operator through a vacuum-matched coarse isometry.
3. Taking the pointwise square root of the ordinary coarse midpoint marginal.

The example below has an exact, regulator-independent coarse midpoint law, equal to the midpoint law of a fixed fast two-state transfer. The actual fine gap closes. Even the two diagonal blocks of the vacuum-matched fine transfer remain bounded by one half; their coupling contains the slow state. The full-rank version also has a reversible continuous-time Markov logarithm.

## 2. Compatible references and the exact vacuum weight

Let the fine state space be

$$
X=\{(b,h):b,h\in\{-1,1\}\},
$$

with uniform reference probability measure $\mu$, and let $B(b,h)=b$. Its pushforward $\mu_c$ is uniform on $\{-1,1\}$. Fix

$$
\frac12\le r<1,\qquad
c^2=\frac{1+r^2}{4r},\qquad c>0,\qquad s=\sqrt{1-c^2}.
\tag{1}
$$

Here $1/2\le c^2\le5/8$, so $c,s$ are strictly positive. Define

$$
w(b,h)=1+c b h,\qquad
\pi=w\mu,\qquad \Omega=\sqrt w.
\tag{2}
$$

The density is strictly positive. Since $\mathbb E_\mu[w\mid b]=1$, both the coarse raw reference and the coarse vacuum measure are $\mu_c$. Moreover

$$
\mathbb E_\pi b=\mathbb E_\pi h=0,
\quad \mathbb E_\pi b^2=\mathbb E_\pi h^2=1,
\quad \mathbb E_\pi bh=c.
\tag{3}
$$

The induced coarse vacuum wavefunction is exactly $\Omega_c=1$. The canonical vacuum-matched isometry from $L^2(\mu_c)$ into $L^2(\mu)$ is therefore

$$
(Jf)(b,h)=\Omega(b,h)f(b).
\tag{4}
$$

Its squared fibre weight is precisely $w$, and $J1=\Omega$. No vacuum mismatch is being omitted.

## 3. A positive fine transfer with a closing gap

On $L^2(\mu)$ define the symmetric kernel

$$
T_r(x,y)=\Omega(x)\Omega(y)\,[1+r h(x)h(y)].
\tag{5}
$$

It is pointwise strictly positive. By (3), $\Omega$ and $\Omega h$ are orthonormal, and

$$
T_r=|\Omega\rangle\langle\Omega|
 +r|\Omega h\rangle\langle\Omega h|.
\tag{6}
$$

Its spectrum is $1,r,0,0$, with a unique positive vacuum. After multiplication by $\Omega$ identifies $L^2(\pi)$ with $L^2(\mu)$, the transfer becomes the reversible Markov operator

$$
K_r=\Pi_0+r\Pi_h,
\tag{7}
$$

where $\Pi_0$ and $\Pi_h$ project onto $1$ and $h$ in $L^2(\pi)$. Regard (5) as the transfer across a prescribed physical time $t>0$. Its nonzero excited transfer energy is $-t^{-1}\log r$, which tends to zero as $r\uparrow1$. Section 7 removes the two zero eigenvalues and supplies a genuine continuous-time Markov Hamiltonian.

## 4. The complete coarse midpoint law is fixed

The ordinary periodic midpoint density at circumference $2t$, relative to $\mu\otimes\mu$, is

$$
\begin{aligned}
p_r(x,y)
&=\frac{T_r(x,y)^2}{\operatorname{Tr}T_r^2}\\
&=w(x)w(y)\left[1+\frac{2r}{1+r^2}h(x)h(y)\right].
\end{aligned}
\tag{8}
$$

The one-endpoint marginal is exactly $w\mu=\pi$, since $\mathbb E_\pi h=0$. At a fixed coarse value $b$, uniform averaging over $h$ gives $\mathbb E_\mu[w\mid b]=1$ and $\mathbb E_\mu[wh\mid b]=cb$. Hence the **entire** coarse endpoint-pair density relative to $\mu_c\otimes\mu_c$ is

$$
p_{r,B}(b,b')
=1+\frac{2r c^2}{1+r^2}bb'
=1+\frac12bb'.
\tag{9}
$$

It is independent of $r$. This is a single coarse observable and an exact equality at the fixed physical lag $t$; no claim of equality at every lag is needed or made.

For a density $1+d bb'$ with $0<d<1$, the associated pointwise square-root operator, represented in normalized indicator coordinates of $L^2(\mu_c)$, is

$$
A_B=\frac12
\begin{pmatrix}
\sqrt{1+d}&\sqrt{1-d}\\
\sqrt{1-d}&\sqrt{1+d}
\end{pmatrix}.
\tag{10}
$$

Its eigenvalues are

$$
\alpha=\frac{\sqrt{1+d}+\sqrt{1-d}}2,
\qquad
\beta=\frac{\sqrt{1+d}-\sqrt{1-d}}2,
$$

so its second-to-first singular-value ratio is

$$
q_B=\frac\beta\alpha
=\frac{d}{1+\sqrt{1-d^2}}.
\tag{11}
$$

With $d=1/2$, this is the fixed number $2-\sqrt3<1$. In fact (9) is exactly the ordinary midpoint law of the genuine positive two-state transfer

$$
T_c=\Pi_0+(2-\sqrt3)\Pi_b,
\tag{12}
$$

because $2q_B/(1+q_B^2)=1/2$. Thus the misleading coarse law is itself a valid fast positive-transfer law, using the correct coarse reference and vacuum.

## 5. Vacuum-matched compression gives a third answer

From (3)–(6), $J^*\Omega=1$ and $J^*(\Omega h)=cb$. Consequently

$$
J^*T_rJ=\Pi_0+r c^2\Pi_b,
\qquad rc^2=\frac{1+r^2}{4}.
\tag{13}
$$

The three normalized spectral ratios are therefore

$$
\begin{array}{c|c}
\text{full fine square-root operator}&r\longrightarrow1\\
\text{vacuum-matched compression}&rc^2\longrightarrow1/2\\
\text{square root of the coarse midpoint marginal}&2-\sqrt3.
\end{array}
\tag{14}
$$

Compression and marginalization cannot be interchanged. Writing $A_f=\sqrt{p_r}=T_r/\sqrt{1+r^2}$, the first coarse construction is

$$
A_B(b,b')
=\sqrt{\mathbb E_{\mu(\cdot\mid b)\otimes\mu(\cdot\mid b')}[A_f(x,y)^2]},
\tag{15}
$$

whereas the compressed kernel is

$$
(J^*A_fJ)(b,b')
=\mathbb E_{\mu(\cdot\mid b)\otimes\mu(\cdot\mid b')}
 [\sqrt{w(x)}\,A_f(x,y)\sqrt{w(y)}].
\tag{16}
$$

Equation (15) is a conditional root mean square. Equation (16) is a conditional weighted mean. They are different even with the exact vacuum-matched weight. For comparison, forming a midpoint law from the compressed transfer (13) would give coefficient $2rc^2/(1+r^2c^4)$, not the actual marginal coefficient $2rc^2/(1+r^2)$ in (9).

## 6. Both diagonal blocks are fast; their coupling is not negligible

In the vacuum representation $L^2(\pi)$, let $P=\mathbb E_\pi[\cdot\mid b]$ and $Q=I-P$. Set

$$
u=b,\qquad v=\frac{h-cb}{s}.
\tag{17}
$$

These are orthonormal mean-zero vectors, with $Pu=u$, $Qv=v$, and $h=cu+sv$. On their span the mean-zero transfer is

$$
K_r=r
\begin{pmatrix}
c^2&cs\\cs&s^2
\end{pmatrix}.
\tag{18}
$$

It vanishes on the remaining one-dimensional mean-zero subspace. In the notation of the [vacuum-fibre criterion](VACUUM_FIBRE_CRITERION.md), the three block norms are exactly

$$
q_c=rc^2,\qquad q_f=rs^2,\qquad c_{\rm cross}=rcs.
\tag{19}
$$

Both $q_c$ and $q_f$ are at most $1/2$ for the family (1), and both tend to $1/2$. The cross norm also tends to $1/2$. The largest eigenvalue of the two-by-two bound is exactly $r$, and its determinant margin is

$$
(1-q_c)(1-q_f)-c_{\rm cross}^2=1-r.
\tag{20}
$$

This demonstrates a stronger limitation than hiding a slow eigenvector wholly inside $Q$: even uniform fast bounds on both diagonal compressions do not imply a uniform gap without a strict bound on their coupling. Here the coupling saturates precisely as the fine gap closes.

## 7. Removing zero transfer eigenvalues and constructing a Markov logarithm

Keep $1/2\le r<1$ and choose

$$
\epsilon=(1-r)^2.
\tag{21}
$$

Then $0<\epsilon\le r<1$ and, explicitly, $\epsilon^2\le r$. On $L^2(\pi)$ put

$$
K_{r,\epsilon}
=\Pi_0+r\Pi_h+\epsilon(I-\Pi_0-\Pi_h).
\tag{22}
$$

Its spectrum is $1,r,\epsilon,\epsilon$. Its transition density relative to $\pi$ is

$$
\epsilon\frac{\mathbf1_{x=y}}{\pi(y)}
 +(1-\epsilon)+(r-\epsilon)h(x)h(y).
\tag{23}
$$

For opposite $h$ values the off-diagonal entry is $1-r>0$; for equal $h$ values it is $1+r-2\epsilon>0$. Diagonal entries are also positive. The unique vacuum and its exact coarse weight remain unchanged.

There is also a reversible continuous-time Markov logarithm. For the prescribed physical lag $t$, define

$$
a=-\frac{\log r}{t},\qquad b_0=-\frac{\log\epsilon}{t},\qquad
H=b_0(I-\Pi_0)+(a-b_0)\Pi_h.
\tag{24}
$$

Then $H$ is self-adjoint and nonnegative, $H1=0$, and $e^{-tH}=K_{r,\epsilon}$. For distinct states, its kernel density relative to $\pi$ is

$$
H(x,y)=
\begin{cases}
t^{-1}\log(\epsilon^2/r),&h(x)=h(y),\\
t^{-1}\log r,&h(x)=-h(y).
\end{cases}
\tag{25}
$$

Thus its off-diagonal entries are nonpositive under the **explicit condition $\epsilon^2\le r$**, and $-H$ is a continuous-time Markov generator. This condition is satisfied by (21) in the stated range. Since also $\epsilon\le r$, its gap is exactly $a=-t^{-1}\log r\to0$.

Returning to raw $L^2(\mu)$ by multiplication by $\Omega$, write the transfer as $T_{r,\epsilon}$. Unitary invariance gives

$$
\|T_{r,\epsilon}-T_r\|_{\rm HS}=\sqrt2\,\epsilon.
\tag{26}
$$

Both Hilbert–Schmidt norms are at least one. Since both kernels are pointwise positive, their normalized kernels are the pointwise roots of their ordinary midpoint densities. Therefore, with $H^2(p,q)=\int(\sqrt p-\sqrt q)^2$,

$$
H(p_{r,\epsilon},p_r)
\le2\sqrt2\,\epsilon.
\tag{27}
$$

Total variation is bounded by this Hellinger distance and contracts under marginalization. The full-rank model's coarse midpoint law is consequently within $2\sqrt2(1-r)^2$ in total variation of the fixed law (9). Hellinger distance itself also contracts under marginalization, so the coarse square-root operator remains within the same Hilbert–Schmidt bound of (10); its singular ratio stays $2-\sqrt3+O(\epsilon)$.

On $\operatorname{span}(u,v)$ the mean-zero block is now

$$
\epsilon I+(r-\epsilon)
\begin{pmatrix}c^2&cs\\cs&s^2\end{pmatrix}.
\tag{28}
$$

Its two eigenvalues are $r,\epsilon$. The exact two-block determinant margin is $(1-r)(1-\epsilon)$, and all three norms in (19) still tend to $1/2$. Thus the same obstruction survives with no zero transfer spectrum and with a genuine Markov Hamiltonian.

## 8. Scope

These are exact finite-state analytical comparisons. The raw reference, induced vacuum, fibre weight, ordinary thermal normalization, and coarse law have all been specified. The examples refute replacing a full fine-state estimate by either a coarse midpoint spectral ratio or separate diagonal-block bounds. They do not refute G4's full-operator comparison, which would detect the missing coupling and conditional information.

The parameters and vacuum measure vary with $r$, and the full-rank construction develops large fast rates. There is no Wilson action, relativistic continuum construction, or sequence of surviving local Yang–Mills states here. A continuum disproof still needs that additional state correspondence. No numerical calculation, scientific program, controls, arrays, formal build, or Qwen research prompt was used in this derivation.
