# The information cost of a Wilson vacuum under straight-link refinement

Let $\nu_f$ be the zero-temperature spatial slice law of the four-dimensional, finite-volume Wilson vacuum on an even periodic spatial cube of side $N\ge4$. The bare coupling tends to infinity; constants below are independent of $N$. Take a fixed compact connected simple group $G$ of dimension $d$ and a fixed faithful finite-dimensional unitary action representation $R$. Let $\mu_f$ be product Haar, $B$ the map retaining the products of each pair of straight links along the coarse cubic skeleton and $\mu_c=B_*\mu_f$ coarse product Haar. Put $\nu_B=B_*\nu_f$. The relative density
$$
 w_*(x)=\frac{d\nu_f/d\mu_f(x)}{(d\nu_B/d\mu_c)(Bx)}
$$
is the density of the physical vacuum **inside** the fibres, with $\mathbb E_{\mu_f}(w_*\mid B)=1$. All quantities are defined at finite spatial cutoff. They are invariant under the appropriate site-gauge action.

**Result.** With $r=14(N/2)^3=7N^3/4$, uniformly in $N$ as $\beta\to\infty$,
$$
 \frac{1}{r}D\!\left(\nu_f\,\middle\|\,\frac{d\nu_B}{d\mu_c}(B\cdot)\,\mu_f\right)
     =\frac d2\log\beta+O(1+\log\log\beta),
 \qquad
 \frac1r\log\|w_*\|_\infty=\frac d2\log\beta+O(1+\log\log\beta).
 \tag{1}
$$
In particular a bare Haar interpolation, or any interpolation below the leading cost specified below, loses the true fine vacuum and cannot give a small operator error in the [fixed-time refinement comparison](../refinement.md). The entropy in (1) measures information discarded by this particular decimation. It is classical relative entropy of spatial-link laws. Its divergence does not determine an energy gap.

### Plaquette control in the actual zero-temperature law

Write $X(g)=1-\operatorname{ReTr}R(g)/\dim R=\|I-R(g)\|_F^2/(2\dim R)$. On a spatial side $N$ and periodic time $K\ge4$, put $V=N^3K$ and $Z=\int e^{-\beta\sum_p X_p}\,d\mu$ with normalized spacetime product Haar. Restrict every link to an identity ball of radius $c/\sqrt\beta$ in a fixed smooth invariant metric. Its Haar mass is at least $c_G\beta^{-d/2}$ for $\beta\ge1$ after adjusting constants. Each plaquette there has action at most $C_G/\beta$ by the representation norm and triangle inequality. There are $4V$ links and $6V$ plaquettes. Consequently $-\log Z\le CV(1+\log\beta)$. Nonnegativity of the relative entropy of the Wilson law against Haar gives $\beta\mathbb E\sum_p X_p\le-\log Z$. Spatial translations and cubic permutations make all spatial plaquette means equal, and their count is $3V$. At each fixed $N,\beta$, send even $K\to\infty$ using the positive finite-volume transfer with simple vacuum. We obtain
$$
 \mathbb E_{\nu_f} X_p\le D_\beta=C(1+\log\beta)/\beta
