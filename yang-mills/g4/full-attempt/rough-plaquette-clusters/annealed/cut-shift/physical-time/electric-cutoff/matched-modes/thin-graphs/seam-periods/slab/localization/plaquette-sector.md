# An exterior-uniform core estimate for all signed plaquette traces in a four-cube

Let $C$ be a four-dimensional $SU(2)$ Wilson cube of active links in a periodic torus, with the other links pinned. Take nondegenerate even periods at least six and large enough for the cube as in the [box test](threshold.md). Let $I$ be a set of core links with rates $u_e\ge u_0>0$, separated from the pins by at least one full plaquette layer so that every face meeting $I$ has all four links active. Write $B=\sum_{e\in C}u_eQ_e$, $B_{\rm in}=\sum_{e\in I}u_eQ_e$, and $W_p=\operatorname{Re}\operatorname{Tr}U_p/2$. Choose one representative per unoriented elementary plaquette. For every pinned exterior, every real coefficient array on the whole torus, and $F=\sum_p b_p W_p$, one has
$$
 \boxed{\displaystyle
 \|BF\|^2\ \ge\
 \frac{400\,u_0}{6\cdot456\cdot(81\cdot52)^2(1+6\beta)^8}
 \,\langle F,B_{\rm in}F\rangle .}
 \tag{1}
$$
The coefficients may depend on the pinned exterior. The estimate holds before and after exterior averaging whenever the forms are finite. It includes all momenta, orientations, overlapping plaquettes and signed sums extending over an entire physical cube. For $R\sim\ell/a$ and $\beta=O(\log R)$ its constant times $R^2$ tends to infinity. This establishes the [interior form estimate](core.md) for this growing linear space of Wilson curvature observables. The remaining all-state question includes nonlinear functions and extended networks. [Wilson plaquette action](https://doi.org/10.1103/PhysRevD.10.2445) · [Earlier mixed-score construction](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/25)

### Why the four derivatives isolate one face

For an active link $e$, all six plaquettes containing $e$ are cycles consisting of $e$ and a three-edge return path. After removing $e$ their union is six length-three paths between the endpoints of $e$, with pairwise disjoint interiors. The periods ensure that these vertices do not collide. This graph has girth six, so contains no complete four-edge plaquette. The single-link integral $E_e W_p$ for $p\ni e$ depends only on these remaining star edges, regardless of the pinned exterior. Thus for **every** elementary face $q$, at least one of its four links is absent from the dependence of $E_e W_p$. The distinct face monomials $W_p$ also omit at least one link of $q$ when $p\ne q$.

Fix a face $q$ meeting $I$. For each of its four links use one of the three left Haar derivative generators $i,j,k$ of the unit quaternions, acting on that link alone. Write $D_{\mathbf a}$ for the product of four such derivatives, $\mathbf a\in\{1,2,3\}^4$. They commute on different links and are internal to the conditional fibre. Rates and coefficients are fixed on that fibre. Expanding $BF$ and applying the support observation gives the pointwise identity
$$
 D_{\mathbf a}(BF)=b_q a_q D_{\mathbf a}W_q,\qquad
 a_q=\sum_{e\in q\cap C}u_e .
$$
In particular no independence approximation for neighboring updates appears here.

At each configuration the sum over the 81 generator choices has the exact value
$$
 J_q=\sum_{\mathbf a}|D_{\mathbf a}W_q|^2=20+W_q^2 .
$$
Inserting a generator in an inverse-oriented factor gives a signed orthogonal change of its imaginary quaternion basis. Moving each insertion to the common basepoint by conjugation makes four such basis changes. The squared tensor norm is invariant under these separate changes. It can therefore be evaluated with each frame equal to $i,j,k$. Modulo sign the 81 products give identity 21 times and each imaginary basis direction 20 times, by the four-step walk on the Klein four-group with steps the three nonidentities. Taking the squared real part after multiplication by $U_q$ gives the displayed formula.

### An adjoint test with bounded overlap

Use the positive Wilson density $\rho$ on the pinned fibre with respect to product Haar. Put
$$
 H_q=\sum_{\mathbf a} \rho^{-1}D_{\mathbf a}(\rho\,D_{\mathbf a}W_q).
$$
Four integrations by parts give $\langle G,H_q\rangle=\sum_{\mathbf a}E[(D_{\mathbf a}G)(D_{\mathbf a}W_q)]$ for smooth real $G$. The even number of derivatives fixes the sign. In particular $H_q$ has mean zero and $\langle BF,H_q\rangle=b_q a_q E[J_q]$.

For any nonempty subset of the four distinct derivatives, the corresponding derivative of $\log\rho$ is bounded by $6\beta$, by the six faces around the first varied edge. Derivatives of the once-differentiated factors in $D_{\mathbf a}W_q$ are bounded by one, since each insertion or repeated insertion has unit quaternion norm. Leibniz and the partition formula for derivatives of the exponential give
$$
 \|H_q\|_\infty\le K_\beta=81\cdot52(1+6\beta)^4 .
$$
Here $52=\sum_{j=0}^4{4\choose j}{\rm Bell}(j)$. The expression for $H_q$ depends only on links in the union of the closed stars of the four edges of $q$. Whenever this union for $p$ omits any edge of $q$, integration by parts gives $\langle H_p,H_q\rangle=0$. For fixed $q$, at most $4\cdot19\cdot6=456$ faces $p$ can even have a closed star meeting an edge of $q$: pick that edge, a cofacial or equal link, and an incident plaquette. The absolute row-sum bound on this Gram matrix yields
$$
 \Big\|\sum_q c_q H_q\Big\|^2\le456 K_\beta^2\sum_q |c_q|^2 .
$$
Duality, the exact pairing, and $J_q\ge20$ give $\|BF\|^2\ge400(456 K_\beta^2)^{-1}\sum_{q\ \rm meeting\ I} b_q^2a_q^2$.

Finally $\|Q_eF\|^2\le 6\sum_{p\ni e}b_p^2$ by Cauchy–Schwarz on the at most six affected terms and $\|Q_eW_p\|^2\le1$. Each face meeting $I$ satisfies $a_q^2\ge u_0\sum_{e\in q\cap I}u_e$. This proves (1). No probability cutoff on the pins is needed. The [geometry and score check](plaquette_check.py) tests the missing-edge identity, quaternion count and signed coefficient extraction on overlapping faces.

**Interpretation.** The denominator of (1) is interior update energy. It is different from the full variance of $F$. A small component of $F$ near zero energy can coexist with the lower bound on the ratio of its second to first stochastic spectral moments. Consequently (1) alone neither bounds the unfiltered susceptibility nor controls the physical transfer spectrum. The typical-ribbon theorem covers arbitrary joint nonlinear tests on a thinner support; it and (1) address different parts of the all-state problem.
