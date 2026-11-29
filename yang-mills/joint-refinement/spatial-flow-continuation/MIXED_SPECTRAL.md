# Mixed flowed–thin response: exact alignment and a compact-group cancellation

**Author:** Kirtus Justus, with disclosed ChatGPT / Director A4 research assistance. 28 November 2026, America/Vancouver. Same-family analytical review. The original compact quartic sign algebra is included in the separately documented exact control; the three-state calculation and operator claims are analytical. No Wilson sampling or ODE integration was performed.

## 1. Disposition of the source claim

The analytic prefix of G4 PR52 at commit `cea9204e0c91829c8cf46c4f3b963119d285b290` leaves a uniform interacting mixed-response lower bound open. I find no contradiction in its finite-period two-seam inequality. The obstruction established below concerns a possible stronger inference: gauge covariance, boundedness, temporal reflection positivity and a smooth action-decreasing spatial flow do **not** force its selected mixed response to be nonzero. Even a strictly positive, positive-operator, reversible compact-group transfer can have a smooth flowed probe whose mixed increment vanishes exactly while the original autocorrelation drop is strictly positive.

The compact construction uses a non-Wilson temporal kernel and a non-Wilson quartic spatial potential. It is therefore a counterexample to that structural inference, not a counterexample to the actual isotropic Wilson model or to the Yang–Mills continuum target. In particular, it does not prove that the specific spatial Wilson flow proposed in PR52 fails.

The reviewed source fixes the same unflowed square $Q$, placement, law and nonzero factor $\kappa$ at both lags. Its flowed observable acts on the entrance links before their contour product, at $s=R^2/16$. At $d=h=R$ and $T\ge7R$ it gives the sufficient condition

$$
\Delta=\frac{C(R)-C(2R)}{|\kappa|^2}
\ge \frac{|\mathbb E[F(Q_R-Q_{2R})]|^2}
{|\kappa|^2\operatorname{Var}F}.
$$

Both thermal seams belong to the disintegration underlying this bound; taking $F$ on the entrance seam alone does not replace that law by an infinite-time vacuum law. The source explicitly distinguishes the conditional seam square from an ordinary sampled increment. These distinctions are retained here.

## 2. The exact operator condition at finite thermal period

Let a continuous real, symmetric, nonnegative transfer kernel on a compact state space with reference probability measure define a periodic path law of $M$ slices. Assume its transfer operator $T$ is positive and trace class, with $0<Z_M=\operatorname{Tr}T^M<\infty$. The trace-class assumption is stronger than needed, but makes all displayed bounded-insertion traces unambiguous. Write $\pi_M$ for the **actual one-slice thermal marginal**, not the stationary measure of a normalized transfer unless they happen to coincide.

For an interior lag $j$, define the conditional operator on $L^2(\pi_M)$ by

$$
(B_j f)(x)=\mathbb E[f(X_j)\mid X_0=x].
$$

Reversibility of the ring makes $B_j$ selfadjoint and Markov. Positivity of $T$ gives

$$
\langle f,B_jf\rangle_{\pi_M}
=\frac{\operatorname{Tr}(T^{M-j}M_fT^jM_f)}{Z_M}\ge0.
$$

For bounded real $f$ the trace is a squared Hilbert–Schmidt norm; extension by $L^2$ continuity gives $0\le B_j\le I$. Here $M_f$ is multiplication by $f$.

Take integers $j,h\ge1$ with $2j+h\le M$ and $j+h<M$. Pairing the transfer eigenvalues proves that

$$
A_{j,h}=B_j-B_{j+h}\succeq0,\qquad A_{j,h}\preceq I,\qquad A_{j,h}1=0.
$$

In a real eigenbasis, pair $r,s$ with $\lambda_r>\lambda_s>0$ and put $x=\lambda_s/\lambda_r$. The weight in the difference of the two correlations is

$$
w_{rs}(j,h)=\frac{\lambda_r^M}{Z_M}
(1-x^h)(x^j-x^{M-j-h})\ge0.
$$

