# A fixed-physical-radius neutral signal in a massless control

To test what the remaining comparison at $R,2R$ could establish, take three independent continuum Maxwell colours in infinite spatial volume and Euclidean time. Use a unit square in a spatial slice and spatial heat flow time $s$ in units of the square's side squared. Let $X_c$ be the circulation of the flowed potential and observe the centered colour-neutral quadratic $\sum_c(X_c^2-\mathbb E X_c^2)$. This is the Gaussian quadratic part of a loop observable. Wick's identity gives its standardized autocorrelation
$$
 \rho_s(d)=\left[C_s(d)/C_s(0)\right]^2,\qquad
 C_s(d)=\int\frac{d^3p}{(2\pi)^3}
 \frac{e^{-2s|p|^2-d|p|}}{2|p|}\,|\widehat J(p)|^2,\quad
 \widehat J(p)=\oint e^{-ip\cdot x}dx .
$$
The closed current is transverse, so the longitudinal projector drops out. The positive integrand has support at nonzero momenta arbitrarily close to zero. For each $s>0$, $\rho_s(1)-\rho_s(2)>0$ while the two-photon spectrum reaches zero. This is an explicit physical-scale check on the interpretation of a positive neutral correlation difference. It uses the equal-time variance of the flowed quadratic itself; the mixed thin-loop counterterm in [PR #52](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/52) is separate. [Free-field propagator conventions and flow](https://arxiv.org/abs/1101.0963)

For $d>0$, dominated convergence gives the unflowed covariance $C_0(d)=[I(d)-I(\sqrt{d^2+1})]/\pi^2$, where $I(h)=2\arctan(1/h)/h-\log(1+h^{-2})$. Integrate the four equal-edge and four opposite-edge contributions against $1/[4\pi^2(|x-y|^2+d^2)]$; adjacent directed edges are orthogonal. At $d=0$, the leading singularity is the self-energy of the four straight sides,
$$
 C_s(0)\sim \frac{4}{8\sqrt{2\pi s}},\qquad
 \lim_{s\downarrow0}\frac{\rho_s(1)-\rho_s(2)}s
 =8\pi[C_0(1)^2-C_0(2)^2].
$$
For one edge, rescale longitudinal separation by $\sqrt{s}$ and use the overlap weight $(1-|u|)_+$. The flowed equal-time scalar kernel scales as $s^{-1}D_1(u/\sqrt{s})$; the integral of $D_1$ along the line is finite and equals $1/(8\sqrt{2\pi})$ by setting the longitudinal momentum to zero. Positivity also follows from its heat integral below, so dominated convergence applies. Opposite edges have separation at least one and bounded contribution as $s\downarrow0$; for example the radial heat integral bounds their kernels uniformly by $C/|x-y|^2$ by splitting the integral at $u=2s$. This proves the coefficient and shows how a positive fixed-width response is lost as the width shrinks.

The [replay](flow_control.py) integrates out the three momenta analytically, using a single positive quadrature over $u>0$. Its integrand is $u^{-1/2}e^{-d^2/(4u)}(4\pi v)^{-3/2}\,4J(v)(1-e^{-1/(4v)})/(2\sqrt\pi)$, $v=u+2s$, $J(v)=2\sqrt{\pi v}\operatorname{erf}(1/(2\sqrt v))-4v(1-e^{-1/(4v)})$. Two quadrature orders, the exact unflowed positive-time formula and the small-width coefficient are checked. The figure uses $R=1$ and physical heat radius parameter $\sqrt s/R$; its values are model evaluations. The integral supplies a comparator for the interacting transfer at fixed physical smoothing. The Wilson estimate at that radius remains open. [Data](flow-plot.json) · [Rust rendering receipt](flow-plot.receipt.txt)

![Standardized Maxwell quadratic correlation difference at separations of one and two side lengths](flow.svg)
