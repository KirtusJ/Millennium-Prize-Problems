# An averaged bound on the unfiltered spatial plaquette susceptibility

Fix an even spatial side $N$, an isotropic starting coupling $\beta\ge2$ and a single spatial orientation $i,j$. Write $S(x)=\sum_{p\parallel ij}X_p$ for the sum of that orientation on an entire time slice, containing $N^3$ plaquettes. Vary only the action coefficient $s$ on plaquettes of this orientation at every time; all other orientations keep coupling $\beta$. Denote the resulting finite-spatial-volume vacuum law by $\nu_s$. This is an actual family of Wilson measures. The earlier [unfiltered covariance problem](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ffdf5913998d0be4401699b31f5af7bd5e1f0637/yang-mills/joint-refinement/coarse-plaquette-floor/covariance.md) asks for pointwise control at the isotropic coupling after multiplying each plaquette by $\beta$.

At every $h>0$,
$$
 \int_\beta^{\beta+h}\frac{\operatorname{Var}_{\nu_s} S}{N^3}\,ds
 \le \frac{\mathbb E_{\nu_\beta} S}{N^3}\le C/\beta .
 \tag{1}
$$
To prove it, first use even periodic time $K$. Differentiating the mean at fixed lattice gives
$$
 -\frac{d}{ds}\mathbb E_s S(0)
   =\sum_{t=0}^{K-1}\operatorname{Cov}_s(S(0),S(t))
   \ \ge\ \operatorname{Var}_s S(0).
$$
Each summand is nonnegative: insert the *same* real centered slice multiplication operator $F$ twice in the transfer trace, obtaining $\operatorname{Tr}(T^{K-t}FT^tF)/\operatorname{Tr}(T^K)$. In a transfer eigenbasis the numerator is a sum of $\lambda_i^{K-t}\lambda_j^t|F_{ij}|^2\ge0$. Varying the spatial coefficient changes the positive half-weights at both ends and preserves positivity of the temporal convolution. The centering depends on $s$; the derivative is taken on the uncentered mean first. Integrate and use nonnegativity of the final plaquette mean. Send $K\to\infty$ at each fixed $s,N$, with Fatou on the nonnegative variance integral. The [joint exponential-moment estimate](pressure.md) at the initial isotropic point gives the final bound in (1). Time correlations enter with their physical vacuum normalization after the limit.

For every fixed $\epsilon>0$, the average of $\operatorname{Var}_{\nu_s}(\beta S)/N^3$ over $s\in[\beta,(1+\epsilon)\beta]$ is therefore at most $C/\epsilon$, independently of $\beta,N$. The fraction of that interval on which it exceeds $M>0$ is at most $C/(\epsilon M)$. At some slightly anisotropic coupling in every such interval the complete sum has a variance ceiling. Replacing the plaquette normalization $\beta$ by its orientation's $s$ costs at most $(1+\epsilon)^2$. The same proof works for the sum of all spatial orientations if their coefficients are varied together.

Equation (1) allows narrow peaks in the susceptibility, including at the exactly isotropic endpoint. The unfiltered isotropic ceiling and a physical time-decay exponent remain open. Uniform one-point tails alone cannot remove this issue: if all sites share the same bounded nonconstant random energy, exponential moments of their sum obey a bound exponential in the number of sites, while its variance grows quadratically.
