# The three-dimensional scalar subtraction is unstable near a constant path

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.

**Session:** Director B4.

**Status:** analytical continuation of A4 PR #64, fixed at commit 2c4ed56cb42d3c6d476090738cd24bc37112f12b; 29 November 2026. This note concerns the specified canonical oscillator comparison model. It does not identify that model with the locally constrained Yang–Mills field.

## 1. Result and order of limits

A4 proves, for every fixed periodic $C^2$ path $\alpha:[0,T]\to[0,1/2]$,

$$
D_N[\alpha]=c\log N\,E[\alpha]+D_{\rm ren}[\alpha]+o(1),
\qquad c=\frac L6,\qquad E[\alpha]=\int_0^T|\alpha'|^2dt.
\tag{1}
$$

The exact conditional hard trace has the form $Q_N=e^{-D_N}R_N$, and A4's renormalized conditional trace is

$$
Q_{\rm ren}[\alpha]
 :=\lim_{N\to\infty}e^{c\log N E[\alpha]}Q_N[\alpha]
 =e^{-D_{\rm ren}[\alpha]}R_\infty[\alpha]>0.
\tag{2}
$$

Here and below the limit in $N$ is taken for each fixed smooth path **before** any limit of temporal frequencies. The source is [A4, THREE_SPATIAL_DIMENSIONS.md, §4, especially §§4.1–4.4](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/2c4ed56cb42d3c6d476090738cd24bc37112f12b/yang-mills/joint-refinement/spatial-exterior-path-cost/THREE_SPATIAL_DIMENSIONS.md). The source already withholds a stable dynamical Hamiltonian or a renormalized rough-path measure.

Fix an interior value $a\in(0,1/2)$, and let

$$
\nu_k=\frac{2\pi k}{T},\qquad
\alpha_{\varepsilon,k}(t)=a+\varepsilon\cos(\nu_k t),\qquad
\mathcal L_k=\log(1+L|\nu_k|).
$$

There are $\varepsilon_0>0,k_0,C<\infty$, depending only on the fixed $a,L,T$, such that for $0<\varepsilon\le\varepsilon_0$, $k\ge k_0$,

$$
\boxed{\left|D_{\rm ren}[\alpha_{\varepsilon,k}]
       +\frac L6 E[\alpha_{\varepsilon,k}]\mathcal L_k\right|
       \le C E[\alpha_{\varepsilon,k}].}
\tag{3}
$$

The constant is uniform in this oscillating family. No uniform bound on its $C^2$ norm is imposed. In particular:

1. For $\varepsilon_k=|\nu_k|^{-1}\mathcal L_k^{-1/4}$, the paths tend uniformly and strongly in $H^1$ to $a$, while

   $$
   D_{\rm ren}[\alpha_{\varepsilon_k,k}]
     =-\frac{LT}{12}\sqrt{\mathcal L_k}+O(\mathcal L_k^{-1/2})
     \longrightarrow-\infty,\qquad
   Q_{\rm ren}[\alpha_{\varepsilon_k,k}]\longrightarrow\infty.
   \tag{4}
   $$

2. If $\varepsilon_k\to0$ and $\varepsilon_k^2\nu_k^2\mathcal L_k\to\lambda<\infty$, then these paths again converge strongly in $H^1$, but

   $$
   Q_{\rm ren}[\alpha_{\varepsilon_k,k}]
      \longrightarrow Q_{\rm frozen,\infty}(T,a)
                  \exp\!\left(\frac{LT}{12}\lambda\right).
   \tag{5}
   $$

Both statements hold in the unrestricted sector and in the sector of one shared residual Cartan charge zero. This is the same shared charge used in A4's comparison model; it is not local Gauss projection.

Consequently $D_{\rm ren}$ is unbounded below in every $H^1$ neighborhood of a constant interior path, and $Q_{\rm ren}$ has no finite continuous extension there agreeing with its smooth values. Any additional finite functional continuous at that constant in $H^1$ preserves the unboundedness of the effective action. A finite continuous local kinetic coefficient or potential is an example.

This does not by itself prove that every chosen path integral diverges: an integrating reference measure, an additional nonlocal or higher-derivative term, or a cutoff-dependent construction has not been specified. It also does not contradict A4's fixed-profile shrinking-window theorem, whose profile has uniformly bounded $C^2$ norm.

## 2. Real coordinates and the finite-part identity

Write $e=2\pi/L$. After the spatial continuum limit, a charged frequency has the form

