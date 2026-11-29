# Dirichlet bounds for a single tilted Wilson link

Let $u\in SU(2)=S^3$ have normalized density proportional to $e^{kt}$ under round unit-sphere Haar measure. Here $k\ge0$ is the staple length and $t$ is a unit coordinate along it. A rotation handles any real tilt vector. For a polynomial $p$ of ambient degree at most $d$, write $D_k(p)=\mathbb E_k|\nabla p|^2$. We prove
$$
D_k(p)\le[d(d+2)+2kd]\operatorname{Var}_k(p),\qquad
D_k(p)\ge(1+k/2)^{-3} D_0(p)\quad(d\le2\text{ for the lower bound}).
$$
Both comparisons hold for the sum of all angular sectors, including cross-degree cancellation within a sector. The first bound replaces the squared dependence on staple length in the [earlier static overlap estimate](../low-mode-overlap.md). The second controls nonzero curvature of the terminal shapes even at growing Wilson coupling.

## Jacobi calculation at arbitrary tilt

Expand $e^{k(1+t)}$ in powers of $1+t$. Conditional on $t$, the power index $J$ in this nonnegative mixture is Poisson with mean $k(1+t)\le2k$. In its $j$th component the density relative to Haar is proportional to $(1+t)^j$. Separate angular harmonics on the imaginary $S^2$ about the tilt axis. In sector $m$ a polynomial is a sum of $(1-t^2)^{m/2}Y_m p_n(t)$ with $n\le d-m$. This follows by decomposing each homogeneous polynomial in the three imaginary coordinates into solid harmonics times powers of the squared radius. The radial squared norm uses the weight $(1-t^2)^{m+1/2}(1+t)^j$.

