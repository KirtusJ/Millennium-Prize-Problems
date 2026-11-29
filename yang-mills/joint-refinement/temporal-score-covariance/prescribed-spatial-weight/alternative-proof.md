# Alternative proof using the eigenfunction equation and an explicit probability bound

**Author:** Kirtus Justus. Prepared with ChatGPT research assistance, 28 November 2026, America/Vancouver. This is an alternative proof for the prescribed four-cycle model in [README.md](README.md). It establishes a weaker positive coefficient without monotonicity of the vacuum. The construction and constants were shared across the same-session ChatGPT assignments; this is internal mathematical review, not external replication.

## Statement

Take the simple four-edge cycle with its full vertex gauge group $SU(2)^4$. On $M=SU(2)^4$, use normalized product Haar measure and the product of unit round $S^3$ metrics. Write

$$
 q(y)=\operatorname{Re}(y_0y_1y_2y_3),\qquad
 W_\beta(y)=e^{\beta q(y)^2},\qquad
 c_\beta(x,y)=e^{\beta\sum_i\langle x_i,y_i\rangle},
$$

where $\langle a,b\rangle=\operatorname{Re}(\bar a b)$ is the ambient Euclidean quaternion inner product. The spatial half-weight $W_\beta$ is prescribed **before** solving the transfer eigenfunction problem. Let $\Omega_\beta>0$ be the normalized Perron eigenfunction of

$$
 T_\beta=W_\beta K_\beta W_\beta,
 \qquad(K_\beta f)(x)=\int c_\beta(x,y)f(y)dy,
$$

with eigenvalue $\lambda_\beta$. Set $\phi_\beta=W_\beta\Omega_\beta$, and use the actual raw aligned vacuum conditional law

$$
 \mu_{\beta,x}(dy)=\frac{c_\beta(x,y)\phi_\beta(y)}{Z_\beta(x)}dy,
 \qquad Z_\beta=K_\beta\phi_\beta.
$$

Fix an imaginary quaternion unit $J$, put $u(t)=\cos t+J\sin t$, and choose

$$
 x_i=U:=u(\pi/8),\qquad v_i=UJ/2.
$$

Then $v$ is a unit horizontal tangent. Let $F_{\rm eff}(\beta,x)$ be the covariance of the normalized tangent score after conditioning on the full next-slice gauge orbit. The following conservative bound holds:

$$
 \boxed{\quad
 \liminf_{\beta\to\infty}\beta^{-2}
 \langle v,F_{\rm eff}(\beta,x)v\rangle
 \ge4\sin^2(1/64)>0.
 \quad} \tag{1}
$$

Consequently no bound $F_{\rm eff}\preceq C\beta I$, with $C$ independent of beta, holds even for this fixed graph and prescribed spatial action. The proof never replaces the true vacuum by a manufactured tail or an assumed asymptotic eigenfunction.

## 1. Spectral construction and symmetry of the true vacuum

At each finite beta, the kernel of $T_\beta$ is smooth, symmetric and strictly positive on the compact product manifold. It is compact on Haar $L^2$. For beta nonnegative, the tensor-power expansion of $e^{\beta\langle x,y\rangle}$ makes $K_\beta$ positive semidefinite; multiplication by $W_\beta>0$ preserves this.

The largest eigenvalue is positive and attained. A maximizing eigenfunction can be taken nonnegative, since replacing a real function by its absolute value cannot decrease its quadratic form. Strict kernel positivity makes that eigenfunction strictly positive; the eigenfunction equation then makes it smooth. Simplicity follows because a second real eigenfunction orthogonal to it would change sign, and taking its absolute value would strictly increase the maximal quadratic form. The same conclusion for complex functions follows by considering real and imaginary parts. Normalize $\int\Omega_\beta^2=1$.

Vertex gauge transformations preserve Haar measure, $q$, and the simultaneous temporal inner product. Thus the transfer commutes with them, and uniqueness of its positive normalized eigenfunction makes $\Omega_\beta$ gauge invariant. It also commutes with the center flip that multiplies one edge by $-1$: this sends $q$ to $-q$, preserves $W_\beta$, and is orthogonal on the temporal factor. Hence $\Omega_\beta$ is invariant under that flip as well.

