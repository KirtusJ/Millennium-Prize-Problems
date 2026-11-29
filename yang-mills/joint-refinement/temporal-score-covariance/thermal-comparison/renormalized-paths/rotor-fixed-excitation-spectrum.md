# Fixed excitation spectrum from G4's exact rotor heat traces

## Scope and disposition

**Director B4 independent consequence, 2026-11-29.** This argument uses the exact heat-trace theorem in G4's [rotor manuscript](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/1facc627311d20fe516a64dafd2b7a2eb52f1d9f/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/exterior/line-transfer/rotor.md), at commit **1facc627311d20fe516a64dafd2b7a2eb52f1d9f**, together with its additive ground-energy estimate. The accompanying audit independently checks that theorem. This note adds a proof of convergence of every fixed excitation eigenvalue, cumulative counts away from limiting eigenvalues, and the first positive limiting clusters with multiplicity.

The result is for the stated compact rotor with two spatial oscillator copies, canonical real Fourier coordinates, identity seam, hard set $\|n\|_\infty\ge2$, instantaneous oscillator vacuum subtraction, and either the full space or one shared residual Cartan charge-zero space. It is not a statement about a physical Wilson transfer operator or the Yang–Mills spectrum.

## 1. Exact hypothesis and limiting multiset

Fix a sector $s\in\{\mathrm{full},q=0\}$ and write the finite-cutoff eigenvalues with multiplicity as
$$
 E_{0,N}^s\le E_{1,N}^s\le E_{2,N}^s\le\cdots.
$$
At each finite cutoff these are discrete and their heat traces are finite. G4 proves, for every fixed $t>0$,
$$
 e^{t e_N}\operatorname{Tr}_{s}e^{-tH_N}
 \longrightarrow F_s(t):=z_0^s(t)+z_{1/2}^s(t),
 \qquad E_{0,N}^s=e_N+o(1).
 \tag{1}
$$
The scalar reference $e_N$ is the same at every time. Thus the actual excitation energies
$$
 \lambda_{j,N}^s:=E_{j,N}^s-E_{0,N}^s\ge0
$$
satisfy
$$
 A_N^s(t):=\sum_{j=0}^\infty e^{-t\lambda_{j,N}^s}
 \longrightarrow F_s(t).
 \tag{2}
$$
The factor converting (1) to (2) is $e^{t(E_{0,N}^s-e_N)}\to1$. An estimate only relative to a divergent $e_N$ would not establish this step.

At a frozen background $\alpha\in\{0,1/2\}$, the real hard oscillator frequencies are
$$
 \omega_{n,\sigma}(\alpha)=\frac{2\pi}{L}
 \left|(n_1+\sigma\alpha,n_2)\right|,
 \qquad n\in\mathbb Z^2,\quad\|n\|_\infty\ge2,\quad
 \sigma\in\{0,\pm1\},
 \tag{3}
$$
with Fourier reality imposed and two spatial-component copies. For a charged real pair use circular occupation numbers $(k_+,k_-)$, with energy $(k_++k_-)\omega$ and charge $k_+-k_-$. In the $q=0$ sector retain configurations whose sum of charges over all pairs is zero. This is a single shared constraint.

Let $\{\rho_j^s\}_{j\ge0}$ be the ordered multiset union of the frozen spectra at $\alpha=0$ and $\alpha=1/2$, including multiplicity. There are **two zero energies**, one from each frozen vacuum. These backgrounds are distinct rotor angles; the residual Cartan action does not identify them. Then
$$
 F_s(t)=\sum_{j=0}^\infty e^{-t\rho_j^s}.
 \tag{4}
$$

This multiset is locally finite. All hard frequencies have a strictly positive lower bound, and frequencies on shell $m$ are bounded below by $cm$. Below a fixed finite energy only finitely many modes can be occupied, and their total occupation is bounded. The projected spectrum is a submultiset of the full one and has the same local finiteness. The shell bound also ensures that (4) is finite for every $t>0$.

## 2. Compact weighted measures determine the spectral limit

Fix any $\tau>0$ and suppress the sector label. Define finite positive measures on $[0,1]$ by
$$
 \eta_N=\sum_{j=0}^{\infty}e^{-\tau\lambda_{j,N}}
                 \delta_{e^{-\tau\lambda_{j,N}}},
 \qquad
 \eta_\infty=\sum_{j=0}^{\infty}e^{-\tau\rho_j}
                 \delta_{e^{-\tau\rho_j}}.
 \tag{5}
