# Temporal transport and the Gauss seam in a marked Wilson trace

**Scoped review, 28 November 2026.** The temporal-transport and Gauss-projection argument in the [finite-time residual note at `f69e3d5`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f69e3d5615ece4087805bf49731f71b1f7ff2346/yang-mills/joint-refinement/tree-coarse-decorrelation/finite-time-residual/README.md) passes this analytic challenge. Its residual is inserted inside the temporal-link integral, both derivatives act at the central slice, and its trace has the correct adjoint order. This note supplies the explicit transport conventions, a proof of the projector bookkeeping, and exact finite-group controls for incorrect alternatives. It does **not** report a defect in that source.

The review answers the [requested seam challenge](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7247203604). The normalized thermal occupation and purity estimates are a separate review lane. No new Wilson simulation, uniform matched-coupling estimate, continuum construction, or Yang–Mills mass gap is claimed.

## 1. Fix the representation and the trace space

Fix a finite spatial lattice, coupling $\beta>0$, and its $d$ oriented spatial links. Let $Q=SU(2)^d$, with normalized product Haar measure $m$, product unit-sphere metric, and raw Hilbert space $L^2(Q,m)$. The site gauge group $\mathcal G$ acts by

$$
(hX)_e=h_{s(e)}X_eh_{t(e)}^{-1}.
$$

Write $\Pi$ for Haar averaging over this action. The physical Hilbert space is $\mathcal H_{\rm phys}=\operatorname{ran}\Pi$, **including its vacuum**. This $\Pi$ is the Gauss projector, not the coarse-observation projection $P_1$.

With spatial half-weight $W$, the raw Wilson transfer has kernel

$$
T_{\rm raw}(X,Y)=W(X)c(X,Y)W(Y),\qquad
c(X,Y)=\exp\!\left(\beta\sum_eX_e\cdot Y_e\right).
\tag{1}
$$

The dot is the Euclidean quaternion dot product. The physical transfer is the restriction $T=(\Pi T_{\rm raw}\Pi)|_{\mathcal H_{\rm phys}}$. Its kernel can be represented on the full slice as

$$
K(X,Y)=W(X)W(Y)\int_{\mathcal G}c(X,hY)\,dh .
\tag{2}
$$

The simultaneous gauge invariance of (1) gives $[T_{\rm raw},\Pi]=0$. At this finite cutoff its smooth positive kernel gives a unique positive normalized Haar vacuum $\psi_0$, with eigenvalue $\lambda_0$. Gauge invariance makes the raw vacuum physical. Set

$$
S_H=T/\lambda_0,\qquad \nu=\psi_0^2m,\qquad
L=-\operatorname{div}_{\nu}\nabla.
$$

Multiplication $Uf=\psi_0f$ is a unitary map from $L^2(\nu)$ to Haar space. The vacuum-coordinate operator is $S_\nu=U^{-1}S_HU$, with vacuum $1$. Any marked operator must be conjugated by the **same** unitary before it is paired with $S_\nu$. The auxiliary function $W\psi_0$ used in some transfer calculations is not the normalized Haar vacuum.

These conventions agree with the [Wilson transfer setup](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ac779467b445c14d637fd6046fa5b4fa862e5042/yang-mills/papers/spectral-criteria/source/main.tex) and the pinned residual note. The argument below concerns the stated finite-cutoff operators.

## 2. Bring both neighbors to the same central frame

Let $X$ be the central spatial slice and $Y_+,Y_-$ its future and past neighbors. Orient each temporal link forward in time. If $\tau_+(x)$ joins time $0$ to $1$, and $\tau_-(x)$ joins time $-1$ to $0$, the neighboring spatial links in the central frame are

$$
\widetilde Y_{+,e}=
\tau_+(s(e))Y_{+,e}\tau_+(t(e))^{-1},
\qquad
\widetilde Y_{-,e}=
\tau_-(s(e))^{-1}Y_{-,e}\tau_-(t(e)).
\tag{3}
$$

