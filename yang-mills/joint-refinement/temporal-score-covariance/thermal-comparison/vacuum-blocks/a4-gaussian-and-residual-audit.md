# Audit of A4's physical-separation and signed-residual comparison

**Research author:** Kirtus Justus, with disclosed ChatGPT assistance.  
**Review prepared for:** Director B4, 29 November 2026.  
**Disposition:** No required mathematical correction found in the declared Gaussian comparison, its relative-source second moment, or the signed residual counterexample. The positive-transfer and finite physical mass statements have the scope stated by A4. This is a same-model-family analytical review, not external or formal certification.

## 1. Exact sources and reading scope

Both files were fetched and read in full at commit **`a6c773e6337dc21b68944a263c4c21456876e125`**, from `KirtusJ/Millennium-Prize-Problems`:

| File under `yang-mills/joint-refinement/transverse-response/` | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `GAUSSIAN_PHYSICAL_SEPARATION.md` | 14,056 | `a219ff471f0e8a326fd7b0aa8a67ea1bc1ff00c3` | `2bc420c9cbd29601539fe480e813d846cf6bdbb3378dfeba32c8935bddcbad27` |
| `LATE_COORDINATION_AND_RESIDUAL.md` | 14,391 | `68a4b0734d42f55e0cd5c14aac162cb5777e56cd` | `dd9ebec2fdbcbacc1b1baa3bbae6c9e1a216b2f85b10239c400cb08b05c9cb30` |

Immutable links: [Gaussian comparison](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a6c773e6337dc21b68944a263c4c21456876e125/yang-mills/joint-refinement/transverse-response/GAUSSIAN_PHYSICAL_SEPARATION.md), [late coordination and residual budget](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a6c773e6337dc21b68944a263c4c21456876e125/yang-mills/joint-refinement/transverse-response/LATE_COORDINATION_AND_RESIDUAL.md).