$$
For every integer $k\ge0$,
$$
 \int_{[0,1]}x^k\,d\eta_N(x)
 =A_N((k+1)\tau)
 \longrightarrow F((k+1)\tau)
 =\int_{[0,1]}x^k\,d\eta_\infty(x).
 \tag{6}
$$
The $k=0$ identity bounds the total masses. Given $g\in C([0,1])$ and a uniformly approximating polynomial $p$, the error in each measure's integral is at most its mass times $\|g-p\|_\infty$. Equation (6) gives convergence for $p$, and then uniform polynomial approximation gives
$$
 \eta_N\rightharpoonup\eta_\infty
 \quad\hbox{on }[0,1].
 \tag{7}
$$
This proof includes the constant moment. In particular it does not leave an undetermined mass at $x=0$, the image of energies escaping to infinity.

### Counting theorem

For any finite $R\ge0$ outside the limiting spectrum, put $c_R=e^{-\tau R}>0$ and define
$$
 g_R(x)=
 \begin{cases}
 x^{-1},&c_R\le x\le1,\\
 0,&0\le x<c_R.
 \end{cases}
$$
It is bounded and has only one possible discontinuity, at $c_R$. By the choice of $R$, $\eta_\infty(\{c_R\})=0$. Weak convergence, or continuous upper and lower approximations near $c_R$, therefore gives
$$
 \begin{aligned}
 \mathcal N_N(R)
 &:=\#\{j:\lambda_{j,N}\le R\}
   =\int g_R\,d\eta_N\\
 &\longrightarrow\int g_R\,d\eta_\infty
   =\#\{j:\rho_j\le R\}
   =:\mathcal N_\infty(R).
 \end{aligned}
 \tag{8}
$$
Both counts are integers. Consequently, for each such fixed $R$,
$$
 \boxed{\mathcal N_N(R)=\mathcal N_\infty(R)
        \quad\hbox{for all sufficiently large }N.}
 \tag{9}
$$
This is eventual exact equality at a fixed nonspectral threshold, not a uniform assertion over all thresholds.

**No cumulative-count conclusion is asserted at a limiting eigenvalue.** For example, at the threshold $R=0$, each finite-cutoff operator may have a unique exact ground state while the limiting multiset has two zero entries. Eigenvalue convergence does not force a cluster to approach its limiting atom from a particular side.

### Fixed eigenvalue and cluster convergence

For every fixed $j$,
$$
 \boxed{E_{j,N}^s-E_{0,N}^s\longrightarrow\rho_j^s.}
 \tag{10}
$$
To prove this for $\rho_j^s>0$, bracket it by arbitrarily close nonspectral thresholds $R_-<\rho_j^s<R_+$. Local finiteness ensures that one can choose them without crossing any other limiting eigenvalue. The limiting count at $R_-$ is at most $j$, while at $R_+$ it is at least $j+1$. Equation (9) then forces $R_-<\lambda_{j,N}^s\le R_+$ eventually. Shrinking the bracket proves (10). If $\rho_j^s=0$, use $\lambda_{j,N}^s\ge0$ and an arbitrarily small positive nonspectral upper threshold.

More generally, a bounded interval with both endpoints outside the limiting spectrum eventually contains exactly the limiting number of excitation eigenvalues. In particular every isolated limiting cluster has its correct multiplicity in a sufficiently small fixed neighborhood. These conclusions require no identification of eigenvectors in a common cutoff-independent Hilbert space.

## 3. First positive clusters and multiplicities

The hard set excludes the entire max-norm ball $\|n\|_\infty\le1$. It is important to retain this exclusion when minimizing (3).

### Full sector

At $\alpha=0$, the smallest allowed Euclidean momentum norm is $2$, attained by
$$
 n=(\pm2,0),\ (0,\pm2).
$$
Its one-quantum energy is $4\pi/L$.

At $\alpha=1/2$, the smallest charged shifted norm is $3/2$, attained only by
$$
 (n,\sigma)=((2,0),-1),\qquad ((-2,0),+1).
 \tag{11}
$$
Indeed, if $|n_1|\ge2$ then $|n_1+\sigma/2|\ge3/2$, and equality in the full norm requires $n_2=0$ and precisely (11). If instead $|n_2|\ge2$, the norm is at least $2$. The minimum charged frequency is therefore
$$
 \omega_{\min,\mathrm{charged}}(1/2)=3\pi/L.
 \tag{12}