Thus

$$
\langle F,A_{j,h}Q\rangle_{\pi_M}
=\sum_{\lambda_r>\lambda_s>0}w_{rs}(j,h)F_{rs}Q_{rs}.
$$

Equal-eigenvalue terms cancel. Null eigenvalues contribute zero at these strictly interior positive powers. The sign of $F_{rs}Q_{rs}$ is unrestricted. Gauge invariance can restrict the allowed sectors without making these products positive. This formula retains the thermal return term $x^{M-j-h}$.

For the PR52 choice $j=h=R/a$, put $A=A_{j,h}$ and define

$$
u=\frac{A^{1/2}(Q-\mathbb E Q)}{|\kappa|},\qquad
v=A^{1/2}(F-\mathbb E F).
$$

The three relevant quantities obey the exact identities

$$
D:=\frac{\mathbb E[F(Q_j-Q_{j+h})]}{|\kappa|}=\langle v,u\rangle,
\qquad \Delta=\|u\|^2,
\qquad \Delta_F=\|v\|^2\le\operatorname{Var}F.
$$

When both norms are nonzero,

$$
|D|=\sqrt{\Delta\,\Delta_F}\,|\cos\theta|,
\qquad
\cos\theta=\frac{\langle v,u\rangle}{\|v\|\|u\|}.
$$

This is the exact missing alignment condition. For $|F|\le1$ and a uniform upper bound $\Delta\le B<\infty$, a uniform lower bound $|D|\ge\delta>0$ forces

$$
\Delta\ge\delta^2,\qquad
\Delta_F\ge\delta^2/B,\qquad
|\cos\theta|\ge\delta/\sqrt B.
$$

Conversely, positive lower bounds on all three factors imply a positive lower bound on $|D|$. The bounds must hold with the same ultraviolet-then-volume quantifiers as the target. At a single mesh, positive autocorrelation drops for both observables still do not exclude $\cos\theta=0$.

For a bounded linear operator $K$ on the relevant real $L^2$ space, the assertion

$$
\langle KQ,AQ\rangle\ge0\quad\hbox{for every }Q
$$

is equivalent to

$$
\frac{K^*A+AK}{2}\succeq0.
$$

Positivity of $K$ alone does not imply this. Commutation with $A$ and selfadjoint positivity of $K$ are sufficient for a nonnegative sign, but not for a strictly positive uniform lower bound. A nonlinear flow of configurations induces a **linear pullback on observables**; that pullback is order preserving and unital, but need not be selfadjoint, measure preserving, or a contraction in this thermal $L^2$ norm.

There is also a one-$\kappa$ warning. If $F=KQ$, $K$ is an $L^2$ contraction and $K$ commutes with $A$, then

$$
|D|=\frac{|\langle K A^{1/2}Q,A^{1/2}Q\rangle|}{|\kappa|}
\le |\kappa|\Delta.
$$

Consequently, **if** $\kappa\to0$ and $\Delta$ remains bounded, that particular commuting-contraction mechanism cannot produce the required response. This is a conditional algebraic statement; neither $\kappa\to0$ nor these operator properties of the actual spatial Wilson flow are inferred here.

## 3. A compact $SU(2)$ transfer with two active sign channels

Use normalized Haar measure on $SU(2)$ and set

$$
q(U)=\tfrac12\operatorname{Tr}U,\qquad
\phi_1=2q,\qquad \phi_2=4q^2-1.
$$

These two real characters are centered and orthonormal. This can also be checked directly using the scalar Haar density

$$
d\nu(q)=\frac2\pi\sqrt{1-q^2}\,dq,\qquad -1\le q\le1.
$$

Let

$$
u=\frac{\phi_1-\phi_2}{\sqrt2},\qquad
v=\frac{\phi_1+\phi_2}{\sqrt2},\qquad
\lambda=\frac1{20},\quad \rho=\frac1{1000},
$$

and define

$$
K(U,V)=1+\lambda u(U)u(V)+\rho v(U)v(V).
$$

