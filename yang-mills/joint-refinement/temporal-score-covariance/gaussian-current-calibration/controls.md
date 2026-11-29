# Exact controls: quadratic equality and two strict quartic losses

**Author:** Kirtus Justus, with ChatGPT research assistance. These are analytic controls of the specified Gaussian current family. They are not Wilson simulations.

## 1. A mixed quadratic needs a solenoidal correction

Let x and y be distinct standard Gaussian color triplets, with oscillator factors p and q, and let

$$
F=\frac{x\cdot y}{\sqrt3}.
$$

Then $\|F\|=1$, $SF=pqF$, and the unweighted Poisson-gradient field is

$$
V_x=\frac{y}{2\sqrt3},\qquad
V_y=\frac{x}{2\sqrt3}.
$$

All fields of the form

$$
V_x=\frac{a\,y}{\sqrt3},\qquad
V_y=\frac{(1-a)x}{\sqrt3}
$$

have BV = F. The difference from the gradient has zero divergence. The [global minimization theorem](spectrum.md) makes the optimizer

$$
a_*=\frac{q(1-p^2)}{(p+q)(1-pq)}.
\tag{1}
$$

The corresponding current is the unrestricted optimal endpoint difference, and its excess cost is

$$
m_{\rm raw}(F)=m_{\rm cond}(F)=\frac{pq}{1-pq}.
\tag{2}
$$

For the rational choice $p=1/2,\ q=1/3$, the two field weights are $c_x=5/9$ and $c_y=5/16$. Hence

$$
a_*=\frac9{25},\quad 1-a_*=\frac{16}{25},\qquad
m_{\rm raw}(F)=\frac15,
$$

$$
\text{gradient cost}=\frac14\left(\frac59+\frac5{16}\right)
=\frac{125}{576},\qquad
\text{gain}=\frac{49}{2880}.
\tag{3}
$$

The optimizer is equivariant but is not a gradient, because the two cross-block derivatives are different. The theorem establishes optimality among all divergence-feasible fields; the rational calculation merely illustrates it.

## 2. A cubic invariant and a comparison that must not be transferred

Take three independent color triplets with the same q. Their normalized determinant

$$
F_3=\frac{\det(x_1,x_2,x_3)}{\sqrt6}
$$

is a unit SO(3) invariant in the third Hermite chaos. It is removed by an O(3) quotient, so replacing the complete SO(3) orbit by Gram entries would remove this control.

The exact raw multiplier gives

$$
m_{\rm raw}(F_3)=\frac{q^2}{3(1-q)},\qquad
\langle F_3,S(I-S)^{-1}F_3\rangle
=\frac{q^3}{1-q^3}.
$$

At q = 1/3 these are $1/18$ and $1/26$, with a strict difference $2/117$.

This establishes a raw-family restriction cost. It does not by itself establish a strict conditioned restriction cost: conditioning can lower the raw cost, and an upper comparison cannot transfer a positive lower gap. The next control proves the conditioned statement separately.

## 3. The radial fourth-chaos source

Use one color vector $x\in\mathbb R^3$, one $0<q<1$, and put $s=|x|^2$. Define

$$
F_4(x)=\frac{s^2-10s+15}{\sqrt{120}},\qquad
V_4(x)=\frac{(s-5)x}{\sqrt{120}}.
\tag{4}
$$

The chi-square moments are

$$
\mathbb Es=3,\quad
\mathbb Es^2=15,\quad
\mathbb Es^3=105,\quad
\mathbb Es^4=945.
$$

They give $\mathbb EF_4=0$ and $\mathbb EF_4^2=1$. The number operator gives $LF_4=4F_4$, and $SF_4=q^4F_4$.

Direct Gaussian divergence gives

$$
B[(s-5)x]=s^2-10s+15,
$$

so $BV_4=F_4$.

### The field is unique in the admissible equivariant class

An SO(3)-equivariant measurable vector field on one nonzero vector has the form $u(r)e_r$, since the stabilizer rotations force its value to be parallel to x. The difference of two feasible fields is a weakly divergence-free radial field.

Away from r = 0, the weighted divergence equation is

$$
\frac{d}{dr}\left(r^2e^{-r^2/2}u(r)\right)=0.
$$

Thus its only possible form is

$$
u(r)=c\,e^{r^2/2}r^{-2}.
\tag{5}
$$

