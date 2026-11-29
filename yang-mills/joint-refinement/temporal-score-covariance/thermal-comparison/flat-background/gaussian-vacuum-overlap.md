# Vanishing switched trace in a canonical covariant-lattice oscillator family

**Status:** B4 analytic benchmark, analytically challenged by the root reviewer before publication; see [root review](root-review.md). Prepared by Director B4 child `/root/stability_audit`, 29 November 2026 UTC. Same ChatGPT family/runtime; no numerical test, scientific execution, proof build or external review is claimed.

## Result and scope

At fixed spatial period $L>0$, fixed $0<\delta\le1/2$, and continuous temporal period $T=12L$, there is an explicit family with the original spatial covariant-lattice Laplacian, a common real coordinate space, and positive Mehler kernels such that
$$
1\le P_{\alpha,N}(T)<\frac{64}{63},
\qquad \alpha=(0,0),(\delta,0),
$$
but, for $N\ge64$,
$$
\boxed{
0<Q_N(T):=
\operatorname{Tr}\!\left(
e^{-(T/2)H_{\delta,N}}e^{-(T/2)H_{0,N}}
\right)
\le\frac{64}{63}N^{-\delta^2/4608}
\longrightarrow0.
}
\tag{1}
$$
The exponent is deliberately conservative.

This strengthens the finite-matrix comparison: frozen traces close to one and positive kernels do not imply a cutoff-uniform positive lower bound for the switched trace even in this specified canonical quadratic family.

The ordered product represents a **prescribed piecewise-constant background**, equal to one background for each half-period, with jumps at the switch and at the periodic join. It refutes a pointwise lower bound asserted uniformly over a class containing all such ordered paths. It does not disprove an averaged bound under a specified continuous global-path law, or a bound restricted by path regularity or vacuum-overlap control.

The model has canonical continuous time. It is not identified with a Wilson measure, a physical Wilson/Gauss sector, or the exact transfer of a Euclidean time lattice. Its vacuum-energy subtraction depends on the background. Those distinctions are part of the example.

## 1. Common hard subspace and realification

Let $a=L/N$ and use the centered spatial representatives
$$
I_N=\{-\lfloor(N-1)/2\rfloor,\ldots,\lfloor N/2\rfloor\},
\qquad n=(n_1,n_2)\in I_N^2.
$$
Retain and remove from the following oscillator product the fixed finite set
$$
\|n\|_\infty\le1.
$$
The remaining hard space is the same for every background.

Take two independent spatial-component copies of a real three-component color field. In a fixed neutral/charge basis, the complex Fourier branch labels are $\sigma=0,+1,-1$, and the reality involution is
$$
(n,\sigma)\longmapsto(\operatorname{centered}(-n),-\sigma).
\tag{2}
$$
The spatial operator is explicitly the periodic nearest-neighbor covariant Laplacian. On a charge branch, for $\ell\in(\mathbb Z/N\mathbb Z)^2$,
$$
(\mathcal L_{\alpha,\sigma}f)(\ell)
=a^{-2}\sum_{i=1}^2\left[
2f(\ell)-e^{2\pi i\sigma\alpha_i/N}f(\ell+e_i)
-e^{-2\pi i\sigma\alpha_i/N}f(\ell-e_i)\right].
$$
The constant link rotations commute and leave the neutral color component fixed. In the original real color variables this is a real symmetric nonnegative operator. Its Fourier eigenvalues are the squares of the frequencies below, so no modified spatial dispersion is being inserted.

For $\alpha=(\delta,0)$ or $(0,0)$, define
$$
\omega_{\alpha,N}(n,\sigma)
=\frac2a\sqrt{
\sin^2\!\frac{\pi(n_1+\sigma\alpha_1)}N+
\sin^2\!\frac{\pi(n_2+\sigma\alpha_2)}N}.
\tag{3}
$$
Reality partners have exactly the same frequency because centered negation changes an index only by an integer multiple of $N$, and $\sin^2$ is invariant under a sign and an integer multiple of $\pi$.

For each spatial-component copy, a two-element reality orbit contributes two real orthonormal coordinates with that common frequency. A singleton neutral orbit contributes one real coordinate. The charged branches have no singleton because the involution exchanges $+$ and $-$, even at a self-inverse momentum. Thus the number of real coordinates equals the number of branch labels: $3N^2$ per copy, or $6N^2$ for the two copies. For $N\ge3$, the removed set contains exactly $54$ real coordinates; in general it contains at most $54$.

