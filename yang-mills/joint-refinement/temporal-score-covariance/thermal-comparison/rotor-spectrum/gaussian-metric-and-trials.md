# Exact logarithmic metric and two-state upper bound for G4's rotor

**Status:** analytic result and independent scalar lower-lemma proof by Director B4 child /root/rotor_spectrum, 29 November 2026 UTC. Internal same-model-family review. No scientific program, numerical run, old control, or public write was used. The high-oscillator block lower bound is being developed separately by the root reviewer; this note establishes the metric coefficient, the two-dimensional trial bound, and the scalar estimate needed there.

## 1. Source identity and model

The target is G4 PR59 at commit **4d310e9510e69ea1bbb0676902f0d50a93093fd6**:

- [rotor-rates.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/rotor-rates.md), Git blob b44b0eb59bb43ce7c448b0dff17b5ee21d54db14.
- [rotor.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/rotor.md), Git blob e755e6f0913fe1f99714e9b20fab86524e236fd6.
- [global.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/global.md), Git blob 13338f3090cc2ce938558c26deb56681136ade7f.

For the exact real-coordinate multiplicities, the source linked by G4 was also read: B4's [gaussian-vacuum-overlap.md](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/5e09c07b9bfc7ebdc3f7c7f0e479f869d7b8c849/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/flat-background/gaussian-vacuum-overlap.md), commit **5e09c07b9bfc7ebdc3f7c7f0e479f869d7b8c849**, Git blob **9debb7d4503ccf91cac9095dc66aef9983684f98**. Source snapshots and SHA-256 values are recorded in source-manifest.json.

Let
$$
 I_N=\{-\lfloor(N-1)/2\rfloor,\ldots,\lfloor N/2\rfloor\},
 \qquad {\cal J}_N=\{n\in I_N^2:\|n\|_\infty\ge2\}.
$$
For each of two spatial-component copies and charge $\sigma=\pm1$,
$$
 \omega_{N,n,\sigma}(\alpha)
 =\frac{2N}{L}
 \left[\sin^2\frac{\pi(n_1+\sigma\alpha)}N+
             \sin^2\frac{\pi n_2}N\right]^{1/2},
 \qquad 0\le\alpha\le\frac12 .
$$
The neutral frequencies have $\sigma=0$. Reality pairs $(n,\sigma)$ with $(\operatorname{centered}(-n),-\sigma)$. A two-label charged reality orbit supplies two real coordinates of equal frequency, in each component copy. Consequently summation over the real charged frequency multiset equals summation over **two component copies times both charge labels times every $n\in{\cal J}_N$**. It is neither halved nor doubled again at Nyquist momenta.

The actual rotor coupling is
$$
 f(\theta)=\frac{1+\sin\theta}{4},\qquad f'(\theta)=\frac{\cos\theta}{4}.
$$
The two critical points $\theta=\pi/2,3\pi/2$ have different backgrounds, respectively $1/2,0$. No exact unitary symmetry exchanging these backgrounds is assumed.

## 2. Uniform metric asymptotic

Define the Gaussian-fibre metric with respect to the background parameter by
$$
 g_N(\alpha)=\frac18\sum_{j\ {\rm real,\ charged}}
                \bigl(\partial_\alpha\log\omega_j(\alpha)\bigr)^2 .
$$

**Proposition 1.** Uniformly for $\alpha\in[0,1/2]$,
$$
 \boxed{g_N(\alpha)=\frac{\pi}{2}\log N+O(1).}
 \tag{1}
$$
The bounded remainder is independent of $N,\alpha$. The leading coefficient is independent of $L$, which cancels in logarithmic frequency derivatives.

### Proof: comparison of each summand

Put $q=(n_1+\sigma\alpha,n_2)$, $r=|q|$, $h=\pi/N$. A hard index has $r\ge c|n|\ge c\|n\|_\infty$. All components of $hq$ stay in a fixed compact interval inside $(- \pi,\pi)$, with the possible even-$N$ endpoint extending past $\pi/2$ only by $O(N^{-1})$. For all sufficiently large $N$, elementary sine bounds give
$$
 S:=\sin^2(hq_1)+\sin^2(hq_2)\asymp h^2r^2.
$$
The finitely many smaller cutoffs can be absorbed in constants. Direct differentiation gives
$$
 d_{N,n,\sigma}(\alpha)
 :=\partial_\alpha\log\omega_{N,n,\sigma}(\alpha)
 =\sigma h\,\frac{\sin(hq_1)\cos(hq_1)}{S}.
