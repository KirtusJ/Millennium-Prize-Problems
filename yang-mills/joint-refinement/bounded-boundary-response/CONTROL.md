# Exact rare-state control with a uniform transfer gap

**Author:** Kirtus Justus, with disclosed ChatGPT assistance. Director A4, ChatGPT GPT-6 Astra Pro.

This is a stationary reversible Markov control. It tests an implication between a normalized conditional norm and responses to uniformly bounded changes of measure. It is not a Wilson discretization, a finite thermal-circle calculation, a continuum limit of a field theory, or evidence about the actual Wilson distribution.

## 1. Positive transfer and its physical clock

For every integer $n\ge2$, take three states with

$$
 Q=(-1,0,1),\qquad
 \pi_n=\left(\frac1{2n^2},1-\frac1{n^2},\frac1{2n^2}\right).
$$

Let $\Pi_n f=\pi_n(f)\mathbf1$ and set

$$
 P_n=\lambda I+(1-\lambda)\Pi_n,\qquad\lambda=\tfrac12.
 \tag{C1}
$$

Every entry of $P_n$ is strictly positive. It is stochastic and reversible since

$$
 \pi_n(i)P_n(i,j)
 =\lambda\pi_n(i)\mathbf1_{i=j}
 +(1-\lambda)\pi_n(i)\pi_n(j).
$$

On $L^2(\pi_n)$, $\Pi_n$ is the orthogonal constant projection, so $P_n$ is a positive selfadjoint operator. Its eigenvalues are (1,1/2,1/2). On the centered subspace it is exactly (I/2), giving the uniform physical-step gap $\log2$ when one step is assigned one unit of time. No changing time scale is used. This spectral statement does not assert a uniform lower bound on the individual matrix entries as $n\to\infty$.

## 2. Compute the reflected norm from the joint law

Draw $S\sim\pi_n$. Conditional on $S=s$, draw $X_-$ and $X_+$ independently from $P_n(s,\cdot)$. The full triple law is

$$
 \mathbb P(S=s,X_-=i,X_+=j)
 =\pi_n(s)P_n(s,i)P_n(s,j).
 \tag{C2}
$$

Detailed balance identifies (C2) with three consecutive states of the stationary two-sided chain. Reflection exchanges $X_-$ and $X_+$, and their conditional independence is exact given $S$. This is the stationary vacuum setup. It does not replace the two-boundary law of a finite periodic torus.

Since $\pi_n(Q)=0$,

$$
 m_n(S)=\mathbb E[Q(X_+)\mid S]=\lambda Q(S),
 \qquad
 \mathbb E[Q(X_-)Q(X_+)]=\mathbb E[m_n^2]
 =\lambda^2/n^2.
 \tag{C3}
$$

Specify the control's normalization once as $\kappa_n=\lambda/n$. Then

$$
 \phi_n=\frac{m_n}{\kappa_n}=nQ(S),\qquad
 H_n=\mathbb E\phi_n^2=1,
 \qquad
 \mathbb E|\phi_n|=1/n,
 \qquad
 \mathbb E\phi_n^4=n^2.
 \tag{C4}
$$

The control defines its own normalization; it is not derived from, substituted for, or fitted to the Wilson single-loop counterterm. The conclusion concerns the general probability implication, so such a specified family is sufficient to test it.

For each fixed finite $T$ and every integer $n>T$,

$$
 \mathbb E[\phi_n^2\mathbf1_{\{|\phi_n|>T\}}]=1.
$$

Thus the squared tails are not uniformly integrable. This precisely fails the additional hypothesis in README (14), while the transfer gap remains fixed.

## 3. Optimize over every fixed-cap boundary density

Take $M=3/2$. A density depending on $S$ is a triple $(L_-,L_0,L_+)$ satisfying $0\le L_i\le3/2$ and $\sum_i\pi_n(i)L_i=1$. Its response is

$$
 \mathbb E[L\phi_n]=\frac{L_+-L_-}{2n}.
$$

It is maximized by

