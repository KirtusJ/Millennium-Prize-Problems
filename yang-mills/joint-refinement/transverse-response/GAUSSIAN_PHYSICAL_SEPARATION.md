# Physical separation, source cost and a massive Gaussian counterexample

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Role:** Director A4. **Date:** 29 November 2026.

This note tests an attempted inference from a positive standardized ultraviolet response to a physical spectral conclusion. It gives an explicit positive-transfer Gaussian comparison with a uniformly positive physical gap and the same nonvanishing short-distance response pattern. At fixed positive physical separation that response instead vanishes. A separate exact calculation shows that keeping the source's relative second moment bounded forces the short-distance response to vanish as well.

The results concern the model defined below. They are not a comparison theorem for the unrestricted Wilson measure, and do not contradict G4's confined-tube theorem, which fixes the separation-to-source-width ratio and explicitly supplies no fixed-physical-distance mass gap. In particular, the Gaussian normalizer and standard deviation below are not asserted to equal the Wilson normalizer and standard deviation.

## 1. Declared model and the original normalization form

Let $N,\ell,P,k$ be integers, with $\ell\ge2$, $N/\ell$ sufficiently large, $k\ge1$ and $P\ge4k+2$. The limiting statements use $\ell\to\infty$ and $N/\ell\to\infty$; in particular the retained Fourier band is nonempty and has the asserted mode count. Even $N,\ell$ may be chosen to match the source convention, although the argument needs no parity identity.

Let $a>0$ be the physical lattice spacing and $\mu\ge0$ a mass parameter. For each of three independent colours, let $A_t(x)\in\mathbb R^3$ be a real spatial vector on the periodic $N^3\times P$ lattice. Its Gaussian action is
$$
\mathcal S_\mu(A)=\frac12\sum_{t=0}^{P-1}
\left[\|A_{t+1}-A_t\|^2+
\langle A_t,(-\Delta_s+(a\mu)^2)A_t\rangle\right]. \tag{1}
$$
The spatial Laplacian acts separately on the vector components. For $\mu=0$, remove the constant spacetime zero mode; the observables below annihilate that mode, so their Gaussian expectations do not depend on its representative. For $\mu>0$ no zero-mode removal is made. This is a local positive vector Gaussian model, not a locally gauge-invariant nonabelian action. Its transverse curl covariance at zero mass is the usual free transverse covariance.

Use the zero-extended wave with only component 1 nonzero,
$$
S_1(x)=\frac2\ell\mathbf1_{0\le x_1<\ell}
\sin(\pi x_2/\ell)\sin(\pi x_3/\ell),
\qquad 0\le x_2,x_3\le\ell . \tag{2}
$$
Then $\|S\|^2=\ell$. Let $\Pi_\ell$ retain the real symmetric spatial band
$$
\mathcal B_{N,\ell}
=\{p:\tfrac12\le\ell|p_i|\le1,\ i=1,2,3\},
\qquad p_i\in(2\pi/N)\mathbb Z\cap[-\pi,\pi).
$$
Define $q=d_s\Pi_\ell S$ and $b=d_s^*q$. For colour $j$, put
$$
X_j=\langle b,A_k^j\rangle,
\qquad Y_j=\langle S,A_0^j-A_{-1}^j\rangle,
\qquad F=|X|^2.
$$
For $h\ge0$ use the positive isotropic source
$$
G_h=\int_{S^2}\exp\!\left(h\,u\cdot Y-\frac{h^2\ell}{2}\right)d\omega(u),
\qquad \int_{S^2}d\omega=1. \tag{3}
$$
This is the outward-difference Gaussian tilt that motivates the periodic seam calculation. It is an explicit definition here, including in the massive model; no substitution of the full noncommuting Wilson source is asserted.

Keep
$$
c_{\mu,h}=\mathbb E_\mu G_h,
\qquad \sigma_\mu^2=\operatorname{Var}_\mu F,
\qquad d_{\mu,h}
=\frac{\mathbb E_\mu(G_hF)/c_{\mu,h}-\mathbb E_\mu F}{\sigma_\mu}.
\tag{4}
$$
The additional relative-source moment studied below is a separate quantity. It does not replace $c_{\mu,h}$ or $\sigma_\mu$ in (4).

## 2. Exact finite-volume formulas

