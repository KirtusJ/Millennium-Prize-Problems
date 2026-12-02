# Constants for a Wilson cube

The weighted comparison can be evaluated without enumerating a large cube. Put $c=2/(R+1)$ and $n_j=R-2j$ for $j\ge0$, $n_j>0$. The weight is $c$ times the number of nested integer cubes containing a tail. Hence
$$
 W_1=c\sum_j n_j^4,\qquad W_2=c^2\sum_j(2j+1)n_j^4 .
$$
For a displacement having $s$ nonzero coordinates, each of magnitude one, the translation loss is
$$
 D_s=c^2\sum_j[n_j^4-n_j^{4-s}(n_j-1)^s] .
$$
Nested cubes of distinct sizes still contain the translated smaller cube, since their nearest walls differ by at least one. This leaves only same-size intersections in the loss.

For one link and each transverse direction, the two adjacent plaquettes give one neighbour with equal tail, four with one-coordinate tail displacement and one with two-coordinate displacement. The loss $18D_R$ in the [box comparison](boxes.md) and [exceptional-wall version](walls.md) can therefore be replaced by $12D_1+3D_2$. As $R\to\infty$, $W_1/R^4\to1/5$, $W_2/R^4\to1/15$, $D_1/R^2\to1/2$ and $D_2/R^2\to1$. A strict $\liminf R^2\gamma_R>45$ is sufficient in (2) of the box note. This number belongs to this weight and counting proof. It need not be optimal. It makes the outstanding finite-physical-box question quantitative.

At strong bare coupling the pinned weighted gap satisfies $\gamma_R\ge 2(1-18\tanh\beta)/(R+1)$ by its minimum weight. At $\beta=0.04$, $R=128$, the sharpened inequality gives an actual global auxiliary gap above $0.00493$, and (1) of the box note then gives a positive volume-uniform physical gap. The direct strong-coupling proof has the larger numerical bound. At weak coupling the [ultraviolet trial](ultraviolet.md) forces $\inf_{\rm walls}\gamma_R\le(12D_1+3D_2+C_f W_2/w^2)/W_1$ when both windows embed in the torus: combine its global rate upper bound with the local lower comparison. Thus for $R\to\infty$ with $R=o(w)$, the scaled local gap cannot exceed this test's limiting threshold 45 by a fixed positive margin. A physical-size cube $R\sim\ell/a$ is outside that obstruction. [Exact rational counts and finite-matrix checks](box_check.py)
