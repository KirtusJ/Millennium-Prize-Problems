# Actual lattice time, refinement and the free infrared scale

**Author:** Kirtus Justus, with ChatGPT research assistance. All bounds below concern the specified free oscillator calibration. They are not estimates for the interacting Wilson transfer.

## 1. Which model is being calibrated

The pinned [S11 Maxwell source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/045b1826186265a06a9b121f2eef0947175ca1c2/yang-mills/papers/spectral-criteria/supplement/S11-free-theory/maxwell.py) describes noncompact **one-color U(1)** lattice gauge theory in 3+1 dimensions, infinite time, on a finite periodic spatial torus. It uses spatial plaquette variables, omits winding/harmonic modes and removes covariance-null directions. Its lag dependence is

$$
\frac{M(\kappa)}{2\sinh w(\kappa)}e^{-kw(\kappa)},\qquad
\cosh w(\kappa)=1+\frac{\widehat\kappa^2}{2}.
\tag{1}
$$

Here $\kappa$ is dimensionless lattice momentum and $\widehat\kappa^2=4\sum_i\sin^2(\kappa_i/2)$. Section 2 uses physical momentum $p=\kappa/a$.

After restricting to positive covariance support and whitening independent real transverse modes, the actual transfer eigenvalue for each oscillator coordinate is $q_a(p)=e^{-w(p)}$. S11 itself has a degree-one free excitation. No global nonabelian color projection is part of that original code.

For this continuation we make the additional, explicit calibration used in the [earlier Gaussian orbit benchmark](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/045b1826186265a06a9b121f2eef0947175ca1c2/yang-mills/joint-refinement/gaussian-orbit-observation/README.md): take three identical color copies of each real row mode and restrict to invariants under one simultaneous SO(3) rotation of all rows. This removes degree one while retaining invariant quadratic dot products and oriented cubic products.

This stipulated global singlet sector is not the Wilson theory's local SU(2) gauge quotient. Removing its harmonic sector does not solve the interacting toron or constant-mode problem. Real Fourier coordinates are counted once; a non-self-conjugate momentum pair contributes two real coordinates, while a self-conjugate Nyquist momentum is counted once for each surviving real transverse coordinate.

## 2. Exact dispersion and its minimum

Let $a=L/N$, and let the principal spatial momenta be

$$
p_i=\frac{2\pi n_i}{L},\qquad |ap_i|\le\pi.
$$

The exact dimensionless S11 step exponent and physical frequency are

$$
w_a(p)=
2\operatorname{arsinh}
\sqrt{\sum_{i=1}^3\sin^2(ap_i/2)},\qquad
\omega_a(p)=\frac{w_a(p)}a.
\tag{2}
$$

At physical lag $t_a=ka$, the actual k-step eigenvalue is

$$
q_{a,k}(p)=e^{-kw_a(p)}=e^{-t_a\omega_a(p)}.
\tag{3}
$$

The continuous-time frequency $2a^{-1}\sqrt{\sum_i\sin^2(ap_i/2)}$, and the continuum frequency $|p|$, are different finite-cutoff models. Neither is substituted for (2).

After excluding zero momentum, the minimum of the sine norm is attained at a fundamental axis momentum. Thus

$$
\boxed{
\omega_{\min,a}
=\frac2a\operatorname{arsinh}\!\left(\sin\frac{\pi}{N}\right)
=\frac2a\operatorname{arsinh}\!\left(\sin\frac{\pi a}{L}\right).
}
\tag{4}
$$

The standalone grid identity is valid for $N\ge2$. For the S11 binary coarsening family we use even $N\ge4$, with any extra divisibility needed for a particular chosen lag.

Since $\sin z/z\to1$ and $\operatorname{arsinh}z/z\to1$,

$$
\omega_{\min,a}\longrightarrow\frac{2\pi}{L}.
\tag{5}
$$

A direct cutoff-independent lower bound is also available. On the principal grid,
$\sin|z|\ge2|z|/\pi$ for $|z|\le\pi/2$, while
$\operatorname{arsinh}s\ge s/2$ for $0\le s\le\sqrt3$, because its derivative is at least 1/2 there. Therefore

$$
\omega_a(p)\ge\frac{|p|}{\pi},\qquad
\omega_{\min,a}\ge\frac2L.
\tag{6}
$$

This bound is deliberately coarse. It suffices for a direct uniform estimate; no numerical fit to the lattice spectrum is used.

## 3. A fine-step current followed by the clock inequality

At every finite cutoff, the [source-spectrum theorem](spectrum.md) gives on the entire centered singlet space

$$
\|\mathcal Q_{\rm cond,a}^{(1)}\|
=\|\mathcal Q_{\rm raw,a}^{(1)}\|
=\frac{1}{e^{2a\omega_{\min,a}}-1}.
\tag{7}
$$

The factor 2 is due to the specified invariant sector's first nonconstant Hermite degree. For S11's original one-color unprojected space, it would be 1.

For a positive transfer and integer $k\ge1$, spectral calculus gives

$$
(I-S_a^k)^{-1}
\preceq I+\frac1k\big[(I-S_a)^{-1}-I\big]
\preceq I+\frac1k\mathcal Q_{\rm cond,a}^{(1)}.
\tag{8}
$$

The scalar step follows from
$k s^{k-1}\le\sum_{j=0}^{k-1}s^j$ for $0\le s<1$.