Its Gaussian L² norm is proportional to
$c^2\int_0^\infty e^{r^2/2}r^{-2}\,dr$, which diverges at both zero and infinity unless c = 0. The weak equation allows no nonzero L² field supported just at the origin. Therefore $V_4$ is the unique feasible equivariant field in the full divergence domain.

This is why the following current calculation evaluates the optimized conditioned cost rather than only a trial-field upper bound. If extra vector modes were added, this uniqueness argument would no longer be the same problem.

## 4. Conditioning lowers this cost strictly

For endpoint radii $s=|X|^2$, $t=|Y|^2$, the raw current of (4) is

$$
j_{V_4}(X,Y)
=F_4(X)-F_4(Y)
+\frac{q^2}{(1-q^2)\sqrt{120}}
\big[s(s-5)-t(t-5)\big]
-\frac{q(s-t)}{(1-q^2)\sqrt{120}}X\cdot Y.
\tag{6}
$$

At fixed endpoints in the auxiliary conditional rotation construction, the relative orientation has density proportional to
$\exp[qX\cdot(gY)/(1-q^2)]$ with respect to Haar measure. For $s,t>0$, $X\cdot(gY)$ has strictly positive conditional variance. The coefficient of that quantity in (6) is nonzero whenever $s\ne t$.

Both conditions hold on a set of positive joint measure. The exact conditional-variance loss for the whole current is therefore strictly positive. Since there is only one feasible equivariant field,

$$
m_{\rm cond}(F_4)<m_{\rm raw}(F_4).
\tag{7}
$$

The exact raw Hermite multiplier is

$$
m_{\rm raw}(F_4)
=\frac{q^2+q^4}{4(1-q^2)}.
\tag{8}
$$

No quadrature of the orbit kernel is needed to prove (7).

## 5. The conditioned current still exceeds the optimal physical flow

The unrestricted optimal flow is

$$
j_*=\frac{F_4(X)-F_4(Y)}{1-q^4}.
$$

At $X=0$ and $|Y|^2=5$, both field values in (4) vanish. The score contractions vanish as well, so the conditioned current satisfies

$$
\bar j_{V_4}(0,Y)=\frac{25}{\sqrt{120}},
\qquad
j_*(0,Y)=\frac{25}{\sqrt{120}(1-q^4)}.
\tag{9}
$$

Their difference is nonzero for every q in (0,1). This point alone has zero Gaussian measure, but both currents are continuous and the conditioned Gaussian endpoint density is smooth and strictly positive. The difference consequently remains nonzero on an open neighborhood of positive measure. Therefore

$$
\frac12\|\bar j_{V_4}-j_*\|_{L^2(\bar r)}^2>0.
$$

The orthogonal current decomposition, together with uniqueness of $V_4$, now proves

$$
m_{\rm cond}(F_4)>
\frac{q^4}{1-q^4}.
\tag{10}
$$

Combining the two independent strict arguments gives

$$
\boxed{
\frac{q^4}{1-q^4}
<
m_{\rm cond}(F_4)
<
\frac{q^2+q^4}{4(1-q^2)}.
}
\tag{11}
$$

The total raw restriction cost is

$$
\frac{q^2+q^4}{4(1-q^2)}-\frac{q^4}{1-q^4}
=\frac{q^2(1-q^2)}{4(1+q^2)}>0.
$$

At q = 1/3,

$$
\frac1{80}<m_{\rm cond}(F_4)<\frac5{144},
\qquad
\frac5{144}-\frac1{80}=\frac1{45}.
$$

The middle value has not been numerically evaluated or given an elementary closed form here. The strict interval and its interpretation are analytic results.

## 6. What the finite arithmetic checks cover

The accompanying [exact-arithmetic script](controls.py) and [recorded result](controls.results.json) check five stipulated rational Hermite blocks, the weighted divergence constraints, weighted stationarity and source-normalized objective identities, quadratic equality, and the explicit cubic/quartic arithmetic. One bounded execution passed 31 checks. The script's heterogeneous quadratic fixture uses factors 1/3 and 2/3; the separate 1/2 and 1/3 example in §1 was checked analytically in the integration review.

They do not prove completeness of the Hermite basis, graph-domain density, compactness, the infinite source supremum, the positive-measure argument in §5, or any Wilson estimate. Those claims are supported by the analytic proofs and scoped internal reviews. No stochastic sampling or current-orbit quadrature was performed.
