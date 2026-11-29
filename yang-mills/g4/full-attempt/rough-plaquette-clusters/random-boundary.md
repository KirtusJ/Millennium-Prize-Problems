# Averaging the conditional response over the actual Wilson exterior

The earlier two-face test prescribes an identity lateral wall. For a specified embedded rectangle in the **periodic four-dimensional $SU(2)$ Wilson measure**, the mixed response can also be measured with its *actual random boundary*. This section gives the observable and states exactly where the normalization occurs. Let $m=j\ell$ be the temporal length with $2\le\ell\le m\le\beta^{1/64}$. Use the waves and bounded colour vectors $\tau,\sigma$ of the [rectangle calculation](boundary-response.md).

Given the exterior, let $\mathcal A(U)$ consist of all boundary vertex gauge transformations that put every tangential boundary log strictly inside $b_0/2$, $b_0=\beta^{-9/20}$. It is open. Its nonemptiness has probability at least $1-Cm^4\beta^{-10}$ by the ordered-path construction and the chessboard bound at $64\log\beta/\beta$, with its strict slack. On that event use normalized product Haar restricted to $\mathcal A(U)$. Applying another boundary gauge right-translates this set, and gives exactly the same framed link arrays after the change of integration variable. Inserting the specified sources into those identical arrays proves invariance of the final observable. The restricted integrals are measurable by integration of the measurable indicator; their denominator is positive for a nonempty open set.

In a selected frame let $Y$ be the boundary logs. Add $S$ on the lower time face and $B$ on the upper one, using the direction-1 sine wave. The letters stand for their full arrays on boundary links, extended by zero elsewhere. For example the compact perturbed links at the upper face are $\exp(Y_e+B_e)$. This prescription fixes the perturbation, including when $Y_e$ and $B_e$ do not commute. The source vanishes at edges it shares with a lateral wall. The perturbed logs are strictly below $b_0$ for sufficiently large $\beta$, because each added amplitude is at most $2\max(|\tau|,|\sigma|)/(\ell\sqrt\beta)$. Denote the exact Wilson Dirichlet partition at logs $Y$ by $Z(Y)$. Define the positive conditional ratio
$$
 D_Y(S,B)=\frac{Z(Y+S+B)Z(Y)}{Z(Y+S)Z(Y+B)}.
$$

All four log partitions equal the same determinant constant minus $\tfrac\beta2\|(I-\Pi)c(\,\cdot\,)\|^2$ to uniform $O(\beta^{-3/40})$. The boundary curl $c$ is linear in the log data. Polarization cancels **every** background term, leaving
$$
 \log D_Y(S,B)=-\beta\langle (I-\Pi)c(S),(I-\Pi)c(B)\rangle+O(\beta^{-3/40})
 = k_{\ell,j}\tau\cdot\sigma+O(\beta^{-3/40}).
$$
This works for every admitted background and every admitted frame. The common-exterior conditional law is always the original Wilson specification.

Rotate $B$ to $\operatorname{Ad}_g B$ with independent probability Haar. The **top-only denominator must use the same rotation** for each $g$, since a fixed background generally breaks the one-face rotational symmetry. Let $F(U_\partial)$ be the average of these ratios over $g$ and the eligible boundary frames. Assign $F=1$ on the rare event of no eligible frame. This gives a bounded gauge-invariant function in the original periodic Wilson probability space. Since $0<k_{\ell,j}\le1$, integrating the uniform multiplicative error gives
$$
 \mathbb E_{\rm Wilson}\left|F-
 \frac{\sinh x}{x}\right|
 \le C_{\tau,\sigma}\big(\beta^{-3/40}+m^4\beta^{-10}\big),\qquad
 x=k_{\ell,j}|\tau|\,|\sigma|.
$$
In particular its mean connected excess tends to a strictly positive number for growing $\ell$ at each fixed $j$ and nonzero bounded fixed amplitudes. Its limit is zero for $j\to\infty$ in the allowed window. This extension averages over the actual exterior **after** forming each conditional ratio. It gives an explicitly normalized ultraviolet response on the torus. It still needs shrinking physical time and does not address the fixed-$R$ flowed-loop counterterm.

## Exchanging the normalization and the exterior average

For one fixed relative colour let $A=Z(Y+S)/Z(Y)$ and $B'=Z(Y+B)/Z(Y)$ under the joint law of the original exterior and its selected frame, conditioned on eligibility. Then $Z(Y+S+B)/Z(Y)=D_YAB'$. Positivity and the uniform bound show that normalizing the separately averaged insertions gives
$$
 \frac{\mathbb E[D_YAB']}{\mathbb E[A]\mathbb E[B']}
 = \exp(k_{\ell,j}\tau\cdot\sigma+O(\beta^{-3/40}))
 \left(1+\frac{\operatorname{Cov}(A,B')}{\mathbb E[A]\mathbb E[B']}\right).
$$
Thus a claim about the ratio **after** exterior integration needs a covariance estimate even on the eligible event, and unconditioned unbounded insertion weights also need a tail estimate. The first formula for $F$ required neither.

For an exact counterexample to exchanging the operations in general, take $z$ a real centered Gaussian of variance $k>0$ and choose $a>k$. Use positive weights $Z_z(s,r)=\exp[-a(s^2+r^2)/2+k s r+z(s-r)]$. The conditional ratio equals $e^{ksr}$ at every $z$. Gaussian integration contributes $e^{k(s-r)^2/2}$ and cancels the mixed term exactly. The ratio of the separately integrated weights is one for every $s,r$. Independent copies in three colours give the same cancellation for the orientation-averaged test. This Gaussian control isolates the missing covariance under the full Wilson marginal. [Conditional and compact-block checks](background_controls.py)