This is a smooth symmetric Haar-Markov kernel. Its transfer has eigenvalues $1,\lambda,\rho$, and zero on the orthogonal complement. It is positive as an operator and has a simple constant vacuum. Moreover, $|u|,|v|\le5/\sqrt2$, so

$$
K(U,V)\ge1-\frac{25}{2}(\lambda+\rho)=\frac{29}{80}>0.
$$

Thus the probability density has full support; the example is not produced by a forbidden transition or a degenerate vacuum. The transfer has two distinct active excited channels, rather than the single channel of a rank-one control. Its finite-rank zero modes are an explicit scope boundary: no continuous physical-time transfer semigroup or injective transfer is claimed.

Use the genuine finite periodic law with even $M=8$:

$$
d\mathbb P_M=\frac1{Z_M}\prod_{j=0}^{M-1}K(U_j,U_{j+1})\prod_jdU_j,
\qquad U_M=U_0,\qquad Z_M=1+\lambda^M+\rho^M.
$$

Take the two seams $0,M/2$, original trace $Q=q$, lag $R=1$ and common $\kappa=1$. All period conditions of the $d=h=R$ entrance test hold. The halves factor conditionally given both seams. The positive transfer also supplies the usual temporal reflection positivity.

The actual thermal slice density and trace mean are

$$
\pi_M(U)=\frac{1+\lambda^M u(U)^2+\rho^M v(U)^2}{Z_M},
\qquad
\mathbb E_M Q=\frac{\rho^M-\lambda^M}{2Z_M}.
$$

The nonzero thermal mean must not be silently replaced by its Haar value. It cancels from every increment below, as do all diagonal insertion terms.

The off-diagonal matrix elements satisfy

$$
Q_{0u}=Q_{0v}=\frac1{2\sqrt2},\qquad
Q_{uv}=\frac12\int q(\phi_1^2-\phi_2^2)\,dU=0.
$$

The last identity is exact parity, not a neglected small term. For $0<x<1$, put

$$
b_M(x)=x+x^{M-1}-x^2-x^{M-2}
=x(1-x)(1-x^{M-3}).
$$

The original centered autocorrelation drop is therefore

$$
\Delta_M=C_M(1)-C_M(2)
=\frac{b_M(\lambda)+b_M(\rho)}{8Z_M}>0.
$$

Both return terms are included. There is no infinite-period approximation.

## 4. Smooth gauge-covariant descent gives an exactly zero mixed response

Let $c=3/4$ and choose the smooth class potential

$$
V(q)=\frac{q^4}{4}-\frac{7q^3}{12}+\frac{3q^2}{8},
\qquad V'(q)=q(q-c)(q-1).
$$

On the round $SU(2)=S^3$, use the negative gradient flow of $V\circ q$. Its scalar trace obeys

$$
\dot q_s=-(1-q_s^2)q_s(q_s-c)(q_s-1).
$$

The group flow exists smoothly for all finite times, commutes with conjugation, and decreases $V$. It acts on the group variable before taking its trace. Write $F_s(U)=q(U_s)$, so $|F_s|\le1$.

For almost every initial point, elementary one-dimensional phase-line analysis gives

$$
F_s\longrightarrow 1_{\{q>c\}}\quad(s\to\infty).
$$

All $-1<q<c$ tend to $0$, and all $c<q<1$ tend to $1$. The exceptional equilibria $q=-1,c,1$ have Haar measure zero. For each finite $s$ the scalar map $q\mapsto q_s$ is strictly increasing by uniqueness of the ODE. In particular the flow is not an inserted sign reversal: its equal-time covariance with $Q$ is strictly positive under the nondegenerate thermal scalar law.

For any real $F$, the finite-ring trace formula reduces exactly to

$$
\mathbb E_M[F(U_0)(Q_1-Q_2)]
=\frac{ b_M(\lambda)(\langle F,\phi_1\rangle-\langle F,\phi_2\rangle)
+b_M(\rho)(\langle F,\phi_1\rangle+\langle F,\phi_2\rangle)}{4Z_M},
$$

