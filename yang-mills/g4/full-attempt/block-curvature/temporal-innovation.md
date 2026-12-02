# A volume-uniform physical-time defect bound for a spatial Wilson link

At one fixed spatial cutoff in the $SU(2)$ vacuum, let $\pi(dU)=\Omega(U)^2\,dU$, $P=\exp(-aH)$ in the normalized ground-state Markov representation, and $E_e f=\mathbb E_\pi[f\mid U_{\ne e}]$ on the central spatial slice. For every gauge-invariant square-integrable $f$, every spatial link $e$, and every $\beta\ge0$,
$$
 \langle f,(I-P^2)f\rangle_\pi
 \ \ge\ \gamma_\beta\|f-E_e f\|_\pi^2,\qquad
 \gamma_\beta=\frac{\delta_\beta}{2+\delta_\beta},\quad
 \delta_\beta=\frac{8}{3\pi^3 e_{\rm E}}(1+6\beta)^{-3}e^{-2\beta}.
 \tag{1}
$$
Here $e_{\rm E}=\exp(1)$. This is a bound for the **physical** transfer at time $2a$ for all dependence on the specified link. It includes atypical spatial exteriors and imposes no curvature bound on the vacuum density. At the conventional bare trajectory $\beta/\log(1/a)\to11/(3\pi^2)$ one has $a/\gamma_\beta\to0$ with a positive power to spare. In particular $\sum_n a_n/\gamma_{\beta_n}<\infty$ on dyadic refinement. Equation (1) controls a single-link complement. The question of a comparable estimate for the entire new fine space remains open. [Physical Wilson transfer](https://bib-pubdb1.desy.de/record/396349?ln=en) · [Original single-link integration in Wilson measurements](https://www.sciencedirect.com/science/article/pii/0370269383909309)

## The two temporal staples determine the exponential cost

Identify $SU(2)$ with the unit quaternions $S^3$ and use probability Haar. Condition on all links except $U_e$ in a stationary vacuum path. Its density is $p_{h+t}(x)=\exp[(h+t)\cdot x]/Z(h+t)$: $h$ is the sum of four spatial staples times $\beta$, completely determined by $U_{\ne e}$ on the same slice. The two temporal staples give $t$, with $|t|\le2\beta$. Thus $|h+t|\le6\beta$. This is the exact finite-range conditional law. For a vacuum derivation, write a three-slice path with endpoint factors $\Omega$, symmetric half spatial actions on its two end slices, and the two layers of temporal gauge transports. The central slice has one full spatial action and one electric interaction on each side. No vacuum factor depends on the single central link after conditioning on the endpoints. Omitting the time neighbors mixes the $p_{h+t}$ with a probability distribution on $t$ depending on the spatial exterior; this distribution need not be known.

Consider two such fields $u=h+t_1$, $v=h+t_2$, so $|u-v|\le4\beta$. There is $x_0\in S^3$ with both $|u|-u\cdot x_0$ and $|v|-v\cdot x_0$ at most $|u-v|/2$. Indeed minimize their maximum over the closed unit ball. By finite-dimensional bilinear minimax its value is the maximum over $0\le s\le1$ of
$$
 s|u|+(1-s)|v|-|su+(1-s)v|.
$$
By the triangle inequality this is at most $2s(1-s)|u-v|\le |u-v|/2$. A minimizing point can be projected to $\operatorname{span}(u,v)$, then raised to the sphere by adding an orthogonal vector, preserving both inner products. On the angular ball of radius $r=(1+6\beta)^{-1}$ about $x_0$, the two deficits rise by at most one. Since $Z(u)\le e^{|u|}$, both normalized densities on this ball are at least $\exp[-2\beta-1]$. The ball has Haar mass $(2/\pi)\int_0^r\sin^2 s\,ds\ge 8r^3/(3\pi^3)$. It follows that every pair has common mass $\int\min(p_u,p_v)\ge\delta_\beta$. The common spatial staples have disappeared from the exponential cost.

For any mixture $\mu=\int p_u\,d\kappa(u)$ of these densities and any square-integrable function $g$ of the link, write $m_u=\mathbb E_{p_u}g$. The pairwise common mass gives
$$
 \delta_\beta |m_u-m_v|^2
 \le 2\big(\operatorname{Var}_{p_u}g+\operatorname{Var}_{p_v}g\big).
$$
This follows by inserting $g(x)$ between the means and integrating the two squares against the common subdensity. Integrate in the two independent indices and use total variance. One obtains $\int \operatorname{Var}_{p_u}g\,d\kappa\ge\gamma_\beta\operatorname{Var}_\mu g$. This proof applies to complex functions with squared modulus.

For the physical step, $\langle f,(I-P^2)f\rangle=\mathbb E\operatorname{Var}(f(U_0)\mid U_{-1})$ by reversibility and the stationary Markov law. Further conditioning on the two neighboring slices, their intervening temporal transports, and all central spatial links except $e$ decreases the expected variance. Apply the preceding mixture bound given the central spatial exterior, then average. This proves (1). Spatial gauge transformations preserve the conditional expectations and the physical invariant subspace. At physical lag $t\ge 2a$, spectral calculus gives $I-e^{-tH}\succeq I-P^2$, but (1)'s strength is its short-time rate. It does not assert a positive physical mass from this inequality alone.

The exponent cannot be improved uniformly over all mixtures with just the stated staple bounds. Consider the auxiliary equally weighted mixture with $h=0$ and $t=\pm2\beta n$. For $g(x)=\operatorname{sgn}(n\cdot x)$ the total variance is one. In the positive component the negative hemisphere has weight at most $1/Z(2\beta n)\le C(1+\beta)^{3/2}e^{-2\beta}$, by integrating the denominator on a cap of radius $(1+2\beta)^{-1/2}$ about $n$. Symmetry handles the negative component and bounds the averaged conditional variance by four times this quantity. Whether this extremal hidden mixture occurs in the Wilson vacuum is a separate question.

## Growing families of bounded link degree

Take any set $J$ of central spatial links no two of which occur in the same action plaquette. Conditional on all other central links, the neighboring time slices and temporal transports, the links in $J$ have a product of the above densities. Suppose $f$ is a finite sum of functions, each depending on at most $D\ge1$ members of $J$, with arbitrary dependence on the retained links. An arbitrary number of summands is allowed. The product-measure orthogonal decomposition by coordinate subsets has degrees at most $D$. Its nonconstant energy is the conditional variance, while the sum of single-coordinate conditional variances counts each subset with its cardinality. Therefore
$$
 \langle f,(I-P^2)f\rangle_\pi
 \ \ge\ \frac{\gamma_\beta}{D}\sum_{e\in J}\|f-E_e f\|_\pi^2 .
$$
In taking the conditional-variance sum, the other members of $J$ are held fixed and then integrated. For each summand the single-link comparison uses exactly the common spatial exterior in (1). Thus the constant is independent of the number of selected links for additive observables ($D=1$), and applies as well to bounded-degree combinations of spatial loops or plaquettes. The right side is a sum of actual vacuum conditional variances. Converting it to the variance of an entire fine complement requires a further many-link estimate.

There is a concrete obstruction to dropping that requirement. Let one hidden fair sign choose between $p_{2\beta n}^{\otimes k}$ and $p_{-2\beta n}^{\otimes k}$ at fixed $\beta>0$. Take the sign of the sum of the $k$ scalar products with $n$. Its mixture variance is one and its average variance conditional on the hidden sign tends to zero by the law of large numbers. The conditional product structure and all the same individual staple bounds hold. This example does not model Wilson temporal correlations. It identifies which independence assertion would be needed to pass from successful one-link overlap to uniform block overlap: the actual exterior cannot act like a common almost perfectly detectable hidden label for growing families.