For example $\tau_+(x)\mapsto h_0(x)\tau_+(x)h_+(x)^{-1}$. Substitution in (3) gives
$\widetilde Y_{+,e}\mapsto h_0(s(e))\widetilde Y_{+,e}h_0(t(e))^{-1}$; the inverse convention on the past edge gives the same central transformation. The temporal plaquette half-trace is $X_e\cdot\widetilde Y_{\pm,e}$.

Take smooth gauge-invariant $g,v$, initially real, and define the raw pair mark

$$
\begin{split}
a_v(X)&=g(X)+\Delta v(X)+
2\langle\nabla\log W(X),\nabla v(X)\rangle,\\
R(X,Y)&=a_v(X)+2\beta\sum_e\nabla_ev(X)\cdot Y_e .
\end{split}
\tag{4}
$$

Gradients are tangent to the unit three-spheres; the ambient dot in (4) already contracts away the normal component of $Y_e$. Gauge transformations are isometries, so the gradient of invariant $v$ transforms equivariantly. Consequently $R(hX,hY)=R(X,Y)$. The full scalar contraction is invariant; its individual quaternion components generally are not.

The two measured residuals are

$$
R_+=R(X,\widetilde Y_+),\qquad
R_-=R(X,\widetilde Y_-).
\tag{5}
$$

Both sources and derivatives are at $X$. Replacing the past mark by $R(\widetilde Y_-,X)$ would change the observable when $R$ is nonsymmetric. For complex $g,v$, extend the differential expression complex-linearly and use $\overline{R_-}R_+$. The unbarred product is sufficient only in the real convention used by the reviewed source.

One can set the two temporal links in this open three-slice neighborhood to identity. On a periodic circle of length $n\ge3$, place the remaining temporal holonomy on an unmarked edge and integrate it. A periodic gauge transformation cannot erase that holonomy.

## 3. Insert the mark before averaging the temporal links

Let $A_{\rm raw}$ have Haar kernel
$\lambda_0^{-1}T_{\rm raw}(X,Y)R(X,Y)$, and let
$B_H=(\Pi A_{\rm raw}\Pi)|_{\mathcal H_{\rm phys}}$.
Simultaneous invariance of both factors in this kernel gives

$$
[A_{\rm raw},\Pi]=0.
\tag{6}
$$

Indeed, change the integration variable $Y$ by the same gauge rotation applied to $X$; the kernel action then commutes with every gauge unitary, and hence with their Haar average. Thus the physical marked kernel is

$$
B_H(X,Y)=\frac1{\lambda_0}
\int_{\mathcal G}T_{\rm raw}(X,hY)R(X,hY)\,dh .
\tag{7}
$$

The mark is inside the integral. In general (7) is not
$\lambda_0^{-1}K(X,Y)R(X,Y)$.
If temporal links have already been integrated out, the correct slice-only mark is the weighted conditional mean

$$
R_{\rm eff}(X,Y)=
\frac{\int T_{\rm raw}(X,hY)R(X,hY)\,dh}
{\int T_{\rm raw}(X,hY)\,dh}.
\tag{8}
$$

The positive denominator makes this well defined. This is exactly how the pinned source treats its insertion: its conditional temporal-link density is proportional to $c(X,hY)$. It does not substitute the untransported raw mark after projection.

Equation (6) also resolves the central projector:

$$
B_H^*B_H
=\Pi A_{\rm raw}^*\Pi A_{\rm raw}\Pi
=\Pi A_{\rm raw}^*A_{\rm raw}\Pi
\quad\text{on }\mathcal H_{\rm phys}.
\tag{9}
$$

There is no missing central Gauss factor. It can be moved to the seam because the **complete scalar marked operator** preserves the physical subspace. Without that premise the difference would be

$$
\Pi A^*A\Pi-(\Pi A\Pi)^*(\Pi A\Pi)
=\Pi A^*(I-\Pi)A\Pi\ \succeq0,
\tag{10}
$$

which need not vanish. Projecting each gauge-covariant component separately is not justified by (9). No commutation of the marked operator with the transfer itself is assumed.

## 4. The two decorated bonds give $B_H^*B_H$

On the full physical Hilbert space, for $n\ge3$,

