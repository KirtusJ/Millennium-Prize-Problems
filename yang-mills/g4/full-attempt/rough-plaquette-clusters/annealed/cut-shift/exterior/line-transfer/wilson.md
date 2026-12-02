# The first winding cross term on the released periodic lattice

Use the original four-dimensional periodic $SU(2)$ Wilson measure $\mu$ with no prescribed side walls. Keep the local log-additive one-face insertion $G$, the ordered paths of the middle cut, and the original normalizations $c=\mu G$, $\sigma^2=\operatorname{Var}_\mu F$. Use the normalized law $\nu=G\mu/c$. Take even $m=j\ell$, cut $k=m/2$ distinct from the source, even $N,\ell$ and enough time sites to embed the source. Write $s=(N+\ell)/2$. The two colour-vector groups in [the preceding calculation](../winding.md) have roots in columns $x<s$ and $x\ge s$, respectively. In the original observable they have relative colour rotation $\operatorname{Ad}(W_1)$ when the latter is expressed using its reverse shortcut.

**Result.** On $\beta=\Theta(\log N)$, $\ell\to\infty$, $\ell\le\beta^{1/64}$, the contribution $2(\nu-\mu)[A\cdot\operatorname{Ad}(W_1)Y]/\sigma$ tends to zero. Here $A,Y$ include the original $\sqrt\beta$ factor. In fact each of its two normalized expectations separately tends to zero. The signed response therefore equals the sum of the two original group-square responses up to $o(1)$. The first winding cross term cannot cancel a nonvanishing **net shift in those two squares** in this regime. The net shift itself could vanish, the squares could shift in opposite directions, and the shortcut cross term could be nonzero. A positive response on a tube with fixed walls has a different baseline and does not supply the missing lower bound.

## Conditional integration of every link on the line

Set the cut root to spatial position zero. Write $U_x$ for its direction-1 link at $(x,0,0)$ and $P_x=U_0\cdots U_{x-1}$. Condition on every link except these $N$ links. No elementary action plaquette contains two of them: its two parallel direction-1 edges differ in a *transverse* coordinate. This remains true at the periodic seam. Product Haar measure then gives independent conditional Wilson laws, one per $x$. The source does not use a line link on the cut. Even if the cut is the adjacent time slice, an inward temporal plaquette altered by the source can touch a cut direction-1 link only above a changed position with both transverse coordinates strictly inside the face. The source tree is at the source time. Thus the same conditional kernel applies under $\nu$ for every shared exterior with positive weight.

In each column perform the remaining direction-2 and direction-3 transports, omitting only the prefix $P_x$, to obtain $v_x$. We use unscaled vectors in this derivation, so $F=\beta|\sum_x\operatorname{Ad}(P_x)v_x|^2$. Those transverse transports use no $U_i$. Both direction-1 links of every measured $12$ or $13$ plaquette have the same $x$, and at most one is a line link. Its inverse is linear in the four real quaternion coordinates. Consequently $v_x=h_x+D_x U_x$ for exterior-dependent coefficients. Pointwise $|v_x|\le L_x=\sum_{p\ {\rm in\ column}\ x}|q_p|$. For $x<y$ the prefixes cancel exactly and the unscaled pair is
$$
 v_x^\top\operatorname{Ad}(U_x)\operatorname{Ad}(U_{x+1})\cdots
 \operatorname{Ad}(U_{y-1})v_y .
$$
In particular every *strictly interior* link carries only the adjoint. The endpoint moments are $a_x=\mathbb E[\operatorname{Ad}(U_x)^\top v_x\mid{\rm ext}]$ and $b_y=\mathbb E[v_y\mid{\rm ext}]$; neither endpoint is assumed independent of its own plaquettes.

The one-link law on $S^3$ has density proportional to $e^{t\,p\cdot U}$ for a unit pole $p$ and $0\le t\le6\beta$. After left translation by $p^{-1}$ it is invariant under conjugation. Its adjoint first moment is $r(t)\operatorname{Ad}(p)$ with $r=I_3(t)/I_1(t)$. Indeed the scalar multiplier is one third of the expected adjoint character $4\cos^2\theta-1$. In the central law radial Haar is proportional to $\sin^2\theta\,d\theta$; the character integral uses $\sin(3\theta)\sin\theta$, and the Bessel recurrence gives the formula after division by dimension three. The recurrence $I_1-I_3=4I_2/t$ and $I_3/I_2\le1$ imply
$$
 0\le r(t)\le \frac{t}{4+t}\le\kappa=\frac{6\beta}{4+6\beta}<1.
