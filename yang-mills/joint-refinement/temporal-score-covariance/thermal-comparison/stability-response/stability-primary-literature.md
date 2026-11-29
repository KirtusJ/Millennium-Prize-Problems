# Primary-literature continuation: two-period stability

**Director B4 literature child:** `/root/stability_literature`, 29 November 2026 UTC. This is a bounded primary-source search and analytic interface review, not independent peer review. It responds to the F.11/G.17 request associated with PR36 pin `271dc869a979cf785a529add57e3bfff34f67767`; another child audits that repository source. No scientific controls, simulations, Lean or TeX builds, source-branch edits, or public writes were performed here.

## Disposition

The literature supplies a potentially useful **tunable** estimate. Its application here requires the geometry, normalization and sector checks below. The inspected sources do not furnish the combined four-dimensional SU(2) theorem requested at this interface.

An exact, known **1+1-dimensional SU(2) heat-kernel calibration** does meet the same-action and positive-trace requirements. The elementary bound below gives a regulator-independent ratio strictly below two while retaining every representation sector. It tests the proposed interface; it does not construct or compare the four-dimensional theory.

## 1. Dimock: stronger estimate, restricted partition function

**Primary evidence:** [Dimock, arXiv:2009.01156v2](https://arxiv.org/html/2009.01156v2), introduction, Proposition 1, Theorem 2, and §§4.1–4.3; the full proof was not audited. For noncompact QED3 with massive fermions on a unit cubic torus, Theorem 2 gives

$$
\frac12\le\left|\frac{Z(N,e)}{Z(N,0)}\right|\le\frac32.
$$

Equation (524) strengthens this, uniformly in the ultraviolet index $N$:

$$
\frac{Z(N,e)}{Z(N,0)}=1+O(e_K^{1/4-8\epsilon}),
$$

with convergence to one as $e\to0$. Proposition 1 sets $\varepsilon_K=m_K=0$. Section 4.1/equation (409) imposes $\delta(\mathcal Q^*A_K)$ beyond axial gauge fixing. These passages supply neither a numerical coupling threshold nor the paired-rectangle/common-counterterm and unrestricted-positive-trace identifications required here.

**Elementary interface reasoning:** if a separate argument supplied positive physical ratios $Q_t=Z(t)/Z_0(t)$ on both periods with $|Q_t-1|\le\eta<1$, then

$$
\frac{Z(T)^2}{Z(2T)}
\le\frac{Z_0(T)^2}{Z_0(2T)}\frac{(1+\eta)^2}{1-\eta}.
\tag{1}
$$

The coarse choice $\eta=1/2$ costs a factor $9/2$. Against a rank-one reference the sharper condition is $\eta<\sqrt5-2$. This algebra shows why tunability is useful, while preserving the need to verify the common action, geometry, and physical trace first. It does not establish those inputs. A modulus bound alone does not authorize real logarithms of a positive partition function.

The [2022 overview](https://arxiv.org/html/2204.07201v1), Theorem 1, states unspecified ultraviolet-uniform constants. The [author's October 2022 lecture notes](https://www.nsm.buffalo.edu/~dimock/Rome.final.pdf), printed page 59, reproduce the coarse modulus bound. Neither replaces the more informative full-proof passages above.

## 2. Wilson stability: periodic boundaries are covered, but the needed error is different

[Faria da Veiga and O'Carroll, arXiv:2205.07376v2](https://arxiv.org/pdf/2205.07376v2), dated 26 August 2024, treats Wilson gauge models in dimensions 2, 3 and 4. Theorem 1, equation (72), gives

$$
z_\ell^{\Lambda_r+\Lambda_e}
\le Z^{u,P}_\Lambda\le Z^u_\Lambda
\le z_u^{\Lambda_r},\qquad \Lambda_e=dL^{d-1}.
$$

Theorem 2 extracts a common singular power from the one-bond factors. Its displayed U(N) power is $(a^{d-4}/g^2)^{-N^2/2}$. Theorem 3 uses the scaled free energy per retained bond, taking a thermodynamic subsequence before a subsequent continuum subsequence. The constants are finite and parameter-uniform; no small error proportional to fixed physical time is supplied in these statements. Selected definitions, theorems and normalization passages were read, not the complete proof or the later published version.

**Interface implication:** an extensive bound with a fixed interval between upper and lower constants does not itself control the cancellation in $2\log Z(T)-\log Z(2T)$. Even when the leading local normalization cancels, the retained-bond count grows under refinement at fixed physical volume. Correlated two-period remainders or a sharper comparison are still needed. This is a limitation of this inference, not a claim that these methods cannot be strengthened.

## 3. A bounded small-box finding and a precise Gaussian obstruction

[Lüscher, Nuclear Physics B219 (1983), 233–261](https://www.sciencedirect.com/science/article/pii/0550321383904364), DOI `10.1016/0550-3213(83)90436-4`, describes a periodic-box expansion in $g^{2/3}$, developed to one-loop order. Only the publisher abstract and a search-indexed first-page scan were accessible; the original full text was not read. This does not establish a quantitative heat-trace obstruction or the required two-period theorem. Searches located additional finite-volume papers, but no result from their unread bodies is used here.

**Direct analytic observation:** an unrestricted noncompact Gaussian reference on a periodic torus has a normalization problem before any spectral comparison. For its quadratic Maxwell form, take a constant Cartan-valued field

$$
A_i(x)=c_i\,\tau_3.
$$

All derivatives vanish, so the quadratic action is zero for every $c_i$. Integrating these constant coordinates with Lebesgue measure contributes an infinite factor. Periodic infinitesimal gauge transformations remove gradients; they do not remove harmonic constants. Consequently an ordinary nonzero-momentum oscillator determinant cannot, by itself, be the complete partition function of that reference.

A compact holonomy domain, a specified global constraint, or a separately treated flat-connection sector can repair the definition. They are different mathematical inputs and must be stated. This observation does **not** prove impossibility of a properly defined compact SU(2) reference, nor failure of every small-box strategy. It pinpoints the invalid step in using an unconstrained Gaussian normalization without its global-mode prescription.

## 4. Exact same-action calibration in 1+1-dimensional SU(2)

**Literature anchor:** [Nguyen, Tanizaki and Ünsal, Physical Review D104 (2021), 065003](https://scoap3-prod-backend.s3.cern.ch/media/files/64383/10.1103/PhysRevD.104.065003.pdf), §II, equations (4)–(10), defines normalized-Haar heat-kernel plaquette weights, their sewing identity, and the representation sum on a closed surface. Its stated simple, connected, simply connected group hypotheses include SU(2). The following explicit constants and compatibility check are elementary calculations for that known model, not a new four-dimensional result.

Fix spatial circumference $L>0$ and coupling $g>0$. Choose an integer $q\ge1$ satisfying

$$
x=\frac{g^2qL^2}{2}\ge2,
\qquad T=qL.
$$

An even $q$ may be used if a separate convention requires it. On every mesh $a=L/N$, the spatial and temporal counts are $N$ and $qN$; the doubled torus uses $2qN$. Thus both periods are compatible with the same isotropic mesh. Use the identical plaquette function on both tori:

$$
w_a(U)=\sum_{j=0,\frac12,1,\ldots}
(2j+1)\chi_j(U)
\exp\!\left[-\frac{g^2a^2}{2}j(j+1)\right].
\tag{2}
$$

Haar measure is normalized to one. The heat kernel is positive and its trivial Fourier coefficient is one; no period-dependent normalization is introduced.

For completeness, sewing plaquettes reduces the torus to a single face with holonomy $UVU^{-1}V^{-1}$. Schur orthogonality gives

$$
\int dU\,dV\,\chi_j(UVU^{-1}V^{-1})=\frac1{2j+1},
$$

which cancels the dimension in (2). The exact lattice partition function, independent of $N$, is therefore

$$
Z_a(T)=\sum_{j=0,\frac12,\ldots}e^{-xj(j+1)}.
\tag{3}
$$

It is a positive heat trace on the gauge-invariant circle Hilbert space, whose orthonormal character basis has one vector per $j$, with energies

$$
E_j=\frac{g^2L}{2}j(j+1).
$$

Every representation sector is retained; the multiplicity in this physical trace is one, not $(2j+1)^2$. The trivial representation is the unique vacuum. The reference $Z_0(t)=1$ below is expressly its rank-one contribution.

Write $Z_a(T)=1+E_T$. Setting $n=2j$ and using $x\ge2$,

$$
E_T=\sum_{n=1}^{\infty}e^{-xn(n+2)/4}
\le\frac{e^{-3/2}}{1-e^{-5/2}}<\frac3{10}.
\tag{4}
$$

The geometric bound follows because successive exponents increase by at least $5/2$. The strict rational estimate uses $e^{3/2}>4$ and $e^{5/2}>6$, each immediate from a finite positive Taylor sum. Also $Z_a(2T)\ge1$, so

$$
\boxed{\displaystyle
\frac{Z_a(T)^2}{Z_a(2T)}
<\left(\frac{13}{10}\right)^2
=\frac{169}{100}<2 .}
\tag{5}
$$

This is a uniform strict margin with a fixed physical period, one action on both tori, and a completely specified physical trace. The exact finite-circle gap is already visible as $E_{1/2}=3g^2L/8$. No inference about four-dimensional Yang–Mills or the infinite spatial-volume mass gap is made.

## 5. What remains to be supplied for the target theory

A usable target theorem must jointly specify the same local action and counterterms on both temporal lengths; an unchanged physical sector and normalization; a positive trace identification including global modes; and a regulator-uniform quantitative bound with a strict margin at a compatible fixed physical time. The literature inspected provides useful components and a solvable calibration, but not that combined theorem.

The accompanying JSON manifest distinguishes direct theorem reads, selected proof passages, abstract-only leads and failed retrievals. A bounded search result is not an assertion of absence throughout the literature.
