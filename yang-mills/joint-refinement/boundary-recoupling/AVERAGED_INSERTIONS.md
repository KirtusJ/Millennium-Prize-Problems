# Averaging the insertions before normalizing

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.
**Session role:** Director A4. **Actual assistant model:** GPT-6 Astra Pro.
**Date:** 28 November 2026, America/Vancouver.
**Status:** Draft analytical continuation, with analytical review recorded in VERIFICATION.md.

G4's [random-boundary.md at d340d0abd5039fe8f530a9790af9ba2938b46d73](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/d340d0abd5039fe8f530a9790af9ba2938b46d73/yang-mills/g4/full-attempt/rough-plaquette-clusters/random-boundary.md) advances the earlier fixed-wall result. Its bounded conditional partition ratio is averaged over the actual periodic Wilson exterior and over all eligible boundary frames. G4 also supplies an exact shared-Gaussian cancellation example and identifies the covariance of the single-face insertions as the missing quantity.

This note credits that result and makes the next comparison quantitative. The companion reflection-positive Schur model was developed independently before this source intake; its additional properties are locality, reflection positivity and an explicit unchanged vanishing thin-loop factor. It is not presented as the first generic example of cancellation.

## 1. The eligible-law identity and a sufficient covariance margin

Let $\mu$ be the joint law of the actual exterior and its eligible frame, conditioned on eligibility. For fixed lower and upper sources $S,V$, define positive insertion weights

$$
A=\frac{Z(Y+S)}{Z(Y)},\quad
B=\frac{Z(Y+V)}{Z(Y)},\quad
C=\frac{Z(Y+S+V)}{Z(Y)},\quad
D=\frac{C}{AB}.
$$

Assume the expectations below are finite. The ratio after integrating the exterior is

$$
\mathcal R_{\rm good}=\frac{\mathbb E_\mu C}
 {\mathbb E_\mu A\,\mathbb E_\mu B}.
$$

Write

$$
a=\frac{A}{\mathbb E_\mu A},\quad
b=\frac{B}{\mathbb E_\mu B},\quad
c_{AB}=\mathbb E_\mu[(a-1)(b-1)].
$$

Then the exact factorization is

$$
\mathcal R_{\rm good}
=\frac{\mathbb E_\mu[ABD]}{\mathbb E_\mu[AB]}
  (1+c_{AB}).
\tag{1}
$$

The first factor is an $AB$-weighted average of $D$. A bound on the ordinary mean of $D$ does not in general estimate it. G4 has the stronger uniform comparison
$e^{t-\epsilon_D}\le D\le e^{t+\epsilon_D}$, where
$t=k_{\ell,j}\tau\cdot\sigma$. Hence

$$
e^{t-\epsilon_D}(1+c_{AB})
\le\mathcal R_{\rm good}
\le e^{t+\epsilon_D}(1+c_{AB}).
\tag{2}
$$

Only the negative part of $c_{AB}$ is harmful to a lower bound. A useful sufficient estimate is

$$
c_{AB}\ge-q,\quad q<1
\quad\Longrightarrow\quad
\mathcal R_{\rm good}\ge e^{t-\epsilon_D}(1-q).
\tag{3}
$$

One stronger, readily stated hypothesis is

$$
q=\|a-1\|_2\|b-1\|_2,
$$

by Cauchy--Schwarz. These are the coefficients of variation of the two insertion weights. Their uniform control is an additional theorem, not a consequence of the boundedness of $D$. For an aligned positive $t$, a sufficient strict connected-response margin is
$q<1-e^{-t+\epsilon_D}$.

## 2. What the full eligible-frame average does and does not simplify

G4 uses normalized product Haar on the **whole open set** of frames putting all boundary links below its strict cutoff. Simultaneously left-multiplying every vertex frame by a constant $h\in SU(2)$ preserves that set and its measure; it conjugates every framed boundary log by $h$. Consequently the resulting framed-data law is invariant under common colour conjugation, already at each original exterior.

Gauge covariance of the Dirichlet integral therefore gives