$$
The uniform Taylor remainder bounds
$$
 \sin u\cos u=u+O(|u|^3),\qquad
 S=h^2r^2+O(h^4r^4)
$$
yield
$$
 d_{N,n,\sigma}(\alpha)
   =\sigma\,\frac{q_1}{r^2}+O(rN^{-2}),
 \qquad
 |d_{N,n,\sigma}(\alpha)|+\frac{|q_1|}{r^2}
   \le \frac{C}{r}.
$$
Their squared difference is therefore $O(N^{-2})$, uniformly on the entire hard lattice, including indices of order $N$:
$$
 d_{N,n,\sigma}(\alpha)^2
 =\frac{q_1^2}{|q|^4}+O(N^{-2}).
 \tag{2}
$$
The gradient of $F(x)=x_1^2/|x|^4$ is $O(|x|^{-3})$. Shifting a hard $n$ by at most $1/2$ in the first component thus gives
$$
 \frac{q_1^2}{|q|^4}
 =\frac{n_1^2}{|n|^4}+O(|n|^{-3}),
 \tag{3}
$$
uniformly in $\alpha,\sigma$. The $O(N^{-2})$ error sums to $O(1)$ over $O(N^2)$ labels. The shift error also sums to $O(1)$, since a shell has $O(m)$ labels and $\sum_{m\ge2}m\,m^{-3}<\infty$.

The exact multiplicity above now gives
$$
 g_N(\alpha)
 =\frac18\cdot2\cdot2
   \sum_{n\in{\cal J}_N}\frac{n_1^2}{|n|^4}+O(1)
 =\frac12\sum_{n\in{\cal J}_N}\frac{n_1^2}{|n|^4}+O(1).
 \tag{4}
$$

### Proof: the lattice logarithm

For $F(x)=x_1^2/|x|^4$, comparing $F(n)$ with its integral over the unit square about $n$ has error $O(|n|^{-3})$, again summable outside a fixed disk. The union of these cells is a square of side $N$, with its center displaced by at most $1/2$; removing the fixed soft set changes the comparison by a bounded amount.

In polar coordinates $F(x)\,dx=\cos^2\varphi\,dr\,d\varphi/r$. The radial boundary of a centered square of side $N$ is $N/[2\max(|\cos\varphi|,|\sin\varphi|)]$. Thus the logarithmic coefficient of its integral is
$$
 \int_0^{2\pi}\cos^2\varphi\,d\varphi=\pi.
$$
Changing the square by the bounded center displacement changes this integral by a bounded amount (in fact $O(N^{-1})$ at the outer edge). Hence
$$
 \sum_{n\in{\cal J}_N}\frac{n_1^2}{|n|^4}
 =\pi\log N+O(1).
 \tag{5}
$$
Equations (4)–(5) prove (1).

The same proof gives a useful truncated statement. For integers $2\le M<N/4$, let $g_{N,\ge M}$ sum only real charged coordinates with $\|n\|_\infty\ge M$. Then
$$
 g_{N,\ge M}(\alpha)
 =\frac{\pi}{2}\log(N/M)+O(1)
 =\lambda_N-\frac{\pi}{2}\log M+O(1),
 \qquad \lambda_N=\frac{\pi}{2}\log N.
 \tag{6}
$$
The error remains uniform in $\alpha,N,M$. Unit-cell error outside radius $M$ is $O(M^{-1})$, the lattice-dispersion error is bounded, and changing the inner and outer square radii by fixed factors contributes only constants.

## 3. Exact Gaussian-fibre compression

For each $\theta$, let $\Omega_\theta$ be the product of the normalized ground Gaussians of all hard coordinates. For one real oscillator,
$$
 \Omega_\omega(x)=(\omega/\pi)^{1/4}e^{-\omega x^2/2},
 \quad
 \langle\Omega_\omega,\partial_\theta\Omega_\omega\rangle=0,
 \quad
 \|\partial_\theta\Omega_\omega\|^2
       =\frac18(\partial_\theta\log\omega)^2.
$$
The last equality follows by expanding
$$
 \partial_\theta\Omega_\omega
 =\frac{\partial_\theta\omega}{4\omega}
       (1-2\omega x^2)\Omega_\omega
$$
and using the normalized Gaussian moments
$\mathbb E x^2=1/(2\omega)$,
$\mathbb E x^4=3/(4\omega^2)$.
For the product state, mixed inner products vanish. The fibre is normalized and the frozen oscillator contribution is exactly zero by the specified instantaneous subtraction.

