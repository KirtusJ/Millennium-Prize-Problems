# Boundary integration with the original loop normalization

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.
**Session role:** Director A4. **Actual assistant model:** GPT-6 Astra Pro.
**Status:** Draft analytical interface, internally reviewed.

## 1. The objects that must be compared

A prescribed lateral boundary is an input to a conditional kernel. Integrating that boundary uses an additional probability law. An estimate for the conditional kernel does not, by itself, estimate that law.

Write a reference two-seam disintegration as

$$
\mu(dB,dx_-,dx_+)
 =\mu_B(dB)\,\mu_-(dx_-\mid B)\,\mu_+(dx_+\mid B).
\tag{1}
$$

Here $B$ consists of both complete separating seams. Let $F(x_-,B)$ be real, $|F|\le1$, and let $\Delta Q(x_+,B)=Q_R-Q_{2R}$ be the original thin-loop increment, with $|Q_t|\le1$. The same specified nonzero factor $\kappa$ is used in every comparison below. Define

$$
f_\mu(B)=\mathbb E_\mu[F\mid B],\quad
a_\mu(B)=\frac{\mathbb E_\mu[\Delta Q\mid B]}{|\kappa|},\quad
m_\mu=\frac{\mathbb E_\mu[F\Delta Q]}{|\kappa|}
      =\int f_\mu a_\mu\,d\mu_B.
\tag{2}
$$

The useful reference input is the **normalized conditional second-moment bound**

$$
\int a_\mu^2\,d\mu_B\le H.
\tag{3}
$$

For the aligned two-seam Wilson construction at even lattice side $R/a$, even temporal period and $T\ge7R$, reflection gives (3) with the original separated-pair quantity

$$
H=H(R)=\frac{\operatorname{Cov}_\mu(Q_0,Q_R)}{|\kappa|^2}.
$$

The seams may be placed at $R/2$ and $R/2+T/2$, so $F$ at time zero and the increment at $R,2R$ lie in opposite halves. The squared conditional mean is the reflected increment norm
$[C(R)-2C(2R)+C(3R)]/|\kappa|^2\le H(R)$.
The odd-side shifted-seam variant replaces these lags by $R+a,2R+a,3R+a$ under its stated compatibility assumptions. The present abstract theorem requires only (1)-(3); it does not create a reflection estimate for a different model.

Sources for this actual-law interface are [A4 PR58, graph review](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/18fdb4f9ca89d257a190f554e08d38d0f901660b/yang-mills/joint-refinement/continuum-interface/G4_GRAPH_REVIEW.md) and the G4 source pinned there. This note preserves their finite-period return and original normalization.

The information in $B$ is part of the hypothesis. Enlarging it from the two seams to an entire block skeleton can increase $\|\mathbb E[\Delta Q\mid B]\|_2$; it may even reveal the thin loop itself. The same $H(R)$ bound cannot be carried over merely because the enlarged information is also called a boundary. A likelihood depending on the whole skeleton is not automatically a boundary-only reweighting for these two seams.

## 2. Boundary-only changes can be controlled without an inverse $\kappa$

**Proposition 1.** Suppose $\nu=h(B)\mu$, with $h\ge0$ and $\int h\,d\mu_B=1$, and assume $H<\infty$ and $\chi^2(\nu_B\Vert\mu_B)<\infty$. Thus both conditional half-laws in (1) are unchanged. Then

$$
|m_\nu-m_\mu|
\le \sqrt H\,\sqrt{\chi^2(\nu_B\Vert\mu_B)},\qquad
\chi^2(\nu_B\Vert\mu_B)=\int(h-1)^2\,d\mu_B.
\tag{4}
$$

**Proof.** The difference equals $\int(h-1)f_\mu a_\mu\,d\mu_B$. Since $|f_\mu|\le1$, Cauchy--Schwarz and (3) prove (4). No division by $\kappa$ occurs after the normalized projection has been bounded. $\square$

If $m_\mu\ge d>0$, $\sqrt H\sqrt{\chi^2}<d$ is a sufficient condition for a positive response after this restricted recoupling. A uniform ceiling on $H$ makes a vanishing boundary $\chi^2$ error useful even when $\kappa\to0$. If $H=0$, $a_\mu=0$ almost surely and every absolutely continuous boundary-only reweighting preserves zero response, even without a finite $\chi^2$ assumption.

Equation (4) compares the displayed **raw signed products** with a common original $\kappa$. If one instead subtracts means separately under each law, the resulting centering terms must also be compared. In the physical stationary laws the increment has zero mean. A general seam-dependent reweighting need not preserve stationarity.

The restriction to a boundary-measurable likelihood is substantive. It allows the conditional projection in (3) to remain the same function. An arbitrary perturbation of the interior law does not satisfy Proposition 1.

## 3. A sharp bound from the oscillation of a partition correction

Suppose

$$
h(B)=\frac{e^{r(B)}}{\int e^r\,d\mu_B},\qquad
\operatorname*{ess\,sup}r-\operatorname*{ess\,inf}r\le\omega<\infty.
$$

Then

$$
\chi^2(\nu_B\Vert\mu_B)\le\sinh^2(\omega/2),
\qquad
|m_\nu-m_\mu|\le\sqrt H\,\sinh(\omega/2).
\tag{5}
$$

This is a sharp likelihood bound. To prove it, put $W=e^r\in[u,v]$, $0<u\le v$ and $\bar W=\mathbb EW$. From $(W-u)(v-W)\ge0$,