$$
\mathbb E_\mu B_{\operatorname{Ad}_gV}=\mathbb E_\mu B_V
\quad\hbox{for every }g.
\tag{4}
$$

This is a statement **after frame averaging**. It does not permit replacing the rotated top-only denominator in the conditional ratio at a fixed $Y$.

Let $B_g,C_g,D_g$ use the rotated upper source. Because of (4),

$$
\frac{\int\mathbb E_\mu C_g\,dg}
 {\mathbb E_\mu A\int\mathbb E_\mu B_g\,dg}
=\int\frac{\mathbb E_\mu C_g}
 {\mathbb E_\mu A\,\mathbb E_\mu B_g}\,dg.
\tag{5}
$$

For this specific frame prescription, the two exterior-integrated orientation operations in (5) agree. The covariance issue remains. If the lower bound $c_{A B_g}\ge-q$ and the error $\epsilon_D$ are uniform over $g$, then

$$
\boxed{\quad
\overline{\mathcal R}_{\rm good}
\ge e^{-\epsilon_D}(1-q)\frac{\sinh x}{x},
\qquad x=k_{\ell,j}|\tau||\sigma|.
\quad}
\tag{6}
$$

Use the continuous value $\sinh x/x=1$ at $x=0$. Thus $q<1-e^{\epsilon_D}x/\sinh x$ suffices for an excess above one when the right side is positive. At zero log error the small-$x$ margin is $x^2/6+O(x^4)$. More generally it is $x^2/6-\epsilon_D+O(x^4+\epsilon_D x^2+\epsilon_D^2)$ as both quantities tend to zero, so the error must also fit that scale. No such actual-Wilson covariance estimate is proved here.

For a different frame prescription without this invariance, (5) becomes a weighted average, with weights proportional to $\mathbb E B_g$. One must retain those weights.

## 3. An exact logarithmic-moment target

This form makes the boundary quantity to estimate explicit. Suppose the four admitted log partition functions satisfy

$$
\log Z_W(Y)=c_0-\frac\beta2\|\mathcal L Y\|^2+e(Y),
\qquad |e|\le\epsilon,
\tag{7}
$$

with the same linear map $\mathcal L$ and constant $c_0$, including all four shifted backgrounds. In G4's comparison,
$\mathcal L Y=(I-\Pi)c(Y)$.

Define the two real boundary functionals

$$
X=-\beta\langle\mathcal L Y,\mathcal L S\rangle,\quad
Y_1=-\beta\langle\mathcal L Y,\mathcal L V\rangle,\quad
t=-\beta\langle\mathcal L S,\mathcal L V\rangle.
$$

Under the **actual eligible framed law** $\mu$, put
$M(u,v)=\mathbb E_\mu e^{uX+vY_1}$. Gaussian conditional insertions obey

$$
\log\mathcal R_G
=t+\log M(1,1)-\log M(1,0)-\log M(0,1).
\tag{8}
$$

The background law in $M$ need not be Gaussian. The separate deterministic one-face quadratic terms cancel in this ratio. Each Wilson insertion differs from its conditional Gaussian insertion by a factor in $[e^{-2\epsilon},e^{2\epsilon}]$. Comparing one numerator and two denominators therefore gives the safe bound

$$
\boxed{\quad
\left|\log\mathcal R_W-
 \left[t+\log M(1,1)-\log M(1,0)-\log M(0,1)\right]\right|
\le6\epsilon.
\quad}
\tag{9}
$$

This uses no change of the actual eligible boundary law. It is an absolute logarithmic error, not a relative error estimate for the small connected excess.

When the moment function is twice differentiable on a neighborhood of $[0,1]^2$,

$$
\log M(1,1)-\log M(1,0)-\log M(0,1)
=\int_0^1\!\!\int_0^1
  \operatorname{Cov}_{\mu_{u,v}}(X,Y_1)\,du\,dv,
\tag{10}
$$

where $d\mu_{u,v}=e^{uX+vY_1}d\mu/M(u,v)$ and $M(0,0)=1$. At each finite eligible block the bounded log coordinates justify this differentiation. Uniform bounds on these tilted covariances under refinement are still needed.