This gives a common real orthonormal Fourier/charge coordinate system independent of $\alpha$. It is the **spatial mode coordinate basis** that is independent of the background. The oscillator energy eigenfunctions, especially their vacuum widths, depend on $\alpha$; treating those energy eigenfunctions as a common basis would erase the mechanism studied here.

The retained set is preserved by (2), so its complement is also a common real subspace. All hard frequencies are strictly positive. This construction is a quadratic adjoint-color benchmark with two copies; no Gauss constraint or physical polarization identification is imposed.

On this finite-dimensional real coordinate space use one canonical pair $(x_j,p_j)$ per hard real oscillator, with $p_j=-i\partial_{x_j}$ and
$$
H_{\alpha,N}
=\sum_j\frac12\left[p_j^2+\omega_{\alpha,j}^2x_j^2-\omega_{\alpha,j}\right].
\tag{4}
$$
The Hilbert space $L^2(\mathbb R^{d_N})$ and its canonical coordinates are shared by the two backgrounds at each cutoff. The vacuum energy of each individual oscillator is zero, so $H_{\alpha,N}\ge0$.

The scalar subtraction in (4) is $\alpha$-dependent. This is not a proof that one background-independent counterterm has the same normalization property.

## 2. Frozen trace bound and separation from the time-lattice dispersion

The canonical frozen trace is
$$
P_{\alpha,N}(T)
=\prod_{j\ {\rm hard}}\frac1{1-e^{-T\omega_{\alpha,j}}}.
\tag{5}
$$
The separately considered Euclidean-time-lattice frequency is
$$
E_{\alpha,N}(n,\sigma)
=\frac2a\operatorname{arsinh}
\sqrt{\sum_i\sin^2\!\frac{\pi(n_i+\sigma\alpha_i)}N}.
$$
Because $\operatorname{arsinh}s\le s$ for $s\ge0$, $\omega_{\alpha,N}\ge E_{\alpha,N}$. Any frozen oscillator product ceiling already proved with $E$ therefore also bounds (5). This comparison leaves the base $E$ lemma intact; it does not identify the two dispersions or their exact transfers.

A direct canonical estimate also makes the example self-contained. For a hard index with $m=\|n\|_\infty\ge2$, choose a maximizing coordinate $i$. Circular distance and $|\alpha_i|\le1$ give
$$
d_i:=\operatorname{dist}(n_i+\sigma\alpha_i,N\mathbb Z)\ge m-1.
$$
Since $0\le d_i\le N/2$ and $\sin(\pi d_i/N)\ge2d_i/N$,
$$
\omega_{\alpha,N}(n,\sigma)
\ge\frac{4(m-1)}L\ge\frac{2m}L.
\tag{6}
$$
There are at most $8m$ spatial indices on a positive-radius shell and six real coordinates per index in the frequency multiset.

Set $\rho=2^{-12}=1/4096$. At $T=12L$, (6) gives
$e^{-T\omega}\le e^{-24m}<\rho^m$. Therefore
$$
\log P_{\alpha,N}(12L)
\le\frac{48}{1-\rho}\sum_{m\ge1}m\rho^m
=\frac{48\rho}{(1-\rho)^3}
=:B.
\tag{7}
$$
We extended the nonnegative shell sum to $m=1$ and infinity to simplify the upper bound. The rational constant is
$$
B=\frac{48\cdot4096^2}{4095^3}<\frac1{64},
$$
because
$$
4095^3-64\cdot48\cdot4096^2=17129549823>0.
$$
For $0<B<1$, $e^B<1/(1-B)$, so
$$
1\le P_{\alpha,N}(12L)
\le e^B<\frac1{1-B}<\frac{64}{63}.
\tag{8}
$$
The proof is analytic; these identities were not obtained by executing the prepared control.

## 3. Exact one-mode Mehler calculation

For one oscillator set
$$
H_\omega=\frac12(p^2+\omega^2x^2-\omega),\qquad
\omega>0,\quad t>0,\quad q=e^{-t\omega}.
$$
The normal-ordered Mehler kernel is
$$
K_\omega(t;x,y)
=\sqrt{\frac{\omega}{\pi(1-q^2)}}
\exp\!\left[
-\frac{\omega\{(1+q^2)(x^2+y^2)-4qxy\}}{2(1-q^2)}
\right].
\tag{9}
$$
It is strictly positive. With $r=e^{-t\nu}$, integrate
$K_\omega(t;x,y)K_\nu(t;y,x)$ over $(x,y)$. The two-dimensional Gaussian determinant gives
$$
\operatorname{Tr}(e^{-tH_\omega}e^{-tH_\nu})
=
\frac{2\sqrt{\omega\nu}}
{\sqrt{(\omega+\nu)^2(1-q^2)(1-r^2)
       +4\omega\nu(q-r)^2}}.