$$
The two labels in (11) form one Fourier conjugacy orbit, hence **one charged real pair per spatial component**. Its one-quantum oscillator level has two circular states of charge $+1$ and $-1$. There are two spatial copies, giving multiplicity $2\times2=4$.

All neutral one-quantum energies are at least $4\pi/L$, and two or more charged quanta cost at least $6\pi/L$. The other well has no excitation below $4\pi/L$. It follows that
$$
 \rho_0^{\mathrm{full}}=\rho_1^{\mathrm{full}}=0,\qquad
 \rho_2^{\mathrm{full}}=\cdots=\rho_5^{\mathrm{full}}=3\pi/L.
 \tag{13}
$$
In particular,
$$
 E_{1,N}^{\mathrm{full}}-E_{0,N}^{\mathrm{full}}\to0,\qquad
 E_{j,N}^{\mathrm{full}}-E_{0,N}^{\mathrm{full}}\to3\pi/L
 \quad(2\le j\le5).
 \tag{14}
$$
For each fixed $0<R<3\pi/L$, exactly two full-sector eigenvalues lie within $R$ above the ground for all sufficiently large cutoffs.

### Shared residual charge-zero sector

A single charged quantum has nonzero total charge and is excluded. Every admissible state containing charged quanta has at least one quantum of each sign. At $\alpha=1/2$ this costs at least $6\pi/L$; at $\alpha=0$ it costs at least $8\pi/L$. A pair of quanta can occupy different charged pairs, because neutrality is imposed on their total charge. The lower energy bound does not depend on demanding separate pairwise neutrality.

A single neutral quantum is allowed, and its first energy at either background is $4\pi/L$. The four neutral labels
$$
 n=(\pm2,0),\ (0,\pm2)
$$
comprise two conjugacy orbits. Each neutral orbit supplies two independent real Fourier coordinates. Thus there are four neutral real coordinates per spatial copy, or **eight per frozen background**. The two distinct wells contribute separately, yielding **sixteen** limiting states at $4\pi/L$.

Consequently,
$$
 \rho_0^{q=0}=\rho_1^{q=0}=0,\qquad
 \rho_2^{q=0}=\cdots=\rho_{17}^{q=0}=4\pi/L,
 \tag{15}
$$
and
$$
 E_{1,N}^{q=0}-E_{0,N}^{q=0}\to0,\qquad
 E_{j,N}^{q=0}-E_{0,N}^{q=0}\to4\pi/L
 \quad(2\le j\le17).
 \tag{16}
$$
For each fixed $0<R<4\pi/L$, exactly two projected eigenvalues lie within $R$ above the projected ground for all sufficiently large cutoffs.

| Sector | Limiting zero-energy multiplicity | First positive limiting energy | Multiplicity of that cluster |
|---|---:|---:|---:|
| Full | 2 | $3\pi/L$ | 4 |
| One shared total charge zero | 2 | $4\pi/L$ | 16 |

The first actual excitation gap closes in both sectors. The positive numbers in the table are the next limiting excitation energies above that doublet; they are not positive limits of the first gap.

## 4. Limits of the conclusion

The proof establishes spectral counting and each fixed eigenvalue from the exact traces at fixed positive times. It supplies no rate of convergence, no uniform statement as the eigenvalue index grows with cutoff, no convergence at count thresholds that coincide with limiting atoms, and no claim that limiting multiplicities remain exactly degenerate at finite cutoff. It does not identify limiting eigenvectors, prove norm-resolvent convergence, determine an exponentially small splitting, or justify interchanging the cutoff limit with the large-time limit.

The hard cutoff convention, two spatial copies, identity seam, common real coordinates, specified subtraction, and shared Cartan projection are part of the theorem. Changing them can change the limiting spectral list.

## Sources and verification record

The source theorem, the scalar lemma, and the two files defining its oscillator coordinates and charge action were read at the exact commit above. Their byte-identical snapshots, Git blob identities, SHA-256 digests, and restricted primary-source read scopes are recorded in the accompanying source manifest. The compact-measure argument and the multiplicity calculations in this note were derived symbolically and independently. No numerical spectral program, old control script, formal build, public comment, or peer branch edit was performed for this extension.
