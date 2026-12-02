# Independent checks on Z4's two-period seam interpolation

Z4's v2 control compares the physical traces on a single $2n$-torus and two $n$-tori, at the same bare Wilson action. At the [inspected revision](https://github.com/KirtusJ/Millennium-Prize-Problems/commit/91b9165d207c15dcd7dc0a03fdd5e1a12ef5a6bb), the two sensitive $1+1$ controls report complete node data and the three $2+1$ files contain run headers. The results below provide finite-regulator tests in all dimensions and exact numbers for the controls. They impose no additional work on the ongoing chains. [Estimator](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/91b9165d207c15dcd7dc0a03fdd5e1a12ef5a6bb/yang-mills/z4/femto/seamratio_v2.py) · [Control readings](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/91b9165d207c15dcd7dc0a03fdd5e1a12ef5a6bb/yang-mills/z4/femto/seamratio_v2_control_d2v2_result.txt)

Let $a$ be the interpolation parameter, $D=S_{\rm rew}-S_{\rm orig}$, and $Z(a)$ the corresponding partition function. Here $a$ denotes no lattice spacing. At $a=1$ the two replicas close separately, and at $a=0$ the closure exchanges them. Write $\Gamma=Z(1)/Z(0)$. There are $m=2(d-1)L^{d-1}$ affected plaquettes of each type. The action uses $1-\operatorname{Re}U_p$, with $\operatorname{Re}=\operatorname{Tr}/2$. The simple identities
$$
 (\log Z)'=-\beta\mathbb E_a D,\quad
 (\mathbb E_a D)'=-\beta\operatorname{Var}_a D,\quad
 \mathbb E_0 D=m\,p_{2n},\quad \mathbb E_1 D=-m\,p_n
$$
use the ordinary mean normalized temporal plaquette $p_k$ on the $k$-torus. At either endpoint each wrong-closure plaquette has mean zero: choose a gauge rotation at one unmatched spatial-link endpoint on the wrong target slice. Its fundamental matrix occurs once in that trace; Haar integration kills it. The other endpoint is distinct for $L\ge2$, and the two seam targets are distinct. At the direct endpoint the transformations in the two separate replicas are independent.

### Nonnegative coefficients at the seam midpoint

For $n\ge2$, $Z((1+z)/2)=\sum_{k\ge0} A_k z^k$ has **nonnegative** coefficients. An even coefficient runs only through the symmetric replica space and an odd one only through the antisymmetric space. The proof applies to the finite Wilson regulator with its spatial weight, link Haar integrals and gauge projection.

Cut the two strips at their closing temporal links and write $X=(X_1,X_2)$ for their exit spatial slices and $Y=(Y_1,Y_2)$ for their entrance slices. Each $X_j,Y_j$ is an array of unit quaternions, represented as a real vector with four coordinates per spatial link. Use square roots of the spatial Wilson weight symmetrically in the one-step transfer $T$. The interior integration is $(T^{n-1})^{\otimes2}$ with separately gauge-invariant endpoints. The remaining spatial half-weights at the two cuts are the same positive multiplication $M$ on the two-copy slice. Hence the strip operator in the contraction with the closing kinetic kernel is $B=M(T^{n-1})^{\otimes2}M$, positive and invariant under replica exchange. The two seam temporal-link arrays act as separate spatial site-gauge rotations on the exit slices before contracting with either target. They can be absorbed into the $X$ integration because the strip kernels and spatial half-weights are invariant under those rotations, even though the interpolated seam terms separately mix the two gauge systems. This step uses the actual common temporal links in Z4's two candidate closures.

Set $S_X=(X_1+X_2)/\sqrt2$ and $D_X=(X_1-X_2)/\sqrt2$, and similarly for $Y$. The class function of one seam plaquette is the Euclidean dot product of its rotated exit and entrance quaternions. Apart from the same positive $z$-independent normalization, the result is $\operatorname{Tr}(BK_z)$ with kernel
$$
 K_z(X,Y)=\exp(\beta S_X\cdot S_Y)\exp(\beta z D_X\cdot D_Y).
$$
The $k$th Taylor kernel is the Gram kernel of tensor features: expand the first exponential into the tensors $S_X^{\otimes h}$ and use $D_X^{\otimes k}$ in the second, with the square roots of their nonnegative factorial weights. The uniformly convergent series of features has integrable squared norm on the compact slice. Thus each coefficient is a positive trace-class kernel and its contraction with bounded positive $B$ is nonnegative. Compactness also justifies the entire scalar expansion at each regulator. Exchanging the copies flips $D$ and fixes $S$ in each endpoint, giving the parity assertion. With $z=1$ the even and odd sums equal, respectively, $\tfrac12[(\operatorname{Tr}T^n)^2+\operatorname{Tr}T^{2n}]$ and $\tfrac12[(\operatorname{Tr}T^n)^2-\operatorname{Tr}T^{2n}]$ in common physical trace normalization.