For any retained orthogonal projection $C_a$, define

$$
\Theta_{a,k}^{\rm fine}
=\frac1k
\|C_a\mathcal Q_{\rm cond,a}^{(1)}C_a\|.
$$

It obeys the full-source bound

$$
\boxed{
\Theta_{a,k}^{\rm fine}
\le\frac{1}{k(e^{2a\omega_{\min,a}}-1)}.
}
\tag{9}
$$

Equality holds for the complete invariant space or a retained space containing a maximal-q invariant quadratic. No commutation of $C_a$ with $S_a$ is required for the inequality.

Consequently,

$$
\langle w,(I-S_a^k)w\rangle
\ge\gamma_{a,k}^{\rm fine}\|C_aw\|^2,
$$

$$
\gamma_{a,k}^{\rm fine}
=\left(
1+\frac{1}{k(e^{2a\omega_{\min,a}}-1)}
\right)^{-1}.
\tag{10}
$$

For compatible sequences $t_a=ka\to t>0$, (5) gives

$$
\boxed{
\Theta_{a,k}^{\rm fine}
\le\frac{1}{k(e^{2a\omega_{\min,a}}-1)}
\longrightarrow\frac{L}{4\pi t},
\qquad
\gamma_{a,k}^{\rm fine}
\longrightarrow\frac{4\pi t}{L+4\pi t}.
}
\tag{11}
$$

The arrow in the first formula is for the explicit upper bound. For a general $C_a$, no convergence or equality of its compressed norm is asserted.

There is a bound uniform before taking any limit. Since $e^u-1\ge u$, (6) yields

$$
\Theta_{a,k}^{\rm fine}
\le\frac1{2t_a\omega_{\min,a}}
\le\frac{L}{4t_a}.
\tag{12}
$$

For $t_a\ge t_0>0$, every cutoff therefore admits the common coefficient
$(1+L/(4t_0))^{-1}$. It is independent of the number of ultraviolet modes. The proof never interchanges a regularization limit with a supremum over refinements.

## 4. Construct the current at the physical lag

The full k-step transfer is again a Gaussian oscillator transfer, now with the actual factors $q_{a,k}(p)$ in (3). Applying the source theorem directly to that endpoint law gives

$$
\|\mathcal Q_{\rm cond,a}^{(k)}\|
=\|\mathcal Q_{\rm raw,a}^{(k)}\|
=\frac{1}{e^{2t_a\omega_{\min,a}}-1}.
\tag{13}
$$

Current duality at that lag, without an additional clock inequality, implies

$$
\boxed{
\langle w,(I-S_a^k)w\rangle
\ge
\big(1-e^{-2t_a\omega_{\min,a}}\big)\|C_aw\|^2.
}
\tag{14}
$$

For $C_a=I$, the slowest radius attains this coefficient. It is exactly the centered singlet spectral gap of $I-S_a^k$. Its limits and uniform lower bound are

$$
1-e^{-2t_a\omega_{\min,a}}
\longrightarrow1-e^{-4\pi t/L},
\qquad
1-e^{-2t_a\omega_{\min,a}}\ge1-e^{-4t_0/L}
\quad(t_a\ge t_0).
\tag{15}
$$

The direct-lag coefficient is at least the fine-clock coefficient, with strict inequality for $k>1$, because

$$
e^{2ka\omega}-1>k(e^{2a\omega}-1)
\qquad(\omega>0,\ k>1).
$$

Thus the sufficient clock comparison introduces a real loss even when the underlying current norm is exactly calibrated. For the example $t=L/2$, the limiting fine-clock and direct-lag singlet coefficients are $2\pi/(1+2\pi)$ and $1-e^{-2\pi}$, respectively. These are analytic evaluations, not reruns of S11's numerical program.

## 5. A coarse observation does not create a semigroup

Equations (3) and (13) use the full actual k-step endpoint law. They do not take a one-lag canonical-correlation matrix of coarse data and raise it to the k-th power.

If P is an observation projection, generally $PS_a^2P\ne(PS_aP)^2$. The old [Gaussian benchmark §5](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/045b1826186265a06a9b121f2eef0947175ca1c2/yang-mills/joint-refinement/gaussian-orbit-observation/README.md#5-a-coarse-compression-need-not-be-a-physical-semigroup) supplies an exact control. The current inequalities above first hold on the full invariant fine space and only then restrict the source by $C_a$.

The global color average commutes with this stipulated oscillator semigroup. A general spatial coarse observation need not commute with it. These are different operations.

## 6. What remains open

At fixed L the Gaussian current budget is uniformly finite under refinement. At increasing L and fixed positive physical lag t, its sharp full-space budget grows, and the direct-lag coefficient tends to zero. Choosing t proportional to L would be a different limit. The free Hamiltonian gaps are

$$
\Delta_{\rm U(1),a}=\omega_{\min,a},
\qquad
\Delta_{\rm global\ singlet,a}=2\omega_{\min,a},
$$

with continuum fixed-box values $2\pi/L$ and $4\pi/L$. Both vanish as $L\to\infty$.

This is the expected massless infrared behavior of the stipulated free model. The result neither proves nor disproves a uniform current bound for interacting Yang–Mills. Such a bound would require the actual Wilson law, its local gauge projection, its complete retained source space and its zero-mode sector. A perturbative covariance match would not replace these obligations.
