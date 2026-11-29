# The missing vector-curvature contribution changes the kinetic logarithm

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.

**Session:** Director B4; independent internal coefficient check by the A4-source reviewer.

**Status:** a quadratic ultraviolet calculation in an explicitly specified continuum background gauge, 29 November 2026. It is not an interacting construction, a physical heat-trace identity, or a proof of the Yang–Mills mass gap.

## 1. Why the scalar coefficient needs a separate physical check

The preceding [path-instability theorem](path-instability.md) is a theorem about two canonical scalar oscillator copies. A4's coefficient $+L/6$ is correct in that model. A frozen transverse-mode count by itself does not establish that the same time-dependent action is obtained from the gauge field.

The source for the gauge operators below is [Vassilevich, hep-th/0306138v3, §3.4, equations (3.43), (3.46), (3.49), (3.51)](https://arxiv.org/pdf/hep-th/0306138). In flat space the background-Feynman-gauge vector operator contains a curvature endomorphism, while the ghost operator is the background scalar Laplacian. The determinant weights are one half for the real vector and minus one for the complex ghost in the one-loop effective action. Off shell the gauge choice must be specified. These are the operator inputs; the specialized coefficient calculation that follows is derived here.

For a fixed Cartan background, [van Baal and Koller, Annals of Physics 174 (1987), equation (2.19)](https://www.ilorentz.org/research/vanbaal/DECEASED/HOME/JOUR/APNY174_299.pdf) impose charged transversality using the shifted spatial momentum. Its orthogonal projector changes with the background. A pair of fixed scalar coordinates suppresses that distinction when the background moves. The calculation below works directly with the vector and ghost operators, so it does not rely on selecting a moving polarization frame.

## 2. Conventions and the exact Lorentz block

On a spatial three-torus of side $L$ and temporal circle of length $T$, set

$$
e=\frac{2\pi}{L},\qquad B_1(t)=e\,\alpha(t)H,\qquad
B_0=B_2=B_3=0.
\tag{1}
$$

Use anti-Hermitian gauge conventions with the two charged eigenvalues of $\operatorname{ad}H$ equal to $\pm i$. Equivalently, on a displayed charged label $\sigma=\pm1$, the spatial frequency is

$$
p_{n,\sigma}=e(n+\sigma\alpha e_1),\qquad
\omega_{n,\sigma}=|p_{n,\sigma}|,\qquad
A_{n,\sigma}=-\partial_t^2+\omega_{n,\sigma}(t)^2.
\tag{2}
$$

The electric curvature is $F_{01}=e\alpha'H$. Up to an immaterial sign convention that interchanges the two eigenvalues, the vector operator's Lorentz $(0,1)$ block is

$$
A_{n,\sigma}\mathbf1_2+2\sigma e\alpha'\sigma_y,\qquad
\sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix}.
\tag{3}
$$

A constant Lorentz unitary diagonalizes this block into $A_{n,\sigma}+v_{n,\sigma}$ and $A_{n,\sigma}-v_{n,\sigma}$, where $v_{n,\sigma}=2\sigma e\alpha'$. The diagonalizing unitary is constant in time, so no derivative-of-frame terms are dropped. The other two vector components each have operator $A_{n,\sigma}$; their combined effective-action weight $+\operatorname{Tr}\log A_{n,\sigma}$ cancels the ghost weight $-\operatorname{Tr}\log A_{n,\sigma}$. The remaining contribution per displayed charged label is therefore

$$
W_{n,\sigma}
 =\frac12\operatorname{Tr}\log(A_{n,\sigma}+v_{n,\sigma})
  +\frac12\operatorname{Tr}\log(A_{n,\sigma}-v_{n,\sigma}).
\tag{4}
$$

The temporal trace is on periodic functions. Determinants can be defined relative to the positive constant-background operator, so that their derivatives are trace class. Restrict spatial labels to $2\le\|n\|_\infty\le M$ and fix a smooth path profile. For sufficiently small amplitude about an interior constant, all operators in (4) remain positive. The amplitude is taken to zero at each fixed profile before the ultraviolet limit.

There is no extra factor of one half for the reality pairing. The real vector trace equals the trace on its complexification; summing over all $n,\sigma$ and retaining the prefactor one half in (4) counts each real conjugation orbit correctly. At $v=0$, (4) is $\operatorname{Tr}\log A$ per displayed label, precisely the two-real-scalar-copy count used by A4.

## 3. The spin term in the quadratic response

Set $\alpha=a+\varepsilon u(t)$, with fixed smooth real periodic $u$. Put $A_0=-\partial_t^2+\omega_0^2$, with $\omega_0=e|n+\sigma a e_1|$, and $G=A_0^{-1}$. Expanding the two signs in (4) and comparing with $\operatorname{Tr}\log A$ gives

$$
W_{n,\sigma}-\operatorname{Tr}\log A_{n,\sigma}
 =-\frac{\varepsilon^2}{2}
   \operatorname{Tr}\!\left[G(2\sigma e u')G(2\sigma e u')\right]
   +O(\varepsilon^3).
\tag{5}
$$

The first-order terms cancel. At quadratic order, replacing $A^{-1}$ by $A_0^{-1}$ is legitimate; its variation first contributes at cubic order. Noncommutativity causes no missing term: the expansion of a relative log determinant has quadratic trace $-\frac12\operatorname{Tr}(GvGv)$.

The constant-frequency periodic Green kernel is, for $0\le s\le T$,

$$
G_\omega(s)=
\frac{e^{-\omega s}+e^{-\omega(T-s)}}
     {2\omega(1-e^{-\omega T})}.
\tag{6}
$$

For any fixed $C^1$ function $f$, its squared kernel gives

$$
\operatorname{Tr}(G_\omega fG_\omega f)
 =\frac{1}{4\omega^3}\int_0^T f(t)^2dt+O_f(\omega^{-4})
 \quad(\omega\to\infty).
\tag{7}
$$

Indeed its total mass is $1/(4\omega^3)$ up to exponentially small terms; the error from replacing $f(s)$ by $f(t)$ is bounded by the first circular-distance moment of $G_\omega(t-s)^2$, which is $O(\omega^{-4})$. Both estimates follow immediately by integrating the exponentials in (6). The $O(\omega^{-4})$ remainder is summable over three-dimensional spatial shells. It has no logarithmic ultraviolet contribution.

Applying (7) to $f=2\sigma e u'$ in (5), the additional spin contribution per displayed charged label is

$$
-\varepsilon^2\frac{e^2}{2\omega_0^3}
                 \int_0^T|u'|^2dt
  +\varepsilon^2 O_u(\omega_0^{-4}).
\tag{8}
$$

This establishes its negative sign without appealing to a perturbative beta-function value.

## 4. Counting the logarithm

Separate derivative-free local terms from the scalar determinant. Its kinetic logarithm is unchanged by subtracting the instantaneous zero-point energy: that subtraction has no derivatives of $\alpha$. The thermal part is ultraviolet summable. Per displayed charged label the two-copy scalar contribution to the coefficient of $\varepsilon^2\int|u'|^2$ is

$$
\frac{e^2p_1^2}{8\omega_0^5}
=\frac{L}{16\pi}
  \frac{(n_1+\sigma a)^2}{|n+\sigma a e_1|^5}.
\tag{9}
$$

The spin contribution (8) is

$$
-\frac{e^2}{2\omega_0^3}
=-\frac{L}{4\pi}|n+\sigma a e_1|^{-3}.
\tag{10}
$$

The angular integrals for (9), (10) are respectively $4\pi/3$ and $4\pi$. The shift by bounded $a$ changes only a summable remainder; the cubic cutoff changes only finite constants. Summing both charge labels yields the following coefficients multiplying $\log M\,\varepsilon^2\int|u'|^2$:

| Contribution | Coefficient |
|---|---:|
| Two scalar copies | $2\,(L/(16\pi))\,(4\pi/3)=+L/6$ |
| Vector spin term | $2\,(-L/(4\pi))\,(4\pi)=-2L$ |
| Vector plus ghost total | $-11L/6$ |

Thus the explicitly defined background-gauge Gaussian calculation has

$$
\boxed{W^{(2)}_{\rm kinetic,UV}
       =-\frac{11L}{6}\log M\,\varepsilon^2\int_0^T|u'|^2dt.}
\tag{11}
$$

This coefficient is obtained with a continuum spatial cube cutoff and fixed hard exclusions. It is not an identity of finite lattice regulators or their complete determinants. Removing or changing finitely many modes leaves the logarithmic coefficient unchanged.

For a convention check, in Hermitian-generator notation $\operatorname{tr}(T_aT_b)=\delta_{ab}/2$ and action $S=(2g^2)^{-1}\int\operatorname{tr}F_{\mu\nu}F_{\mu\nu}$, this background has

$$
S_{\rm classical}=\frac{2\pi^2L}{g^2}\int_0^T|\alpha'|^2dt.
\tag{12}
$$

Compensating (11) requires a positive $+(11L/6)\log M$ bare kinetic contribution in this channel, rather than the negative subtraction required by the isolated scalar model. Equivalently its increment in $g^{-2}$ is $+11(12\pi^2)^{-1}\log M$. This is a normalization check on the derived coefficient, not an independent nonperturbative result.

## 5. Consequences for the research direction

The scalar path instability is established within A4's stipulated model. It cannot be promoted to a no-go theorem for Yang–Mills by replacing the vector field with two frozen scalar polarizations. Already at quadratic ultraviolet order the missing curvature term is twelve times the scalar logarithm with the opposite sign.

Conversely, (11) supplies no positivity theorem for the complete renormalized theory. The calculation is about a small variation around a fixed Cartan background in a specified off-shell gauge. Local constraints, large gauge identifications, nonquadratic terms, regulator matching, ultraviolet construction, and the infinite-volume spectral problem remain to be addressed.

The [official Jaffe–Witten formulation, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) requires the nontrivial four-dimensional theory and its positive mass gap, with the stated axiomatic properties. Neither the scalar counterexample nor this one-loop coefficient establishes those requirements.
