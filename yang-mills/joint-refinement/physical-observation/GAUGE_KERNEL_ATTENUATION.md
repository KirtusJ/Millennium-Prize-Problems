# The complete Gaussian slice kernel loses its entire amplitude under refinement

**Research by Kirtus Justus, with disclosed ChatGPT assistance as Director A4.** Analytical result for G4's precise bounded kernel, not a disproof of the Yang–Mills mass gap. No scientific execution is used.

## 1. The object and the conclusion

G4's [all-time criterion](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/all-times.md) uses the Gaussian kernel of the full array of spatial link quaternions divided by the square root of the number of links, followed by separate endpoint site-gauge averages. At every finite regulator it has strictly positive weight on every nonzero physical eigenfunction. That exact statement is retained.

Here a deterministic estimate shows that the *sum* of all its nonvacuum weights nevertheless tends to zero. This holds for every gauge-invariant vacuum measure, independently of the Wilson coupling, the spectrum, or a continuum construction. The leaf-elimination geometry is also used in G4's [gauge-invariant growing-graph estimate](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/c801cc963fee933e28866ec2bc3aa66c79c7d0b6/yang-mills/g4/full-attempt/rough-plaquette-clusters/annealed/cut-shift/physical-time/electric-cutoff/matched-modes/thin-graphs/graph.md). The new application here is to the exact normalized Gaussian kernel itself and its entire spectral weight, with no conditional Wilson mixing assumption.

Let the spatial graph be finite, simple and undirected, with one chosen orientation of each of its $E$ edges. Its maximum degree is at most $d\ge2$, and its girth is at least $g\ge3$. Edge configurations are $X=(X_e)\in SU(2)^E$, represented by unit quaternions. The site group acts by

$$
 (hX)_e=h_{s(e)}X_eh_{t(e)}^{-1}.
$$

The raw and averaged kernels are

$$
 K_E(X,Y)=\exp\left[-\frac12\left|X/\sqrt E-Y/\sqrt E\right|^2\right],
 \qquad \overline K_E(X,Y)=\int dh\,dk\,K_E(hX,kY).
$$

Put

$$
 J=E^{-1},\quad z(J)=\int_{SU(2)}e^{J\operatorname{ReTr}u/2}\,du,
 \quad \delta=e^{2/E}-1,\quad c_E=e^{-1}z(E^{-1})^E.
$$

If $(d-1)\delta<1$, define

$$
 B_E=e^{-1}z(E^{-1})^E(1+\delta)^E
 \frac{E(d-1)^{g-1}\delta^g}{g[1-(d-1)\delta]}.
 \tag{1}
$$

Then

$$
 \sup_{X,Y}|\overline K_E(X,Y)-c_E|\le B_E.
 \tag{2}
$$

For fixed $d,g$, $B_E=O(E^{1-g})$. On a periodic cubic spatial lattice with each side at least four, $d=6$ and $g=4$ are valid, so the error is $O(E^{-3})$. A fixed physical cube has $E=3N^3$ and $aN\to L\in(0,\infty)$; the error is therefore $O(a^9)$. The constants do not depend on the physical bare coupling.

## 2. Reduction to one gauge integral

The site action is orthogonal on the real quaternion arrays. Applying $k^{-1}$ to both arguments gives $K_E(hX,kY)=K_E(k^{-1}hX,Y)$. Haar invariance reduces the double average to a single site-group integral. Since both normalized arrays have norm one,

$$
 \overline K_E(X,Y)
 =e^{-1}\int dh\prod_e e^{Jq_e(h;X,Y)},
 \qquad
 q_e=\operatorname{ReTr}\!\left(h_{s(e)}X_eh_{t(e)}^{-1}Y_e^{-1}\right)/2.
 \tag{3}
$$

For each fixed choice of all other site variables, integrating either endpoint variable makes $q_e$ the scalar coordinate of a Haar unit quaternion. Thus its single-edge exponential integral is exactly $z(J)$, independent of $X,Y$ and the other endpoint.

Write $v_e=e^{Jq_e}/z(J)-1$. The elementary bounds $|q_e|\le1$ and $e^{-J}\le z(J)\le e^J$ give $|v_e|\le e^{2J}-1=\delta$. Its integral over either endpoint variable is zero.

## 3. Only supports containing a cycle can contribute

Expand the finite product in (3):

$$
 \overline K_E(X,Y)=c_E\sum_{S\subseteq\mathcal E}
 \int dh\prod_{e\in S}v_e.
 \tag{4}
