# The full ribbon clears the matched scale on typical Wilson exteriors

Consider the full open ribbon of [the length-uniform estimate](full-ribbon.md), with both rails and **every** rung active. Use the actual four-dimensional periodic $SU(2)$ Wilson law, even periods, $(\log\beta)/V$ bounded, and a ribbon with guard space as in the rectangle proof. Suppose $\beta\to\infty$ and $\log(L+1)=O(\beta)$ for $L$ cells. For exterior data $\xi$ pinning all links outside the strip, and unit rates on its links, there is a constant $c>0$ such that
$$
 \mathbb P\{\operatorname{gap}_{\rm strip}(\xi)\ge c\,e^{-36\beta/7}\}
 \longrightarrow1 .
 \tag{1}
$$
On good exteriors the inequality holds for every square-integrable strip observable. If rates throughout the strip are bounded below by $w_{\min}$ the bound is multiplied by $w_{\min}$. At $L\asymp R\asymp\ell/a$ on the prescribed sequence $\beta/\log R\to11/(3\pi^2)$ the scaled lower bound grows as $R^{2-132/(7\pi^2)+o(1)}$. Its exponent is positive. The shrinking-threshold estimate below improves the exponent to five. This controls a ribbon of fixed physical **length** and width one lattice spacing. The all-state estimate for a four-dimensional physical cube is open.

### Screening across one rung with a large exterior staple

Each interior rung has two incident strip cells and four other plaquettes. The four contribute the unary factor $\exp(\beta b\cdot r)$ with $|b|\le4$, $r$ the rung quaternion. The field $b$ depends only on links exterior to the strip. Group two consecutive cells, leaving the two outer rungs fixed. Conditional on their four private rail links the middle rung integral is
$$
 M_b(u,v)=d_0(\beta|b+u+v|),\qquad |u|=|v|=1 .
$$
Here $u$ is the left endpoint quaternion with the left rails and their orientations absorbed, and $v$ the corresponding right quantity. All the rail unary weights can be integrated independently on the two sides. Thus the actual two-cell kernel is obtained from $M_b$ by a positive integral transformation in each variable separately. A bound on the cross ratio $K(x,y)K(x',y')/[K(x,y')K(x',y)]$ survives such transformations: multiply the two kernels, integrate over four independent dummy variables, apply the bound pointwise and interchange the right dummy variables.

Call the middle rung good if $|b|\ge s_0=15/4$. On the product of the two closed unit balls, $|b+u+v|\ge s_0-2=7/4$. For $A(k)=(\log d_0)'(k)$ the tangential and radial eigenvalues of the Hessian of $\log d_0(\beta|z|)$ are $\beta A(\beta|z|)/|z|$ and $\beta^2 A'(\beta|z|)$. The first is at most $\beta/(s_0-2)$. The second is nonnegative and bounded by a constant for $\beta\ge1$: $A'(k)=\operatorname{Var}_k(\cos t)\le E_k(1-\cos t)^2\le C/k^2$. In the polar integral the last estimate follows by $1-\cos t\le t^2/2$, $1-\cos t\ge 2t^2/\pi^2$, $\sin^2 t\le t^2$, and the lower normalization bound $c e^k k^{-3/2}$ for $k\ge1$. Integrating the mixed derivative over straight chords of length at most two in both unit balls bounds the log cross ratio by
$$
 4\beta/(s_0-2)+C .
$$
Consequently the two-cell transition, even after an arbitrary positive future tilt, has total-variation contraction at most $1-c_1e^{-8\beta/7}$. The same holds backward. This uses the normalized row-ratio inequality of the full-ribbon proof. The positive constant $c_1$ is independent of the rail tilts, of $b$ in the good range, and of the exterior.

### How often good rungs occur in the actual Wilson measure

A bad field $|b|<15/4$ forces $\sum_{p\ {\rm private}}(1-\operatorname{Re}U_p)\ge1/4$ for **every** value of the middle rung, by $4-b\cdot r\ge4-|b|$. The four private faces for different rungs are distinct because each contains exactly one strip link. The [joint Wilson pressure bound](../../../../../pressure.md), equation (3), gives $E\exp(\alpha\beta\sum_{p\in P}(1-\operatorname{Re}U_p))\le C_\alpha^{|P|}$ for any set of distinct faces and any fixed $0<\alpha<1/4$. Here $\operatorname{Re}$ denotes normalized real trace. Therefore the probability that $k$ specified interior rung fields are bad is at most
$$
 (C_\alpha^4 e^{-\alpha\beta/4})^k .