$$
\omega_{n,\sigma}(t)=e\,|n+\sigma\alpha(t)e_1|,
\qquad n\in\mathbb Z^3,\quad m=\|n\|_\infty\ge2,
\quad\sigma=\pm1.
\tag{6}
$$

There are two field copies. The reality orbit $(n,\sigma),(-n,-\sigma)$ represents two real coordinates per copy. Thus summing over all displayed $n,\sigma$, then multiplying by two, is exactly the sum over real charged coordinates. No extra reality factor is to be inserted. In all sums and products indexed by $r$, include all real hard coordinates, including the neutral coordinates with $\omega_{n,0}=e|n|$. Their $D_r$ and $a_r$ vanish, but their nontrivial frozen thermal factors remain in $R_\infty$ and in (18).

Let $q_r$ be the positive periodic solution

$$
q_r'=\omega_r^2-q_r^2,\qquad
D_r=\int_0^T\frac{(\omega_r-q_r)^2}{4q_r}dt,\qquad
a_r(b)=\frac{(\partial_b\omega_r(b))^2}{16\omega_r(b)^3}.
\tag{7}
$$

Define $A_{\le R}(b)=\sum_{r:m\le R}a_r(b)$. A4's spatial finite-part calculation gives uniformly on the chart

$$
A_{\le R}(b)=c\log R+O(1),\qquad c=\frac L6.
\tag{8}
$$

For clarity, a single displayed real label contributes

$$
a_{n,\sigma}(b)=\frac{L}{32\pi}
 \frac{(n_1+\sigma b)^2}{|n+\sigma b e_1|^5}.
$$

The homogeneous angular integral is $\int_{S^2}\widehat x_1^2\,d\widehat x=4\pi/3$. Four charged real labels per momentum therefore give $4(L/(32\pi))(4\pi/3)=L/6$. The cubic cutoff changes a bounded finite part, not this logarithmic coefficient. Uniform boundedness of the shifted finite part follows either by pairing the charge signs or by the summable first-derivative tail of this degree-minus-three homogeneous function.

Let $B_{\rm lat}$ denote A4's continuous finite part of the original sine-lattice coefficient after $c\log N$ is removed. Its exact additive constant is fixed by that regulator. The source's convergent remainder representation is