$$

If the edge support $S$ has a vertex of degree one, its only incident selected factor integrates to zero at that vertex. All other factors in this term are independent of that vertex variable. Consequently every nonempty contributing support has minimum degree at least two on its nonisolated vertices, and hence contains a simple cycle. No independence of physical links or plaquettes is assumed; the integration here is only the explicit endpoint gauge average.

Let $N_m$ count unoriented simple cycles of length $m$. Starting at an oriented edge and counting at most $d-1$ choices for each subsequent step gives

$$
 N_m\le\frac{E(d-1)^{m-1}}{m}.
 \tag{5}
$$

The count deliberately includes walks which do not close or are not simple, so it is an upper bound. Each actual simple cycle has $2m$ oriented starts.

Use a union bound over a cycle contained in a contributing support; multiple counting only enlarges the bound:

$$
 \begin{aligned}
 |\overline K_E-c_E|
 &\le c_E\sum_{\substack{S\ne\varnothing\\S\text{ contains a cycle}}}\delta^{|S|}\\
 &\le c_E\sum_{\gamma\text{ simple cycle}}
       \delta^{|\gamma|}(1+\delta)^{E-|\gamma|}\\
 &\le c_E(1+\delta)^E\sum_{m\ge g}\frac{E(d-1)^{m-1}}m\delta^m\\
 &\le B_E.
 \end{aligned}
 \tag{6}
$$

The last line uses $m\ge g$ and a geometric series. This proves (2). A forest has no nonempty surviving support and gives exactly the constant $c_E$, as a separate limiting case.

For the asymptotic bound, $(1+\delta)^E=e^2$ exactly, $z(E^{-1})^E\le e$, and $E\delta\to2$. Thus all prefactors apart from $E\delta^g$ remain bounded as $E\to\infty$ with $d,g$ fixed. This establishes the claimed power without estimating a Wilson expectation.

## 4. Consequences for every vacuum and every time

Let $\nu_E$ be any gauge-invariant probability on the slice. Let a stationary positive self-adjoint Markov transfer $U_E=e^{-aH_E}$ on its physical Hilbert space have simple vacuum $1$. In the finite Wilson setting these are the source's transfer assumptions. Define

$$
 C_E(k)=\mathbb E\overline K_E(X_0,X_k)
       -\mathbb E\overline K_E(X,Y),
 \tag{7}
$$

where $X,Y$ are independent with law $\nu_E$, and use $\overline K_E(X,X)$ at $k=0$. The constant in (2) cancels. Positivity of the averaged kernel and of the transfer gives

$$
 0\le C_E(k)\le2B_E\qquad(k\ge0),
 \qquad \sum_{j>0}w_{E,j}=C_E(0)\le2B_E.
 \tag{8}
$$

For completeness, the separate gauge averaging is an orthogonal projection of the Gaussian feature map. Its Gram kernel remains positive semidefinite. Subtracting its $\nu_E$ mean and applying Parseval gives $C_E(k)=\sum_{j>0}w_{E,j}e^{-kaE_{E,j}}$, with the source's strictly positive weights in its finite nontrivial Wilson setting. The integral spectral formulation gives the same nonnegativity when an eigenbasis is unavailable. The upper bound in (8) needs only (2) and the fact that the two expectations are probabilities.

In particular every specified energy band, and the entire complement of the vacuum together, has at most $2B_E$ of this kernel's unnormalized weight. This is **amplitude disappearance**, not a statement that a variance-normalized spectral probability escapes to high energy. Normalizing by $C_E(0)$ may retain low energies; (8) alone does not determine that normalized law.

Equation (8) is uniform in the lag. There is no moving-time insertion into a local Gaussian limit. The all-time ratio at a fixed regulator can still identify the full gap exactly, despite both numerator and denominator vanishing through refinement.

The averaged coincident kernel in (7) is essential. Substituting the raw diagonal $K_E(X,X)=1$ changes the equal-time definition and does not give the physical feature variance used in the source or in (8).

The upper bound also survives any deterministic gauge-covariant preprocessing $F_E$ whose output consists of one unit $SU(2)$ link on every edge of the same graph. Indeed the separately averaged composed kernel equals $\overline K_E(F_E(X),F_E(Y))$, so (2) applies pointwise again. This includes any spatial Wilson flow time at a finite regulator for this **same full-array Gaussian kernel**, even a flow time growing in lattice units. It is not a claim that arbitrary physically flowed observables lose their overlap, and it does not extend the source's bare-graph transfer theorem to that flow range. The lower bound in §4.1 below is for the original unprocessed Wilson array; no such lower bound is inferred for a noninjective preprocessing.