$$
No independence of exteriors or unconditional replacement by a product is used. This probability bounds an event measurable solely from the pinned links. [Chessboard estimates, Fröhlich–Israel–Lieb–Simon](https://www.math.caltech.edu/SimonPapers/93.pdf)

Choose $h$ divisible by four and of size $A e^{8\beta/7}$, with sufficiently large fixed $A$. In each full interval of $h$ cells between successive selected separator rungs, group the cells into pairs. Their $h/2$ middle rungs are distinct and internal. If fewer than $h/4$ are good, at least $h/4$ specified positions from some subset are bad. A union bound over subsets and intervals gives
$$
 \mathbb P(H)\le L\,2^{h/2}(C_\alpha^4 e^{-\alpha\beta/4})^{h/4}
 \le L e^{-c_2\beta h}
$$
for all sufficiently large $\beta$. If there are no full intervals to test, set $H=\varnothing$. On $H^c$ the product of forward contractions across each central interval, with any endpoint conditioning, is bounded by $(1-c_1 e^{-8\beta/7})^{h/4}<1/4$. Reverse contraction obeys the same estimate. The two-colour separator argument from the full-ribbon proof now applies with this shorter $h$. Every single-colour interval, including both end intervals, has at most $6h+1$ active variables. The deterministic splice estimate gives (1) with exponent $4+8/7=36/7$. This also covers strips shorter than the chosen spacing.

### The same proof gives exponent five

A shrinking threshold improves the exponent to **five**. Fix $0<\alpha<1/4$, and choose a constant $K$ so large that $p=C_\alpha^4e^{-\alpha K}<1/64$. Declare a middle rung bad when $|b|<4-K/\beta$. A bad rung forces a private action sum of at least $K/\beta$. The same joint pressure inequality bounds the chance of any $k$ specified bad rungs by $p^k$. For $\beta\ge K$ the argument of the radial Hessian has length at least $2-K/\beta\ge1$, and
$$
 \frac{2\beta}{2-K/\beta}\le\beta+K .
$$
Thus a good two-cell kernel contracts total variation by at most $1-c_K e^{-\beta}$ after either endpoint reweighting, in either direction. Choose $h$ divisible by four of size $A_K e^\beta$. The failure probability for any full interval is bounded by $2^{h/2}p^{h/4}\le e^{-c h}$. The union has probability at most $L e^{-c h}$. On its complement the deterministic length comparison now gives $\operatorname{gap}_{\rm strip}\ge c_K' e^{-5\beta}$. In particular the lower margin at the prescribed slope grows as $R^{2-55/(3\pi^2)+o(1)}$. All constants here are independent of $L$ and the mesh. The fixed threshold above has the faster stated exceptional-probability bound at the price of a larger coupling exponent. [Angular and scaling checks](rung_check.py)

### Averaging the strip exterior

Let $u_e\in[0,1]$ be the cube rates, with the strip inside its core and $u_e\ge w_{\min}>0$. For a function of the strip and the pinned outer-cube exterior satisfying $|f|\le M$, the full equilibrium forms obey
$$
 \|Bf\|_2^2\ \ge\
 c w_{\min} e^{-36\beta/7}
 \left(\langle f,B_{\rm in} f\rangle-M^2(3L+1)\mathbb P(H)\right).
 \tag{2}
$$
On good strip exteriors use (1) before averaging; on the remaining ones use positivity of the squared norm. The missing conditional update energy is at most $M^2$ per link because a scalar bounded in magnitude by $M$ has variance at most $M^2$. Events $H$ are exterior-measurable. All active updates outside the strip fix $f$, so the forms on $f$ use precisely the strip generator. The shrinking-threshold version gives the same inequality with $e^{-5\beta}$ and its own bad set of probability at most $Le^{-c h}$, $h\asymp e^\beta$. This additive error can be compared to an observable's actual energy before making a relative claim. The estimate allows joint functions of all links in the ribbon. It gives no uniform relative bound for a test of unit $L^2$ norm concentrated on exceptionally bad exteriors.

Uniformly over all pinned exteriors the established lower bound is $c e^{-6\beta}$. The four-dimensional physical box and infinite-volume continuum spectrum still require control of more general coupled supports. A direct next test is two adjacent rows of cells with all their links active, where a separator contains multiple collinear rungs whose effective interactions arise after integrating the longitudinal rail shared between the two rows.