$$
for every spatial plaquette. We use the resulting estimate at large $\beta$ where $D_\beta<1$. This elementary pressure bound is sufficient. Existing weak-coupling free-energy and plaquette estimates provide related context with their own domains and normalizations. [Chatterjee](https://arxiv.org/abs/1602.01222) · [Faria da Veiga and O'Carroll](https://www.sciencedirect.com/science/article/pii/S0034487725000357) · [Wilson transfer](https://doi.org/10.1007/BF01614090)

### Recovering all new independent cycles under reference Haar

Subdivide the three coarse axes successively. At a stage with $V_0$ old vertices, split each positive axial link into $A_x,D_x$ with old product $C_x=A_xD_x$. For each of the two transverse directions $j$ and each old vertex there is one new edge $V_{x,j}$ at the middle axial layer. Write $W_{x,j}$ for the old transverse edge at the lower layer. Retain the loop
$$
 Y_{x,j}=A_x\,V_{x,j}\,A_{x+j}^{-1}\,W_{x,j}^{-1}.
$$
All variables are positively oriented except the displayed inverses. Given the old links and all $A$, each $Y$ is a left/right translate of its own new $V$. Conversely $D_x=A_x^{-1}C_x$ and $V_{x,j}=A_x^{-1}Y_{x,j}W_{x,j}A_{x+j}$. Product Haar is preserved by this invertible change. The $A$ and $Y$ are independent Haar conditional on the old raw links. Iterating gives exactly $r=2(1+2+4)(N/2)^3$ new independent Haar loop coordinates, independent of $B$. The other $(1+2+4)(N/2)^3$ coordinates are frames at the newly inserted vertices. The loop count equals the difference of the cycle ranks $|E|-|V|+1$ of the connected graphs.

In final fine units, each displayed loop bounds a rectangle of area one or two: the split axial half has final length one and a transverse edge has final length one or two. The ordered product of at most two suitably conjugated elementary holonomies has this rectangle's holonomy, up to a basepoint conjugation. Unitary invariance and the triangle inequality give $X(Y)\le l\sum_{p\subset Y}X_p$ for area $l\le2$. Thus each of the $r$ means is at most $4D_\beta$ in the physical vacuum. The $Y$ need not be independent there. [Subdivision and gauge checks](subdivision.py)

### Entropy lower bound and loss of the undressed vacuum

For $t\ge1$, $z(t)=\int e^{-tX(g)}\,dg\le C t^{-d/2}$. Indeed faithfulness gives a unique zero of $X$ at the identity, with positive definite quadratic part, and away from a neighbourhood of that point $X$ has a positive minimum. Under the reference law with the **exact** coarse marginal and Haar fibres, the $r$ loops are independent Haar. The entropy variational inequality tested on $-t\sum X(Y)$ therefore gives
$$
 D\ge-4rtD_\beta-r\log z(t)
   \ge r[(d/2)\log(1/D_\beta)-C']
$$
on taking $t=1/D_\beta$. The variational inequality follows directly by making the exponential tilt a probability density and using nonnegative relative entropy against that density.

More generally let $J_w f=\sqrt{w}\,f\circ B$ where $w\ge0$, $\mathbb E_{\mu_f}(w\mid B)=1$, and $M=\|w\|_\infty$. Take $F=\{r^{-1}\sum X(Y)\le\eta\}$, $0<\eta<1$. Markov gives $\nu_f(F^c)\le4D_\beta/\eta$. Under the unweighted lift of *any* unit coarse vector, exponential Markov at $t=1/\eta$ gives $\Pr(F)\le[eC\eta^{d/2}]^r$. Weighting the lift by $w$ costs at most $M$. Splitting the Hilbert inner product across $F$ and $F^c$ yields
$$
 \|J_w^*\Omega_f\|\le
 \sqrt{M[eC\eta^{d/2}]^r}+\sqrt{4D_\beta/\eta}.
$$
If $\limsup \log M/[r\log\beta]<d/2$, choose $\eta=D_\beta^\alpha$ with $0<\alpha<1$ and $(d/2)\alpha$ above that limsup. Both terms tend to zero. Thus for *any* coarse contraction $C_c$ and any lag $k\ge1$ the actual vacuum-normalized Wilson transfer obeys
$$
 \|U_f^k-J_w C_c J_w^*\|\ge 1-\|J_w^*\Omega_f\|^2\ \longrightarrow\ 1
 \quad\text{as a lower bound}.
$$
Testing the quadratic form on the true unit vacuum gives the inequality. This obstruction also persists on global low-spin compressions that approximate $U_f$ and its vacuum in norm as in [the electric-spin estimate](wilson.md). The conclusion is about the proposed amplitude comparison. It is compatible with a positive physical gap.

### Matching upper bound for the true conditional law

Condition one raw fine spacetime link on all others at finite $K$. Its density is proportional to $e^{\beta\psi(g)}$, where $\psi$ is the sum of six normalized real staple traces. The Hessian of $\psi$ in a fixed invariant metric is uniformly bounded in every exterior. At any maximum its gradient vanishes; integration on a ball of radius $c/\sqrt{1+\beta}$ there shows that the conditional density is bounded above by $M_0=C_G(1+\beta)^{d/2}$. Averaging over unobserved links preserves domination by $M_0$ times Haar. This bound passes to the zero-temperature marginal: test the domination against nonnegative continuous functions of the other links and of the varied link, take weak limits on the compact lattice, then use disintegration. It also holds for a single retained link of any intermediate spatial stage given the other retained links. The retained links are products on disjoint chains of microscopic links. Vary one pivot in the chain while fixing the remaining microscopic links: the chain product is a Haar translate of the pivot, and all other retained links are fixed.

At one subdivision, condition on the old stage and use the gauge transformations supported on the inserted vertices. All $Y$ and all old links are fixed. Each $A_x$ is independently right-translated. The resulting conditional law of all the $A$ given old links and $Y$ is therefore product Haar. Given the old links, $A$ and any earlier $Y$ in a chosen order, the next $Y$ has density at most $M_0$ relative to Haar. It is a translate of a distinct middle transverse edge whose value did not enter those conditionings; use the previous single-edge bound and average over the unspecified links. This bounds the joint density of the $2V_0$ new $Y$ by $M_0^{2V_0}$. The independent Haar frames add no factor. Applying the chain rule for conditional laws over the three subdivisions yields $w_*\le M_0^r$ almost everywhere. Finally $D=\mathbb E_{\nu_f}\log w_*\le\log\|w_*\|_\infty$. Together with the lower bound this proves (1).

The matched choice $w_*$ sends the square root of the *fine vacuum's coarse marginal* to $\Omega_f$ exactly. In fact for any specified coarse vacuum density $p_c$, the largest possible overlap of its lifted square root with $\Omega_f$ is $\int\sqrt{p_c\,d\nu_B/d\mu_c}\,d\mu_c$, attained by $w_*$. Conditional Cauchy–Schwarz proves the upper bound and equality. Agreement of that coarse marginal with the independently defined coarse Wilson vacuum, and decay on the complement of this matched vacuum, remain separate physical estimates.