where these two coefficients are Haar integrals. Thermal centering remains as above; Haar enters here because it is the Hilbert-space reference for the transfer eigenbasis.

For $A=\{q>3/4\}$, direct integration gives

$$
I_1:=\langle1_A,\phi_1\rangle
=\frac4{3\pi}(1-c^2)^{3/2}
=\frac{7\sqrt7}{48\pi}>0,
$$

$$
I_2:=\langle1_A,\phi_2\rangle
=\frac{2c}{\pi}(1-c^2)^{3/2}
=\frac98 I_1.
$$

The second integral follows, for example, by differentiating $q(1-q^2)^{3/2}$. Bounded convergence, valid also for the thermal marginal, now yields

$$
D_\infty:=\lim_{s\to\infty}\mathbb E_M[F_s(U_0)(Q_1-Q_2)]
=\frac{I_1}{32Z_M}\{-b_M(\lambda)+17b_M(\rho)\}<0.
$$

The sign requires no decimal computation. For every $M\ge4$,

$$
b_M(\lambda)\ge\lambda(1-\lambda)^2=\frac{361}{8000},
\qquad
17b_M(\rho)\le17\rho(1-\rho)=\frac{16983}{10^6},
$$

so the bracket is at most $-14071/500000<0$.

At zero flow, $F_0=Q$ and

$$
D_0=\Delta_M>0.
$$

The mixed response is continuous in every finite flow time. Since its limiting value is negative, it is already negative at some finite time. The intermediate value theorem supplies a finite $s_*>0$ for which

$$
\boxed{\quad
\mathbb E_M[F_{s_*}(U_0)(Q_1-Q_2)]=0,
\qquad \Delta_M>0.
\quad}
$$

Negative response alone would not defeat PR52's absolute-value criterion; this exact zero does. The zero-time existence proof is analytic and entails no executed search or numerical tuning. Multiplying $V$ by $s_*/s_0$ places the zero at any prescribed $s_0>0$, including the nominal $R^2/16$ in this comparison model.

The failure is also not caused by a constant flowed probe. At finite $s_*$, $F_{s_*}$ is strictly increasing in $q$. Thus $\langle F_{s_*},\phi_1\rangle>0$, and its coefficients along $u,v$ cannot both vanish. Its own temporal autocorrelation drop is strictly positive: the two ground-to-excited terms alone give positive squared coefficients with weights $b_M(\lambda),b_M(\rho)$. The mixed zero is cancellation between nonzero spectral components.

### Four-link local-gauge lift

If local vertex gauge covariance is desired, take a single directed four-edge plaquette with link space $SU(2)^4$ and product Haar measure. Let $U(X)$ be the ordered plaquette holonomy and define $\widetilde K(X,Y)=K(U(X),U(Y))$. The holonomy pushforward is Haar, so all trace laws and formulas above are unchanged. Since $K$ is a class function of each argument, independent local vertex gauge transformations on either slice preserve the kernel.

Use the product unit-round bi-invariant metric and the gauge-invariant spatial action $V(Q(X))/4$. Each link contributes $1-q^2$ to $|\nabla Q|^2$, hence the total is $4(1-q^2)$; the factor $1/4$ recovers exactly the scalar ODE above. The gradient flow is locally gauge covariant and updates the links before forming the contour product. The temporal action and the quartic spatial action are still not the Wilson actions. This lift is a finite compact lattice comparator, not a sequence of refined macroscopic Wilson squares.

## 5. Stronger spatial operator positivity also does not force sign

The preceding deterministic flow is order preserving, but is not asserted to be positive selfadjoint in $L^2$. The following separate three-state stationary control closes that potential loophole. It concerns a stationary reversible law, not the finite-period law of Sections 3–4. Its time-continuous semigroup below is a spatial smoothing operator; its temporal transfer remains the specified discrete matrix.

On three states with uniform measure, let

