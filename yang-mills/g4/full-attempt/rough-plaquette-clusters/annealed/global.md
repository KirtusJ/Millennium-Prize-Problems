# Following the physical global mode through two periods

As a control for the two-period trace, consider a compact $U(1)$ electric Hamiltonian on an oriented spatial circle of $L$ links. Two static occupation numbers $b_+,b_-\in\{0,1\}$ at vertices $0,r$ carry opposite unit charges, $0<r<L$. The electric variables $n_i$ are integers. Take $H=h\sum_i n_i^2+M(b_++b_-)$ with $h>0,M\ge0$. There are no hopping or magnetic terms. Gauss projection imposes $n_i-n_{i-1}=q_i$ at every site. Summing around the circle forces $b_+=b_-$, so there are precisely two charge sectors. Write $n=n_{L-1}$. In the pair sector $r$ consecutive links carry $n+1$ and the other $L-r$ carry $n$. In the empty sector every link carries $n$.

**Two-period check.** Write $f=r/L$, $u=t hL$ and $\Theta_u(f)=\sum_{n\in\mathbb Z}e^{-u(n+f)^2}$. Completing the electric square and tracing over the allowed states gives
$$
 Z(t)=\Theta_u(0)+e^{-2tM-u f(1-f)}\Theta_u(f).
$$
Use the very same Hamiltonian at $2t$ by doubling $u$ and $tM$. Charge-conjugate spatial separations $r$ and $L-r$ agree by $n\mapsto -n-1$ in the pair sum. The empty and pair sectors use distinct theta factors. Freezing $n=0$ in both sectors chooses a reference electric flux and generally changes $Z(t)^2/Z(2t)$.

Poisson summation gives $\Theta_u(f)\le\Theta_u(0)$ because each Fourier term has a positive Gaussian coefficient times $\cos(2\pi kf)$. Direct pairing $n,-n$ in the original sum gives $\Theta_u(f)\ge e^{-uf^2}\Theta_u(0)$; one may first translate $f$ by an integer to minimize $|f|$. A sum truncated to $|n|\le k$ has tail at most
$$
 2\,\frac{\exp[-u(k+1-|f|)^2]}{1-\exp[-u(2(k+1-|f|)+1)]}
$$
for $k+1>|f|$, by a geometric bound on consecutive Gaussian terms. The [control](controls.py) compares both periods to a direct solution of every local Gauss constraint on small circles. It also compares the full and fixed-reference ratios on one physical trajectory. If the physical circumference is fixed, $h=g^2a/2$ with $aL$ constant and a common rational $f$, the trace is exactly independent of the compatible mesh, since $hL$ and $f$ are unchanged.

For Dimock's noncompact QED in three Euclidean dimensions, the averaged Wilson lines are constrained in §4.1. Equation (524) concerns the constrained partition ratio on the unit cube. The spatial global-mode measure, the temporal Gauss projection with dynamical matter, and a comparison at two time periods with the same action still need to be identified. The circle computation gives an explicit two-period example where retaining the global flux and the matter-sector dependence can be checked separately. [Dimock, §§4.1 and 4.3](https://arxiv.org/pdf/2009.01156v2) · [Sulejmanpasic and Gattringer, compact abelian lattice fields](https://doi.org/10.1016/j.nuclphysb.2019.114616)