$$
\operatorname{Var}W\le(v-\bar W)(\bar W-u).
$$

Maximizing the right side divided by $\bar W^2$ over $u\le\bar W\le v$ gives

$$
\frac{\operatorname{Var}W}{\bar W^2}
\le\frac{(v-u)^2}{4uv}
=\sinh^2\!\left(\frac{\log(v/u)}2\right).
$$

Equality holds for a two-point $W$ with
$\mathbb P(W=v)=u/(u+v)$ and $\mathbb P(W=u)=v/(u+v)$.
The mean then equals $2uv/(u+v)$.

Only the **oscillation** of $r$ matters. An arbitrarily large boundary-independent bulk constant disappears when the boundary law is normalized. If $r=\sum_j r_j$, one safe deterministic input is $\operatorname{osc}r\le\sum_j\operatorname{osc}r_j$. Shared seams do not justify replacing this sum by a square-root sum without an additional concentration or cancellation theorem.

## 4. Conditional kernel errors and boundary errors are separate

Suppose a second law also disintegrates into independent halves given the **same** $B$:

$$
\nu(dB,dx_-,dx_+)=\nu_B(dB)\nu_-(dx_-\mid B)\nu_+(dx_+\mid B).
$$

Define $f_\nu,a_\nu$ as in (2), retaining $\kappa$. Assume

$$
\frac{d\nu_B}{d\mu_B}=h\le M,\quad
\chi^2(\nu_B\Vert\mu_B)\le\varepsilon_B^2,\quad
\|f_\nu-f_\mu\|_{L^2(\nu_B)}\le\varepsilon_F,\quad
\|a_\nu-a_\mu\|_{L^1(\nu_B)}\le\varepsilon_A.
$$

Then

$$
\boxed{\;
|m_\nu-m_\mu|
\le \sqrt{MH}\,\varepsilon_F+\varepsilon_A+\sqrt H\,\varepsilon_B.
\;}
\tag{6}
$$

Indeed, add and subtract $f_\nu a_\mu$ and then integrate $f_\mu a_\mu$ against the two marginal laws. The three terms are bounded respectively by Cauchy--Schwarz, $|f_\nu|\le1$, and Proposition 1. The first uses
$\|a_\mu\|_{L^2(\nu_B)}\le\sqrt{MH}$.

If the two halves are not conditionally independent under $\nu$, add

$$
\frac{1}{|\kappa|}
\left|\mathbb E_\nu\operatorname{Cov}_\nu(F,\Delta Q\mid B)\right|.
\tag{7}
$$

A bound on each marginal conditional kernel does not remove (7).

For total variation in the convention
$\|\rho-\sigma\|_{\rm TV}=\sup_E|\rho(E)-\sigma(E)|$, let the entrance and target conditional errors be $\delta_-(B)$ and $\delta_+(B)$. The generic estimates are

$$
|f_\nu-f_\mu|\le2\delta_-,\qquad
|a_\nu-a_\mu|\le\frac{4\delta_+}{|\kappa|}.
\tag{8}
$$

Thus a raw target-kernel TV estimate can lose an inverse $\kappa$. This is a limitation of that estimate, not a theorem that every useful comparison must have $o(\kappa)$ error. Same-law $L^2$ matching of the entrance observable, Proposition 1, or a direct bound on the normalized conditional projection can avoid that loss.

## 5. Where the boundary density comes from

If unnormalized block weights are $w_\mu(B,x)$ and $w_\nu(B,x)$, define
$Z_\rho(B)=\int w_\rho(B,x)\,dx$. With outside weights $u_\rho(B)$, the boundary likelihood has the form

$$
h(B)\propto
\frac{u_\nu(B)}{u_\mu(B)}
\frac{Z_\nu(B)}{Z_\mu(B)}.
\tag{9}
$$

The normalized conditional laws $w_\rho/Z_\rho$ do not determine the ratio in (9): multiplying $w_\nu$ by any positive function of $B$ leaves every normalized conditional kernel unchanged.

Pointwise relative estimates for **unnormalized** kernels can survive integration. For example, if $e^{-\epsilon}w_\mu(B,x)\le w_\nu(B,x)\le e^\epsilon w_\mu(B,x)$ on the entire integration domain, integrating over $x$ preserves that inequality. Such an estimate includes the boundary-dependent minimum energy and determinant, and it is stronger than conditional TV closeness.

A restriction to a good-boundary set needs its own complement estimate under the boundary law actually used in (9). The set's probability under a different Gaussian law is insufficient. For a bad-boundary probability $p$ under the reference law, the bound
$\int_{\rm bad}|f_\mu a_\mu|\,d\mu_B\le\sqrt{Hp}$
follows from (3), but its counterpart under $\nu$ needs control of that law as well.

## 6. Exact question for the four-dimensional block calculation

A two-face Dirichlet comparison can therefore support the original loop response if it supplies all applicable pieces of (6): the shared-boundary law, an entrance matching estimate, and the normalized conditional target estimate. A pointwise unnormalized relative theorem on both good and bad sectors could furnish a different route.

The Gaussian Schur-complement example in the companion note shows that even an exact fixed-boundary Gaussian kernel and a positive prescribed-boundary signal can coexist with a zero integrated signal. It tests a generic inference; it does not assert that the actual Wilson boundary marginal produces that cancellation.

No new scientific program, numerical control, pilot or array was used to derive this note.