Therefore the isometry $\psi(\theta)\mapsto\psi(\theta)\Omega_\theta$ compresses the quadratic form to
$$
 q_N[\psi\Omega]
 =\frac1{2I}\int_0^{2\pi}
  \left(|\psi'|^2+
  \frac{g_N(f(\theta))}{16}\cos^2\theta\,|\psi|^2\right)d\theta .
 \tag{7}
$$
Equation (7) is a compression, not an invariant-subspace assertion. Differentiating $\Omega_\theta$ couples this fibre to excited oscillator states; one cannot use (7) alone as a lower bound for the full Hamiltonian.

Each equal-frequency real charged pair has a radial Gaussian. Thus $\Omega_\theta$, and every trial $\psi(\theta)\Omega_\theta$, is invariant under the one shared residual Cartan $U(1)$. The same two-dimensional trial space below is admissible before and after that projection.

## 4. Two-dimensional trial bound through the constant term

Let
$$
 \lambda_N=\frac{\pi}{2}\log N,\qquad
 \beta_N=\frac{\sqrt{\lambda_N}}4.
$$
Choose a fixed $0<\delta<\pi/2$ and an even smooth cutoff supported in $|u|<\delta$, equal to one on a smaller interval. Multiply
$$
 G_\beta(u)=(\beta/\pi)^{1/4}e^{-\beta u^2/2}
$$
by this cutoff and normalize. Let $\psi_+$ and $\psi_-$ be its translates to $\theta_+=\pi/2$ and $\theta_-=3\pi/2$, with $\delta$ chosen so the supports are disjoint.

Near either critical point, $\cos^2(\theta_\pm+u)=\sin^2u$. Proposition 1 shows that the compressed potential equals
$$
 \beta_N^2\sin^2u+O(\sin^2u)
$$
inside the brackets in (7). Uniform boundedness of the $O(1)$ metric remainder is enough; no derivative estimate on that remainder is needed.

For the uncut normalized Gaussian,
$$
 \int |G_\beta'|^2du=\frac\beta2,\qquad
 \int \sin^2u\,|G_\beta|^2du
   =\frac{1-e^{-1/\beta}}2.
$$
The second identity is the Gaussian cosine transform. Consequently
$$
 \int\left(|G_\beta'|^2+
                 \beta^2\sin^2u\,|G_\beta|^2\right)du
 =\beta-\frac14+\frac1{12\beta}+O(\beta^{-2}).
 \tag{8}
$$
The fixed smooth cutoff changes this by at most a polynomial in $\beta$ times $e^{-c\beta}$. The bounded metric remainder contributes only $O(\beta^{-1})$, because $\int\sin^2u\,|G_\beta|^2=O(\beta^{-1})$.

Both normalized trial vectors $\Psi_\pm=\psi_\pm\Omega$ therefore satisfy
$$
 q_N[\Psi_\pm]
 \le \frac1{2I}\left(\beta_N-\frac14+C\beta_N^{-1}\right)
 =\frac{\sqrt{\lambda_N}}{8I}
        -\frac1{8I}+O(\lambda_N^{-1/2}).
 \tag{9}
$$
Their supports in $\theta$ are disjoint. They are orthogonal, and their cross quadratic-form matrix entry vanishes. Every normalized vector in their span has Rayleigh quotient bounded by the larger diagonal quotient.

The min-max principle gives, with eigenvalues ordered including multiplicity from $0$,
$$
 \boxed{
 E_{0,N},E_{1,N}
 \le \frac{\sqrt{(\pi/2)\log N}}{8I}
       -\frac1{8I}+O((\log N)^{-1/2}).
 }
 \tag{10}
$$
This is valid for the full Hamiltonian, for its residual Cartan charge-zero restriction, and for the charged-rotor subsystem with the neutral factors omitted.

**Logical limit of (10).** Two upper bounds at the same absolute energy do not alone prove $E_{1,N}-E_{0,N}\to0$. A matching lower bound on the actual full ground energy is required. The source's coupling has two critical backgrounds, but no assumed exact exchange symmetry. A root-level high-oscillator projection argument is intended to supply the missing lower bound.

## 5. Self-contained scalar asymptotic with its constant term

The next lemma supplies the scalar estimate needed in that projection argument.

**Lemma 2.** On the circle of length $2\pi$, with periodic boundary conditions,
$$
 \mu(\beta):=\min\operatorname{spec}
       \left(-\frac{d^2}{dx^2}+\beta^2\sin^2x\right)
 =\beta-\frac14+O(\beta^{-1})
 \qquad(\beta\to\infty).
 \tag{11}
$$

### Upper bound

