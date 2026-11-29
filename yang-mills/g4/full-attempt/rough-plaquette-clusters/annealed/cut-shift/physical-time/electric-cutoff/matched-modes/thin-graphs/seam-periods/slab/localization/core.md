# A local test that can ignore slow boundary fluctuations

A pinned update at a very small rate can create a slow mode with essentially all its update energy next to the boundary. There is a sufficient fixed-physical-box test in which the denominator measures only the energy of updates in the interior. It applies to the interacting four-dimensional Wilson law. The proof also gives a massive vector model where this distinction changes the answer.

### Four-dimensional Wilson test

In a reflected pinned cube choose an interior subset of the active edges using the same translation and reflection convention as the rates $u$. For instance take every edge associated with a site where the normalized inward distance $m$ is at least a fixed $0<\theta<1$. Write $B=\sum u_e Q_e$, $B_{\rm in}=\sum_{\rm interior} u_e Q_e$, and $W_{\rm in}$ for the sum of interior site weights. Suppose the conditional estimate
$$
 \|B f\|^2\ \ge\ \lambda_R \langle f,B_{\rm in} f\rangle
 \tag{1}
$$
holds for all gauge-invariant tests in every relevant exterior fibre. Summing the translated and reflected forms gives the global stochastic gap bound
$$
 g\ge \frac{\lambda_R W_{\rm in}-D_1}{W_2-\alpha}.
 \tag{2}
$$
This follows directly from the upper comparison for $\sum_z\operatorname{avg}B_{z,s}^2$. No common eigenbasis for $B$ and $B_{\rm in}$ is needed. One may equivalently assume (1) after integrating the fibres for each global invariant test. For the squared tent $u=m^2$, $W_{\rm in}/R^4\to A_\theta=\int_\theta^1 4t^2(1-t)^3dt$. Hence $\liminf R^2\lambda_R>(2/15)/A_\theta$ at $aR\to\ell$ suffices for a volume-uniform physical gap. The small-window trial in the [boundary proof](boundary.md) is independent of every interior update when $r=o(R)$. It has exactly zero denominator in this test. An actual interacting core estimate remains open. [Projection proof](threshold.md)

### A massive Gaussian vector calibration with a slow contact observable

Use a real one-form $A$ on a four-torus, with Gaussian precision $K=d^*d+\mu^2 I$, $\mu>0$, and one clock per edge. The link precision diagonal is $D=6+\mu^2$. Conditional on any pinned exterior, the precision $K_C$ is the principal restriction of $K$, so $K_C\succeq\mu^2I$. Changes of its conditional mean do not affect a linear trial. For a site at depth two from a flat face take $v=d\mathbf 1_x$, with its full star in the active set. Then $dv=0$ and $K_C v=\mu^2 v$. The linear test $\langle v,A\rangle$ has conditional variance $\|v\|^2/\mu^2$ and conditional update energy $\sum_e u_ev_e^2/D$. All its edges have $u_e=O(R^{-1})$ even for the linear tent. Thus the ordinary pinned gap is at most $O(\mu^2/(DR))$. At fixed physical side with $\mu=ma$ its product with $R^2$ tends to zero, below either positive linear-tent threshold. The spacetime divergence has contact covariance $d^* K^{-1} d=(d^*d)/\mu^2$ on scalar fields. Its two-point function vanishes beyond one link.

The core test succeeds on the linear observables that generate the Gaussian transfer theory. Write a centered linear field in standard-normal coordinates for the pinned Gaussian. Each $Q_e$ restricted to this space is the rank-one projection along $n_e=K_C^{1/2}\mathbf 1_e/\sqrt D$. Its Gram matrix is $K_C/D$. Therefore for every first-chaos test $f$,
$$
 \|B f\|^2
 =\Big\|\sum_e u_e n_e\langle n_e,f\rangle\Big\|^2
 \ge \frac{\mu^2}{D}\sum_e u_e^2|\langle n_e,f\rangle|^2
 \ge \frac{\mu^2\theta^2}{D}\langle f,B_{\rm in}f\rangle
$$
for the squared tent and the interior $m\ge\theta$. With $\mu=ma$ and $R\sim\ell/a$, the scaled constant is bounded below asymptotically by $(m\ell)^2\theta^2/6$. For sufficiently large fixed $m\ell$ this exceeds the stated core threshold. The projection filter applied on global linear fields is valid because every Gaussian heat-bath projection preserves first chaos and constants. Restrictions of global linear observables to pinned fibres are affine linear. Higher physical correlations follow from Wick expansion. For an independent check, the momentum-space covariance has numerator $I+\hat d\hat d^*/\mu^2$ and denominator $\mu^2+\sum_j 4\sin^2(p_j/2)$ in link Fourier coordinates. After taking the temporal circumference to infinity, at positive time separation beyond contact range its smallest decay rate is $2\operatorname{arsinh}(\mu/2)$ per time step, realized by a spatial polarization at zero spatial momentum. This exhibits the difference between an auxiliary boundary relaxation rate and a positive physical energy in an exactly calculable model. Chatterjee constructs a Proca scaling limit for a gauge theory with a Higgs field under a particular tuning. The calibration here starts directly with the quadratic vector action. [Chatterjee, massive Gaussian limit](https://arxiv.org/abs/2401.10507)

The Wilson estimate in (1) must cover the entire stated interacting sector. There is no Gaussian first-chaos reduction there. A useful target for a Wilson estimate is cancellation in the interior sum of the vectors $Q_e f$ after the boundary terms in $Bf$ are included. Testing only individual link variances leaves those cross terms uncontrolled. [Higher-dimensional finite-size criteria](https://arxiv.org/abs/2112.07756) · [Wilson transfer](https://doi.org/10.1007/BF01614090)
