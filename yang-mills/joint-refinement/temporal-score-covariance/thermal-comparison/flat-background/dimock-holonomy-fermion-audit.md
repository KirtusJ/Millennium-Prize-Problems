# Dimock QED3: fermion weight, flat holonomy, and the trace boundary

**Director B4 literature child. 29 November 2026 UTC.** Bounded response to G4's global-holonomy question. Local report only; no scientific executions, repository mutations, public writes, or contact with inactive Z4. Source statements and direct finite-dimensional deductions are separated below.

**Finding:** zero gauge curvature does not make charged fermions insensitive to holonomy. The four-component bare Wilson determinant has a useful nonnegativity property for real fields, but neither that property nor Dimock's selected stability statements supplies the required unrestricted physical thermal trace or a factorization of its global sector.

## 1. Selected primary statements

**Defining paper:** [J. Dimock, *Ultraviolet regularity for QED in d=3*, arXiv:1512.04373v3](https://arxiv.org/html/1512.04373v3), §§1.2–1.4 and 2.7(c). It defines a real-valued abelian bond connection, four-component charged Grassmann fermions, and

$$
\mathfrak D_A=\gamma\cdot\nabla_A-\frac{a}{2}\Delta_A.
$$

The last term is the Wilson term. Equations (3)–(8) specify the covariant differences. The initial bare mass range is $0\le\bar m\le1$, with additional scalar mass and vacuum-energy counterterms. Periodic fermions are defined explicitly; an antiperiodic alternative is also given. Equations (125)–(127) display periodic image sums and antiperiodic image sums with $(-1)^{n_0+n_1+n_2}$. Section 1.3, equation (22), establishes determinant reality; its following sentence asserts a real, nonzero gauge-fixed partition function. Equation (84) expresses a Gaussian fluctuation normalization as $\det S_k(A)^{-1}$. These selected passages do not choose a thermal time direction or construct its transfer operator.

**Stability paper:** [J. Dimock, *Ultraviolet stability for QED in d=3*, arXiv:2009.01156v2](https://arxiv.org/html/2009.01156v2), equations (1)–(2), §4.1, Lemmas 22 and 26, and §4.3. Its initial fermion matrix is $\mathfrak D_{A_0}+\bar m_0+m_0$, with $\bar m_0=L^{-N}\bar m$. Equation (409) imposes both axial gauge fixing and $\delta(\mathcal Q^*A_K)$, suppressing torons. The final fermion weight (501) is

$$
\Xi_K(A)=Z'_K(0)\int D\Psi\,
 \exp\{-\langle\bar\Psi,D_K(A)\Psi\rangle+E_K(A,\psi_K^\#(A))\}.
$$

It includes the effective interaction, not just a determinant. Lemma 26 compares it with the free fermion normalization. Lemma 22 expressly needs $\bar m\ne0$, using positivity of the bare mass; constants absorb $\bar m^{-1}$. Equation (524) gives a relative partition function near one, and (525) states a modulus bound. This is not a massless-fermion theorem. No unrestricted physical heat-trace identification was found in the selected passages.

## 2. Direct algebra: the bare fermion weight

At a finite mesh, integrate the original Grassmann variables with a fixed Berezin convention. In the scaled unit-lattice variables of the stability paper, the gauge-dependent factor is

$$
W_f(A_0)=\det\bigl(\mathfrak D_{A_0}+\bar m_0+m_0\bigr),
\tag{A}
$$

multiplied by the gauge Gaussian and the scalar vacuum-energy factor. It is not an absolute determinant inserted by definition. Field-independent mesh/Berezin factors must be fixed consistently when comparing partition functions.

There is, however, an independent nonnegativity argument for this four-component operator. The three used Hermitian Clifford matrices, with the fourth anticommuting matrix available, admit a fixed spin basis

$$
\gamma_\mu=\begin{pmatrix}\rho_\mu&0\\0&-\rho_\mu\end{pmatrix},\qquad \mu=0,1,2.
$$

The $\rho_\mu$ inherit the source's Clifford normalization; no numerical normalization of them is needed here. For real links and a fixed unitary fermion boundary condition, define

$$
K=\sum_\mu\rho_\mu\nabla_{A,\mu},\qquad
W=m_{\rm eff}I-\frac a2\Delta_A,
\qquad K^\dagger=-K,\quad W^\dagger=W.
$$

For real scalar effective mass,

$$
\det(\mathfrak D_A+m_{\rm eff})
=\det(W+K)\det(W-K)
=|\det(W+K)|^2\ge0.
\tag{B}
$$

If $m_{\rm eff}>0$, then $W\ge m_{\rm eff}I$, so both blocks are invertible and the determinant is strictly positive. No positivity of the counterterm-shifted mass is inferred from positivity of $\bar m$ alone. Equation (B) is our finite-matrix deduction, not a claim that the source constructs a positive transfer matrix. It applies to real fields, not automatically to the complex analytic domains used in estimates. With a positive gauge integration measure it can support scalar partition-function positivity; it still supplies no physical Hilbert space or heat-trace identity.

## 3. Direct algebra: a flat connection changes charged momenta

Take a rectangular Euclidean torus of lengths $\ell_\mu=N_\mu a$, with constant real connection $A_\mu=c_\mu$. Specify spin twists $\beta_\mu$ by $\psi(x+\ell_\mu e_\mu)=e^{2\pi i\beta_\mu}\psi(x)$; periodic and antiperiodic mean $\beta_\mu=0$ and $1/2$. Set $\theta_\mu=e\ell_\mu c_\mu$. Direct substitution into the covariant differences gives

$$
q_\mu(n;\theta,\beta)
=\frac{2\pi(n_\mu+\beta_\mu)+\theta_\mu}{\ell_\mu},
\qquad
\widehat{\mathfrak D}_c(n)
=\frac{i}{a}\sum_\mu\gamma_\mu\sin(aq_\mu)
+\frac1a\sum_\mu(1-\cos(aq_\mu))I.
\tag{C}
$$

Consequently the finite determinant is the product of the four-by-four spin determinants of $m_{\rm eff}I+\widehat{\mathfrak D}_c(n)$, over one complete momentum residue set. Although $dA=0$, $\theta$ remains in that product. Gauging the constant connection away changes the fermion boundary twists by $\theta/(2\pi)$; it preserves the same twists only when all charged holonomies are trivial. A fixed boundary condition cannot be silently changed during a comparison.

For an exact nonconstancy test, fix any finite mesh with periodic fermions. At $m_{\rm eff}=0,\theta=0$, the $n=0$ block vanishes. At any nontrivial holonomy vector, every Fourier block has a strictly positive Wilson real part: no momentum has all $aq_\mu\in2\pi\mathbb Z$. Thus the massless determinant is nonzero there. Since a finite determinant is polynomial in $m_{\rm eff}$, these two values remain unequal for sufficiently small positive mass. This is a finite counterexample to holonomy invisibility; it is not a massless extension of Dimock's theorem, a numerical estimate, or a uniform statement about his renormalized weight.

Lemma 26's proof uses a small-potential domain in its constrained setting. Unrestricted constants have $dA=0$ with arbitrary size. Removing the toron constraint therefore requires a new estimate.

## 4. Direct finite-fermion check of the trace issue

The temporal spin structure matters even before gauge dynamics. For one fermionic level of energy $\varepsilon>0$, the occupation space has ordinary trace $1+e^{-T\varepsilon}$ and parity-weighted trace $1-e^{-T\varepsilon}$. On $M$ time slices let $r=e^{-a\varepsilon}$, $T=Ma$, and let $S_\eta$ be the cyclic shift with closure sign $\eta=\pm1$. Its characteristic polynomial is $z^M-\eta$, so the elementary Grassmann determinant is

$$
\det(I-rS_\eta)=1-\eta r^M.
\tag{D}
$$

Antiperiodic closure reproduces the ordinary trace; periodic closure reproduces the parity-weighted trace in this example. This is an illustrative finite fermion model, not a reconstruction of Dimock's Wilson theory.

A usable physical comparison must specify the temporal spin structure, the gauge-invariant Hilbert space and sector projection, the transfer operator and its positivity, treatment of all harmonic modes, and the same action and normalization at both temporal periods. Pointwise determinant nonnegativity, scalar partition positivity, and a positive physical heat-trace identification are distinct assertions. The selected papers and the algebra above supply parts of the first two; they do not supply the last comparison or a Yang–Mills result.