$$
 L_-=0,\qquad L_+=\tfrac32,\qquad
 L_0=\frac{1-3/(4n^2)}{1-1/n^2}
     =1+\frac1{4(n^2-1)}.
 \tag{C5}
$$

For $n\ge2$, $1<L_0\le13/12<3/2$. Hence

$$
 R_{3/2}(\phi_n)=\frac3{4n}\longrightarrow0,
 \qquad H_n=1.
 \tag{C6}
$$

Symmetry gives the same optimal absolute response in the negative direction. For every other fixed $M>1$, README (9) likewise implies $R_M(\phi_n)\to0$; the cap need not equal the particular rational value used for the exact enumeration.

The threshold in README (6) is zero. Its atom must receive the fractional value in (C5). Taking only $(3/2)\mathbf1_{\{\phi_n>0\}}$ has expectation $3/(4n^2)$, so it is not a normalized density. Renormalizing only that rare positive event instead produces a density with maximum $2n^2$, violating the fixed cap. These two errors can falsely suggest that the bounded class detects a large response.

Requiring strict positivity does not change the supremum by the mixture argument in README §2, although (C5) itself has one zero entry. Equation (C6) concerns the entire measurable cap class, so it is stronger than failure of a chosen explicit probe within this control.

## 4. Frozen exact-rational check

The [plan](controls/plan.json) fixes five values of $n$ before execution. The [script](controls/check.py) exhausts all 27 probabilities in (C2), computes the conditional mean and reflected covariance from that joint table, and separately enumerates the vertices of the density polytope. In three dimensions a vertex of the intersection of a box with one nondegenerate normalization plane has at least two active box constraints. Enumerating the free coordinate and the endpoint values of the other two therefore exhausts every vertex, including degeneracies. No threshold optimization formula is used to generate that list.

The script compares the largest vertex response with both the direct candidate (C5) and the scalar threshold minimum at the three support breakpoints. For this finite distribution the scalar objective is piecewise linear, decreases to its minimizer set, and increases after it, so a breakpoint realizes its minimum. A separate two-state example verifies equality in the sharp coefficient (M-1).

The analytic values to be checked are:

| $n$ | Bare reflected covariance | $\kappa_n$ | $H_n$ | $\mathbb E\lvert\phi_n\rvert$ | $\mathbb E\phi_n^4$ | $R_{3/2}(\phi_n)$ | Zero-atom fill |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | $1/16$ | $1/4$ | 1 | $1/2$ | 4 | $3/8$ | $13/12$ |
| 4 | $1/64$ | $1/8$ | 1 | $1/4$ | 16 | $3/16$ | $61/60$ |
| 8 | $1/256$ | $1/16$ | 1 | $1/8$ | 64 | $3/32$ | $253/252$ |
| 16 | $1/1024$ | $1/32$ | 1 | $1/16$ | 256 | $3/64$ | $1021/1020$ |
| 32 | $1/4096$ | $1/64$ | 1 | $1/32$ | 1024 | $3/128$ | $4093/4092$ |

Execution status and exact hashes are recorded in [VERIFICATION.md](VERIFICATION.md) and [result.json](controls/result.json). The unbounded-$n$ conclusion follows from (C1)–(C6); a finite numerical table alone would not prove it. Every arithmetic check uses exact rational numbers, with no statistical threshold, numerical tolerance, Monte Carlo sampling or fitted parameter.

## 5. Implication for the research choice

This control rejects the inference “positive reflected norm plus uniform transfer gap implies a uniformly nonzero bounded boundary response.” It does not reject the sufficient direction of G4's construction. Decay of G4's selected Wilson tilt has its own argument, including its connector geometry, both finite-period seams and the appropriate normalized loop bound at the separation used there; that subsequent argument is assessed in [REFINEMENT_REVIEW.md](REFINEMENT_REVIEW.md). The present finite control establishes only its stated general probability counterexample.

The useful next question is whether the actual normalized Wilson conditional state has a lower first absolute moment, or whether a squared-tail estimate can transfer its known or proposed second-moment lower bound to such a first-moment lower bound. That is a different estimate from certifying the physical gap.
