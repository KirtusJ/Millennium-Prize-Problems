# Nonlinear single-plaquette functions at every fixed spin cutoff

The [four-link argument](plaquette-sector.md) extends to sums $F=\sum_p g_p(U_p)$ over all overlapping elementary faces in the four-dimensional cube. Each $g_p$ may be a different real linear combination of the nontrivial $SU(2)$ characters of spins at most $d/2$, for a fixed positive integer $d$. Constants may also be added. At every pinned exterior,
$$
 \|BF\|^2\ge c_d u_0(1+6\beta)^{-8-4d}\,
                 \langle F,B_{\rm in}F\rangle .
 \tag{1}
$$
Here $c_d>0$ depends only on $d$. In particular this space includes additive sums of powers of the individual plaquette traces up to degree $d$, with arbitrary exterior-dependent coefficients. For every fixed $d$ the estimate clears inverse-square scaling throughout logarithmic refinement. Cross-plaquette products are outside the stated space.

### A localized polynomial estimate on the three-sphere

For any restriction $P$ of a degree-at-most-$d$ real polynomial to $S^3$ and a linear tilt $\nu(dU)\propto e^{\kappa n\cdot U}dU$ of probability Haar, one has uniformly in the unit vector $n$ and $\kappa\ge0$
$$
 \int P^2\,d\nu\ \ge\ c_d'(1+\kappa)^{-2d}\int P^2\,dU .
$$
Rotate $n$ to the first coordinate axis and use stereographic coordinates $U(z)=(1-|z|^2,2z)/(1+|z|^2)$ on $\mathbb R^3$. The polynomial $A(z)=(1+|z|^2)^dP(U(z))$ has degree at most $2d$. If $a_\alpha$ are its monomial coefficients, $\sup_{S^3}|P|^2\le C_d\sum_\alpha a_\alpha^2$ by the rational representation, including the point at infinity by continuity. On $|z|\le r=(1+\kappa)^{-1/2}$, the Haar Jacobian is bounded below and the tilted density relative to Haar is at least $c r^{-3}$. Indeed $1-n\cdot U(z)\le2r^2$, and $d_0(\kappa)\le C e^\kappa(1+\kappa)^{-3/2}$ by the sphere integral. The polynomial Gram matrix on the unit three-ball is positive definite. Scaling $z=r y$ yields
$$
 \int_{|z|\le r} A(z)^2\,dz \ \ge\
 c_d'' r^3\sum_\alpha a_\alpha^2 r^{2|\alpha|}
 \ \ge\ c_d''r^{4d+3}\sum_\alpha a_\alpha^2 .
$$
The stereographic denominator is at most $2^d$ there. Combining these inequalities proves the comparison, including for polynomials vanishing to high order at the mode.

### The local score at higher spin

Discard constants and normalize each nonzero character coefficient vector at a face to Euclidean norm one, keeping its original length $t_p$. Characters of spin $j$ are polynomials of degree $2j$ in the real part of the unit quaternion, by the $SU(2)$ character recursion. Lie derivatives preserve polynomial degree. For the holonomy $H$ of one face write its four mixed derivatives by inserting the four generators into the four factors. At a fixed configuration the varied holonomy is a product of four generator exponentials at the common basepoint followed by $H$, with each basis rotated or signed by an orthogonal matrix. The squared tensor norm $J(g,H)$ therefore equals the sum of squared ordered fourfold Lie derivatives of $g$ at $H$ in the fixed $i,j,k$ basis. This description is pointwise and requires no independence of the base changes.

The Haar integral of $J(g,H)$ is bounded below uniformly over the normalized coefficient sphere. Indeed if it vanishes all the fourth derivatives vanish by continuity. In particular along any of the three one-parameter generator subgroups the fourth derivative vanishes identically, so the restriction is a periodic polynomial of degree at most three and hence constant along that subgroup. The three directions span every tangent space. The function is constant on $SU(2)$, which contradicts normalization and linear independence with the trivial character. Compactness and continuity supply the strictly positive minimum.

Condition on all but one active link of the face. Its holonomy under this conditional law is a linear tilt of Haar with $\kappa\le6\beta$ by translations and inversion. Apply the sphere comparison to each component of the fourth derivative tensor in the fixed basis. This gives $E[J(g,H)]\ge c_d'(1+6\beta)^{-2d}$ uniformly on the outer fibre. The adjoint probe built from $g$ has sup norm at most $C_d(1+6\beta)^4$, since all derivatives up to order eight and all values are bounded on this fixed finite-dimensional coefficient sphere. The missing-edge property, Gram sparsity, and signed score pairing of the [fundamental proof](plaquette-sector.md) carry over because the integrated single-link term still cannot contain an elementary four-cycle. Squaring the lower pairing and bounding the interior energy by $C_d\sum_p t_p^2\sum_{e\in I\cap p}u_e$ prove (1).

Quantification is for each fixed $d$ before refinement. There also exists a sufficiently slowly diverging cutoff $d(R)$ by diagonal selection along a given logarithmic trajectory. This argument estimates no useful growth rate for it. Even the union of these additive spaces omits general gauge-invariant functions coupling different faces.
