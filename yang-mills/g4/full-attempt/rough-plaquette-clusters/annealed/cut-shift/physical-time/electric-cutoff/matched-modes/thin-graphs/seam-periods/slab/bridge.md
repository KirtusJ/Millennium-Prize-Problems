# A three-interval Wilson bridge test without a volume prefactor

Fix the ordinary periodic physical Wilson transfer $T$, a time interval $t=ha$, and $K=T^h$. It has a smooth positive separately gauge-invariant kernel with respect to spatial product Haar. Let $u,v$ be arbitrary fixed endpoint slices three intervals apart. The two interior slices $x,y$ have density proportional to $K(u,x)K(x,y)K(y,v)$. Let $c$ be the supremum over $u,v$ of their maximal correlation: optimize the absolute covariance over centered functions of $x$ and $y$ separately with unit variance in this pinned law. The following one-time criterion controls the complete physical transfer in a finite spatial box:
$$
 0<c<\tfrac12\quad\Longrightarrow\quad
 \Delta\ge t^{-1}\operatorname{arcosh}(1/(2c)).
$$
A common strict margin at fixed $t$ would give a common positive finite-box energy. Independent fields tensorize the test by taking the maximum of the factors. The previous [thermal information criterion](../information.md) adds information for independent factors. Both properties follow from the respective normalized operators. [Lüscher](https://doi.org/10.1007/BF01614090) · [Witsenhausen](https://doi.org/10.1137/0128010)

**Heat bath on a time ring.** Use $n\ge5$ equal intervals with weight proportional to $\prod_i K(x_i,x_{i+1})$. In the real $L^2$ of this law let $Q_i=I-E_i$, where $E_i$ integrates $x_i$ conditionally on the other slices. The expectation is the exact Wilson bridge with both neighbouring complete slices pinned. Nonadjacent projections commute. With all but a neighbouring pair pinned, the two conditional expectations are projections onto functions of $x$ and of $y$. Outside constants their cross norm is the maximal correlation. To see the quadratic-form bound, decompose the two projection ranges into principal-angle blocks: a nontrivial singular value $s$ of the centered conditional-expectation operator gives eigenvalues $1\pm s$ for $Q_i+Q_{i+1}$, and common range/kernel pieces give only $0,1,2$. This also follows directly from the block Gram matrix of the two isometric inclusions of centered one-variable functions. The compact normalized pair kernel has an ordinary singular decomposition at fixed endpoints. Thus
$$
 Q_iQ_{i+1}+Q_{i+1}Q_i\ \succeq\ -c(Q_i+Q_{i+1}),\qquad
 G_n^2\succeq (1-2c)G_n,\quad G_n=\sum_i Q_i .
$$
Unpinning is integration over the exterior. Intersections of all the kernels consist only of constants by strict positivity of the joint density relative to product Haar. So the spectral gap of this auxiliary heat-bath generator is at least $1-2c$ on every time ring.

**Extract the physical energy.** At fixed spatial regulator let the time ring tend to infinity. For any fixed finite strings of slices the limit is the vacuum Markov chain, with invariant law $\Omega^2dx$ and transition $K(x,y)\Omega(y)/(\lambda_0^h\Omega(x))$. This follows from compact transfer and the simple positive vacuum. Put $r=(\lambda_1/\lambda_0)^h$ and use a centered unit physical eigenfunction $f=\psi_1/\Omega$. It is bounded in the fixed box. Test the Poincaré inequality for $G_n$ on a sum of $k$ consecutive copies of $f$. First take $n\to\infty$ at fixed $k$. Each term of the Dirichlet form is at most the mean square error of predicting its $f$ by $r(f_{\rm left}+f_{\rm right})/(1+r^2)$. That error is $(1-r^2)/(1+r^2)$ by the vacuum covariances $r^{|i-j|}$. All $k$ terms have this bound even at the ends of the sum because both neighbours are observed by the heat bath. The variance per term tends to $(1+r)/(1-r)$ as $k\to\infty$. Consequently
$$
 1-2c\le (1-r)^2/(1+r^2),\qquad r/(1+r^2)\le c .
$$
This proves the criterion, including the rank-one implication when $c=0$. The proof uses all states in the Gauss-projected periodic sector. No finite-time estimate of the ground-state occupation is required.

**A longer pinned window.** If the ordinary heat bath of $m$ consecutive interior slices with arbitrary two endpoint values has conditional gap at least $\gamma_m>1/m$, put $G_j^{(m)}=\sum_{i=j}^{j+m-1}Q_i$. For $n>2m$ we have
$$
 m\gamma_m G_n\preceq\sum_j (G_j^{(m)})^2\preceq (m-1)G_n^2+G_n .
$$
The adjacent anticommutators have identical coefficient $m-1$ in the upper comparison. More distant anticommutators are positive. In the physical extraction replace $1-2c$ by $g=(m\gamma_m-1)/(m-1)$. This is a conditional-expectation application of the finite-size gap method. Stronger thresholds for quantum spin chains have additional hypotheses. [Gosset–Mozgunov](https://arxiv.org/abs/1512.00088)

**Calibration.** For a real massive oscillator the Mehler kernel gives the interior pair precision matrix with diagonal $2\omega\coth(\omega t)$ and off-diagonal $-\omega/\sinh(\omega t)$. Endpoints change only the two means. Hermite expansion makes maximal correlation the absolute Gaussian correlation, $1/(2\cosh(\omega t))$. The bound returns the exact gap $\omega$ for every $t>0$. Products of any number of independent real oscillators return the smallest frequency even when the total thermal vacuum probability tends to zero. The binary transfer $K(x,y)=1+rxy$ on uniform signs gives $c=r/(1+r^2)$ at every endpoint pair, by taking the determinant of its two-by-two pinned table and dividing by the geometric mean of its row and column totals.

**Nonabelian Wilson ring at fixed physical scale.** In the [periodic physical ring](../ring.md) normalize out the vacuum eigenvalue, so $K=\sum_i q_i\chi_i\otimes\chi_i$ with $q_0=1$ and $q_i=(I_{i+1}(\beta)/I_1(\beta))^{Lh}$. For fixed endpoints the standardized pair kernel acting on Haar $L^2$ is $M_1 K M_2$, where $M_1(x)^2=K(u,x)/K^2(x,v)$ and $M_2(y)^2=K(y,v)/K^2(u,y)$. The square in a denominator is operator composition. The top singular value is one and the next is the desired correlation. Subtract the rank-one term $M_1(\chi_0\otimes\chi_0)M_2$. With $\eta_2=\sum_{j>0}(1+j)^2q_j^2<1$ we get the endpoint-uniform bound
$$
 c\le \frac{\left(\sum_{k\ge0}(2k+1)q_{2k}\right)\sum_{i>0}q_i}{1-\eta_2}.
$$
Indeed $K^2\ge1-\eta_2$, and $\int K(u,x)\chi_i(x)^2dx=\sum_{k=0}^i q_{2k}\chi_{2k}(u)$ by the $SU(2)$ character product. Apply the triangle inequality to the remaining rank-one norms. Under $aL\to\ell$, $\beta=4/(g^2a^2)$, $ha\to t$, the sums converge with their indicated polynomial weights by the prior single-link majorant. At $g^2\ell=1,\ t=4$, $q_i\to e^{-i(i+2)/2}$ and this bound is less than $0.323$. Keeping $i\le6$ and bounding subsequent terms by a geometric series gives the strict inequality. Hence sufficiently fine rings pass the threshold even for arbitrarily many independent copies. As $t\to\infty$ the bound is $e^{-3g^2\ell t/8}(1+o(1))$, so the inferred rate tends to the circle's first flux energy. A uniform bound for the interacting four-dimensional pinned pair is still open.