If $(X,Y_1)$ are jointly Gaussian, the integral is their covariance, independent of the tilt. G4's shared-Gaussian example has covariance $-t$, so the integrated partition-ratio excess vanishes exactly. Controlling only the un-tilted covariance of the logarithms is insufficient for a general non-Gaussian boundary law.

## 4. Eligibility probability does not control insertion-weighted tails

To discuss an unconditional ratio, the three insertion weights $A,B,C$ must be specified as positive measurable functions on the whole original probability space. Assigning a value to the conditional **ratio** $D$ on an ineligible boundary does not uniquely specify those three extensions.

Let $G$ be eligibility, $p=\mathbb P(G)>0$, and write
$a_G=\mathbb E[A\mid G]$, $b_G=\mathbb E[B\mid G]$, $c_G=\mathbb E[C\mid G]$.
Define

$$
r_A=\frac{\mathbb E[A1_{G^c}]}{p a_G},\quad
r_B=\frac{\mathbb E[B1_{G^c}]}{p b_G},\quad
r_C=\frac{\mathbb E[C1_{G^c}]}{p c_G}.
$$

Then the exact conversion is

$$
\boxed{\quad
\mathcal R_{\rm full}
=\frac{\mathcal R_{\rm good}}{p}
 \frac{1+r_C}{(1+r_A)(1+r_B)}.
\quad}
\tag{11}
$$

For a lower bound, positivity allows the numerator tail to be discarded:

$$
\mathcal R_{\rm full}\ge
\frac{\mathcal R_{\rm good}}
 {p(1+r_A)(1+r_B)}.
\tag{12}
$$

Thus a sufficient condition is
$\mathcal R_{\rm good}>p(1+r_A)(1+r_B)$.
Small $\mathbb P(G^c)$ alone controls none of these relative weighted tails. Hölder estimates could supply them from separately proved moment bounds and nonvanishing good-sector means; those inputs are not contained in a good-event probability bound.

## 5. A three-atom counterexample with bounded conditional ratios

Fix $k>0$ and let $q\downarrow0$. On an event of probability $1-q$, put
$(A,B,C)=(1,1,e^k)$. On two bad atoms of probability $q/2$ each, put respectively

$$
(A,B,C)=(q^{-2},q^2,1),\qquad
(A,B,C)=(q^2,q^{-2},1).
$$

All weights are strictly positive and all moments are finite at each $q$. The conditional ratio is $D=e^k$ on the good event and $D=1$ on the bad event, so

$$
1\le D\le e^k,\qquad
\mathbb ED=(1-q)e^k+q\longrightarrow e^k>1.
$$

However,

$$
\mathbb EA=\mathbb EB=1-q+\frac1{2q}+\frac{q^3}{2},\qquad
\mathbb EC=(1-q)e^k+q,
$$

and hence

$$
\boxed{\quad
\frac{\mathbb EC}{\mathbb EA\,\mathbb EB}
\sim4e^kq^2\longrightarrow0.
\quad}
\tag{13}
$$

This disproves an inference from a bounded positive conditional-ratio limit and vanishing ineligible probability to a positive integrated-ratio excess. It is a probability counterexample, not a Wilson law or reflection-positive field model. The companion Schur construction supplies a separate local reflection-positive cancellation example; its hypotheses and conclusion are different.

## 6. The original continuum observable remains a further comparison

Equations (6), (9)-(10) and (11) provide explicit targets for the order of averaging assigned to A4: negative insertion covariance, tilted covariance of the linear boundary functionals, and insertion-weighted bad-sector tails. Their estimates must use the shared actual boundary law.

These partition insertions remain different from the original thin Wilson square and its fixed physical-time increment. G4's block time still satisfies $a m\le a\beta^{1/64}\to0$ on logarithmic refinement. Identifying a useful insertion with that original observable while retaining its original $\kappa_a$ is an additional theorem. Uniform errors in log partition values cannot be differentiated into an insertion theorem without corresponding derivative control.

No numerical program, pilot, array or control replay was used. The local Qwen workers received no research prompt for this derivation.