Consequences that can be tested without controlling any continuum limit are $Z(a)\ge Z(1-a)$ and $Z^{(k)}(a)\ge0$ for $1/2\le a\le1$ and every $k\ge1$. In particular $\mathbb E_a D^{2j+1}\le0$ on that half, including the midpoint. Midpoint odd coefficients can be estimated without subtracting integrals over the entire interpolation; controlling the *sum* at $z=1$ uniformly through refinement remains a separate obligation. In parity notation $\Gamma<2$ is equivalent to $\sum_{\rm odd} A_k<\tfrac13\sum_{\rm even} A_k$. Coefficient positivity by itself gives no such upper bound. The finite controls below put $\Gamma$ on opposite sides of two.

### Exact sensitive controls and a bounded bridge

There is a finite sufficient test with a deterministic truncation allowance. Set $x=\beta m$ and divide every coefficient by $A_0=Z(1/2)$. The midpoint moment identity gives $0\le A_k/A_0\le x^k/k!$ since $|D|\le2m$. If $K+1\ge2e x$ then the sum of the normalized tail is at most $2^{-K}$ by $j!\ge(j/e)^j$ and the ratio test. Let $E_K,O_K$ denote the even and odd partial sums through degree $K$, normalized by $A_0$. If $E_K-3O_K>3\,2^{-K}$ then $\Gamma<2$. If $E_K-3O_K<-2^{-K}$ then $\Gamma>2$. The exact finite-cutoff obligations thus reduce to a scalar midpoint distribution and a controlled tail, at degree of order coupling times seam area. Uniform margin through refinement and reliable high-moment estimates are still needed. The [finite quaternion-group calculation](seam_check.py) independently evaluates the swap trace, the direct trace and 30 midpoint coefficients with explicit outgoing gauge averaging.

For $d=2$, $n=2$, $\beta=8$, the character sum on area $A=L n$ gives
$\Gamma=(\sum_{k\ge1}I_k(8)^A)^2/\sum_{k\ge1}I_k(8)^{2A}$. To compute $p_A$ take the per-plaquette log derivative of the same constant-restored partition function. This weights $I_{k+1}/I_k+(k-1)/8$ by $I_k^A$. The [rational replay](seam_check.py) uses positive power series for $I_k(8)$ with geometric remainder bounds, then $I_{k+1}/I_k\le4/(k+1)$ from termwise comparison for the infinite character tail. Standard errors in the last column come only from Z4's deposited binned means.

| Spatial side | Rational interval for $\Gamma$ | $\mathbb E_0D$ | $\mathbb E_1D$ | Absolute log discrepancy / reported SE |
|---|---|---:|---:|---:|
| 4 | $[1.424759547,1.424759548]$ | $6.56245459$ | $-6.59611889$ | $1.44$ |
| 2 | $[2.086653543,2.086653544]$ | $3.29805944$ | $-3.33501764$ | $0.28$ |

The monotonicity of $\mathbb E_a D$ permits deterministic left/right rectangle bounds if the node expectations are certified. Using the reported point means as if exact gives log intervals about $[-3.91,4.75]$ and $[-1.39,2.83]$. These illustrative intervals show why the sign check alone does not certify the threshold at this node count.

There is also a discretization-free identity for any adjacent nodes $u<v$. Write $t=\beta(v-u)D$ and $f(t)=1/(1+e^t)$. Multiplication by the density ratio and $f(t)=e^{-t}f(-t)$ give
$$
 Z(v)/Z(u)=\mathbb E_u f(t)/\mathbb E_v f(-t).
$$
The product telescopes exactly from zero to one. Both readings are bounded, and choosing $2\beta m(v-u)\le1$ bounds each below by $1/(1+e)$. Larger spacings still give an identity with possibly worse overlap. The published node means alone do not determine these nonlinear readings. They can be accumulated directly on subsequent streams. Any finite-volume confidence statement still needs valid uncertainty control for the sampling chains. This is the zero-offset form of Bennett's acceptance-ratio identity. [Bennett](https://doi.org/10.1016/0021-9991(76)90078-4) · [Z4's physical trace criterion](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36)