Write $s_i(p)=e^{ip_i}-1$,
$\lambda(p)=\sum_i|s_i(p)|^2$ and
$\lambda_\perp(p)=|s_2(p)|^2+|s_3(p)|^2$. With the Fourier convention
$\|S\|^2=N^{-3}\sum_p|\widehat S_1(p)|^2$,
$$
\widehat b(p)=\mathbf1_{\mathcal B_{N,\ell}}
\big[\lambda(p)I-s(p)s(p)^*\big]e_1\widehat S_1(p).
$$
Consequently
$$
\widehat b(p)^*e_1\widehat S_1(p)
=\mathbf1_{\mathcal B}\lambda_\perp|\widehat S_1|^2,
\qquad
|\widehat b(p)|^2
=\mathbf1_{\mathcal B}\lambda\lambda_\perp|\widehat S_1|^2. \tag{5}
$$
These identities account for the transverse projection even though $S$ itself is not divergence free on the full torus.

For $\lambda+(a\mu)^2>0$, set
$$
\theta_p=2\operatorname{arsinh}\frac{\sqrt{\lambda(p)+(a\mu)^2}}2,
\qquad
C_p(t)=\frac{e^{-\theta_pt}+e^{-\theta_p(P-t)}}
{2\sinh\theta_p(1-e^{-\theta_pP})},\quad0\le t\le P. \tag{6}
$$
This is the inverse of $-\Delta_t+\lambda+(a\mu)^2$: substituting (6) into the second-order recurrence verifies the zero equation away from zero, the unit jump at zero and periodicity. No continuum-time replacement is used.

Let $V_\mu=\operatorname{Var}(X_1)$,
$B_\mu=\operatorname{Cov}(X_1,Y_1)$ and
$W_\mu=\operatorname{Var}(Y_1)$. Then
$$
V_\mu=N^{-3}\sum_{p\in\mathcal B}
\lambda\lambda_\perp|\widehat S_1|^2C_p(0),
\qquad
B_\mu=N^{-3}\sum_{p\in\mathcal B}
\lambda_\perp|\widehat S_1|^2[C_p(k)-C_p(k+1)], \tag{7}
$$
and
$$
W_\mu=2N^{-3}\sum_p|\widehat S_1(p)|^2[C_p(0)-C_p(1)]. \tag{8}
$$
At the massless spatial zero mode the last difference is interpreted as
$2[C_0(0)-C_0(1)]=(P-1)/P$, the covariance difference of the mean-zero periodic time chain. That mode never occurs in (7).

The joint vector $(X,Y)$ is Gaussian and colour-isotropic, with covariance blocks $V_\mu I_3,B_\mu I_3,W_\mu I_3$. Completing the square at each fixed unit $u$ gives
$$
c_{\mu,h}=\exp\!\left[\frac{h^2(W_\mu-\ell)}2\right].
$$
The tilted $X$ law at fixed $u$ is $N(hB_\mu u,V_\mu I_3)$. The normalizer is independent of $u$, so the normalized colour average has the same second-moment gain $h^2B_\mu^2$. Since the unchanged variance of $F$ is $6V_\mu^2$,
$$
\boxed{\displaystyle d_{\mu,h}=\frac{h^2B_\mu^2}{\sqrt6\,V_\mu}.} \tag{9}
$$
This calculation normalizes the full source before making any spectral inference.

## 3. The band response distinguishes two distance scalings

Fix $r_0>0$ and a finite $M$. Suppose $k/\ell\ge r_0$, $a\mu\ell\le M$, and $P\ge4k+2$. Uniformly in these parameters and sufficiently large $N/\ell,\ell$,
$$
V_\mu\asymp\ell^{-2},
\qquad 0<B_\mu\le C\ell^{-1}e^{-c k/\ell},
\qquad
0\le d_{\mu,h}\le C h^2e^{-c k/\ell}. \tag{10}
$$
Constants may depend on $r_0,M$. If also $k/\ell\le r_1<\infty$, then
$$
B_\mu\asymp_{r_0,r_1,M}\ell^{-1},
\qquad d_{\mu,1}\asymp_{r_0,r_1,M}1. \tag{11}
$$

To prove the estimates, each nonnegative sequence in (2) is even about its centre. On the retained band, removing the centre phase bounds the cosine in each one-dimensional Fourier sum below by $\cos(1/2)$. Its three sums are comparable to $\ell$. Thus $|\widehat S_1|\asymp\ell^2$ on the band; its mode count is comparable to $(N/\ell)^3$. Also
$\lambda,\lambda_\perp\asymp\ell^{-2}$ and
$\theta_p\asymp\ell^{-1}$ there. Equation (6) gives
$C_p(0)\asymp\ell$ because $P\theta_p$ is bounded below.