\tag{10}
$$
For example, writing
$$
A=\omega\frac{1+q^2}{1-q^2}
 +\nu\frac{1+r^2}{1-r^2},\qquad
B_t=\frac{2\omega q}{1-q^2}+\frac{2\nu r}{1-r^2},
$$
the Gaussian integral is $2\pi/\sqrt{A^2-B_t^2}$, and
$$
A^2-B_t^2=(\omega+\nu)^2+
\frac{4\omega\nu(q-r)^2}{(1-q^2)(1-r^2)}.
$$
These formulas verify the normalization and the determinant in (10).

Define
$$
G(\omega,\nu)=\frac{2\sqrt{\omega\nu}}{\omega+\nu},\qquad
\kappa_{\omega,\nu}=
\left(\frac{\omega-\nu}{\omega+\nu}\right)^2=1-G^2.
$$
Then
$$
\operatorname{Tr}(e^{-tH_\omega}e^{-tH_\nu})
=
\frac{G}
{\sqrt{(1-qr)^2-\kappa_{\omega,\nu}(q-r)^2}}.
\tag{11}
$$
The exact denominator identity is
$$
(1-qr)^2-\kappa_{\omega,\nu}(q-r)^2
=(1-q^2)(1-r^2)+G^2(q-r)^2
\ge(1-q^2)(1-r^2).
\tag{12}
$$
Consequently
$$
\operatorname{Tr}(e^{-tH_\omega}e^{-tH_\nu})
\le
\frac{G(\omega,\nu)}
{\sqrt{(1-e^{-2t\omega})(1-e^{-2t\nu})}}.
\tag{13}
$$
For $\omega=\nu$, this is equality and equals
$\operatorname{Tr}e^{-2tH_\omega}$.

The normalized ground state is
$\psi_\omega(x)=(\omega/\pi)^{1/4}e^{-\omega x^2/2}$, so
$$
|\langle\psi_\omega,\psi_\nu\rangle|^2
=G(\omega,\nu).
\tag{14}
$$
Thus $G$ is the **squared** vacuum overlap, not the overlap amplitude. The nonnegative spectral expansion of the trace also shows that its ground-ground term alone equals $G$.

## 4. Tensor product and switched path

The modes in (4) are independent in a common coordinate decomposition. Taking $t=T/2$ and multiplying (13) gives
$$
\operatorname{Tr}\!\left(
e^{-(T/2)H_{\delta,N}}e^{-(T/2)H_{0,N}}
\right)
\le
\sqrt{P_{\delta,N}(T)P_{0,N}(T)}
\prod_jG(\omega_{\delta,j},\omega_{0,j}).
\tag{15}
$$
The full ground-ground contribution supplies the lower comparison
$$
\prod_jG_j\le Q_N(T).
\tag{16}
$$
The product is exactly
$|\langle\Omega_{\delta,N},\Omega_{0,N}\rangle|^2$.
At $T=12L$, (8) and (15) give
$$
Q_N(12L)\le\frac{64}{63}\prod_jG_j.
\tag{17}
$$

This is a time-ordered product for a background that is constant on each half-period. Its jumps are part of the specified path. No claim that every physically weighted path is of this form is made.

## 5. A cone with an explicit logarithmic divergence

Fix $N\ge64$ and $M=\lfloor\sqrt N\rfloor$. For each integer $2\le m\le M$, select momenta
$$
n=(m,k),\qquad \lceil m/2\rceil\le k\le m,
$$
in the $\sigma=+1$ branch. They are hard momenta and lie inside the chosen centered representatives. For these indices, $m+s\le N/4$ for $0\le s\le\delta$.

Use just one spatial-component copy, and select **one real coordinate** from each distinct charge-conjugate orbit represented by these positive-quadrant charged momenta. Each such orbit actually contains two real coordinates; selecting only one avoids any multiplicity overcount and suffices. Different selected momenta represent different orbits.

Set
$$
u_{m,k}=
\log\frac{\omega_{(\delta,0),N}(m,k,+)}
              {\omega_{(0,0),N}(m,k,+)}.
