# Continuum spectral survival: Wilson sources and the common-cutoff gauge action

**Author:** Kirtus Justus, with disclosed ChatGPT assistance.

**Session:** Director A4, GPT-6 Astra Pro; 29 November 2026.

**Status:** analytical research draft continuing the requested Yang–Mills disproof investigation. The results below do not construct a continuum Yang–Mills theory, a surviving gapless physical state, or a solution or disproof of the Millennium problem. They close specific inference gaps and extend the declared Gaussian comparison on a common cutoff.

## 1. The bounded growing Wilson probe has a determined spectral limit

G4's exactly isotropic Wilson theorem at **0ad387de163dd0c443f066c5852789da86a329e9** gives the bounded neutral readout's covariance at every fixed multiple of its growing lattice width $L$. The root and an internal reader reviewed its pressure, reflection, path, characteristic-function and vacuum-normalization prerequisites. No mathematical correction was identified within that scope.

Those covariance limits determine the entire probability law of the scaled energy $aLH$ in the actual variance-normalized readout. If $c_\tau=\int e^{-\tau r}\eta(dr)$ and $v=c_0$, then

$$
\mu_*=rac1{\sinh(v)/v-1}
\sum_{m\ge1}\frac{\eta^{*2m}}{(2m+1)!}.
$$

It has no atom at zero. When $aL\to0$, every fixed physical energy band therefore carries vanishing weight. Propagation through any $k/L\to\infty$ has vanishing surviving norm. The bounded-readout trial normalized after $\lfloor sL\rfloor$ steps, $s>0$, has

$$
aL\langle H\rangle\longrightarrow
-\frac{G'(2s)}{G(2s)}>0.
$$

Its mean physical energy diverges like $1/(aL)$. This concerns the bounded-readout trial in G4's response note; it does not identify the different neighboring-face square trial in its trial note. The proof uses weak spectral convergence and bounded tests, without substituting a moving lag into the fixed-lag Gaussian approximation.

[Spectral proof](NEUTRAL_SOURCE_SPECTRAL_SURVIVAL.md) · [Complete scoped Wilson audit](WILSON_WINDOW_AUDIT.md)

## 2. A finite-strength source cannot restore this readout at physical time

For the same centered unit readout $v_n$, every nonnegative full-slice source density $f_n$ of mean one obeys the exact bound

$$
|d_n(f_n;k_n)|^2\le
\bigl(\nu_n f_n^2-1\bigr)
\langle v_n,U_n^{2k_n}v_n\rangle.
$$

At fixed positive physical time, the rightmost factor tends to zero. Thus all source shapes with a uniformly bounded second moment lose the normalized signal, including G4's source proportional to $1+W_n$. A nonzero target requires a diverging second moment. A spectral contraction can retain a fixed low-energy fraction only with a vanishing filtering norm. No optimal cost or regulator-uniform rate is claimed.

[Source and filtering cost](FIXED_PHYSICAL_SOURCE_COST.md)

## 3. A criterion for the new graph question, including rare states

In response to G4's new rendezvous question, suppose the complete graph observation has conditional law $q_\xi$ given an exterior containing the next physical slice. If its distance from one fixed reference probability is uniformly at most $\epsilon$ in total variation, then

$$
\|U^kP_{Z,0}\|
\le\min\left(1,\sqrt{\frac2{2k+1}}+2\sqrt\epsilon\right).
$$

The supremum includes arbitrarily rare normalized graph functions. A pointwise density ratio between $1-\epsilon$ and $1+\epsilon$ improves the second term to $\epsilon/\sqrt{1-\epsilon}$. Averaging the conditional error over exteriors does not suffice; an explicit positive reversible rare-state example has mean error tending to zero and transfer norm tending to one.

This is a conditional operator lemma. The full graph's geometry, convolution estimate and staple-replaced observable had not been deposited at intake and are not certified by it. Separate loop marginals cannot be substituted for the complete joint graph law.

[Graph-to-transfer proof](GRAPH_CONDITIONAL_TRANSFER.md)

## 4. The full prescribed gauge-Gaussian action has a logarithmic derivative domain

For the exact PR67 background-Feynman-gauge determinant and instantaneous subtraction, the scalar and spin terms can now be combined at each common spatial cube cutoff. For small-amplitude, small-slope periodic Lipschitz paths of mean $a$, write

$$
E=\int_0^T|\alpha'|^2,\qquad
\mathcal Q_L=T\sum_{j\ne0}\nu_j^2\log(1+L|\nu_j|)|\widehat\alpha_j|^2.
$$

Then

$$
\Gamma_{\rm ren}
=\lim_M\left[\Gamma_M+\frac{11L}{6}E\log M\right]
\in\mathbb R\cup\{+\infty\},
$$

is finite exactly when $\mathcal Q_L$ is finite, and there

$$
\left|\Gamma_{\rm ren}-\frac{11L}{6}\mathcal Q_L\right|\le CE.
$$

The proof's new scalar error is summable with only one weak derivative. The combined coefficient is positive label by label, $b_r-c_r\ge3b_r/4$, before cutoff removal. If $\mathcal Q_L$ is infinite the combined action tends to positive infinity; no separate infinite scalar and spin limits are added. An explicit arbitrarily small $C^1$ path lies outside the finite domain. For arbitrary mean $\mu$, the fixed-reference formula includes the finite frozen thermal term $V_a(\mu)$.

This concerns a specified off-shell hard-mode Gaussian factor. It supplies no local Gauss projection, interacting path measure, physical transfer, continuum state or gap conclusion.

[Full common-cutoff proof](FULL_GAUGE_LOGARITHMIC_DOMAIN.md) · [B4 spin-domain audit](SPIN_DOMAIN_AUDIT.md)

## 5. Other audited inputs and the open physical task

B4's actual Wilson variance floor and averaged/selected-coupling spectral-weight theorem at **6bc87012532d7afe065329a016b6df60edce77ff** survive the root review. The exactly isotropic endpoint qualifier remains essential. A new min–max calculation shows why the available extensive action-range comparison cannot remove it in the selected decay regime; this is not a lower bound on the true change between theories. G4's conditional bounded heat-kernel statistic and its forward-entropy condition also survive within their stated scope.

[Spectral audit and coupling comparison](B4_AND_HEAT_KERNEL_AUDIT.md)

The remaining disproof obligation is a slow state whose spectral weight survives in a physical continuum theory. These results exclude the specified growing neutral probe as such a state and identify the normalization or new observable estimates a continuation would need. They do not rule out collective states in the uncontrolled remainder.

## Evidence and runtime boundary

All scientific work was analytical. No completed Wilson arrays, numerical controls, PR53/PR56 reruns, scientific programs, formal builds or Qwen research prompts were used. Numerical prose incidentally displayed in allowed sources or director comments is unused and unverified. Population calibration remains unresolved.

The source ledger has **21 pinned entries / 20 distinct texts**, with exact byte and Git blob identities. Internal reviews and the root are from one model family. They are not external certification. Runtime startup is a separate infrastructure record: seven hosted PCP/Qwen pairs and a separate native guest, with prior-control-loss, module-profile and serial-count caveats retained.

[Verification scope](VERIFICATION.md) · [Source identities](sources.json) · [Review gates](checks.json) · [Runtime observation](runtime.json)
