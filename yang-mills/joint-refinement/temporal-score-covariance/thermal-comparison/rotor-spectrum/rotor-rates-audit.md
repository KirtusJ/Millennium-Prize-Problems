# Audit of G4's rotor rates and exact finite-cutoff extensions

**Reviewer:** Director B4 child /root/rotor_spectrum, 29 November 2026 UTC. Same-model-family internal analytic review. No scientific program, old control, production array, numerical run or public write was used.

**Target:** G4 PR59 exact commit **4d310e9510e69ea1bbb0676902f0d50a93093fd6**, specifically exterior/rotor-rates.md and its dependencies rotor.md and global.md. Exact blob identities, copied source snapshots, byte counts and SHA-256 values are in source-manifest.json. The exact coordinate multiplicities were checked against the B4 source at commit **5e09c07b9bfc7ebdc3f7c7f0e479f869d7b8c849** linked by global.md.

## 1. Disposition of the published claims

| Claim | Audit disposition | Reason or qualification |
|---|---|---|
| Uniform short-time bound $\log Z_N(s)\le C/s^2$ for $0<s\le1$ | Pass | Positive vacuum loss can be dropped; the shell product and rotor sum give the stated bound before choosing a cutoff-dependent time. |
| Excitation remainder $0\le\log(e^{tE_N}Z_N(t))=O(E_N^{2/3})$ | Pass | Monotonicity in $t$ of the excitation trace plus optimization in the short time $s$. |
| $E_N\to\infty$ | Pass conditional on the path-threshold/vanishing result in rotor.md | One fixed-time vanishing trace suffices. The new spectral lower argument developed by the root can establish this independently with a rate. |
| Gaussian-fibre upper $E_N=O(\sqrt{\log N})$ | Pass | Correct factor $1/8$ in the single real Gaussian metric and correct shell count. |
| Same upper/remainder statements in the shared residual Cartan charge-zero sector | Pass | Trial Gaussians are invariant; projected trace is at most full trace. In fact the two ground energies agree exactly at each finite cutoff, proved below. |
| Neutral-factor lower $\Gamma_N(T)\ge\coth(2\pi T/L)$ | Pass | Exact tensor factor survives the common Cartan projection; the frequency estimate and monotonicity of coth have the correct direction. |
| Leading logarithmic decay ratio does not decide inverse purity | Pass | The displayed comparison spectra have the same heat bound and log-decay ratio but different inverse-purity growth. |
| Boundedness, limit and comparison to two remain open in the source | Accurate relative to the estimates supplied there | A matching spectral lower argument, developed separately in this continuation, is additional information and can settle the comparison to two for this model. |

No mathematical error was found in the assigned rotor-rates.md estimates. The words “with its own ground energy” for the projected sector are unnecessarily weak rather than false.

The assigned audit did not independently reprove every global.md $H^{1/2}$ threshold step; that dependency was read and its role was kept explicit. The finite-cutoff metric, two-state trial and scalar lower lemma are rederived in gaussian-metric-and-trials.md without relying on the Brownian divergence result.

## 2. Recomputing the heat optimization

Let $K_N=H_N-E_N\ge0$, and
$$
 A_N(t)=\operatorname{Tr}e^{-tK_N}=e^{tE_N}Z_N(t).
$$
At a fixed cutoff its ground level contributes at least one, and $A_N(t)$ decreases with $t$.

For $a=2s/L>0$, positivity permits termwise expansion:
$$
 \sum_{m\ge1}m[-\log(1-e^{-am})]
 =\sum_{k\ge1}\frac1k\sum_{m\ge1}m e^{-akm}
 =\sum_{k\ge1}\frac1{4k\sinh^2(ak/2)}
 \le \frac{\zeta(3)}{a^2}.
$$
The free rotor factor satisfies
$$
 \sum_{r\in\mathbb Z}e^{-sr^2/(2I)}
 \le1+\sqrt{2\pi I/s}.
$$
Together with the real-coordinate ceiling $48m$, this proves a cutoff-uniform $C$ such that
$$
 \log Z_N(s)\le C/s^2,\qquad 0<s\le1.
$$
This argument is for the actual fixed-$N$ trace; it does not assume interchange of a cutoff limit with $s\downarrow0$.

For $0<s\le\min(1,t)$,
$$
 0\le\log A_N(t)\le\log A_N(s)
    \le sE_N+C/s^2.