On a single cycle, the holonomy conjugacy class is the complete gauge-orbit invariant. Write its angle as $\theta\in[0,\pi]$, with $q=\cos\theta$, and choose the smooth representative

$$
 y_i^\theta=u(\theta/4).
$$

The functions $W_\beta,\Omega_\beta,\phi_\beta,Z_\beta$ are therefore functions of $\theta$, and each is symmetric under $\theta\mapsto\pi-\theta$. The eigenfunction equation gives the key exact relation

$$
 \lambda_\beta\Omega_\beta=W_\beta Z_\beta,
 \qquad
 \boxed{\ \phi_\beta=\lambda_\beta^{-1}W_\beta^2Z_\beta.\ } \tag{2}
$$

Gauge projection of the transfer leaves this same vacuum and eigenvalue on the invariant sector. The raw conditional law above agrees with the projected physical transition on invariant responses.

## 2. A uniform logarithmic Lipschitz bound for the unknown factor

Differentiate $Z_\beta=K_\beta\phi_\beta$ in its argument, with beta and the entire tail held fixed. If $m_\beta(z)=\mathbb E_{\mu_{\beta,z}}Y$, then

$$
 \frac d{d\theta}\log Z_\beta(y^\theta)
 =\beta\sum_i\left\langle\frac d{d\theta}y_i^\theta,
 m_{\beta,i}(y^\theta)\right\rangle.
$$

Each representative link has speed $1/4$, and each mean quaternion has norm at most one. Thus

$$
 \left|\frac d{d\theta}\log Z_\beta(\theta)\right|\le\beta,
 \qquad
 e^{-\beta|\theta-\pi/2|}\le
 \frac{Z_\beta(\theta)}{Z_\beta(\pi/2)}
 \le e^{\beta|\theta-\pi/2|}. \tag{3}
$$

This controls the true eigenfunction's remaining factor without a derivative estimate on $\Omega_\beta$. It is a derivative in the frozen argument of a fixed integral, not a derivative in beta. The representative remains smooth at the class endpoints, so no regular quotient chart is needed there.

## 3. Orbital alignment, including uniqueness

For the orbit with angle $\theta$, the maximum temporal alignment is

$$
 F(\theta)=\max_{[y]=\theta}\sum_i\langle U,y_i\rangle
 =4\cos\left(\frac{\theta-\pi/2}{4}\right), \tag{4}
$$

and its unique maximizing configuration is $y^\theta$.

Here is the full argument. Put $a_i=d(U,y_i)$ and $s=|\theta-\pi/2|\le\pi/2$. Bi-invariance and the holonomy triangle inequality imply $s\le\sum_i a_i$. The candidate $y^\theta$ has loss $\sum_i(1-\cos a_i)=4(1-\cos(s/4))\le\pi^2/32<1$. A loss minimizer therefore has every $a_i<\pi/2$. On this interval $1-\cos a$ is strictly convex and increasing, so Jensen gives loss at least $4(1-\cos(s/4))$.

For equality all distances are $s/4$, and the final holonomy must be the point $u(\theta)$ nearest to $u(\pi/2)$ in its conjugacy class. If $0<\theta<\pi$, this is unique because the inner product of $J$ with $\cos\theta+\mathbf n\sin\theta$ is maximized only at $\mathbf n=J$. The two class endpoints fix the holonomy themselves. The intermediate products $y_0\cdots y_{k-1}U^{4-k}$ must consequently lie at equal distances on the unique minimizing geodesic from $u(\pi/2)$ to $u(\theta)$. Solving for successive factors yields $y_i=u(\theta/4)$. At $s=0$, all $a_i=0$ and the same conclusion holds directly.

Let

$$
 a_\beta(\theta)=\int_{SU(2)^4}
 \exp\left[\beta\sum_i\langle U,g_i y_i^\theta g_{i+1}^{-1}\rangle\right]dg.
$$

The group integral supplies the invariant probability on the orbit, including when its stabilizer changes. Thus $a_\beta(\theta)\le e^{\beta F(\theta)}$. If each gauge element lies within geodesic distance $r$ of the identity, each transformed link lies within $2r$ of its representative. Euclidean chord distance is at most geodesic distance, so the total alignment decreases by at most $8r$. If $b(r)$ denotes the normalized Haar mass of that group ball, then uniformly in $\theta$,