### 4.1 A matching power and an actual Wilson lower bound

The upper power is not just an artifact of the cycle union bound. Suppose every cubic side has at least five sites, so every simple four-cycle is an elementary plaquette. Write $W_p(X)=\operatorname{ReTr}X_p/2$.

Expand the *original* Gaussian exponential in homogeneous powers of $X\cdot Y$. Every homogeneous kernel, before and after separate gauge averaging, is positive semidefinite: it is a tensor-power Gram kernel with a positive coefficient. Its centered covariance under any $\nu_E$ is nonnegative. Absolute uniform convergence of the exponential series allows subtraction of the mean and summation.

In degree four, any edge support that is a forest gives a constant independent of $X,Y$. To see this even when an edge repeats, successive integration at leaves makes the transformed links on a forest independent Haar variables. Only a four-cycle can give a nonconstant term. Schur orthogonality around a simple $m$-cycle gives

$$
 \int dh\prod_{e\in\gamma}q_e(h;X,Y)
 =2^{2-2m}W_\gamma(X)W_\gamma(Y).
 \tag{9}
$$

Orient the cycle consistently; reversing an edge also inverts both its $X$ and $Y$ matrices and leaves its real trace unchanged. Integrating $m-1$ consecutive site variables joins the traces with a factor $2^{-(m-1)}$; the last conjugation integral contributes $2^{-1}\operatorname{Tr}X_\gamma\operatorname{Tr}Y_\gamma^{-1}$. The $m$ normalized traces contribute a further $2^{-m}$, proving (9).

The $4!$ orderings of a plaquette's distinct edges cancel the exponential factorial. Thus the degree-four averaged kernel is a constant plus

$$
 \frac{e^{-1}}{64E^4}\sum_p W_p(X)W_p(Y).
$$

All higher homogeneous centered covariances are nonnegative, so

$$
 C_E(0)\ge\frac{e^{-1}}{64E^4}
              \sum_p\operatorname{Var}_{\nu_E}(W_p).
 \tag{10}
$$

For product Haar, each plaquette holonomy is Haar, $\mathbb EW_p=0$ and $\mathbb EW_p^2=1/4$. There are $E=3N^3$ plaquettes. Consequently $C_E(0)\ge e^{-1}/(256E^3)$, matching the power in the upper bound. Product Haar is an exact reference example, not a claim about the weak-coupling Wilson vacuum.

For the **actual isotropic four-dimensional Wilson vacuum**, a single-plaquette variance floor also holds:

$$
 \operatorname{Var}_{\nu_E}(W_p)\ge\frac{c}{(1+\beta)^2}.
 \tag{11}
$$

Use B4's [uniform quaternion covariance floor](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/6bc87012532d7afe065329a016b6df60edce77ff/yang-mills/joint-refinement/temporal-score-covariance/thermal-comparison/spectral-weight/wilson-spectral-weight.md), §2: the density $e^{b\cdot u}/Z_b$ on $S^3$ has covariance at least $c_1(1+|b|)^{-2}I_4$. This is the longitudinal-safe bound, not the larger transverse variance alone. On a finite ordinary Wilson spacetime torus, condition on every link except one edge of $p$. Its field has $|b|\le6\beta$, and $W_p$ is a real linear functional of the remaining unit quaternion with coefficient of norm one. Total variance proves the bound uniformly in temporal size. Send that size to infinity at fixed spatial regulator; the first two moments of the bounded slice variable converge to the actual vacuum moments. This proves (11) without a one-slice independence assumption. The covariance floor itself follows by two separated radial intervals at distance $O(1/|b|)$ from the pole for the longitudinal component, and by rotational symmetry for the transverse components; its constants are independent of orientation.

Combining (8), (10) and (11), for all sufficiently large cubic regulators there are fixed positive constants such that

$$
 \frac{c'}{E^3(1+\beta)^2}\le C_E(0)\le\frac{C'}{E^3}.
 \tag{12}
$$

On logarithmic bare-coupling refinement this pins down the power of the total variance up to two logarithmic factors. It does **not** bound the fraction of this variance in any fixed physical energy band. Dividing by this small variance is a separate operation whose physical spectral consequences remain open.