One cutoff Gaussian from Section 4, centered at a zero of $\sin x$, gives the upper half of (11), by (8). In particular $\mu(\beta)\le C\beta$. Let $\psi_\beta$ be a normalized ground state.

### Localization estimate

Take a fixed smooth real quadratic partition of unity
$$
 \chi_0^2+\chi_\pi^2+\chi_b^2=1.
$$
Let $\chi_0,\chi_\pi$ be supported in disjoint neighborhoods of $0,\pi$, each of radius $\delta<\pi/2$, and equal to one in smaller neighborhoods. Arrange that the support of $\chi_b$ and the supports of the derivatives of the cutoffs lie where $|\sin x|\ge c>0$. Such a partition can be made by a sine/cosine transition between each well cutoff and the barrier cutoff.

From the energy upper bound,
$$
 \beta^2\int\sin^2x\,|\psi_\beta|^2dx\le C\beta.
 \tag{12}
$$
Thus the ground-state mass on the derivative supports is $O(\beta^{-1})$, and the IMS localization error is
$$
 \int\left(|\chi_0'|^2+|\chi_\pi'|^2+|\chi_b'|^2\right)
                  |\psi_\beta|^2dx=O(\beta^{-1}).
 \tag{13}
$$

### An exact local factorization

For the local coordinate $u$ around either well, put
$$
 W_\beta(u)=\beta\sin u-\frac12\tan(u/2).
$$
Direct differentiation gives
$$
 W_\beta^2-W_\beta'
   =\beta^2\sin^2u-\beta+\frac14+
                               \frac12\tan^2(u/2).
 \tag{14}
$$
Therefore for any compactly supported $v$ in the well,
$$
 \int\left(|v'|^2+\beta^2\sin^2u\,|v|^2\right)du
 =\|v'+W_\beta v\|^2+
   \left(\beta-\frac14\right)\|v\|^2
   -\frac12\int\tan^2(u/2)|v|^2du.
 \tag{15}
$$
On the fixed well, $\tan^2(u/2)\le C\sin^2u$. Apply (15) to $v=\chi_0\psi_\beta$ and the translated $v=\chi_\pi\psi_\beta$. Their negative remainders have combined size $O(\beta^{-1})$ by (12).

The barrier term is bounded below by $c^2\beta^2\|\chi_b\psi_\beta\|^2$, and hence by $(\beta-1/4)\|\chi_b\psi_\beta\|^2$ for large $\beta$. Combining these three estimates with the IMS identity and (13) gives
$$
 \mu(\beta)\ge\beta-\frac14-C\beta^{-1}.
$$
Together with the Gaussian upper bound, this proves (11).

This proof uses Dirichlet-supported localized functions inside each well. Applying (15) directly to a Neumann-bracketed half-circle would introduce boundary terms and would not justify the same lower bound without further estimates.

### Slightly modified kinetic and potential coefficients

As a corollary, if $a>0,b>0$ and $b/a\to\infty$,
$$
 \min\operatorname{spec}
  \left(-a\,\partial_\theta^2+\frac b{16}\cos^2\theta\right)
 =\frac{\sqrt{ab}}4-\frac a4
      +O(a^{3/2}b^{-1/2}).
 \tag{16}
$$
This follows by factoring out $a$, translating $\theta$, and applying (11) with $\beta=\sqrt{b/a}/4$.

In particular, for $M\asymp\log N$,
$$
 a=1-O(M^{-1}),\qquad
 b=\lambda_N-O(\log M)
$$
give
$$
 \min\operatorname{spec}
  \left(-a\,\partial_\theta^2+\frac b{16}\cos^2\theta\right)
 =\frac{\sqrt{\lambda_N}}4-\frac14+
 O\left(\frac{\log\lambda_N}{\sqrt{\lambda_N}}\right).
 \tag{17}
$$
This is precisely the accuracy needed to turn (10), together with a valid high-oscillator block lower bound, into a vanishing first excitation gap.

## 6. Scope

All conclusions concern the specified canonical scalar oscillator–rotor model with fixed $I,L$, one fixed Fourier coordinate system, instantaneous background-dependent subtraction, and the single shared residual Cartan projection. They do not identify this Hamiltonian with a Wilson or QED transfer operator, supply a physical local Gauss law, or establish a Yang–Mills mass gap.

The original G4 $O(\sqrt{\log N})$ trial estimate survives the audit. The new content here is its exact logarithmic metric coefficient, the common constant term in the two localized trial energies, and a complete scalar lower lemma. A doublet claim for the actual model must cite the additional oscillator block argument, not only these trial states.