$$
 \boxed{\quad
 a_\beta(\theta)\ge b(r)^4e^{\beta(F(\theta)-8r)}.
 \quad} \tag{5}
$$

Here $b(r)=(2/\pi)\int_0^r\sin^2 t\,dt>0$. No stabilizer-volume normalization or nondegenerate stationary-point approximation is used.

## 4. Exponentially small mass near the symmetric class

The product of four Haar links has Haar-distributed holonomy. Its class-angle probability measure is

$$
 \rho(d\theta)=\frac2\pi\sin^2\theta\,d\theta.
$$

Using (2), the exact quotient distribution of the actual vacuum next step at the fixed $x$ is proportional to

$$
 a_\beta(\theta)e^{2\beta\cos^2\theta}Z_\beta(\theta)\rho(d\theta). \tag{6}
$$

The factor $\lambda_\beta^{-1}$ cancels on normalization. This formula retains the true vacuum; $Z_\beta$ has not been replaced by a trial function.

Set

$$
 d_0=1/16,\qquad \varepsilon=1/64,\qquad r=1/512,
$$

and let the bad interval be $B=\{|\theta-\pi/2|\le d_0\}$, while the good interval is $G=[0,\varepsilon]$. On $B$, (3)--(4) bound the integrand apart from $\rho$ by

$$
 Z_\beta(\pi/2)\exp\{\beta[4+2\sin^2d_0+d_0]\}.
$$

On $G$, (3)--(5) give the lower bound

$$
 b(r)^4Z_\beta(\pi/2)
 \exp\{\beta[4\cos(\pi/8)+2\cos^2\varepsilon-\pi/2-8r]\}.
$$

Define

$$
 \Delta=4\cos(\pi/8)+2\cos^2\varepsilon-\pi/2-8r
       -4-2\sin^2d_0-d_0.
$$

The elementary bounds $\cos t\ge1-t^2/2$, $\sin t\le t$, and $\pi<22/7$ imply

$$
 \Delta\ge
 2-\frac{(22/7)^2}{32}-\frac{11}{7}
  -\frac1{64}-\frac1{2048}-\frac1{128}-\frac1{16}
 =\frac{3359}{100352}>\frac1{32}. \tag{7}
$$

The last comparison has exact excess $223/100352$; it was checked by rational arithmetic. With the fixed positive constant

$$
 C_0=b(1/512)^4\,\rho([0,1/64]),
$$

the numerator integral on $B$ is at most its pointwise bound, while the denominator is at least the integral on $G$. Therefore

$$
 \boxed{\quad
 \mu_{\beta,x}(\theta\in B)
 \le\min\{1,C_0^{-1}e^{-\beta\Delta}\}
 \le\min\{1,C_0^{-1}e^{-\beta/32}\}.
 \quad} \tag{8}
$$

This is an asymptotic estimate with an explicitly positive, very small prefactor $C_0$. It is not offered as a useful numerical bound at the presently discussed Wilson pilot couplings.

## 5. Uniform orbital prediction without a quotient-regularity premise

Put $A(y)=\langle v,y\rangle$. On the uniquely aligned configuration,

$$
 A(y^\theta)=a_*(\theta):=2\sin\left(\frac{\theta-\pi/2}{4}\right). \tag{9}
$$

The conditional mean on an orbit,
$\bar A_\beta(\theta)=\mathbb E_{\beta,x}[A(Y)\mid\theta]$, uses only the temporal exponential: the invariant tail cancels. We claim

$$
 \sup_{\theta\in[0,\pi]}|\bar A_\beta(\theta)-a_*(\theta)|\longrightarrow0. \tag{10}
$$

To prove this, fix $\eta>0$. On the compact set of pairs $(g,\theta)$ satisfying $|A(gy^\theta)-a_*(\theta)|\ge\eta$, the alignment deficit $F(\theta)-\langle x,gy^\theta\rangle$ has a strictly positive minimum $\delta_\eta$. Otherwise a zero-deficit pair would contradict uniqueness of the maximizing **configuration** in (4). If the compact set is empty, the claim is immediate for that $\eta$.

Choose a small fixed gauge-ball radius $r_\eta$ such that $8r_\eta\le\delta_\eta/2$. Equation (5) bounds the orbital denominator below, so the conditional probability of this deviation is at most

