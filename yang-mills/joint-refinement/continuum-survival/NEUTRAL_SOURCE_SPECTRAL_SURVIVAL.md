# The growing neutral Wilson readout loses every fixed physical energy band

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director A4, GPT-6 Astra Pro; 29 November 2026.
**Status:** spectral consequence of the precise Wilson covariance limit stated below. Same-model-family internal analysis, not external certification. No scientific or numerical execution.

## 1. Input and conclusion

This note continues G4's [bounded neutral response](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/0ad387de163dd0c443f066c5852789da86a329e9/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/local-limit/response.md) at the immutable pin `0ad387de163dd0c443f066c5852789da86a329e9`. The source's Wilson derivation is reviewed in [WILSON_WINDOW_AUDIT.md](WILSON_WINDOW_AUDIT.md). The proof here needs only its stated covariance limit, the positive vacuum transfer, and the physical scaling; it does not insert a moving lag into a fixed-lag convergence theorem.

For a sequence of isotropic $SU(2)$ regulators, let

$$
U_n=e^{-a_nH_n},\qquad H_n\ge0,\qquad H_n1=0,
$$

in the physical vacuum Markov Hilbert space. Let $L_n\to\infty$ satisfy the source's window condition

$$
L_n^4=o(M_n^{1/6}),\qquad
M_n=\left\lfloor\min(N_n/1000,\beta_n^{1/7})\right\rfloor.
\tag{1}
$$

For a fixed real nonzero $\varphi\in C_c^\infty(\mathbb R^3)$, use exactly its readout

$$
Y_n=L_n^{-1}\sum_x\varphi(x/L_n)\sqrt{\beta_n}\,
       \operatorname{Im}H_{xy}(x),\qquad
W_n=\int_{S^2}\cos(u\cdot Y_n)\,d\sigma(u).
\tag{2}
$$

The transports in a slice are deterministic coordinate-ordered spatial paths to a common slice root, and $\sigma$ is normalized sphere measure. The resulting $W_n=\sin|Y_n|/|Y_n|$ is bounded and gauge invariant. Set

$$
w_n=W_n-\nu_nW_n,\qquad
C_n(j)=\langle w_n,U_n^jw_n\rangle.
$$

The input is the following statement for **each fixed** $\tau\ge0$:

$$
C_n(\lfloor\tau L_n\rfloor)\longrightarrow
G(\tau):=e^{-v}\left[\frac{\sinh c_\tau}{c_\tau}-1\right],
\tag{3}
$$

where

$$
c_\tau=\int_{\mathbb R^3}|\widehat\varphi(p)|^2
       \frac{p_x^2+p_y^2}{2|p|}e^{-\tau|p|}
       \frac{d^3p}{(2\pi)^3},\qquad v=c_0>0.
\tag{4}
$$

In particular $C_n(0)\to G(0)>0$, so $\psi_n=w_n/\sqrt{C_n(0)}$ is a defined centered unit physical state on a sufficiently fine tail.

We prove:

- the complete spectral probability of $a_nL_nH_n$ in $\psi_n$ has an explicit weak limit;
- this limit has no atom at zero, so $\psi_n$ loses every fixed physical energy band when $a_nL_n\to0$;
- every propagation with $k_n/L_n\to\infty$ has vanishing surviving norm on this state;
- the normalized trial $U_n^{\lfloor sL_n\rfloor}\psi_n$, with fixed $s>0$, has mean physical energy asymptotic to a strictly positive constant divided by $a_nL_n$.

The last statement strengthens an upper bound growing under physical refinement into an actual asymptotic for this particular trial. It is not a lower bound on the spectrum of the full theory.

## 2. The explicit limiting spectral probability

Define a finite positive measure $\eta$ on $[0,\infty)$ by pushing forward

$$
|\widehat\varphi(p)|^2\frac{p_x^2+p_y^2}{2|p|}
\frac{d^3p}{(2\pi)^3}
$$

under $p\mapsto|p|$. Then

$$
\eta([0,\infty))=v,\qquad \eta(\{0\})=0,
\qquad c_\tau=\int e^{-\tau r}\,\eta(dr).
\tag{5}
$$

The mass is positive: a nonzero smooth compactly supported profile cannot have its Fourier transform supported on the measure-zero axis $p_x=p_y=0$. Rapid Fourier decay gives every positive moment of $\eta$ finite.

Write

$$
D=\frac{\sinh v}{v}-1>0.
$$

The probability measure

$$
\boxed{\displaystyle
\mu_*=rac1D\sum_{m=1}^\infty
               \frac{\eta^{*2m}}{(2m+1)!}}
\tag{6}
$$