The supporting [NIST DLMF Mehler identity, 18.18.28](https://dlmf.nist.gov/18.18.E28), and its immediately displayed domain and positivity statement were retrieved. The reviewer independently matched its coefficients to the stated Gaussian transfer kernel. No complete DLMF chapter read is claimed.

The late note's summaries of G4's earlier localization and reflected-overlap arguments were read and examined as displayed, but this reviewer did not reopen their upstream G4 source files or recertify those separate theorems. Their scope is described in section 5 below. This review does not audit the separate three-dimensional rotor file or A4's complete branch-localization file. No source scripts, numerical histories, pilot/production arrays, formal files, or unread runtime receipts were used. File copying and hashes were mechanical bookkeeping only; there were zero scientific program runs or external model prompts.

## 2. Gaussian covariance and normalization checks

The Fourier multiplier for $b=d_s^*d_s\Pi_\ell S$ is $(\lambda I-ss^*)e_1\widehat S_1$. Its product with the original source is $\lambda_\perp|\widehat S_1|^2$, and its squared norm is $\lambda\lambda_\perp|\widehat S_1|^2$. The second identity uses $(\lambda I-ss^*)^2=\lambda(\lambda I-ss^*)$. It does not assume that $S$ itself is divergence free.

The periodic Green function in equation (6) has $\cosh\theta=1+[\lambda+(a\mu)^2]/2$. The homogeneous second-order recurrence holds away from zero. The jump fixes the factor $2\sinh\theta$, and the images produce the factor $1-e^{-P\theta}$. Direct subtraction gives the directed difference in equation (12), including its factor $e^{-(k+1)\theta}/(1+e^{-\theta})$. The sign is positive because $P-2k-1>0$. This check retains the periodic images and uses no continuum replacement.

For the massless spatial zero mode, removing the constant spacetime mode leaves a periodic mean-zero chain whose electric increment variance is $1-1/P$. This agrees with the limit of equation (19). That mode is absent from the retained nonzero band for $X$, but contributes correctly to the all-mode source variance $W_\mu$.

At each fixed colour direction, exponential tilting shifts the mean of $X$ by $hB_\mu u$ and leaves its covariance $V_\mu I_3$ unchanged. Its normalizer is independent of $u$. Therefore normalizing the full colour average gives a gain exactly $h^2B_\mu^2$. The baseline squared-observation variance is $6V_\mu^2$. Equation (9), $d_{\mu,h}=h^2B_\mu^2/(\sqrt6V_\mu)$, has the correct original denominator; it does not replace it with a source-variance denominator.

## 3. Distance scaling and the actual massive transfer gap

On the specified real symmetric band, each source Fourier factor has phase at most $1/2$ after removal of its center phase. The pointwise lower cosine bound gives $|\widehat S_1|\asymp\ell^2$. The band has $\asymp(N/\ell)^3$ modes. Together with $\lambda,\lambda_\perp\asymp\ell^{-2}$, $\theta\asymp\ell^{-1}$, and $C_p(0)\asymp\ell$, this gives $V_\mu\asymp\ell^{-2}$.

For $k/\ell\ge r_0>0$, $P\ge4k+2$, and bounded $a\mu\ell$, the directed difference is at most $Ce^{-ck/\ell}$; at a ratio also bounded above, it has a positive lower bound depending on that ratio interval. Inserting the band weights gives $B_\mu\le C\ell^{-1}e^{-ck/\ell}$, and $B_\mu\asymp\ell^{-1}$ only for fixed bounded ratios. The lower bound must not be taken uniform as the ratio tends to infinity. A4 makes that restriction explicitly.

The small-mass comparison in equation (14) is uniform over all allowed periods. The frequency change is $O((a\mu)^2\ell)$. Both relevant logarithmic Green-function derivatives are $O(\ell)$. The terms containing the potentially long period are controlled by $x/(e^x-1)\le1$; they do not introduce an uncontrolled factor of $P$. Since all band weights are nonnegative, relative mode estimates pass to their sums.

For the transfer kernel in equation (15), the exponent is
$$
-\frac12(1+\Lambda/2)(x^2+y^2)+xy.
$$
Take $\cosh\theta=1+\Lambda/2$ and oscillator scale $\gamma=\sinh\theta$. The Mehler kernel has cross coefficient $\gamma/\sinh\theta=1$ and diagonal coefficient $\gamma\coth\theta/2=\cosh\theta/2$, exactly the displayed kernel. Its eigenvalue ratio is $e^{-\theta}$. Multiplication by a positive Gaussian on both sides of positive Gaussian convolution also verifies positivity directly. For $\Lambda>0$, its Gaussian diagonal is integrable and the Hermite expansion is trace class.

There are finitely many spatial modes and vector/colour components at each regulator. Their tensor product has minimum oscillator frequency at the spatial zero mode when $\mu>0$. Thus the full comparison-model first excitation is exactly $2\operatorname{arsinh}(a\mu/2)/a\to\mu$. This is an actual gap in the declared full Gaussian Hilbert space, with the zero spatial mode included. The positive ultraviolet response is therefore compatible with a uniformly positive physical gap in that comparison. A local nonabelian Gauss-law projection and a Wilson identification are not supplied or needed for this counterexample.

## 4. Source second moment, uniform source variance, and the stronger continuation

For two independent unit directions $u,v$, Gaussian integration and cancellation of the normalizer leave $\exp(h^2W_\mu u\cdot v)$. The variable $u\cdot v$ is uniform on $[-1,1]$; its integral is $\sinh(h^2W_\mu)/(h^2W_\mu)$. The zero argument is interpreted by continuity. This verifies equation (17).

Put $r=e^{-\theta}$. The one-mode electric variance is
$$
\frac{2r}{1+r}\frac{1-r^{P-1}}{1-r^P}.
$$
For $P\ge2$, the second factor lies between $1/(1+r)$ and one. When $a\mu\le1$, the spatial eigenvalue plus squared mass is at most 13, so $r$ has a fixed positive lower bound. The variance is consequently bounded above by one and below by a positive constant uniformly in the mode and period. Parseval gives $c\ell\le W_\mu\le\ell$.

For the sharper estimate, splitting the electric-variance deficit into a hyperbolic-tangent term and the periodic image term yields
$$
0\le1-2[C(0)-C(1)]\le\frac12\sqrt{\lambda+(a\mu)^2}+\frac1P.
$$
The exact source gradient energy is $2+8\ell\sin^2(\pi/(2\ell))$: the longitudinal step has two endpoint jumps and each transverse sine contributes $4\ell\sin^2(\pi/(2\ell))$. Weighted Cauchy–Schwarz proves equation (20), hence $W_\mu/\ell\to1$ in the stated scaling. For fixed $h>0$, logarithms of the exact relative second moment divided by $\ell$ tend to $h^2$. Conversely bounded relative second moment forces $h^2W_\mu=O(1)$, hence $h^2=O(\ell^{-1})$ and the response vanishes. No dropped normalizer or dimensional factor was found.

A stronger self-contained continuation is supplied in `optimal-gaussian-source-cost.md`. For every normalized nonnegative $L^2$ source $g(Y)$, not only A4's exponential family, it proves
$$
|d(g)|\le\frac{B^2}{VW}\sqrt{\mathbb Eg^2-1}.
$$
It also solves the exact minimum-cost problem for a fixed positive target. With $\eta=B^2/(VW)$, $m=3+\sqrt6d_*/\eta$, and $U=|Y|^2/W\sim\chi^2_3$, the minimizer is the normalized positive part $(U-t)_+$, where $t$ is fixed by its target moment. The optimal logarithmic cost is
$$
\frac m2-\frac12\log m+\frac12\log(2\pi)-2+O(m^{-1}).
$$
At a fixed separation-to-width ratio, $\eta\asymp\ell^{-1}$, so every source shape maintaining a fixed positive response pays an optimal $\exp(\Theta(\ell))$ relative-second-moment cost. This assertion concerns only sources measurable with respect to the same three-component $Y$. It is not a uniform bound for the full field algebra, Wilson sources, or arbitrary additional correlated source variables.

## 5. Scope of the late note's G4 summaries

The displayed longest-segment reasoning in the late note uses at most five straight segments, removes at most eight endpoint perimeter links, and relies on the original insertion being exterior measurable under that conditioning. It bounds each law's spatial pair expectations before taking the difference of means. The row-sum exponent is three spatial dimensions. The displayed original-normalization deletion error has exponents $19+7/128-20<0$ and $19+4/64-40<0$ at radius power 40. These algebraic and scope statements are consistent with the displayed proof.

The reflected-overlap summary distinguishes the site-centered undifferentiated factor from the cell-centered differentiated factor. The first carries an antipodal subtraction, while the even-cycle cell reflection has no fixed site. Retaining half of each signed transverse overlap gives a quadrant amplitude at least $b/4$; controlling the deleted tail by $\sqrt{\ell/R}=o(b)$, and then using the two-square inequality, gives the coefficient $1/32$. The calculation is explicitly at fixed ratio and retains no claimed physical-time uniformity.

Those passages correctly stop at mean localization and a Gaussian gain. They do not claim variance equivalence, a Wilson response sign, or a complete continuum observable. The present reviewer did not reopen the upstream G4 proofs; the scope here is the displayed A4 summary, with the pre-existing B4/G4 source audit remaining a separate record.

## 6. Signed residual identity and its counterexample

For every predictor $n_g$ of unit length, the coefficient $a_g=\widetilde\nu(n_g\cdot V_g)$ makes $R_g=V_g-a_gn_g$ orthogonal to its predictor in the tilted $L^2$ space. Expanding its squared norm gives exactly $\nu|V_g|^2=a_g^2+\widetilde\nu|R_g|^2$, regardless of the dependence of the prediction direction on the field. Summing therefore gives the signed budget $(A-D)/\sigma$. Positivity of residual norms alone does not force $D<A$. The displayed sufficient condition requires an aggregate error over all groups, which is the correct quantifier.

For the radial Gaussian source $\exp(hn\cdot Y-r|Y|^2/2)$, completing the square gives posterior variance $W/(1+rW)$ and mean $hWn/(1+rW)$ for $Y$. Applying the Gaussian conditional law of $X$ then gives mean $hBn/(1+rW)$ and covariance $[V-rB^2/(1+rW)]I_3$. The latter is nonnegative by $B^2\le VW$. The net shift is exactly
$$
B^2\left[\frac{h^2}{(1+rW)^2}-\frac{3r}{1+rW}\right].
$$
At $V=W=h=r=1$, this is $-5B^2/4$, whereas the aligned mean is $B/2$. At $r=0$ the shift is positive; at $r>0$ and $h^2=3r(1+rW)$ it is zero with a nonzero aligned mean when $B\ne0$. Thus all signs are permitted under the abstract assumptions.

Three independent stationary unit-variance Ornstein–Uhlenbeck coordinates with one-step correlation $0<\rho<1$ realize $B=\rho^k>0$ at separated times. Conditional expectation of Hermite polynomials gives transfer eigenvalues $\rho^{n_1+n_2+n_3}$, which are positive. The Hamiltonian gap is $-\log\rho$, while the Markov-operator gap is $1-\rho$; the note distinguishes them correctly. The radial source acts at one time and leaves the positive transfer operator unchanged. Its additional quadratic penalty is explicit, so the example does not silently replace the actual Wilson source.

## 7. Consequence for the next proof obligation

The audited counterexamples close two inferential shortcuts: fixed ultraviolet ratios cannot determine a physical gap, and aligned colour means cannot determine the sign of a squared-observation response. The new source-cost theorem also closes the attempt to repair the same three-variable Gaussian witness merely by choosing a different bounded-cost source shape.

At fixed positive physical time, an actual positive bounded-cost response would still give only a lower bound on a particular transfer matrix element. In a unique-vacuum setting this gives an upper bound on a possible gap. A positive gap proof requires an upper bound on the entire centered physical slab norm; source and observable controls must refer to the same theory and physical units. Neither these audits nor the source-cost continuation supply that uniform Wilson bound or a nontrivial four-dimensional continuum construction.