## 5. Cost of representing a physical observable by this kernel

Let $\mathcal H_E$ be the real reproducing-kernel Hilbert space of $\overline K_E$, with canonical feature vectors $\Phi_E(X)$. From (2),

$$
 \|\Phi_E(X)-\Phi_E(Y)\|_{\mathcal H_E}^2
 =\overline K_E(X,X)+\overline K_E(Y,Y)-2\overline K_E(X,Y)
 \le4B_E.
 \tag{13}
$$

Every real $f\in\mathcal H_E$ therefore has oscillation at most $2\sqrt{B_E}\|f\|_{\mathcal H_E}$. For any probability $\nu_E$, the elementary range bound on variance gives

$$
 \operatorname{Var}_{\nu_E}f\le B_E\|f\|_{\mathcal H_E}^2.
 \tag{14}
$$

If $u_E$ is any centered unit vector of $L^2(\nu_E)$ and
$\|f-u_E\|_2\le\varepsilon<1$, centering is an orthogonal contraction, so
$\|f-\nu_Ef\|_2\ge1-\varepsilon$. Hence

$$
 \|f\|_{\mathcal H_E}\ge\frac{1-\varepsilon}{\sqrt{B_E}}.
 \tag{15}
$$

On cubic refinements this necessary norm grows at least as $E^{3/2}$, or $a^{-9/2}$ in a fixed physical box. The vector $u_E$ can be any bounded-energy physical state if one is available; the bound does not assume its existence or identify it. A fixed norm ball in this complete kernel cannot approximate such a state with nonvanishing accuracy. Characteristicness at each finite mesh does not supply a uniformly conditioned physical observable algebra.

For G4's mixture $(1-\eta)F(X)F(Y)+\eta\overline K_E(X,Y)$, a state orthogonal to $F-\nu_EF$ receives at most $2\eta B_E$ of kernel weight. The physically chosen feature can improve the visible signal but does not remove this bound on the auxiliary component used to ensure completeness.

## 6. What this does and does not decide

The source's fixed-regulator positivity and late-time gap criterion remain valid. The new result shows a uniform, coupling-independent loss of the particular complete kernel's total amplitude and a necessary norm cost for using its features to represent a unit physical state. It is stronger than an example in which one rare state's overlap vanishes, because here *every* nonvacuum weight vanishes in total for every vacuum law on the refining graph.

A rescaling, a changing kernel bandwidth, a different physical observation or a separately controlled normalized spectral measure may still be useful. This proof does not bound those alternatives. It does not furnish a low-energy Wilson state, a continuum Hilbert-space identification, or a Yang–Mills disproof.

The precise remaining disproof obligation is to exhibit states with small physical energy **and** nonzero weight after the chosen continuum identification. Completeness of the finite-cutoff kernel is insufficient for that step; equations (8), (12) and (15) quantify the extra cost for this exact choice.

## Source and proof status

- G4, all-times.md, immutable pin a2f669e9ea7b9f9b0cddc9ef6156551b4dce81a8, Git blob 106bb3fa3ec8b0a7ac3d7298dcb57ef4d1d8d126, SHA-256 e4437aaa73f12284638ad30ea39a27e61242cde748f0a9f1eaa68576a7326bc8. Completely read.
- G4, graph.md, immutable pin c801cc963fee933e28866ec2bc3aa66c79c7d0b6, Git blob 6552ff799b89623f6d16dde2952a8121ba4e84c3, SHA-256 f7bb8e7e7a1d472647521b2e42d624a698eb780ea9a72f0d301dc5a4c0ca3be3. Completely read; credited for the related leaf-elimination mechanism.
- B4, wilson-spectral-weight.md, immutable pin 6bc87012532d7afe065329a016b6df60edce77ff. Exact source from the completed PR70 intake, SHA-256 d1a20f45b2e1f794b9b65988d76ccd91e0a242accd2a2a50a1f6b0a83c013301. Sections 2–3 reread for the single-link covariance floor and the finite-time-to-vacuum passage; the previous broader audit is not repeated.
- [Sriperumbudur et al., JMLR 11 (2010)](https://jmlr.org/papers/v11/sriperumbudur10a.html) supplies the cited characteristic-kernel background; the leaf-integration and cycle bound above are derived here, not attributed to that paper.
- The estimate is a direct finite graph calculation and an analytical consequence, not numerical or externally certified evidence. Internal review and source identity receipts are recorded separately.