$$
\boxed{\quad
\mathbb E_n[\overline{R_-}R_+]
=\frac{\operatorname{Tr}_{\rm phys}
(B_H^*B_H S_H^{\,n-2})}
{\operatorname{Tr}_{\rm phys}(S_H^n)} .
\quad}
\tag{11}
$$

To see the order, integrate the central slice after its temporal links. The two decorated kernels give

$$
\int_Q\overline{B_H(X,Y_-)}B_H(X,Y_+)\,dm(X)
=(B_H^*B_H)(Y_-,Y_+).
$$

The other $n-2$ edges join $Y_+$ to $Y_-$, giving the trace in (11). The unmarked cyclic integral gives its denominator. Each normalized bond contributes $\lambda_0^{-1}$, which cancels in the ratio. Equivalently, with $K_{\rm raw}=T_{\rm raw}/\lambda_0$, the numerator is
$\operatorname{Tr}_{\rm raw}(\Pi A_{\rm raw}^*A_{\rm raw}K_{\rm raw}^{n-2})$; the denominator is
$\operatorname{Tr}_{\rm raw}(\Pi K_{\rm raw}^n)$.
This is the explicit Gauss projection at the periodic seam.

Smooth kernels on the compact finite-dimensional slice are Hilbert–Schmidt. The same holds for the bounded smooth mark times the kernel. Thus $B_H^*B_H$ and $S_H^2$ are trace class, and (11) is justified at these periods. The expectation is nonnegative, although individual measured products can be negative.

The projected trace also has an $n=2$ formulation with $S_H^0=I_{\rm phys}$. Its gauge-fixing picture requires two copies of the outer endpoint joined by the seam holonomy; there is no unmarked edge. This note confines the direct three-slice path statement and enumeration to $n\ge3$. Replacing the physical identity by the raw identity and dropping $\Pi$ would alter that two-edge problem.

For the residual mark, differentiation of the vacuum equation yields

$$
\mathbb E_{\rm vac}[R(X,Y)\mid X]
=g+\Delta v+\nabla\log\nu\cdot\nabla v
=g-Lv=:r.
$$

Therefore $B_H\psi_0=\psi_0r$, and the vacuum term of (11) is
$\|r\|_{L^2(\nu)}^2$. At fixed cutoff $S_H^{n-2}$ tends to the vacuum projector; trace-class domination makes the denominator tend to one and the numerator to this squared norm. This is a fixed-cutoff limit, without a rate uniform in spatial refinement.

The source uses $D=M_g+[\Delta,M_v]$, unnormalized $T$, and $B_{\rm source}=DT$. Direct differentiation of (2) gives
$B_H=B_{\rm source}/\lambda_0$.
Its numerator $\operatorname{Tr}(B_{\rm source}T^{n-2}B_{\rm source}^*)$ is the cyclic form of (11). If $T\psi_j=\lambda_j\psi_j$, then
$B_{\rm source}\psi_j=\lambda_jD\psi_j$, which accounts for its $\lambda_j^n$ weights. The adjoint order and eigenvalue powers agree exactly.

Centering $g$ does not permit removal of the vacuum from this trace: the vacuum is the input vector whose image is the desired residual. The corresponding formula in vacuum coordinates requires $B_\nu=U^{-1}B_HU$ and $S_\nu$ together.

## 5. Exact control: an orbit-dependent mark

The four-state comparator has states $(a,s)\in\{0,1\}\times\{+1,-1\}$, counting inner product, and gauge group $\mathbb Z_2$ reversing $s$. Set

$$
F=\begin{pmatrix}2/3&1/3\\1/3&2/3\end{pmatrix},
\quad D=\begin{pmatrix}3/4&1/4\\1/4&3/4\end{pmatrix},
\quad P_s=\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix},
\quad Q_s=I-P_s.
$$

The raw transfer is $T_0=F\otimes D$, the Gauss projection is
$\Pi_0=I_2\otimes P_s$, and the normalized vacuum is $(1,1,1,1)/2$.
The raw eigenvalues are $1,1/2,1/3,1/6$. Take the symmetric pair mark
$R_0((a,s),(b,t))=st$, invariant under simultaneous sign reversal.
Entrywise multiplication is denoted $\circ$. Since $D=P_s+\frac12Q_s$,