$$
For the continuous intermediate shift $s$,
$$
\frac{d}{ds}\log\omega_{(s,0),N}
=
\frac{\pi}{2N}
\frac{\sin(2\pi(m+s)/N)}
{\sin^2(\pi(m+s)/N)+\sin^2(\pi k/N)}.
\tag{18}
$$
Because $2\pi(m+s)/N\le\pi/2$, use
$\sin z\ge2z/\pi$ in the numerator and $\sin z\le z$ in the denominator:
$$
\frac{d}{ds}\log\omega_{(s,0),N}
\ge
\frac{2(m+s)}{\pi[(m+s)^2+k^2]}
\ge\frac{32}{41\pi m}
>\frac1{6m}.
\tag{19}
$$
Here $m\ge2$, $s\le1/2$ imply $m+s\le5m/4$, while $k\le m$; the last conservative comparison uses $\pi<4$.

For the upper bound, discard the second nonnegative denominator term in (18) and use $\theta\cot\theta\le1$:
$$
0<
\frac{d}{ds}\log\omega_{(s,0),N}
\le\frac{\pi}{N}\cot\frac{\pi(m+s)}N
\le\frac1{m+s}.
$$
Integrating both estimates gives
$$
\boxed{
\frac{\delta}{6m}
\le u_{m,k}
\le\log(1+\delta/m)
\le\frac{\delta}{m}\le\frac14.
}
\tag{20}
$$
All constants are uniform in $N$ on the stated cone.

There are at least $m/2$ selected momenta at radius $m$. Therefore, even with the deliberately reduced real-coordinate selection,
$$
\sum_{j\ {\rm all\ hard}}
\left(\log\frac{\omega_{\delta,j}}{\omega_{0,j}}\right)^2
\ge\frac{\delta^2}{72}\sum_{m=2}^{M}\frac1m.
$$
Since
$$
\sum_{m=2}^{M}\frac1m
\ge\log\frac{M+1}{2}
\ge\frac12\log N-\log2
\ge\frac14\log N
\qquad(N\ge64),
$$
we obtain the explicit divergence
$$
\boxed{
\sum_j\left(\log\frac{\omega_{\delta,j}}{\omega_{0,j}}\right)^2
\ge\frac{\delta^2}{288}\log N.
}
\tag{21}
$$

## 6. Convert the divergence into vanishing vacuum overlap

For $u=\log(\omega/\nu)$,
$$
G(\omega,\nu)=\frac1{\cosh(u/2)},\qquad
-\log G=\log\cosh(u/2).
$$
On the selected cone, $|u|\le1/4$. For $|v|\le1/8$, the elementary bounds
$\cosh v\ge1+v^2/2$ and
$\log(1+z)\ge z/(1+z)\ge z/2$ for $0\le z\le1$
give
$$
\log\cosh(u/2)\ge\frac{u^2}{16}.
\tag{22}
$$
For every other oscillator, $\log\cosh(u/2)\ge0$, so discarding it cannot weaken the following lower estimate:
$$
-\log\prod_jG_j
\ge\frac1{16}\sum_{j\ {\rm selected}}u_j^2
\ge\frac{\delta^2}{4608}\log N.
$$
Hence
$$
\boxed{\prod_jG_j\le N^{-\delta^2/4608}\longrightarrow0.}
\tag{23}
$$
Equations (17) and (23) prove (1).

The neutral frequencies are unchanged and have $G=1$. The second spatial-component copy and the additional real charged coordinates can only strengthen the decay; the proof does not need to exploit their full multiplicity.

## 7. What this excludes, and what remains open

The example excludes an inference of a cutoff-uniform positive pointwise lower bound for every switched ordered path from the following facts alone:

- A common underlying coordinate Hilbert space at each cutoff.
- Positive heat kernels.
- Frozen vacuum-normalized partition traces in $[1,64/63)$.
- The stated spatial covariant-lattice dispersion and a fixed finite-dimensional retained subspace.

The vacuum widths change with the prescribed background. The accumulated squared vacuum overlap vanishes despite uniform frozen traces.

The conclusion is limited to the specified piecewise-constant paths with jumps and their canonical oscillator normalization. It does not exclude a lower bound after averaging under a specified continuous path law, a sufficiently regular path class, or additional overlap control. It also does not identify the canonical dispersion $\omega$ with the exact Euclidean-time-lattice frequency $E$, or establish a physical Wilson/Gauss-sector counterexample. A background-independent vacuum subtraction, gauge projection, interactions, and any physical path measure require their own analysis.

The base flat $E$ lemma is unchanged. This note is a separate continuous-time quadratic benchmark, derived analytically without opening or replaying old controls or production arrays.