$$
For the ratio bound, differentiate $t^{-2}I_2(t)$ in its integral representation over $[-1,1]$ with weight $e^{tz}(1-z^2)^{3/2}$: $I_3/I_2$ is the tilted mean of $z$. Use continuity at $t=0$. The two endpoint norms are at most $L_x,L_y$, so the absolute conditional *mean* of the pair is bounded by $L_xL_y\kappa^{y-x-1}$. This is an estimate for an expectation. Individual configurations can have large interference. [Modified Bessel recurrences](https://dlmf.nist.gov/10.29) · [Integral representations](https://dlmf.nist.gov/10.32) · [Sublattice averaging](https://arxiv.org/abs/hep-lat/0108014)

## Pairs on opposite sides of the split

Let $D_N$ denote the one-dimensional symmetric band projection and $u=D_N\mathbf1_{[0,\ell-1]}$. Its convolution kernel is a sum of two finite geometric progressions divided by $N$. It has $\ell^1$ norm at most $C\log(2N)$, is bounded by $C/\ell$ at every point, and is $O(1/N)$ at circular distance comparable to $N$ from zero. More generally $|u(x)|\le C\min(1,\ell/(1+d_x))$, where $d_x$ is circular distance to the source interval. The two transverse factors are the band-filtered sine profile and its forward difference. Before filtering their $\ell^1$ norms are $O(\ell)$ and $O(1)$, respectively. The source carries the prefactor $2/\ell$. Separability therefore gives
$$
 L_x\le C\log^2(2N)|u(x)|,\qquad
 \sum_x L_x\le C\ell\log^3(2N).
$$
These estimates include the sharp edges of the frequency band.

For $x<s\le y$ with $y-x\ge N/4$, use the two total masses and the exponential contraction. For $y-x<N/4$ both columns have $d_x,d_y$ comparable to $N$ when $N/\ell$ is sufficiently large. There are at most $d$ crossing pairs of length $d$. Summing $\sum_{d\ge1}d\kappa^{d-1}=(1-\kappa)^{-2}$ bounds the absolute mean of the full scaled cross term, uniformly in the common exterior, by
$$
 C\beta\ell^2\left[
 \frac{(1+\beta)^2\log^4(2N)}{N^2}
 +\log^6(2N)\kappa^{\lfloor N/4\rfloor-1}\right].
$$
Both the baseline and the changed exterior averages inherit this bound. The [four-link variance estimate](../../wilson.md) gives $\sigma\ge c_0\beta(1+\beta)^{-16}\ell^{-4}$ under the original periodic law. Division yields the stated conclusion along logarithmic refinement. No Haar-independence assumption on a completed loop, rare-exterior bound, or change of standardization is involved.

## Replacing the winding paths in the surviving squared groups

There is a stronger localization in the first coordinate. Write $R=\lceil(1+\beta)^{48}\rceil$; eventually $\ell\ll R\ll N$. Keep $x<\ell+R$ in the low group and $x\ge N-R$ in the high group. In the latter group use the reverse first segment for *every* summand. Its common left rotation cancels in its own square. Keep both other direction segments as originally specified and take the **sum of the two squares**, omitting their mutual cross. Call this observable $F_R$. Then
$$
 (\nu F-\mu F)/\sigma=(\nu F_R-\mu F_R)/\sigma+o(1).
$$
Indeed for any selected subset $S$ of a group its vector has conditional squared norm in expectation at most $C\beta(1+\beta)\sum_{x\in S}L_x^2$ by the pair bound and $2L_xL_y\le L_x^2+L_y^2$. For all columns the sum of squared weights here is $O(\ell\log^4(2N))$, and on $d_x\ge R$ it is $O(\ell^2\log^4(2N)/R)$. In either law, dropping the tail from a group square costs at most its second moment plus twice the product of the retained and dropped root-mean-square norms. After division by $\sigma$ the error is bounded by
$$
 C(1+\beta)^{17}\log^4(2N)
       [\ell^6/R+\ell^{11/2}/\sqrt R].
$$
The chosen $R$ makes this vanish. Endpoints at distance $R$ may be assigned on either side with the same estimate. This replacement eliminates first-direction wraps in the remaining observable; other spatial paths and the full periodic law are retained. Along fixed-physical-scale logarithmic refinement the physical first-segment length bound $a(R+\ell)$ tends to zero. The unresolved problem is the signed shift of these two shortened group squares.

The [finite calculation](integrate.py) uses the two endpoint moments and the directed product above for the prescribed and shortcut orderings. The two orders cut the circle at different positions, which is why the same decay estimate need not apply to the shortcut cross term. [Checks](line_checks.py)