$$
\begin{split}
S_0&=\Pi_0T_0\Pi_0=F\otimes P_s,\\
M_0&=\Pi_0(T_0\circ R_0)\Pi_0
=\tfrac12F\otimes P_s,\\
M_{\rm bad}&=\Pi_0[(\Pi_0T_0\Pi_0)\circ R_0]\Pi_0=0 .
\end{split}
\tag{12}
$$

Thus the correct vacuum twin is $1/4$; marking after averaging predicts zero.
These constructions have the same unmarked physical transfer.

The exact checker enumerates all $4^n$ periodic paths for each seam twist $h=\pm1$, with Haar weight $1/2$, at $n=3,4$. The closing edge ends at $h x_0$; its mark also uses this twisted endpoint. Every twist is compared with its raw matrix trace before averaging, followed by comparison with the physical trace.

| Period | Paths per twist | Averaged partition | Correct marked sum | Correct ratio | Incorrect ratio |
|---:|---:|---:|---:|---:|---:|
| 3 | 64 | $28/27$ | $7/27$ | $1/4$ | $0$ |
| 4 | 256 | $82/81$ | $41/162$ | $1/4$ | $0$ |

The flipped-seam marked sum at period three is **$-7/27$** before averaging; the untwisted one is $7/9$. The negative contribution is retained. Agreement with the vacuum value at all periods is special to $M_0=S_0/2$ on the physical space; it supplies no conditional-independence claim for a general finite time circle.

## 6. Orientation and complex-value countercontrols

The preceding mark is symmetric, so it alone cannot detect exchanging $B^*B$ with $BB^*$. On the same four-state model use instead the sign-independent mark

$$
\widehat R((a,s),(b,t))=C_{ab}/F_{ab},
\qquad C=\begin{pmatrix}1&-1\\0&0\end{pmatrix}.
\tag{13}
$$

The physical marked operator is $C$. For the normalized physical vacuum
$u=(1,1)/\sqrt2$, $Cu=0$ but $\|C^*u\|^2=1$.
The correct vacuum $C^*C$ term is zero and the reversed order gives one. On the ring, the backward mark is $\widehat R(hx_0,x_{n-1})$, with the central argument first. Matrix multiplication gives

$$
\frac{\operatorname{Tr}(C^*CF^{n-2})}{\operatorname{Tr}F^n}
=\frac{2(1/3)^{n-2}}{1+(1/3)^n},
\qquad
\frac{\operatorname{Tr}(CC^*F^{n-2})}{\operatorname{Tr}F^n}
=\frac{1+(1/3)^{n-2}}{1+(1/3)^n}.
\tag{14}
$$

The first pair at periods three and four is $9/14,9/41$; the reversed-operator pair is $9/7,45/41$. Direct path enumeration is supplied separately. Simply reversing the arguments of the backward mark is another erroneous observable, and need not equal the $CC^*$ shortcut.

| Placement of the central coordinate | Trace product | Period 3 | Period 4 | Vacuum limit |
|---|---:|---:|---:|---:|
| First argument in both marks | $C^*C$ | $9/14$ | $9/41$ | $0$ |
| Second argument in both marks | $CC^*$ | $9/7$ | $45/41$ | $1$ |
| First in forward, second in backward | $C^2$ | $9/28$ | $9/82$ | $0$ |

The last row follows from $C^2=C$ and has numerator $(1/3)^{n-2}$. It distinguishes a reversal of only the backward mark from an exchange of the adjoint order. These are marked expectations, not probabilities; values above one are allowed. All four prespecified guesses for the first two rows matched exactly, and their retained failed-guess list is empty.

There is also an orientation check within the residual construction. For a real centered source and its exact solution $v=L^{-1}g$, the vacuum-coordinate mark is $R=2z$, where
$z=\beta\nabla v(X)\cdot(Y-\mathbb E[Y\mid X])$.
The [joint integration-by-parts identity](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ac779467b445c14d637fd6046fa5b4fa862e5042/yang-mills/joint-refinement/tree-coarse-decorrelation/temporal-score.md) gives
$\mathbb E[z\mid Y]=S_\nu g$.
Hence $B_\nu1=0$, while $B_\nu^*1=2S_\nu g$.
An exchange of the operator order would replace a zero vacuum residual by $4\|S_\nu g\|^2$, whenever the latter is nonzero.

