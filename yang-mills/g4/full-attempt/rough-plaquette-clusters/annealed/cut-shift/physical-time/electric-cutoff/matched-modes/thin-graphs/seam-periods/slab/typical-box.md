# The physical-box threshold fails on typical ultraviolet Wilson boundaries

Use the actual four-dimensional periodic isotropic $SU(2)$ thermal ensemble on the logarithmic refinement. Place a nonwrapping cube of link tails of side $R\to\infty$ with $R^5/\sqrt\beta\to0$, well inside the lattice periods. Condition on all links outside the cube and denote its weighted Dirichlet gap by $\gamma_R(\xi)$, with the tent weight of the [physical-box test](boxes.md). The conclusion holds also if the infimum is restricted to interior gauge-invariant functions:
$$
 \mathbb P_\mathrm{Wilson}\{R^2\gamma_R(\xi)<14\}\ \longrightarrow\ 1.
$$
The sufficient threshold from the [incidence count](coefficients.md) is 45. This failure occurs with probability tending to one, so discarding exceptional boundaries cannot repair the test at these scales. On boxes with $aR$ bounded away from zero the conclusion is open.

### Compact curls stay fluctuating after the exterior is revealed

Take a fixed smooth spatially and temporally compact one-form $b$ inside the open unit four-cube. Put $b_R(e)=R^{-1} b(x_e/R)$ and use the **exact** discrete two-form $f_R=db_R$. Let $Z_R=F(f_R)$ be its three common-root colour components with paths entirely inside the cube. For almost all exterior data in the sense of convergence in probability, its conditional law tends weakly to the centered three-component Gaussian of covariance $\sigma^2 I$, $\sigma^2=\|db\|_2^2$. In particular conditional expectations of each fixed bounded continuous function converge in $L^1$ of the exterior. This proof does not need quantitative control of a harmonic zero mode.

Here is the conditional identity. In a fixed root-colour axis vary link $e$ by left multiplication at speed $1/\sqrt\beta$, transporting that axis by an $e$-avoiding path. Haar integration by parts remains valid after inserting any exterior test bounded by one since all varied links are internal. Let $\Phi=e^{it\cdot Z_R}$ for fixed $t\in\mathbb R^3$. The log-density derivative with minus sign is the corresponding component of $J_e=(d^*F)_e$ plus an $O_{L^p}(R^2/\sqrt\beta)$ error. This is the incidence of the six face curvatures, after comparing root paths through fillings of area $O(R^2)$. The variation of $Z_R$ is the root-axis vector times $(d^* f_R)_e$, plus an error $O_{L^p}(R^2/\sqrt\beta)$. Indeed an incident face gives its signed identity derivative up to its face and frame errors, and a changed frame of a nonincident face contributes a commutator times $1/\sqrt\beta$. Sum with $\|f_R\|_1=O(R^2)$. Single-plaquette pressure controls each needed moment. These are the infinitesimal versions of the [rooted update estimates](ultraviolet.md).

In particular the test has the same paths for every varied link. Only the variation axis uses a bypass. For an original path $P$ containing $e$, the logarithmic derivative $\dot P P^{-1}$ under the scaled variation has norm at most $1/\sqrt\beta$ because the path is simple. Its contribution to a transported imaginary face vector is the commutator with $F_p$, bounded by $2|F_p|/\sqrt\beta$. If the varied link is in the face, its directly inserted generator compared to the chosen bypass axis traverses the closed difference of two paths of length $O(R)$. Sorting the two coordinate words fills that loop by $O(R^2)$ elementary faces. Hölder and pressure bound the direction error by $O_{L^p}(R^2/\sqrt\beta)$. Thus the full derivative error is bounded by $C_p[\|f_R\|_1+R^2\sum_{p\ni e}|f_R(p)|]/\sqrt\beta$. Both operations use the same original rooted observable. A fixed compact support collar leaves room for each bypass inside the conditioned cube.

Multiply by $b_R(e)$ and sum. Its $\ell^1$ norm is $O(R^3)$, and $\langle b_R,d^* f_R\rangle=\|f_R\|_2^2$. Thus, in $L^1$ of the conditional exterior, for each coordinate $\alpha$,
$$
 \mathbb E[Z_R^\alpha e^{it\cdot Z_R}\mid\xi]
 = i t_\alpha\|f_R\|_2^2\,\mathbb E[e^{it\cdot Z_R}\mid\xi]
   + O((1+|t|)R^5/\sqrt\beta).
$$
The error bound follows by testing against arbitrary exterior phases or by conditional Jensen applied to the explicit errors. Integrate the characteristic-function differential equation on the segment from $0$ to $t$. Its Gaussian propagator has norm at most one and $\|f_R\|_2^2\to\sigma^2$. This proves conditional characteristic convergence in $L^1$. For bounded smooth tests such as the Gaussian readout and its derivatives one may integrate directly against their integrable Fourier transforms. More generally use compact approximation and tightness in probability of the conditional laws: unconditional tightness follows from the characteristic convergence and the expected conditional tail is the unconditional tail.

### A conditional relaxation trial