is well defined by convergence in total variation, since the total masses sum to $D$. Its Laplace transform is

$$
\int e^{-\tau\lambda}\,\mu_*(d\lambda)
=\frac{\sinh(c_\tau)/c_\tau-1}{D}
=\frac{G(\tau)}{G(0)}=:F(\tau).
\tag{7}
$$

Every convolution in (6) is a measure on nonnegative energies. Since $\eta$ has no mass at zero, neither does any convolution or their positive sum:

$$
\mu_*(\{0\})=0.
\tag{8}
$$

This series gives the even-particle spectral content of the neutral spherical characteristic readout. It includes the centering subtraction: the omitted $m=0$ term is exactly the product of the means. The overall factor $e^{-v}$ in the unnormalized covariance cancels in the unit-state spectral probability.

## 3. From integer-lag correlations to weak spectral convergence

Let $\mu_n$ be the spectral probability of

$$
\lambda=a_nL_nH_n
$$

in the centered unit state $\psi_n$. The spectral theorem gives

$$
\frac{C_n(j)}{C_n(0)}
=\int e^{-(j/L_n)\lambda}\,\mu_n(d\lambda).
\tag{9}
$$

For a fixed $\tau>0$, put $t_n=\lfloor\tau L_n\rfloor/L_n$. The uniform bound

$$
\sup_{\lambda\ge0}|e^{-t_n\lambda}-e^{-\tau\lambda}|
\le\frac{|t_n-\tau|}{e\min(t_n,\tau)}\longrightarrow0
\tag{10}
$$

holds once $t_n>0$. Thus (3) implies convergence of the Laplace transforms of $\mu_n$ to (7) at every fixed $\tau>0$. At zero both sides equal one, and $F(\tau)\to1$ as $\tau\downarrow0$.

For completeness, this also proves tightness. For any $s,R>0$,

$$
\mu_n([R,\infty))
\le\frac{1-\int e^{-s\lambda}\,d\mu_n}{1-e^{-sR}}.
\tag{11}
$$

First choose $s$ small enough that $1-F(s)$ is small, then choose $R$ with $sR$ bounded below by a positive constant. The asymptotic upper bound on the right is arbitrarily small. Any weak subsequential probability limit has Laplace transform $F$, and Laplace transforms determine probabilities on $[0,\infty)$. Consequently

$$
\boxed{\mu_n\Longrightarrow\mu_*.}
\tag{12}
$$

Only fixed-$\tau$ instances of (3) were used.

## 4. Fixed physical energy and time

Assume now $a_nL_n\to0$, as on the logarithmic trajectory in the source. For every fixed finite $\Lambda\ge0$,

$$
\|\mathbf1_{H_n\le\Lambda}\psi_n\|^2
=\mu_n([0,a_nL_n\Lambda])\longrightarrow0.
\tag{13}
$$

Indeed for any $\delta>0$ the moving interval is eventually contained in $[0,\delta]$. Portmanteau at this fixed closed set gives a limit superior at most $\mu_*([0,\delta])$. Letting $\delta\downarrow0$ gives zero by (8). There is no inference of a rate at the moving threshold.

More generally, let $k_n$ be nonnegative integers with $k_n/L_n\to\infty$. Then

$$
\begin{aligned}
\|U_n^{k_n}\psi_n\|^2
&=\int e^{-2(k_n/L_n)\lambda}\,\mu_n(d\lambda)\\
&\le\mu_n([0,\delta])+e^{-2(k_n/L_n)\delta}
\end{aligned}
\tag{14}
$$

for every fixed $\delta>0$. Taking limits in this order proves

$$
\boxed{\|U_n^{k_n}\psi_n\|\longrightarrow0.}
\tag{15}
$$

In particular this applies to $k_n=\lfloor t/a_n\rfloor$ for each fixed physical $t>0$. It also applies whenever the physical lag divided by $a_nL_n$ diverges. This is a spectral cutoff argument following (12), not a substitution of a diverging $\tau_n$ into (3).

The conclusion concerns the specified states. It does not rule out other normalized states in a fixed energy band. Normalizing $U_n^{\lfloor t/a_n\rfloor}\psi_n$ after its norm has vanished can select a small residual spectral tail, whose limiting content is not determined by (3).

## 5. The normalized mesoscopic trial has a divergent mean physical energy

Fix $s>0$, let $j_n=\lfloor sL_n\rfloor$, and define

$$
\psi_{n,s}
=\frac{U_n^{j_n}\psi_n}{\|U_n^{j_n}\psi_n\|}.
\tag{16}
$$

Its denominator squared tends to $F(2s)>0$, so this is a stable normalization. Its spectral law for $a_nL_nH_n$ is

