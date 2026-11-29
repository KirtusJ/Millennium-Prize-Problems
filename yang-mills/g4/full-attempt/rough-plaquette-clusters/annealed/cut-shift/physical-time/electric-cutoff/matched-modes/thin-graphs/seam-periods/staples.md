# A finite list of bounded staple measurements for a one-time gap test

The [link-by-link information bound](reveal.md) admits a derivative-free variant in the actual four-dimensional Wilson law. It quantifies the error of missing higher spins even if the first excitation has no known overlap with any prescribed set of Wilson loops.

Let $s=S_{i-1}$ be the already revealed spatial links of one slice, $u$ its next link, and $y$ the entire opposite slice on a $2h$-step thermal circle. Neither conditioning set fixes $u$. Given *all* other links, its Wilson heat-bath density is
$$
 k(u\mid\xi)=\frac{\exp[\kappa\,\operatorname{ReTr}(uV^{-1})/2]}{2I_1(\kappa)/\kappa},\qquad 0\le\kappa\le6\beta .
$$
Here $\kappa V$ is the quaternion sum of the six oriented staples times $\beta$, with adjoints chosen to give this displayed action. Set nonconstant coefficients to zero when $\kappa=0$. Haar is normalized. For unitary spin $l/2$ put $d_l=l+1$ and $A_l(\xi)=a_l(\kappa)\pi_l(V)$, $a_l=I_{l+1}/I_1$. Central convolution gives $\mathbb E[\pi_l(u)\mid\xi]=A_l(\xi)$. The two predictive densities $f_{s,y}$ and $f_s$ of $u$ are mixtures of this single-link law with their respective *normalized*, generally different exterior distributions. Their Fourier matrices for $l>0$ differ by
$$
 M_{il}=\mathbb E[A_l\mid S_{i-1},Y]-\mathbb E[A_l\mid S_{i-1}].
$$
These are single-link matrix functions in the same frame. They need not be central conditional on the revealed links. Define
$$
 B_K=\sum_{i=1}^E\sum_{l=1}^K d_l\,\mathbb E\|M_{il}\|_{\rm HS}^2 .
$$
Peter–Weyl Parseval gives the exact identity $B_\infty=\sum_i\mathbb E_{s,y}\int|f_{s,y}-f_s|^2du$. This step retains all orientations and uses the dimension factor once. Every conditional increment can be read as the difference between two expected real Hilbert–Schmidt dot products of $A_l$ evaluated on two conditionally independent completions, conditioned first on $(s,y)$ and then on $s$. The tower property proves this variance identity. Each single dot product multiplied by $d_l$ has absolute value at most $d_l^2$. No ground-state wavefunction or spatial mixing constant enters. [Original Wilson action](https://doi.org/10.1103/PhysRevD.10.2445) · [One-link character normalization](ring.md)

Each conditional density is at least $e^{-12\beta}$ by the six-plaquette oscillation comparison in the preceding note. The elementary $D(f\|g)\le\int(f-g)^2/g$ bounds the information by $e^{12\beta}B_\infty$. A second estimate costs only a factor linear in $\beta$: the log ratio has oscillation at most $24\beta$ since the two log densities each have oscillation at most $12\beta$. Bound relative entropy by the symmetric sum of the two relative entropies, which equals $\int(f-g)\log(f/g)$. The latter is at most $24\beta$ times total variation. Haar has total mass one. Cauchy–Schwarz over the link, the conditioning data, and the link index now gives
$$
 I_h\le \min\{e^{12\beta} B_\infty,\;12\beta\sqrt{E B_\infty}\}.
$$

### Explicit allowance for high spins

Termwise comparison of the positive Bessel series gives $a_l(\kappa)\le(\kappa/2)^l/(l+1)!$. For $l\ge6e\beta$ this is at most $2^{-l}$. Thus for $K\ge\max(1,\lceil6e\beta\rceil)$,
$$
 0\le B_\infty-B_K\le b_K
 =4E\sum_{l>K}(l+1)^2\,4^{-l}
 \le 12E(K+2)^2\,4^{-(K+1)} .
$$
The first inequality in the bound uses $\|M_{il}\|_{\rm HS}\le2\sqrt{d_l}\,2^{-l}$. For the second the successive term ratio is at most $(4/3)^2/4$ for $K\ge1$, so even a factor 2 suffices in place of 3. Constants are intentionally conservative. Therefore put
$$
 b=\min\{e^{12\beta}(B_K+b_K),\ 12\beta\sqrt{E(B_K+b_K)}\}.
$$
If a certified $b<\log 2$ holds, the complete physical gap satisfies $\Delta\ge-\log(e^b-1)/(2ha)$. At fixed physical box and logarithmic bare coupling, an additive allowance less than any fixed $\epsilon$ in the first information bound needs only $K=O(\beta+\log(E+1)+\log(1/\epsilon))$; the polynomial factor in $K$ is absorbed by increasing the constant. For a time-first exponential test with target error $e^{-2ham}$ the same argument allows $K$ to grow also linearly in $ham$.

A spanning tree may be revealed first with zero contribution from those tree links; general nonzero increments live on the remaining cycle edges. They use a *local staple conditional on all the exposed coarse information and the opposite slice*. Replacing those conditionals by the unconditional mean would erase the signal. All matrix observations are bounded at each spin; obtaining simultaneous upper bounds on their conditional responses with controlled statistical or analytic error remains the four-dimensional problem. A fixed spin truncation independent of the coupling, or a simulation of unconditional plaquette means, does not implement this test.
