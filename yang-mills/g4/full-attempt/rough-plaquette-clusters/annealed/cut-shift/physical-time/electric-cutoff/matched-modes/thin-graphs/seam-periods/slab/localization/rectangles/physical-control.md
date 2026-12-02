# A physical-wavelength calibration for the single-slice criterion

The [single-slice criterion](slice.md) asks for a slice decorrelation measurement after diffusive sampler time $t=\tau/a^2$. Lattice Maxwell theory gives a closed prediction for such a measurement at each physical wavelength. It also supplies an explicit massless counterexample that passes the [plaquette–rectangle residual estimate](frame.md).

Use the four-dimensional Gaussian exact curvature space and take infinite temporal extent first. On the spatial slice take a real cosine mode of the $12$ curvature component with lattice momentum $p=(p_1,0,0)$, $p_1\ne0$ and $p_1\ne\pi$. Center and normalize it to get a real Gaussian scalar $Z$. The stationary random-clock heat bath on first Gaussian chaos has generator $dd^*/6$, hence its Fourier rate on exact curvature is $(\ell_s+\ell_0)/6$ with $\ell_s=4\sin^2(p_1/2)$ and $\ell_0=4\sin^2(p_0/2)$. The slice variance density in temporal frequency is proportional to $\ell_s/(\ell_s+\ell_0)$ by the exact curvature projector. Thus its normalized sampler correlation is
$$
 \frac{\int_{-\pi}^{\pi} e^{-t(\ell_s+\ell_0)/6}
                  (\ell_s+\ell_0)^{-1}dp_0}
      {\int_{-\pi}^{\pi}(\ell_s+\ell_0)^{-1}dp_0}.
$$
On refinement $p_1/a\to k>0$ at fixed physical spatial period, put $p_0=a y$. The elementary lower bound on $\sin(s/2)/s$ for $|s|\le\pi$ gives dominated convergence against $C/(k^2+y^2)$. The limit at $t=\tau/a^2$ is
$$
 \operatorname{erfc}(k\sqrt{\tau/6}).
$$
Indeed integrating $e^{-c(k^2+y^2)}/(k^2+y^2)=\int_c^\infty e^{-u(k^2+y^2)}du$ over $y$ gives $(\pi/k)\operatorname{erfc}(k\sqrt c)$. The forward physical transfer correlation of the same mode at physical separation $s$ tends instead to $e^{-ks}$ by the one-dimensional lattice resolvent. [Maxwell physical transfer](../../../../../maxwell-transfer.md)

The loss of the full-slice deficit as $k\downarrow0$ persists for a quadratic invariant. For three colours choose the centered squared norm of three copies of $Z$. Condition on a finite-volume Poisson update schedule. Each resampling is a linear orthogonal replacement plus an independent Gaussian increment. The joint initial and final fields conditional on the schedule are Gaussian with their stationary marginals, with the same one-mode correlation $r$ in each colour and zero correlations across colours. Wick's identity gives normalized quadratic correlation $E[r^2]\ge(E[r])^2$. The inequality passes to infinite temporal extent at fixed time by the finite-volume first-chaos formula and lower bounds. Increasing the physical spatial period sends the first allowed $k$ to zero. Hence the supremum of the centered single-slice sampler correlation tends to one even on these colour-invariant quadratic fields. The exact positivity on signed local rectangle and plaquette spans coexists with failure of a full physical gap.

For a real massive Gaussian scalar with precision $\mu^2-\Delta_{\rm lat}$, $\mu=ma$, the same linear slice calculation gives $\operatorname{erfc}(\sqrt{k^2+m^2}\sqrt{\tau/8})$ in the continuum. The all-function criterion actually holds in this calibration. The one-particle generator has gap at least $\mu^2/(8+\mu^2)$ and on each nonconstant Gaussian chaos $I-P_e^{\otimes n}\succeq (I-P_e)\otimes I^{\otimes(n-1)}$. Thus every full-slice centered function has deficit at least $1-\exp[-\tau m^2/(8+\mu^2)]$, independently of the spatial volume. The linear prediction alone would not prove that statement about all functions. The singlet Maxwell and massive scalar comparisons give discriminating checks for a proposed Wilson slice measurement. [Quadrature and fixed-seed simulation](slice_check.py) · [Physical and update-time curves](curves.svg)
