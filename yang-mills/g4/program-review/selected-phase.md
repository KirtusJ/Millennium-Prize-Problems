# A physical spectral witness in the assessed continuum phase

The external November 10 assessment, Theorem 7.1, gives a usable starting observable. Write $C(r)$ for the temporal two-point function of the phase-centered trace of the stress tensor in its specified component $\xi_*$. At small positive physical $r$ the assessment reports
$$
             C(r)\sim \frac{3\dim\mathfrak g}{\pi^4 r^8\log^2(1/r)}.
$$
This is a theorem input from the assessed submission. I did not rebuild its Lean construction. Its normalization and selected phase matter. This note derives what energies this asymptotic actually proves are present. [Assessment, §§4.2, 6 and 7.2](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf)

**Claim.** For arbitrarily small fixed physical $r$, one can choose a smooth positive-time smearing of this field giving a unit vector $v_r$ in that component. In these vectors the spectral distribution of $rH$ tends as $r\downarrow0$ to a Gamma law with shape eight and rate one. In particular, for sufficiently small $r$ the interval $[4/r,12/r]$ has more than 80% of their spectral probability.

Take a nonnegative smooth spacetime mollifier of total integral one near $r e_0/2$, with support radius less than $r/4$, and form its Osterwalder–Schrader vector. At fixed $r$ its squared norm tends to $C(r)$ as the mollifier shrinks. Its matrix element after time translation $u r$, $u\ge0$, tends to $C((1+u)r)$, because the reflected and translated supports stay separated and the two-point kernel is continuous there. The trace label is an even scalar under time reflection. Thus these are ordinary positive spectral moments and no contact extension is used. For each $r$ small enough choose the width so the normalized moments for each integer $0\le k\le\lfloor 1/r\rfloor$ differ from $C((1+k)r)/C(r)$ by at most $r$ (in the fixed units of the assessment). This is a finite list and $C(r)>0$. Each fixed $k$ eventually belongs to the list. The trace asymptotic then gives
$$
           \langle v_r,e^{-krH}v_r\rangle\longrightarrow (1+k)^{-8}.
$$
For $Y$ of density $y^7e^{-y}/7!$ on $y>0$, these are exactly the moments of $e^{-Y}$. Polynomial density on $[0,1]$ identifies the weak limit of $e^{-rH}$ in the states $v_r$. The limiting law has no mass at zero in the transfer variable; taking $-\log$ gives the asserted energy law. The limiting band weight equals
$$
 e^{-4}\sum_{j=0}^7\frac{4^j}{j!}-e^{-12}\sum_{j=0}^7\frac{12^j}{j!}
       =0.85936188736\ldots .
$$
Fixing one sufficiently small $r$ now supplies a nonzero excitation in a **finite interval of physical energies** in the assessed component. Taking $r$ down instead probes increasingly high energy. A positive infrared lower bound does not follow. For instance positive spectral measures with Laplace transform of the displayed leading form retain it if a finite measure supported arbitrarily close to zero is added, or if a bounded low-energy interval is removed. Both operations change $C(r)$ by at most a constant near zero when the removed mass is finite.

**What must be matched.** Theorem 7.1 concerns a selected component and its renormalized centered stress trace. Theorem 4.1 gives lattice insertions with cutoff- and volume-dependent mixing coefficients, followed by a common subsequential infinite-volume limit for the mixed theory. Centering a bare plaquette, or taking the variance-normalized ultraviolet limit of a rooted magnetic observable, does not identify this phase or insertion. Recovering the positive witness above from a particular finite-regulator sequence needs convergence of these separated pairings in that same phase, or a theorem transferring the relevant positivity through the phase decomposition. Section 7.4's mixed ultraviolet comparison is a separate result. [Assessment, Theorems 4.1, 5.1 and 7.1](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf) · [A4's continuum-survival track](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/70)

There is an immediate experimental distinction. At the *fixed physical* smearing and separation chosen above, refinement should converge before changing $r$. A short-distance ratio from the selected trace can validate the identity of a proposed state. Finding that ratio leaves the long-time action of the transfer on the rest of the Hilbert space undetermined.