$$
D_{\rm ren}[\alpha]
 =\sum_r\left(D_r[\alpha]
       -\int_0^T a_r(\alpha)|\alpha'|^2dt\right)
       +\int_0^T B_{\rm lat}(\alpha)|\alpha'|^2dt.
\tag{9}
$$

The sum converges absolutely for each fixed $C^2$ path. Splitting this already convergent continuum representation at $m=R$ is legitimate; it does not interchange a joint $N,k$ limit. Changing the finite subtraction convention by a bounded continuous kinetic coefficient changes (9) by $O(E)$, and so does not affect (3)–(5).

## 3. Uniform low- and high-shell estimates

In this section constants may depend on $a,L,T$ and a fixed chart-contained amplitude bound, but never on $m,k,\varepsilon$. On a shell $m\ge2$,

$$
c_1m\le\omega,q\le c_2m,\quad
|\partial_\alpha\omega|\le C,\quad
|\partial_\alpha^2\omega|\le C/m.
\tag{10}
$$

There are $O(m^2)$ real coordinates on a shell. The periodic Riccati width lies between the minimum and maximum of $\omega$. Since the frequency range of $a+\varepsilon\cos\nu t$ is $O(\varepsilon)$,

$$
|\omega-q|\le C\varepsilon,\qquad D_r\le CT\varepsilon^2/m.
\tag{11}
$$

Choose $R=\lceil\max(2,L|\nu|)\rceil$. The total low-shell loss obeys

$$
0\le D_{\le R}\le C\varepsilon^2\sum_{m\le R}m
                   \le C\varepsilon^2R^2
                   \le C\varepsilon^2\nu^2.
\tag{12}
$$

For high shells, set $\zeta=\omega-q$, $v=\omega'/(2\omega)$. Direct subtraction of the Riccati equation gives

$$
\zeta'+(q+\omega)\zeta=\omega',\qquad
(\zeta-v)'+(q+\omega)(\zeta-v)=-v'+\zeta v.
\tag{13}
$$

The periodic inverse of $d/dt+b(t)$, when $b\ge c_1m>0$, has $L^\infty$ norm at most $(c_1m)^{-1}$. Applying it to (13), using

$$
|\omega'|\le C\varepsilon|\nu|,\qquad
|\omega''|\le C(\varepsilon\nu^2+\varepsilon^2\nu^2/m),
$$

yields

$$
|\zeta|+|v|\le C\varepsilon|\nu|/m,\qquad
|\zeta-v|\le C(\varepsilon\nu^2/m^2+
                         \varepsilon^2\nu^2/m^3).
\tag{14}
$$

As $v^2/(4\omega)=\omega'^2/(16\omega^3)$, the difference of the two integrands is bounded by

$$
\frac{(|\zeta|+|v|)|\zeta-v|}{4\omega}
 +\frac{\zeta^2|\omega-q|}{4q\omega}.
$$

Consequently the one-coordinate remainder satisfies

$$
\left|D_r-\int_0^T a_r(\alpha)|\alpha'|^2dt\right|
 \le CT\left(\frac{\varepsilon^2|\nu|^3}{m^4}
             +\frac{\varepsilon^3|\nu|^3}{m^5}\right).
\tag{15}
$$

Multiplying by the shell count and summing $m>R$ gives

$$
\left|\sum_{r:m>R}\left(D_r-\int a_r(\alpha)|\alpha'|^2\right)\right|
 \le C\left(\frac{\varepsilon^2|\nu|^3}{R}
            +\frac{\varepsilon^3|\nu|^3}{R^2}\right)
 \le C\varepsilon^2\nu^2.
\tag{16}
$$

This proves the needed uniformity directly. In particular no remainder with an unspecified frequency-dependent $C^2$ constant has been used.

## 4. Completion of the nonlinear proof

Use (9) split at $R$, then apply (8), (12), (16), and boundedness of $B_{\rm lat}$:

$$
\begin{aligned}
D_{\rm ren}[\alpha]
 &=D_{\le R}-\int A_{\le R}(\alpha)|\alpha'|^2
   +\sum_{r:m>R}\left(D_r-\int a_r(\alpha)|\alpha'|^2\right)
   +\int B_{\rm lat}(\alpha)|\alpha'|^2\\
 &=-cE\log R+O(E).
\end{aligned}
\tag{17}
$$

Here $E=T\varepsilon^2\nu^2/2$ and $\log R=\log(1+L|\nu|)+O(1)$. This proves (3).

It remains to control the thermal factor, since a loss estimate alone does not prove a statement about $Q_{\rm ren}$. If $\varepsilon_k\to0$, then for every fixed spatial label, the entire range of $\omega_{r,k}$ tends to the frozen $\omega_r(a)$. The Riccati range bound forces $q_{r,k}\to\omega_r(a)$ uniformly, irrespective of $\nu_k$. Thus $\gamma_{r,k}:=\int q_{r,k}\to T\omega_r(a)$. The bound $q_{r,k}\ge c_1m$ and the $O(m^2)$ shell count give a uniform summable thermal tail, so

$$
R_\infty[\alpha_{\varepsilon_k,k}]
 =\prod_r(1-e^{-\gamma_{r,k}})^{-1}
 \longrightarrow\prod_r(1-e^{-T\omega_r(a)})^{-1}
 =Q_{\rm frozen,\infty}(T,a).
\tag{18}
$$

For the shared-charge-zero sector, use the same occupation expansion restricted to total charge zero. Its nonnegative terms are dominated by the unrestricted thermal sum; the vacuum term is one. The same dominated convergence gives the projected version of (18). The path-dependent scalar $D_{\rm ren}$ is common to both sectors.

For (4), $E_k=T/(2\sqrt{\mathcal L_k})\to0$ and $\|\alpha_k-a\|_{L^2}\to0$. Equation (17) gives the stated diverging negative loss and (18) a finite strictly positive thermal limit. For (5), $E_k\to0$, $E_k\mathcal L_k\to T\lambda/2$, and (17)–(18) give the result. More generally $\varepsilon_k^2\nu_k^2\to0$ and $\varepsilon_k^2\nu_k^2\mathcal L_k\to\infty$ suffice for the divergence in (4).

If $F$ is finite and continuous at the constant $a$ in $H^1$, then $F[\alpha_k]\to F[a]$. Hence $D_{\rm ren}[\alpha_k]+F[\alpha_k]\to-\infty$. For example,

$$
F[\alpha]=\int_0^T J(\alpha)|\alpha'|^2dt+\int_0^T V(\alpha)dt
$$

has this property when $J,V$ are continuous near $a$. This is a local instability of the specified scalar effective action, with a sequence inside every prescribed $H^1$ neighborhood; it is not a conclusion about an unspecified measure's integrability.

## 5. Exact quadratic response and its temporal symbol

There is a complementary linear calculation, with all limiting orders explicit. First fix a finite cutoff $N$ and a smooth real periodic $u$, and expand $\alpha=a+\varepsilon u$. For one real oscillator write $\omega_0=\omega(a)$, $h=\partial_a\omega(a)$, and $q=\omega_0+\varepsilon q_1+O(\varepsilon^2)$. Then

$$
q_1'+2\omega_0q_1=2\omega_0 h u,\qquad
\widehat{(h u-q_1)}(\nu)
 =h\frac{i\nu}{2\omega_0+i\nu}\widehat u(\nu).
\tag{19}
$$

Use $\widehat u(\nu)=T^{-1}\int_0^T u(t)e^{-i\nu t}dt$, $\nu\in(2\pi/T)\mathbb Z$. The coefficient of $\varepsilon^2$ in $D_N$, rather than the Hessian with its extra factor two, is

$$
T\sum_\nu|\widehat u(\nu)|^2 K_N(a,\nu),\qquad
K_N(a,\nu)=\sum_r\frac{h_r^2}{4\omega_r}
                       \frac{\nu^2}{4\omega_r^2+\nu^2}.
\tag{20}
$$

If $a_r=h_r^2/(16\omega_r^3)$ and $A_N=\sum_r a_r$, this is exactly

$$
K_N(a,\nu)=\nu^2 A_N(a)
       -\nu^4\sum_r\frac{a_r}{4\omega_r^2+\nu^2}.
\tag{21}
$$

Now subtract $c\nu^2\log N$ and take $N\to\infty$ at each fixed $\nu$. The second sum has a summable $O(m^{-5})$ one-label tail for fixed $\nu$, uniformly in the lattice cutoff. Therefore the renormalized quadratic response is

$$
K_{\rm ren}(a,\nu)=\nu^2\left[B_{\rm lat}(a)
       -\nu^2\sum_r\frac{a_r^\infty(a)}
                       {4(\omega_r^\infty(a))^2+\nu^2}\right].
\tag{22}
$$

This formula is defined by the stated order $\varepsilon\to0$, then $N\to\infty$. The nonlinear proof above does not need an unproved exchange of differentiation and renormalization.

For large $|\nu|$, the weight in the last sum is comparable to a smooth spatial cutoff at $m\asymp L|\nu|$. Below that scale its difference from one is $O(m^2/(L\nu)^2)$; above it the weight is $O((L\nu)^2/m^2)$. Since a shell of the $a_r$ sum is $O(m^{-1})$, both differences from the sharp cutoff have a bounded total. Equations (8), (22) imply

$$
\boxed{K_{\rm ren}(a,\nu)
       =-\frac L6\nu^2\log(1+L|\nu|)+O(\nu^2).}
\tag{23}
$$

A fixed finite addition to the coefficient of $\nu^2$ cannot make this scalar quadratic response nonnegative at all temporal frequencies. This is consistent with, but weaker than, the explicit nonlinear $H^1$ instability in (4).

## 6. What a bare local implementation would require

Suppose one implements precisely the subtraction in (1) as a bare local action for a compact rotor $\theta$, with $\alpha=f(\theta)$ and a fixed finite inertia $I$. The candidate kinetic term becomes

$$
\int_0^T\left[\frac I2-\frac L6\log N\,|f'(\theta)|^2\right]
                              |\theta'|^2dt.
\tag{24}
$$

Choose a compact subinterval of a chart where $\inf|f'|>0$. Its kinetic coefficient is uniformly negative for sufficiently large $N$. Smooth rapid oscillations contained in the interior of that subinterval make this standalone local kinetic action unbounded below. Likewise a proposed self-adjoint second-order Hamiltonian with a negative principal kinetic coefficient there is not lower semibounded: testing its quadratic form on $\chi(\theta)e^{ik\theta}$ gives a negative $k^2$ term, while fixed potentials and lower-order terms cannot compensate it. A fixed finite oscillator packet can be tensored into this test if needed.

This is a conditional obstruction to that particular local implementation. A4 does not claim to have constructed it. A physical gauge-field calculation also contains vector-curvature and ghost contributions absent from two scalar copies; the separate [background-gauge check](background-gauge.md) quantifies that distinction at quadratic ultraviolet order.