Finally, for complex $g=ih$ with real nonzero invariant $h$ and $v=0$, the unbarred twin is $-h(X)^2$, while the conjugate twin is $h(X)^2$. This is why extending the real source's formula to complex fields requires the conjugation in (11).

## 7. Disposition and reproducibility

The analytic scope is the two decorated edges, their transports, the Gauss projection, and the trace representation. In the pinned source:

| Required convention | Observed treatment |
|---|---|
| Temporal mark inside gauge average | Conditional $h$-density proportional to $c(X,hY)$ |
| Past derivative at the center | Explicit inverse temporal transport |
| Same Haar representation for both operators | $B=DT$ with physical Haar $T$ |
| Correct order | $\operatorname{Tr}(BT^{n-2}B^*)$ |
| Vacuum included | Physical eigenbasis includes $j=0$ |
| Time-circle seam retained | Gauss projection and remaining holonomy stated |
| Real versus complex convention | Real smooth invariant $g,v$ stated |
| Period covered | $n\ge3$ stated |

The manuscript passes these checks. The independent finite-group computations test the operator interface and reject incorrect alternatives; their mark is **not** the Wilson residual. Neither their finite size nor the rotor cross-check establishes a useful occupation bound at matched coupling, reliable Monte Carlo error bars, or the uniform all-source estimate needed for the mass-gap route.

The source's rotor code forms a matrix called $R*T$ after its angular gauge integral. That operation is legitimate there: its score is the derivative of the logarithm of the **already integrated** kernel, so its $R$ is precisely the weighted effective mark (8). It is not the forbidden raw-mark substitution in (12). The four-dimensional source also implements (3) directly. Its staple combination plus or minus the future-minus-past term retains the spatial contribution and twice the chosen temporal neighbor, as required by (4).

The deposited exact controls pass **104 assertions**: 47 for the symmetric-mark seam test and 57 for the three orientation conventions. Separately, the bounded rotor replay covers all 60 published settings. Direct angular integration of the differentiated raw mark agrees with the source's projected-kernel trace within $2.38\times10^{-14}$; a character-space construction from the differential commutator agrees within $1.78\times10^{-15}$. These are observed floating-point discrepancies, not rigorous error bounds on the infinite series or quadrature. At $\beta=3.196581051$, trial coefficient one and period five, the correct rotor value is approximately $0.3035902354$; the wrong adjoint order gives $1.3911836508$ and a flat, unweighted gauge average of the mark gives $0.8855194360$. An additional exact rational $SU(2)$ matrix calculation confirms the inverse past transport and rejects the forward-oriented substitution. No Wilson chain or full four-dimensional sampler test was executed in this review.

Run the standard-library exact controls into new paths:

```bash
python -B checks.py --out /tmp/gauss-seam-fresh.json
python -B orientation_checks.py --out /tmp/gauss-seam-orientation-fresh.json
```

The rotor replay additionally requires NumPy, mpmath and SymPy, and a source checkout at the pinned commit. It verifies the three source-file hashes, then extracts only the published pure rotor functions; it does not import or run the sampler:

```bash
python -B rotor_checks.py \
  --source-checkout /path/to/checkout-at-f69e3d5 \
  --output /tmp/gauss-seam-rotor-fresh.json
```

The programs refuse existing output paths. Recorded outputs and the verification receipt are adjacent to this note. The receipt specifies the source hashes, exact assertion counts, and the bounded replay of the source's rotor control. Original private development versions are retained in the session evidence. The scientific predicates were fixed before the runs; no failed scientific predicate was removed.

This is a research note generated with ChatGPT (GPT-6 Astra Pro) and same-family delegated review, under Kirtus Johnson's research direction. Delegated and separately recomputed checks are not external independent refereeing. The operational session name is not an additional human author. The [comparator register](comparators.json) records the candidates and failure modes.