The exact directed difference is
$$
C_p(k)-C_p(k+1)
=\frac{e^{-(k+1)\theta_p}
\big(1-e^{-(P-2k-1)\theta_p}\big)}
{(1+e^{-\theta_p})(1-e^{-P\theta_p})}. \tag{12}
$$
It is positive in the specified period range. The upper bound is $Ce^{-ck/\ell}$; when $k/\ell$ lies in the fixed compact interval, its lower bound is positive as well. Substituting the band weights in (7) proves (10)–(11).

For a fixed ratio $m/\ell=j$ with observation $k=m/2$, (11) permits a positive uniform ultraviolet response. But if
$$
aN\longrightarrow L>0,\qquad a\ell\longrightarrow0,
\qquad ak\longrightarrow\tau>0,
\qquad P\ge4k+2,
$$
then (10) gives, for fixed $h$,
$$
d_{\mu,h}\le C h^2
\exp\!\left[-\frac{c\tau}{a\ell}\right]\longrightarrow0. \tag{13}
$$
In particular $\ell\le C(\log N)^A$ for any fixed finite $A$ has this property. Sending $j$ to infinity is not covered by a lower bound whose constant depends on fixed $j$.

## 4. A fixed physical mass is invisible to the fixed-ratio response

For $k/\ell\in[r_0,r_1]$, $P\ge4k+2$ and $a\mu\ell\to0$,
$$
\frac{V_\mu}{V_0}=1+O((a\mu\ell)^2),
\qquad
\frac{B_\mu}{B_0}=1+O((a\mu\ell)^2),
\qquad
\frac{d_{\mu,1}}{d_{0,1}}=1+O((a\mu\ell)^2). \tag{14}
$$
The error is uniform over the allowed periods. Indeed
$|\theta_p(\mu)-\theta_p(0)|\le C(a\mu)^2\ell$. The logarithmic derivative of $C_p(0)$ with respect to $\theta_p$ is $O(\ell)$. The logarithmic derivative of (12) is also $O(k+1+\theta_p^{-1})=O(\ell)$: the two apparently long-period derivatives are bounded using
$x/(e^x-1)\le1$. All weights in (7) are nonnegative, so the same relative estimates pass to their sums.

Thus the nonvanishing response (11) occurs for every fixed $\mu>0$, and agrees asymptotically with the massless response in this scaling. It cannot by itself distinguish these physical masses.

### The massive comparison really has a positive transfer gap

For one real spatial mode with $\Lambda=\lambda+(a\mu)^2>0$, the one-step kernel is, up to a positive scalar,
$$
T_\Lambda(x,y)=
\exp\!\left[-\frac{(x-y)^2}{2}-\frac\Lambda4(x^2+y^2)\right]. \tag{15}
$$
It is a positive operator: it factors as positive multiplication, Gaussian convolution, and the same multiplication. It is trace class. Let $\cosh\theta=1+\Lambda/2$ and $\gamma=\sinh\theta$. Mehler's Hermite expansion identifies (15), up to its scalar factor, with the kernel having eigenvalues $e^{-\theta(n+1/2)}$. The ratio of its two largest eigenvalues is therefore $e^{-\theta}$. The primary identity is [NIST DLMF 18.18.28](https://dlmf.nist.gov/18.18.E28); here the scale $\gamma$ matches the cross coefficient $1$ exactly.

Taking the tensor product over all spatial modes and colour/vector components gives a positive finite-volume transfer operator. With its vacuum energy removed, its physical first excitation is exactly
$$
\Delta_{a,\mu}=\frac{2\operatorname{arsinh}(a\mu/2)}a
\longrightarrow\mu>0. \tag{16}
$$
The zero spatial mode is included for $\mu>0$, so this is the actual smallest excitation of the full Gaussian-field Hilbert space, not merely a lower bound for a retained band. A restriction to colour-invariant states may increase the first excitation; no such restriction is used to obtain (16). The finite-cutoff gaps are uniformly positive on every sufficiently fine sequence. This is a gapped positive-transfer comparison displaying (11). It is not Yang–Mills theory.

## 5. The source's relative second moment is an additional obstruction