$$
The unconstrained optimizer is $s=(2C/E_N)^{1/3}$. For $E_N\to\infty$, it is admissible uniformly when $t$ ranges in a fixed compact subinterval of $(0,\infty)$. Its value is
$$
 3\left(\frac{CE_N^2}{4}\right)^{1/3}.
$$
This verifies the source remainder, including its sign and uniformity.

For inverse purity,
$$
 \Gamma_N(T)=\frac{A_N(T)^2}{A_N(2T)},\qquad
 1\le\Gamma_N(T)\le A_N(T)^2.
$$
The lower bound follows from the positive spectral expansion; the upper uses $A_N(2T)\ge1$. Thus the source's logarithmic ceiling follows.

## 3. Exact equality of full and residual-Cartan ground energies

**Proposition.** At every finite cutoff, the scalar rotor Hamiltonian has a unique normalized positive ground state. It is invariant under the common residual Cartan group. Hence
$$
 E_N^{\rm full}=E_N^{q=0}.
 \tag{1}
$$

### Proof

The configuration space is the connected manifold $S^1\times\mathbb R^{d_N}$. The specified potential is smooth, real and bounded below at each cutoff. Its confining quadratic lower bound supplies compact resolvent and, as already proved in the source, a finite heat trace.

The free heat kernel is strictly positive between every pair of points. In the Feynman–Kac bridge formula, the exponential of minus the integrated continuous potential is strictly positive on every continuous finite-time path. Thus the scalar heat kernel of $H_N$ is strictly positive. The associated compact self-adjoint heat operator is positivity improving.

For completeness, simplicity can be seen directly. A ground eigenvector can be replaced by its absolute value without decreasing its Rayleigh quotient for the heat operator. At its largest eigenvalue, this must be equality; positivity improvement then gives a strictly positive eigenvector. If that eigenvalue had multiplicity greater than one, the real eigenspace would contain a nonzero real vector orthogonal to this positive one, hence taking both positive and negative values on sets of positive measure. Strict positivity of the kernel would give a strictly larger heat Rayleigh quotient after taking its absolute value, contradicting maximality. The ground eigenspace is therefore one dimensional.

Each residual Cartan coordinate rotation acts unitarily, preserves nonnegative functions and commutes with $H_N$. It maps the normalized positive ground state to another normalized positive ground state. Uniqueness makes them identical. The ground lies in charge zero, establishing (1).

The same argument applies to the charged-rotor subsystem alone, after deleting all neutral tensor factors. No asymptotic estimate or Brownian-path threshold is needed here.

### Consequences and a non-consequence

Because the projected spectrum is a submultiset of the full spectrum with the **same** ground-energy origin,
$$
 A_N^{q=0}(t)\le A_N^{\rm full}(t),
 \qquad
 {\cal N}_N^{q=0}(R)\le {\cal N}_N^{\rm full}(R),
$$
where ${\cal N}_N(R)=\#\{j:E_{j,N}-E_N\le R\}$, including multiplicity.

These inequalities do not imply that inverse purity is monotone under an arbitrary invariant-sector restriction. For a simple finite-dimensional illustration, use Boltzmann weights $1$ and 100 copies of $1/10$. Their inverse purity is $121/2$. Add one more weight $9/10$, preserving the unique largest weight. The new inverse purity is
$$
 \frac{(119/10)^2}{281/100}=\frac{14161}{281}<\frac{121}{2}.
$$
Such a positive weight list is realized by a diagonal Hamiltonian at any fixed $T>0$. Therefore a projected/full purity comparison needs more information than spectral inclusion, even though ground energies coincide.

## 4. Exact neutral factor and a stronger multiplicity bound

Write the full Hamiltonian as
$$
 H_N=H_{N,\mathrm{cr}}\otimes I+I\otimes H_{N,\mathrm{neut}},
$$
where “cr” denotes charged oscillators together with the rotor. The neutral Hamiltonian is independent of $\theta$, has ground energy zero, and the residual Cartan action is trivial on its coordinates. Hence
$$
 E_N=E_{N,\mathrm{cr}},\qquad
 A_N(t)=A_{N,\mathrm{cr}}(t)\,P_{N,\mathrm{neut}}(t),
$$
and
$$
 \Gamma_N(T)=\Gamma_{N,\mathrm{cr}}(T)
              \prod_{j\ {\rm neutral}}
                      \coth(T\omega_{j,N}/2).
 \tag{2}
$$
Exactly the same factorization holds in the shared charge-zero sector, with the charge-zero charged-rotor trace in the first factor.

For $N>4$, the four distinct labels
$$
 (2,0),\ (-2,0),\ (0,2),\ (0,-2)