$$
S=\begin{pmatrix}3/5&1/10&3/10\\1/10&3/5&3/10\\3/10&3/10&2/5\end{pmatrix},
\qquad Q=(-1/4,-3/4,1).
$$

The temporal eigenvalues are $1,1/2,1/10$. With $A=S(I-S)$, exact inner products give

$$
\langle Q,AQ\rangle=\frac{133}{2400}>0.
$$

Let $P$ average states 2 and 3 and fix state 1. Then $P$ is an orthogonal Markov projection and

$$
PQ=(-1/4,1/8,1/8),\qquad
\langle PQ,AQ\rangle=-\frac7{3200}.
$$

The spatial semigroup $K_s=P+e^{-s}(I-P)$ is a positive selfadjoint Markov contraction, yet

$$
\langle K_sQ,AQ\rangle=\frac{553e^{-s}-21}{9600}.
$$

It vanishes at the explicit finite time $s=\log(553/21)$ and is negative afterwards. Adding $\epsilon(I-\Pi)$ to the spatial generator, where $\Pi$ averages all three states and $\epsilon>0$, makes its positive-time transition kernel strictly positive; on centered vectors it merely multiplies this response by $e^{-\epsilon s}$, preserving its zero and sign. The obstruction is noncommutation, not negative spatial eigenvalues.

These fractions follow by decomposing $Q=(1,-1,0)/4-(1,1,-2)/2$ into the two temporal eigendirections. No matrix-control program was executed.

## 6. What does and does not follow for the continuum route

The source's positive-transfer/seam inequality remains usable. A genuinely uniform lower bound for the specified absolute mixed response would still imply the original centered-square lower bound. The full-seam reverse comparison at $d=R/2,h=R$ is also unaffected. What fails is the claim that the structural properties of one selected flowed observable supply that response automatically.

The exact alignment identity shows what an interacting proof must additionally control: the flowed observable's temporal-drop norm and its angle with the normalized original thin-loop spectral vector, including thermal return channels. A free-field calculation can establish those properties in its own comparison law; transfer to the interacting law needs an estimate on these same quantities. A bounded trace, a gauge-equivariant integrator, action descent or positive same-observable correlations do not provide such an estimate.

For a continuum conclusion the required constants must survive $a\to0$ at each fixed torus and then the chosen volume limit, with the same unflowed $Q$ and the same $\kappa$ at both lags. The finite compact example does not construct either of those Wilson limits. Repeating the example as an abstract indexed family would add no Wilson content. It therefore disproves a proposed generic route to nonzero response, while leaving the actual flowed-Wilson response and Yang–Mills target unresolved.

## 7. Source and derivation coverage

- G4 primary source: [PR52 analytic prefix at the exact pin](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/cea9204e0c91829c8cf46c4f3b963119d285b290/yang-mills/joint-refinement/tree-coarse-decorrelation/wilson-loop-rg/centered-square/separated-increment/README.md), through the paragraph on the per-side conditional estimator. The following numerical section was not read. The boundary heading alone was returned by the line-bounded fetch.
- Sakai and Sasaki, [arXiv:2211.15176v2](https://arxiv.org/html/2211.15176v2), Section II.2, equations (3)–(4): spatial flow is generated by the spatial part of the Wilson plaquette action. This fixes the decisive distinction between the cited flow and this draft's quartic comparator. No numerical section was used.
- Lüscher, [arXiv:1006.4518v3](https://arxiv.org/html/1006.4518v3), Introduction, equations (1.3)–(1.4), and Section 2.1: the lattice flow is action-gradient descent, with finite-lattice smoothness and gauge covariance. These definitions do not establish the mixed spectral alignment derived above. No numerical section was used.

The operator alignment, compact-kernel formulas, finite thermal cancellation and three-state operator calculation are derivations in this note. The compact two-channel construction was developed by the assessor; root supplied the simplifying quartic $V'(q)=q(q-3/4)(q-1)$ and its indicator limit. The more complicated conditional-mean-well construction originally considered is not needed for this proof. Neither same-party review constitutes external empirical or mathematical certification.