For every finite cutoff, exact colour averaging gives
$$
\boxed{\displaystyle
\frac{\mathbb E_\mu G_h^2}{c_{\mu,h}^2}
=\int_{S^2\times S^2}e^{h^2W_\mu u\cdot v}\,d\omega(u)d\omega(v)
=\frac{\sinh(h^2W_\mu)}{h^2W_\mu}.} \tag{17}
$$
The quotient is defined as one at zero. For fixed $u$, $u\cdot v$ is uniform on $[-1,1]$, which proves the last equality. Hence
$\mathrm{CV}^2(G_h)=\sinh(h^2W_\mu)/(h^2W_\mu)-1$.

When $a\mu\le1$ and $P\ge2$,
$$
c\ell\le W_\mu\le\ell. \tag{18}
$$
For one mode put $r=e^{-\theta}$. Its electric-difference variance is
$$
2[C(0)-C(1)]
=\frac{2r}{1+r}\frac{1-r^{P-1}}{1-r^P}. \tag{19}
$$
Since $0\le\lambda+(a\mu)^2\le13$, $r$ is bounded below. The second factor lies between $1/(1+r)$ and one. The continuous zero-mode limit is $(P-1)/P$. These observations prove (18) after Parseval.

One can sharpen the statement to $W_\mu/\ell\to1$ in the scaling of (10). From (19),
$$
0\le1-2[C(0)-C(1)]
\le\tfrac12\sqrt{\lambda+(a\mu)^2}+\frac1P.
$$
The spatial scalar-gradient energy of (2) is
$$
\langle S,-\Delta_sS\rangle
=2+8\ell\sin^2\!\frac{\pi}{2\ell}.
$$
Cauchy–Schwarz in Fourier space therefore gives
$$
0\le1-\frac{W_\mu}\ell
\le\frac12\sqrt{\frac{2+8\ell\sin^2(\pi/(2\ell))}{\ell}}
+\frac{a\mu}{2}+\frac1P\longrightarrow0. \tag{20}
$$
For fixed $h>0$, (17) consequently implies
$$
\frac1\ell\log\frac{\mathbb E_\mu G_h^2}{c_{\mu,h}^2}
\longrightarrow h^2. \tag{21}
$$
The fixed-amplitude nonzero response has an exponentially growing relative source second moment in this comparison.

Conversely, suppose $h=h_\ell$ is adjusted so that
$\mathbb E_\mu G_h^2/c_{\mu,h}^2\le C_*$ uniformly. The function $\sinh z/z$ is increasing and unbounded for $z\ge0$, so (17)–(18) force $h_\ell^2=O(\ell^{-1})$. Equation (10) then yields
$$
0\le d_{\mu,h_\ell}
\le\frac C\ell e^{-c k/\ell}\longrightarrow0. \tag{22}
$$
This is an exact tradeoff within the declared source family. It does not alter the denominator in (4). If one separately wants the ordinary normalized correlation, its value is $d_{\mu,h}/\mathrm{CV}(G_h)$ when the source variance is nonzero. A bound on (4) alone does not control that separate source norm.

## 6. What the counterexample excludes, and what remains open

The calculation excludes inferring a vanishing physical gap merely from a positive response at fixed $m/\ell$ with $a\ell\to0$: a gapped positive-transfer model has that response. It also shows why a uniform source-norm assumption cannot be silently added to a fixed-amplitude Gaussian witness.

It does not disprove a theorem that supplies additional physical-scale, observable and source controls. G4's [periodic confined-tube theorem](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/4d310e9510e69ea1bbb0676902f0d50a93093fd6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/periodic-time.md) fixes $j$, retains the spatial walls and explicitly supplies no fixed-physical-distance mass gap. Its short-distance interpretation here follows from $a\ell\to0$ and $k=j\ell/2$. The source geometry, periodic Green difference and normalization form motivate this note; the Wilson-to-Gaussian comparison at growing physical separation, unrestricted transverse transport, and the exact Wilson source moments are not proved here.

The official [Jaffe–Witten formulation](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf) concerns a nontrivial four-dimensional quantum Yang–Mills theory and its positive spectral gap. A comparison-model ultraviolet response neither constructs that theory nor refutes its gap.

All derivations are analytical. No scientific program, numerical control, pilot/production array or formal build is used. The numerical prose encountered while reading the pinned source notes is unused and unverified.