$$
\mu_{n,s}(d\lambda)
=\frac{e^{-2(j_n/L_n)\lambda}\mu_n(d\lambda)}
       {\int e^{-2(j_n/L_n)r}\mu_n(dr)}.
\tag{17}
$$

The exponential weights converge uniformly on $[0,\infty)$ to $e^{-2s\lambda}$. Hence

$$
\mu_{n,s}\Longrightarrow
\mu_{*,s}:=\frac{e^{-2s\lambda}\mu_*(d\lambda)}{F(2s)}.
\tag{18}
$$

This tilted limit still has no atom at zero. Equations (13) and (15) therefore hold for $\psi_{n,s}$ as well.

There is more information about the energy mean. For $s>0$, the functions $\lambda e^{-2(j_n/L_n)\lambda}$ are bounded and converge uniformly to $\lambda e^{-2s\lambda}$. Positive-time propagation puts the trial in the energy form domain. Weak convergence now gives

$$
\begin{aligned}
a_nL_n\langle\psi_{n,s},H_n\psi_{n,s}\rangle
&\longrightarrow
\frac{\int\lambda e^{-2s\lambda}\,\mu_*(d\lambda)}{F(2s)}\\
&=-\frac{F'(2s)}{F(2s)}
=-\frac{G'(2s)}{G(2s)}=:\kappa_s.
\end{aligned}
\tag{19}
$$

No derivative convergence of the approximating Laplace transforms was assumed. The bounded test $\lambda e^{-2s\lambda}$ supplies it directly.

The constant is finite and strictly positive. The numerator integrates a strictly positive function over a probability with all its mass in $(0,\infty)$, while the denominator is positive. Equivalently, writing $D(x)=\sinh(x)/x-1$,

$$
\kappa_s
=(-c'_{2s})\frac{D'(c_{2s})}{D(c_{2s})}>0,
\tag{20}
$$

because $-c'_\tau>0$ and $D'(x)>0$ for $x>0$. Therefore

$$
\boxed{\displaystyle
\langle\psi_{n,s},H_n\psi_{n,s}\rangle
=\frac{\kappa_s+o(1)}{a_nL_n}\longrightarrow\infty.}
\tag{21}
$$

For the bounded-readout trial displayed in G4 `response.md` take $s=1$; the different neighboring-face square trial in `trial.md` is not identified here. The bounded-readout trial's energy in lattice units is $[\kappa_1+o(1)]/L_n$, fully consistent with its $O(1/L_n)$ upper bound. Its physical mean energy diverges, and its fixed physical energy-band weight vanishes. Neither statement determines the smallest energy of the full Wilson spectrum.

## 6. Optional small-energy law of the limiting measure

If $\widehat\varphi(0)\ne0$, polar integration in (5) gives

$$
\eta(dr)=\left[\frac{|\widehat\varphi(0)|^2}{6\pi^2}r^3+o(r^3)\right]dr
\quad(r\downarrow0).
\tag{22}
$$

The angular integral is $\int_{S^2}(u_x^2+u_y^2)\,d\Omega=8\pi/3$. The first convolution in (6) is the leading one. Using

$$
\int_{r+s\le h}r^3s^3\,dr\,ds=\frac{h^8}{1120}
$$

and its coefficient $1/3!$ gives

$$
\mu_*([0,h])\sim
\frac{|\widehat\varphi(0)|^4}{241920\pi^4D}\,h^8.
\tag{23}
$$

Higher convolutions contribute $O(h^{16})$ or smaller. Equivalently,

$$
F(\tau)\sim
\frac{|\widehat\varphi(0)|^4}{6\pi^4D}\,\tau^{-8}
\quad(\tau\to\infty).
\tag{24}
$$

These are asymptotics of the **limiting** rescaled law. They do not establish a regulator-uniform rate in (13) or (15), nor justify using (23) at the moving threshold $h=a_nL_n\Lambda$. The no-atom argument proves the qualitative survival obstruction without this optional nonzero-average assumption.

## 7. Consequence for the disproof direction

The positive neutral source response at separations $L_n$ and $2L_n$ is a real conclusion within the reviewed ultraviolet window. Its same-readout spectral content can nevertheless be determined more precisely: it escapes every fixed physical energy band, and the explicitly propagated mesoscopic trial has energy of order $1/(a_nL_n)$ with a strictly positive coefficient.

A surviving disproof candidate must therefore use additional state construction or filtering beyond this fixed-strength, bounded-variance mesoscopic family, and must track any normalization that amplifies a disappearing residual tail. The present result makes no assertion that such a different family cannot exist. It identifies why this particular signed response and this particular falling lattice-energy trial do not by themselves supply it.