Use $Y_R=\Phi(Z_R)$ for a smooth bounded radial $\Phi$ with bounded first two derivatives. The cube root and all paths are internal. Conditional on each exterior this function is invariant under all interior gauge rotations. The weighted conditional Dirichlet form satisfies
$$
 R^2\mathcal E_{\xi,w}(Y_R)\ \longrightarrow\
 \frac16\int_{[0,1]^4} w_*(x)|\delta db(x)|^2\,dx\
             \mathbb E|\nabla\Phi(Z)|^2,\qquad
 w_*(x)=2\min_j(x_j,1-x_j)
$$
in probability for the exterior, with $Z\sim N(0,\sigma^2 I)$. Its conditional variance tends in probability to $\operatorname{Var}\Phi(Z)$.

To check the conditional Dirichlet step, use one half of the sum of squared update differences, with the same fixed exterior. Write $c_e=(d^* f_R)_e=O(R^{-3})$. In (2) of the ultraviolet note the paired error, squared and summed on the $R^2$ time scale, is $O(R^{10}/\beta)$. Cauchy–Schwarz controls the cross term by $O(R^5/\sqrt\beta)$. The bounded scalar Taylor remainder contributes $o(1)$ at this scale. Formula (3) there gives the conditional covariance $I/6$ and drift $-J_e/6$ in the old configuration. Both expansions are local and only use pressure and the root fillings. The empirical squared-drift matrix satisfies
$$
 R^2\sum_e w_e c_e^2(J_e J_e^\top-6I)\longrightarrow0\quad\text{in }L^2 .
$$
For clarity at this larger scale, apply the same integration by parts just above with $b_R$ replaced by one or two unit link probes in any chosen colour directions. Their $\ell^1$ norms are bounded, as are those of their curls, and possible root mismatches still cost $O(R^2/\sqrt\beta)$. This yields the joint Gaussian characteristic identity with covariance equal to the two curl inner products. For disjoint face stars the latter is zero off diagonal and six on the diagonal. Pressure gives uniform eighth moments. Thus the squared components have uniformly vanishing covariance for disjoint stars, by characteristic convergence and truncation, and the conclusion for matrices follows by polarization. Each of the $O(R^4)$ empirical weights is $O(R^{-4})$, and each star overlaps only boundedly many others. This proves the displayed concentration even with the deterministic cube weights. Multiplication by the common bounded gradient of $\Phi$ and conditional Jensen preserve $L^1$ errors. The remaining conditional expectation of $|\nabla\Phi|^2$ is settled by the compact-curl identity. Discrete difference convergence gives the continuum integral.

### A trial strictly below 14

Temporarily take $b=\prod_{j=1}^4\sin^2(\pi x_j)\,dx_1$ on the unit cube and zero outside. It belongs to $H^2_0$ by its vanishing value and first derivative at the faces. Inward dilation followed by convolution gives the required smooth compact approximants. For $\Phi(z)=\exp(-\eta|z|^2/(2\sigma^2))$, the Gaussian ratio $\mathbb E|\nabla\Phi|^2/\operatorname{Var}\Phi$ tends to $2/\sigma^2$ as $\eta\downarrow0$, by the second and fourth moments. It suffices to bound $\int w_*|\delta db|^2/(3\|db\|^2)$. Without the weight this is $8\pi^2/3$. The tent appreciably lowers it.

Write $u=\sin^2(\pi x)$ and integrate $A=u^2,\ B=(u')^2,\ C=(u'')^2,\ D=u''u$ on $[r,1-r]$, using the letters also for the resulting four integrals. Then $\|db\|^2=3B(0)A(0)^3$. The squared codifferential integral on the central cube of this side is
$$
 J(r)=3CA^3+(6D^2+3B^2)A^2 .
$$
In component 1 the three pure second derivatives add. The other three components are mixed derivatives involving axis 1. Layering the tent gives the numerator $2\int_0^{1/2} J(r)dr$. The integrand decreases by nested domains. Thirty-two left/right rectangles and outward rational trigonometric enclosures give the interval $[12.7736,13.5962]$ for the limiting weighted quotient. The [rational replay](typical_box_check.py) verifies these bounds from Machin's formula and Taylor remainders. Fix a sufficiently close smooth approximant, then a sufficiently small **fixed** $\eta>0$. The quotient is strictly below 14. Conditional convergence and the variational principle prove the probability statement.

**A rate on the full Wilson torus.** Taking $R=\lfloor c\beta^{1/10}\rfloor$ with sufficiently small fixed $c>0$ gives $g_{\rm stochastic}\le C\beta^{-1/5}$ on logarithmic refinement. Use the same invariant trial on the full torus. The characteristic error on bounded Fourier sets is now $O_t(c^5)$. For the Gaussian readout and its square cut off their integrable Fourier tails first, then choose $c$ small. The variance stays bounded below. The update estimates give an unconditional unweighted Dirichlet upper bound $C(1+R^{10}/\beta)/R^2$ by squared Lipschitz increments. This upper bound restricts the speed of the auxiliary dynamics. Inferring a physical lower energy bound requires an auxiliary **lower** estimate on the physical-scale boxes.
