# A shifted-boundary norm with a universal massless threshold

There is a second way to target all positive energies in a candidate relativistic continuum theory. Compare an open physical time slab with the same slab after translating one spatial end by a fixed **physical distance** $L$. With $s>0$ the physical time, define
$$
 R(s,L)=\left\|e^{-sH}\frac{I-e^{iL P_1}}2\right\| .
$$
The shift kills the vacuum. If there is any nonvacuum positive spectrum, Lorentz invariance and the spectrum condition give
$$
 R(s,L)=\max_{p\ge0}e^{-s\sqrt{m^2+p^2}}\,|\sin(Lp/2)|
$$
where $m$ is the lower invariant mass from the [moving-window proof](moving-window.md). The upper bound follows from $E\ge\sqrt{m^2+p_1^2}$. For equality choose support points of invariant mass approaching $m$, boost and rotate to spatial momentum $(p,0,0)$ with either sign, and use continuity of the multiplier on joint spectral support. Values at a single point of support are approached by operator norms on its neighborhoods. There is no assumption of a particle pole.

For $x=L/(2s)$ the massless value is
$$
 R_0=\frac{x}{\sqrt{1+x^2}}\exp[-\arctan(x)/x] .
$$
Indeed the maximum occurs in the first half-wave at $p_0=2\arctan(x)/L$. Later waves are smaller at the same sine value. For $m>0$ the maximum is strictly smaller since it is attained at finite positive $p$ and the exponential decreases strictly there. Conversely any $R(s,L)\le c<R_0$ gives
$$
 m\ \ge\ \sqrt{\left(s^{-1}\log[\sin(Lp_0/2)/c]\right)^2-p_0^2}.
$$
This follows by substituting $p_0$ into the massive maximum. For $L=2s$ the target is strictly below $e^{-\pi/4}/\sqrt2$. The threshold concerns the norm over the full Hilbert space. A few small signed correlations supply lower bounds on this norm.

### Positive Wilson integrals and Z4's trace test

At a finite regulator let $S_d$ translate the endpoint by $d$ spatial lattice steps and $D=(I-S_d)/2$. It commutes with the symmetric transfer $T$. The corresponding Wilson quantity is $R_a=\|T^kD\|/\|T\|^k$, with $ka\to s$, $da\to L$ and spatial physical volume growing. For the endpoint matrix $M$ and its translation representation $S_{d,P}$ from the [open-slab enclosure](open-slab.md), set $\widehat R=\|M(I-S_{d,P})/2\|/m_0$. The enclosure
$$
      (1-\epsilon^2)\widehat R\le R_a\le\widehat R+\epsilon^2
$$
follows by decomposing into spatial characters. The shift multiplier has modulus at most one, the complete cutoff commutes with it, and the squared tail bounds every character's largest eigenvalue. A common strict upper margin below $R_0$ suffices if transfer and physical translation expectations converge on a dense set of correctly normalized continuum states. For example bound $\|e^{-sH}Dv\|^2$ by passing the matrix elements at $2s$ and spatial shifts $0,\pm L$ on approximants to $v$. This needs physical-scale convergence and the field-theory construction. The kinematic formula does not assert lattice boost covariance.

A complementary upper bound uses strictly positive partition functions with different temporal boundary identifications. Write $Z(n,jd)=\operatorname{Tr}(T^n S_{jd})$, equivalently the Wilson torus integral with a spatially shifted temporal seam. Reflection makes it real in the present setup. Giusti and Meyer derived and measured shifted-seam partition functions as thermal momentum characteristic functions. Here the target is a transfer **norm**. [Giusti–Meyer](https://arxiv.org/abs/1011.2727)

For an integer $r\ge1$ set
$$
 A_r=\sum_{j=-r}^{r}4^{-r}(-1)^j {2r\choose r+j} Z(2kr,jd),\qquad
 \Gamma(n)=Z(n,0)^2/Z(2n,0).
$$
Expanding $|D|^{2r}$ shows $A_r=\operatorname{Tr}(T^{2kr}|D|^{2r})\ge0$. Therefore
$$
 R_a\le \left[\Gamma(2kr)\,\frac{A_r}{Z(2kr,0)}\right]^{1/(2r)} .
$$
Indeed a top eigenvalue is bounded by the positive trace, and $\|T\|^{2kr}\ge Z(4kr,0)/Z(2kr,0)$. At fixed regulator the right side converges to $R_a$ as $r\to\infty$ by trace-class power asymptotics. In particular for $r=1$ the quantity under the square root is $\Gamma(2k)[1-Z(2k,d)/Z(2k,0)]/2$. This uses the same ordinary ratio as Z4 plus one *different* shifted seam. The old Q1/Q2 data alone cannot evaluate it. At growing physical volumes an inverse-purity factor or trace multiplicity can overwhelm the signal. The alternating integrals can also nearly cancel. A finite-order estimate is sufficient only if its actual upper bound stays strictly below threshold with controlled errors. [Exact interacting four-dimensional finite-gauge control](open_check.py) · [Massive and massless lattice dispersion](window_check.py)
