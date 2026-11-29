# A compact Wilson box where one face gives a uniform middle-slice shift

This calculation holds the lateral links and the upper time face fixed at identity. Compare lower boundary identity with the unit sine wave on that face. It gives a positive result for a single spatial Dirichlet mode in the interacting measure, with an explicit limit. The periodic measurement uses a different spatial test and integrates the exterior.

Let the box be $[0,m]\times[0,\ell]^3$ with even $m=j\ell$, fixed $j\ge1$ and $m\le\beta^{1/64}$. The one-colour unit wave $S$ occupies direction 1 and has value $2\sin(\pi x_2/\ell)\sin(\pi x_3/\ell)/\ell$. At the lower face prescribe either identity or $\exp(S_e u/\sqrt\beta)$ for one unit colour $u$. All boundary plaquettes have the original closed-block weights. At the middle slice $k=m/2$ use the unfiltered box weights $q=d_s S$. Parallel-transport each plaquette vector to the lower spatial corner of that slice along ordered spatial paths, pair with $q$ and form $F=\beta|\sum q_p\operatorname{Ad}(g_p)\operatorname{Im}U_p|^2$. Let $\mu_S,\mu_0$ denote the two normalized interacting Dirichlet measures. Then
$$
 \frac{\mu_S F-\mu_0 F}{\sqrt{\operatorname{Var}_{\mu_0}(F)}}
 =\frac{\ell\sinh\alpha}{\sqrt6\sinh(m\alpha)}+O_j(\beta^{-3/40}),
 \qquad
 2(\cosh\alpha-1)=\lambda=8\sin^2(\pi/(2\ell)).
$$
In particular the limiting standardized shift for growing $\ell$ is $\sqrt2\pi/[\sqrt6\sinh(j\sqrt2\pi)]>0$. A uniform independent rotation of the lower source leaves this scalar result unchanged. The increment and the standard deviation of the **squared** unrescaled observation $F$ both have order $\ell^{-2}$ for fixed $j$.

**Gaussian bridge.** In variables rescaled by $\sqrt\beta$ the wave satisfies $\|S\|^2=\ell$ by the discrete sine sums. On free spatial edges, $d_s^*d_s S=\lambda S$. This follows from the two one-dimensional sine differences and constancy in direction 1. Off-polarization differences cancel pairwise; any missing direction-1 incidence occurs on a fixed tangential edge. Its divergence at all free temporal-link positions is zero. Consequently the wave amplitudes $a_t=\langle S,A(t)\rangle/\ell$ decouple in the free curl energy with quadratic form $\ell[\sum_t(a_{t+1}-a_t)^2+\lambda\sum_t a_t^2]/2$ and prescribed endpoints. The same statement follows by taking the variation on the free-edge forest; all nonzero coefficients of $S$ are spatial. Hence the mean of the colour-vector pairing at the cut moves by length $b$, and its three independent component variances are $v$, where
$$
 b=\ell\lambda\frac{\sinh((m-k)\alpha)}{\sinh(m\alpha)},\qquad
 v=\ell\lambda^2
 \frac{\sinh(k\alpha)\sinh((m-k)\alpha)}
 {\sinh\alpha\,\sinh(m\alpha)} .
$$
The inverse tridiagonal Dirichlet kernel in the variance is verified by its unit jump at $k$. The unperturbed squared observation has variance $6v^2$ and the change of its mean is $b^2$. At the midpoint $b^2/v=\ell\sinh\alpha/\sinh(m\alpha)$. Multiplying the vector by $\ell$ makes both its variance and its shifted mean bounded, with $\ell^2 v$ bounded away from zero for fixed $j$.

**Returning to the compact field.** Use the [uniform Dirichlet comparison and its common good set](../../local-gaussian.md) on the [time rectangle](../../boundary-response.md) in the same relative forest. Both prescribed boundaries satisfy the small-log condition. On the good set, the links have log size $\rho\le C_j\ell^2\beta^{-2/5}$ and the compact plaquette angles are $O(\sqrt\eta)$ for $\eta=\beta^{-4/5}$. The vector part of each product differs from its additive curl by $O(\rho^2)$. A tree path has length at most $3\ell$, so transporting the vector changes it by $O(\ell\rho\sqrt\eta)$. With $\sum|q_p|\le C\ell$ the absolute difference of the **$\ell\sqrt\beta$-scaled vector pairings** is at most
$$
 C_j\ell^2\sqrt\beta(\rho^2+\ell\rho\sqrt\eta)
 \le C_j\ell^6\beta^{-3/10}=O_j(\beta^{-33/160}).
$$
The transported scalar is gauge invariant, permitting evaluation in this forest; the Gaussian variable is defined in the common coordinate chart. On the good set the normalized densities differ multiplicatively by $1+O_j(\beta^{-3/40})$. Gaussian moments through order eight of the scaled vector are uniformly bounded by the bridge formulas. Replacing its second and fourth moments thus costs $O_j(\beta^{-3/40})$ under both measures, using $||x|^r-|y|^r|\le r|x-y|(|x|+|y|)^{r-1}$. On the excluded set the compact scaled vector is deterministically $O(\sqrt\beta\,\ell^2)$ and the conditional probability is exponentially small; Cauchy–Schwarz and the Gaussian eighth moment dispose of the Gaussian tail. The limiting lower floor for the scaled baseline variance allows division. This argument uses the actual changed boundary in the conditional compact action, and gives no uniform bound on the signed contribution of an integrated exterior. [Independent free-curl matrix check](checks.py)