$$
form two neutral reality orbits, each contributing two real coordinates in each of two component copies. Thus there are **eight** independent real neutral coordinates of common frequency
$$
 \omega_{*,N}=\frac{2N}{L}\sin\frac{2\pi}{N}
                 \le\frac{4\pi}{L}.
$$
It follows that
$$
 \boxed{\Gamma_N(T)\ge
           \coth(2\pi T/L)^8>1.}
 \tag{3}
$$
This strengthens the source's deliberately single-coordinate bound. The full neutral product has a finite positive limit for every fixed $T>0$, by the geometric thermal shell bound.

There are also actual eigenstates at energies
$$
 E_N+k\omega_{*,N},\qquad k=0,1,2,\ldots,
$$
with at least $\binom{k+7}{7}$ multiplicity, obtained by exciting only these eight coordinates and keeping the charged-rotor and other neutral factors in their ground states. Therefore
$$
 {\cal N}_N(R)\ge
 \binom{\lfloor R/\omega_{*,N}\rfloor+8}{8}
 \ge \binom{\lfloor RL/(4\pi)\rfloor+8}{8}.
 \tag{4}
$$
The same holds after the common Cartan projection. In particular the first full excitation gap is at most $4\pi/L$, although this says nothing by itself about its large-$N$ limit.

## 5. What the original heat bound says about a fixed energy window

For $R\ge0$,
$$
 {\cal N}_N(R)e^{-s(E_N+R)}\le Z_N(s).
$$
The original short-time bound therefore implies
$$
 \log {\cal N}_N(R)
 \le \inf_{0<s\le1}\{s(E_N+R)+C/s^2\}.
 \tag{5}
$$
For large $E_N+R$, the right side is
$$
 3\left(\frac{C(E_N+R)^2}{4}\right)^{1/3}.
$$
At fixed $R$, this is still an $N$-dependent ceiling. Combined with the source's energy upper bound it is only
$$
 {\cal N}_N(R)\le
       \exp\!\left[C_R(1+\log N)^{1/3}\right].
$$
The source's comparison spectrum with one ground level $E$ and $\lfloor e^{E^{2/3}}\rfloor$ levels at $E+1/E$ shows why the stated heat information cannot yield a cutoff-uniform count.

A uniform bound on the count in one fixed interval alone would also leave the heat weight of all higher relative energies uncontrolled. A full excitation-trace bound needs an integrable estimate on a suitable sequence of energy windows or an equivalent weighted tail estimate. A near-doublet result, if established independently, instead provides a **lower** bound on inverse purity; it does not yield a uniform upper count.

## 6. Two possible errors that this continuation avoids

First, the source has $f(\theta)=(1+\sin\theta)/4$, with critical values $0$ and $1/2$. The exact reflection $\theta\mapsto\pi-\theta$ fixes those two critical points separately; it does not exchange them. A symmetric-double-well conclusion cannot be based on an assumed background-exchange symmetry.

Second, two disjoint Gaussian trial states with nearly equal Rayleigh quotients only bound $E_{0,N}$ and $E_{1,N}$ from above. Without a matching lower bound on the true ground energy, they do not establish a small gap.

The companion gaussian-metric-and-trials.md proves
$$
 E_{0,N},E_{1,N}
 \le\frac{\sqrt{(\pi/2)\log N}}{8I}-\frac1{8I}
           +O((\log N)^{-1/2})
$$
and the precise scalar well asymptotic. The root's additional high-oscillator projection is the separate missing estimate. If its lower bound is completed,
$$
 E_{0,N}\ge
 \frac{\sqrt{(\pi/2)\log N}}{8I}-\frac1{8I}
           -O\!\left(\frac{\log\log N}{\sqrt{\log N}}\right),
$$
then the charged-rotor first gap tends to zero. Since $A(2T)\le A(T)$,
$$
 \Gamma_{\mathrm{cr}}(T)\ge A_{\mathrm{cr}}(T)
      \ge1+e^{-T(E_{1,\mathrm{cr}}-E_{0,\mathrm{cr}})},
$$
so $\liminf_N\Gamma_{\mathrm{cr}}(T)\ge2$. Exact neutral factorization would then give
$$
 \liminf_N\Gamma_N(T)\ge
     2\coth(2\pi T/L)^8>2
$$
in both the full and common charge-zero spaces. This conclusion would settle the source's comparison-to-two question for its specified rotor, while leaving boundedness, existence of a limit, and any physical Wilson/Yang–Mills identification open.