Integration by parts in the radial variable gives the positive Jacobi operator on $p_n$ plus the multiplication term
$$m(m+2)+jm-\frac{jm}{1+t}.$$
For instance the Jacobi operator is $-(1-t^2)\partial_t^2+[(2m+3+j)t-j]\partial_t$. It is symmetric for this weight and preserves polynomial degree. Its eigenvalue on degree $n$ orthogonal to lower degrees is $n(n+2m+2+j)$, by the leading coefficient. Boundary flux vanishes for these polynomials at both endpoints. The potential term for $jm=0$ is interpreted directly without the rational term. Dropping the nonpositive part bounds the component Dirichlet form by $[d(d+2)+jd]\mathbb E_j p^2$. Apply this to $p-\mathbb E_kp$, which has the same degree and gradient. On summing with the original mixture weights, the $j$ term is bounded by $2k\mathbb E_k(p-\mathbb E_kp)^2$ by conditioning on $t$ and the angular coordinates. [Jacobi weight and conventional normalization](https://dlmf.nist.gov/18.3) · [Wilson one-link conditional law](https://doi.org/10.1103/PhysRevD.21.2308)

For the all-tilt lower bound put $s=(1-t)/2$. In the $j$th component $s$ is $\mathrm{Beta}(3/2,j+3/2)$. Write $H_j(a,b)=\mathbb E_j[s^a(1-s)^b]=(3/2)_a(j+3/2)_b/(j+3)_{a+b}$ using rising factorials. In sector $m$ use radial basis $s^i$, $0\le i\le2-m$. For $m=0$ the energy matrix is $ih H_j(i+h-1,1)$ with row and column zero omitted. For $m\ge1$, set $n=m+i+h$, $a_i=-(2i+m)$, $b_i=2(i+m)$. The energy entry is
$$4^{m-1}\big[(a_i a_h+m(m+1))H_j(n-1,m-1)
 +(a_i b_h+a_h b_i)H_j(n,m-1)+b_i b_h H_j(n+1,m-1)\big].$$
This follows from the radial derivative and the $S^2$ eigenvalue $m(m+1)$. Call these matrices $D_j^{(m)}$. The matrix
$$(j+3)_4[(1+j/4)^3 D_j^{(m)}-D_0^{(m)}]$$
is positive semidefinite at every nonnegative integer $j$. To reproduce the exact algebra, take every principal minor of each matrix of order at most two. The cleared entries have degree at most seven and their determinants at most fourteen. Evaluate at $j=0,\ldots,16$. All forward differences at zero through degree fourteen are nonnegative and the higher differences vanish. Newton's formula in the nonnegative integer basis $\binom{j}{l}$ gives the claim for all such $j$. This calculation concerns normalized component energies. Jensen's inequality for the decreasing convex function $(1+j/4)^{-3}$ and $\mathbb E J\le2k$ gives the lower bound in the display above. [Exact minor checker](jacobi.py) · [Newton coefficients of all principal minors](degree-two-minors.json)

## Sharper constants where the regulator needs them

For the six-colour estimate we also bound the true normalized exponential law directly. The norm matrix in sector $m$ has entries $4^m\mathbb E[s^{m+i+h}(1-s)^m]$. The energy matrix has the same formula as above, with moments of the tilted law. At a rational midpoint $k_0$ replace $e^{2k_0(1-s)}$ by its Taylor polynomial through degree 100. With $k\le21$ the relative omitted part is less than $10^{-3}$. The exact check uses monotonicity of the Poisson upper tail up to argument 42 and bounds it by $e^{-42}42^{101}/[101!(1-42/102)]$. Every remaining moment is a finite sum of rational Haar beta moments. Both matrices may be left unnormalized in the upper comparison.

On an interval $[a,b]$ about $k_0$, the original unshifted weights have ratio between $e^{-(b-a)/2}$ and $e^{(b-a)/2}$. Therefore the factor $d_I=(1-b+a)(1-10^{-3})$ with $b-a<1$ suffices for both comparisons. The exact checker tests positive definiteness of $d_I C_d M_{\rm tr}-D_{\rm tr}$ on the entire sector of ambient degree $\le d$ for each $d=1,\dots,4$. For the degree-two lower bound it tests $d_I D_{\rm tr}-Z_{\rm tr}D_0/K$ after dropping the radial constant. Here $K=3$ on $[0,2]$ and $K=1100$ on $[0,21]$. The bounds extend to every interior tilt by the ratio estimate. Rational pivots are strictly positive throughout both covers. No sampling or generalized-eigenvalue rounding enters the certificates.

| Tilt interval | Subintervals | Upper constants for degrees 1 to 4 | Lower factor for degree two |
|---|---:|---|---:|
| $[0,2]$ | 64 | $4.07,\ 9.3,\ 16.7,\ 26.2$ | $1/3$ |
| $[0,21]$ | 106 | $42,\ 79,\ 113,\ 146$ | $1/1100$ |

Run **python -B tilted_cap.py --replay --small strong-coupling-caps.json** and **python -B tilted_cap.py --replay matched-caps.json**. These replays use Python rational arithmetic and the standard library. [Checker](tilted_cap.py) · [Small-coupling cover](strong-coupling-caps.json) · [Matched cover](matched-caps.json)

## Why the shape has a nonzero absolute gradient budget

Write $d_r=2(r-1)$ for the largest coordinate offset in the double average, and $\alpha=r^{-6}$ for the weight of one ordered pair of paths. Use the $y$ links at $x=d_r+1$ and the $x$ links at $y=d_r+1$. They occur only on the far boundary of one elementary $xy$ plaquette and never on any transport path. Use layers $0,1,r+d_r-1,r+d_r$ exclusive to one of the two shape anchors. We count only terminal links whose affected plaquette is reached by one or two ordered paths.

On its link fibre the shape vector is $b+\alpha\sum_\gamma O_\gamma\operatorname{Im}(a u^{\pm1}a')$. The fixed factors give a Haar isometry and each $O_\gamma$ is a proper adjoint rotation. The other shape is constant. Thus the quadratic part of $g$ on the fibre, up to its sign, has a zero eigenvalue in the real direction and imaginary eigenvalues those of $\alpha^2(\sum O_\gamma)^\top(\sum O_\gamma)$. The linear part is orthogonal to the traceless quadratic part in Haar Dirichlet energy. For any real symmetric $A$ the energy of $u^\top A u$ is $\tfrac23\|A-\operatorname{tr}(A)I/4\|_{\rm HS}^2$, by the sphere fourth moment and degree-two eigenvalue 8.

One path gives at least $\alpha^4/2$. With two paths the four eigenvalues of the unscaled matrix are $0,4,v,v$ for $0\le v\le4$, by the axis and rotation plane of $O_1^\top O_2$. The squared traceless norm is $8+(v-2)^2$, giving at least $16\alpha^4/3$. At $r=2$ there are eight distinct one-path and twelve two-path terminal links. For general $r\ge2$ the outermost two layers give eight one-path links by taking extreme tangential coordinates. On those layers taking tangential coordinate one step from an extreme gives at least four two-path links. On the two layers one step inward, the four extreme tangential links per layer each have two paths. These counts follow by decomposing a coordinate offset into two integers in $[0,r-1]$. The enumeration was separately checked at $r=2,3,4$. [Incidence checks](checks.py)

Each conditional tilt has magnitude at most $6\beta$. Summing the link contributions and using the lower comparison for the *full* degree-two polynomial gives $B_g\ge68\alpha^4/K$ for either certified range above. At arbitrary $\beta\ge0$ it gives the explicit refinement estimate
$$B_g\ge \frac{68}{r^{24}(1+3\beta)^3}.$$
This bound controls an observable whose unnormalized fluctuations can shrink under refinement. Its decay is relevant when converting an absolute trial gain into a uniform comparison for the normalized retained space.