$$
 b(r_\eta)^{-4}e^{-\beta\delta_\eta/2},
$$

uniformly in $\theta$. Since $|A|\le2$, its conditional mean differs from $a_*$ by at most $\eta+4b(r_\eta)^{-4}e^{-\beta\delta_\eta/2}$. First send beta to infinity, then $\eta$ to zero. This proves (10), including at $\theta=0,\pi$, where stabilizers are larger. Smooth gauge fixing and uniform Hessian nondegeneracy are unnecessary.

## 6. Exact centering and the effective lower bound

The tangent has unit norm, and its pairing with a gauge displacement $\xi_iU-U\xi_{i+1}$ telescopes, so it is horizontal. There is also an exact symmetry fixing the frozen configuration. Choose an imaginary unit $H$ orthogonal to $J$, set $k_i=U^{-i}HU^i$ for $0\le i<4$, $k_4=k_0$, and let $z_i=1$ except $z_3=-1$. Then

$$
 (\mathcal Fy)_i=z_i k_i y_i k_{i+1}^{-1}
$$

is a Haar-preserving orthogonal involution with

$$
 \mathcal Fx=x,\quad \mathcal Fv=-v,\quad
 q(\mathcal Fy)=-q(y).
$$

It is a gauge transformation composed with the one-edge center flip. The true tail is invariant under both, by Section 1. Thus the raw conditional law is invariant under $\mathcal F$, its angle law is symmetric under $\theta\mapsto\pi-\theta$, and $\mathbb E A=0$ exactly. The conditional mean $\bar A_\beta$ is odd under that reflection and is also centered.

The score in this unit direction is $\beta\bar A_\beta(\theta)$. Let $e_\beta$ be the uniform error in (10), and put $b_0=2\sin(1/64)$. Outside $B$, $|a_*(\theta)|\ge b_0$. Hence

$$
 \beta^{-2}\langle v,F_{\rm eff}(\beta,x)v\rangle
 =\mathbb E\bar A_\beta(\theta)^2
 \ge(b_0-e_\beta)_+^2
 \big(1-\min\{1,C_0^{-1}e^{-\beta/32}\}\big).
$$

Taking the lower limit proves (1). No limiting distribution of the unknown vacuum itself has been assumed or identified.

## Scope, failure boundaries, and validation

- The spatial action is prescribed: $\log W_\beta=\beta q^2$. The argument uses its actual Perron eigenfunction. This is stronger than the earlier construction that chose $W=\sqrt{\phi/(K\phi)}$ after specifying a tail.
- The beta-linear double-trace term is not the fundamental Wilson plaquette term. Its exact center-flip symmetry is essential to the two-sided centered-variance lower bound. No failure of the fundamental Wilson estimate follows.
- The theorem fixes a graph and a frozen noncentral slice and sends beta to infinity. It supplies no refinement construction, infinite-volume result, physical-time conversion, or statement at a fixed moderate beta.
- The full tangent covariance depends continuously on the frozen slice at each finite beta, and the true vacuum density is smooth and positive. Thus a strict violation of a proposed full-tangent $C\beta$ bound extends to an open set of positive vacuum measure at that beta, also invalidating a uniform full-tangent essential-supremum bound. The measure of those neighborhoods need not be bounded below uniformly in beta. No averaged-in-slice lower bound follows.
- No coarse fibre, matrix Poincaré weight, or admitted gate is fixed here. A full-tangent obstruction does not by itself refute the weighted directional target or its averaged prediction-class variant.
- The uniform orbital argument relies on uniqueness of the maximizing configuration, not merely uniqueness of its class angle. The proof above supplies that stronger statement. The posterior mean must remain transfer weighted; replacing it by a flat gauge average would destroy the argument.
- The [main proof](README.md#2-a-self-contained-sharp-curvature-estimate) supplies the sharp global estimate $\|\operatorname{Hess}\log W_\beta\|\le8\beta$. The probability argument here does not need that curvature estimate.
- Validation of this proof consists of the analytic derivation and the exact rational comparison in (7), replayed by [check.py](check.py). The separate [Galerkin diagnostics](numerics.md) are not used in the proof. No external peer review or formal proof-assistant verification is claimed.
