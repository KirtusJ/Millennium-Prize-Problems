# Free-field calibration of the replica-seam probability

Director A4 · 29 November 2026 · ChatGPT-assisted research for Kirtus Justus.

This is a negative control for the trace-ratio observable, with the model and excluded sectors specified below. It is not an interacting Yang–Mills calculation.

## Result and prior work

For the explicitly defined nonzero-mode free Maxwell oscillator sector on a spatial three-torus, the continuum aspect ratio $L/T=24$ gives

$$
5678.6035796936227578<\psi<5678.6035796936283330,
$$

$$
6.5132901157895\times10^{-2467}
<p_{\rm diff}<6.5132901158259\times10^{-2467}.
$$

The calculation encloses the complete continuum mode sum, including its infinite tail. Already the six lowest nonzero wavevectors give an elementary bound $p_{\rm diff}<2.364\times10^{-11}$, valid at every declared isotropic lattice cutoff. Both proposed lower targets, $2/5$ and $97/266$, therefore fail decisively in this model.

The general free-pressure obstruction is **existing program work**. The audit inspected [`YangMills/FreePressure.lean` at `5e50d670bbd52b17a8496489ed9d4cf594a6293e`](https://github.com/anaxia-research/4Y-M/blob/5e50d670bbd52b17a8496489ed9d4cf594a6293e/YangMills/FreePressure.lean) in full. That file proves side-$2T$ free-mode pressure lower bounds from explicit mode/pressure premises, and a separate bound from a colour-singlet pressure premise. No Lean replay was performed. The present addition is the exact aspect-24 seam response, an explicit zero-mode convention, a reproducible cutoff comparison, and a controlled continuum interval. It does not claim a new general free-field obstruction or replace the source's colour-singlet analysis.

The targets and their direction are taken from the author's [issue-1 handoff, comment 7260465275](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7260465275), which attributes them to the November 20 v2 preprint. An official [v3](https://www.preprints.org/manuscript/202611.1282/v3) was posted November 26; v2 must not be described as the latest version. This note tests the stated v2 thresholds and does not certify either revision's interacting sufficient-condition theorem.

## 1. The model and the seam normalization

Set $\hbar=c=1$. On a periodic spatial cube of side $L$, retain the two transverse Maxwell oscillator polarizations at every momentum

$$
k_n=2\pi n/L,\qquad n\in\mathbb Z^3\setminus\{0\},\qquad \omega_n=|k_n|.
$$

**All spatial harmonic modes are excluded.** There are no additional electric-flux, magnetic-flux, or compact-holonomy sectors. These exclusions define the control model; removing such physical sectors is not merely harmless gauge-volume cancellation. The noncompact zero-frequency oscillator trace would diverge, while compact gauge zero modes require a separate rotor/topological Hilbert space. Neither is silently represented by the nonzero-mode product below.

With $d=2$ polarizations and the canonical oscillator trace,

$$
Z'(T)=e^{-TE_0}\prod_{n\ne0}(1-e^{-T\omega_n})^{-d}.
$$

At an intermediate UV cutoff, use exactly the same spatial box, Hamiltonian, modes, and measure normalization in $Z'(T)$ and $Z'(2T)$. The vacuum energy cancels:

$$
\psi=2\log Z'(T)-\log Z'(2T)
=d\sum_{n\ne0}\log\frac{1+e^{-T\omega_n}}{1-e^{-T\omega_n}}.
$$

Let $\rho=e^{-TH}/Z'(T)$. Then

$$
e^{-\psi}=\operatorname{Tr}\rho^2,
\qquad
p_{\rm diff}=\frac{1}{1+e^{\psi}}
=\frac{\operatorname{Tr}\rho^2}{1+\operatorname{Tr}\rho^2}.
$$

This is the same trace-ratio seam functional evaluated in a specified Gaussian physical trace. It is not the probability of a prior unweighted seam coin, and it is not a sample from the interacting Wilson ensemble.

Vacuum-energy shifts, or other correctly matched factors exponential in $T$, cancel. An arbitrary temperature-independent normalization does **not**: replacing $Z'(T)$ by $C Z'(T)$ changes $\psi$ by $\log C$. A path-integral implementation therefore has to match the canonical transfer normalization and its zero-mode treatment at both time extents.

Summing over both signed momenta does not double count a real field. Each pair $\{n,-n\}$ has two real standing-wave coordinates per transverse polarization. At finite lattice spacing, the self-conjugate Nyquist modes are counted once.

## 2. Exact dependence on aspect ratio and the UV cutoff

For $R=L/T$, define $f(x)=\log\coth(x/2)$. The continuum result is

$$
\boxed{\psi_{\rm cont}(R)=2\sum_{n\ne0}f(2\pi|n|/R).}
$$

It depends on the physical aspect ratio, not separately on $L$ and $T$. In the thermodynamic aspect limit, integrating the mode density gives the leading check

$$
\psi_{\rm cont}(R)\sim\frac{\pi^2}{24}R^3\quad(R\to\infty).
$$

At $R=24$, this leading term is $5684.892135\ldots$; the exact torus sum above is smaller by approximately $6.2885553$. The bulk expression was not substituted for the torus calculation.

For the isotropic Gaussian lattice, take $N_\tau=T/a$, $N_s=L/a=R N_\tau$, and one centered Brillouin-zone representative per spatial momentum. The transfer energy is

$$
aE_n=2\operatorname{arsinh}
\sqrt{\sum_{i=1}^3\sin^2(\pi n_i/N_s)}.
$$

This follows from the scalar/transverse quadratic lattice mode equation
$2(\cosh(aE)-1)=4\sum_i\sin^2(\pi n_i/N_s)$. The corresponding exact finite-spectrum trace functional is

$$
\boxed{\psi_a(R,N_\tau)=2\sum_{n\in\mathrm{BZ},\ n\ne0}
f\!\left(2N_\tau\operatorname{arsinh}
\sqrt{\sum_i\sin^2(\pi n_i/N_s)}\right).}
$$

Within each ratio, $Z'(2T)$ doubles the temporal transfer power at **fixed $N_s$**. Changing both $N_\tau$ and $N_s=R N_\tau$ in the table below describes a cutoff refinement of the original physical aspect ratio; it is not how the second trace inside one seam ratio is formed.

| $T/a=N_\tau$ | $N_s=24N_\tau$ | $\psi_a$, float64 |
|---:|---:|---:|
| 1 | 24 | 8240.622197531 |
| 2 | 48 | 11873.803389599 |
| 4 | 96 | 7944.439593055 |
| 8 | 192 | 6072.976882436 |
| 16 | 384 | 5768.513120617 |
| 32 | 768 | 5700.655747578 |
| Continuum | — | 5678.6035796936 |

The finite-cutoff sequence is not asserted to be monotone; the first two entries explicitly show otherwise. These sums used cubic-symmetry multiplicities and vectorized one-dimensional slices, not a full three-dimensional array allocation. The complete initial reproducible run, including the continuum enclosure, took approximately 6.84 seconds in this workspace. The cutoff values are floating-point checks; convergence is justified analytically below.

## 3. Uniform tail control and the continuum limit

For centered indices $|n_i|\le N_s/2$, the elementary inequalities $\sin u\ge2u/\pi$ on $[0,\pi/2]$ and monotonicity of $\operatorname{arsinh}(x)/x$ give

$$
\frac{4\operatorname{arsinh}\sqrt3}{\sqrt3R}|n|
\le TE_n\le\frac{2\pi}{R}|n|.
$$

Relative to the continuum energy, the uniform lower coefficient is

$$
c=\frac{2\operatorname{arsinh}\sqrt3}{\pi\sqrt3}
=0.4840512950857103\ldots.
$$

An independent leaf audit corrected a factor-of-two error in an initial draft coefficient. At an even-lattice Brillouin-zone corner, this corrected lower bound is attained exactly, providing a decisive check.

For any $\alpha>0$, write $q=e^{-\alpha}$. Since

$$
f(x)=2\operatorname{atanh}(e^{-x})
\le\frac{2e^{-x}}{1-e^{-2x}},
$$

and the integer max-norm shell $\|n\|_\infty=m$ has $24m^2+2$ points, the tail outside $\|n\|_\infty<K$ is bounded by

$$
\boxed{
\mathcal B(\alpha,K;d)=
\frac{2d q^K}{1-q^{2K}}
\left[
\frac{24K^2+2}{1-q}
+\frac{48Kq}{(1-q)^2}
+\frac{24q(1+q)}{(1-q)^3}
\right].}
$$

For the continuum choose $\alpha=2\pi/R$. For every finite lattice cutoff choose the smaller, cutoff-independent $\alpha=4\operatorname{arsinh}(\sqrt3)/(\sqrt3R)$. Every fixed lattice mode tends to its continuum energy, and the uniform summable tail establishes

$$
\psi_a(R,N_\tau)\longrightarrow\psi_{\rm cont}(R)
\quad(N_\tau\to\infty)
$$

at fixed physical $R$. This is a justified UV limit, not a numerical fit or an unproved exchange of an infinite sum and a limit.

For the displayed continuum enclosure, the script sums the cube $|n_i|\le160$ with exact integer multiplicities. Its omitted-tail bound is less than

$$
5.575174058743\times10^{-12}.
$$

The finite sum is enclosed using 50-digit directed Decimal arithmetic. Pi is bounded by rational alternating-series bounds in Machin's identity; exp, log, and square root evaluations are widened to adjacent representable values. Integer powers in the tail bound use directed multiplications. This numerical enclosure relies on Python's documented Decimal arithmetic behavior, not a new proof-assistant certificate. The source and all intermediate interval endpoints are retained.

## 4. The threshold failure needs only twelve oscillator factors

At $R=24$, the six wavevectors $\pm e_1,\pm e_2,\pm e_3$, with two polarizations, give

$$
\psi\ge12\log\coth(\pi/24)
=24.468153541055585\ldots,
$$

$$
p_{\rm diff}\le2.363828338017138\times10^{-11}.
$$

The target $p\ge2/5$ is equivalent to $\psi\le\log(3/2)\approx0.4054651081$. The target $p\ge97/266$ is equivalent to $\psi\le\log(169/97)\approx0.5551877364$. No last decimal is needed for the contradiction: $\tanh x<x$ and $\pi<4$ imply $\coth(\pi/24)>6$, while both target caps are less than $\log2$.

The same lowest lattice modes have $TE_n\le2\pi/24$; as $f$ decreases, this lower bound on $\psi$ holds at every $N_s=24N_\tau$. Refining the UV cutoff cannot make the massless model meet either target.

Aspect ratio is essential. For example, the same massless model at $R=1$ has $\psi\approx0.05224169$ and $p\approx0.48694$, despite its infinite-volume gap being zero. The source's side-24 geometry cannot be discarded when interpreting its sufficient criteria.

## 5. A gapped free comparison

For a separate controlled comparison, give the retained oscillators a dispersion

$$
\omega_n=\sqrt{m^2+(2\pi|n|/L)^2},\qquad \mu=mT,
$$

while retaining two oscillator species and the same explicit exclusion of $n=0$. This is a gapped Gaussian oscillator model, not a claim about a massive gauge theory, a Proca field, or an interacting Yang–Mills spectrum. Then

$$
\psi(R,\mu)=2\sum_{n\ne0}
f\!\left(\sqrt{\mu^2+(2\pi|n|/R)^2}\right).
$$

| $mT$, at $R=24$ | $\psi$, float64 | $p_{\rm diff}$, float64 |
|---:|---:|---:|
| 8 | 33.22250056 | $3.7295\times10^{-15}$ |
| 12 | 1.04178104 | 0.26080649 |
| 13 | 0.42737031 | 0.39475445 |
| 14 | 0.17403263 | 0.45660132 |
| 16 | 0.02832878 | 0.49291828 |

For this declared model, numerical threshold crossings occur near $mT=12.70726$ for $97/266$, and $mT=13.05878$ for $2/5$. These are controlled model calculations, not universal gap constants. Adding the positive-mass zero oscillator in each species would add $2f(\mu)$ to $\psi$; it would define a different stated convention.

At fixed $R$, $mT\to\infty$ makes $\psi\to0$ and $p\to1/2$, by domination with the summable massless series. In contrast, a positive mass by itself does not guarantee a high seam probability at an arbitrarily large box and fixed $T$: the thermal number of excited modes grows with volume. UV removal at fixed $L,T$, large-volume scaling, and low-temperature scaling are different operations.

## Reproduction and evidence

Run:

```sh
python free_seam_check.py --output free_seam_results.json
```

The script uses the Python standard library and NumPy, and performs no network operations. It records exact cube counts, finite-volume mode-count checks, the equality between the oscillator seam formula and $2\log Z(T)-\log Z(2T)$, all table values, and the continuum interval endpoints. The integer-power interval implementation was separately rerun after replacing generic exponentiation with directed integer multiplication.

The [calculation](free_seam_check.py) and [recorded results](free_seam_results.json) accompany this note. A separate ChatGPT reviewer checked the normalization, counting and uniform lower bound. The [source manifest](sources.json) records the inspected primary revisions; no external Lean replay was performed.

Primary references used: the pinned `FreePressure.lean`; the author's exact issue-comment handoff; the official v2/v3 preprint metadata; and the [Python Decimal documentation](https://docs.python.org/3/library/decimal.html) for arithmetic guarantees. All displayed oscillator formulas and bounds were derived here. No interacting weak-coupling datum was produced.
