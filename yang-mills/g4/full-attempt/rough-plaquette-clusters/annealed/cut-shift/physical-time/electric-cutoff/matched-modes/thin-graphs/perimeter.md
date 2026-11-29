# The conditional Wilson perimeter factor through second order

Use the isotropic four-dimensional $SU(2)$ Wilson weight $\exp(\beta\sum_p\operatorname{Re}U_p)$ on unit quaternions. Spatial sides tend to infinity in lattice units at finite physical box, with $\beta\to\infty$. Take the vacuum by first sending time to infinity at each regulator. On even periodic spacetime tori require all sides to diverge and $(\log\beta)/V$ bounded. The second-order result below uses this project's manuscript-level [closed-plane pressure estimate](../../pressure.md) and [joint fixed-window Maxwell curvature limit](../local-limit/curvature.md). Z4 independently reviewed the signed reflection step in that limit. [Z4's review](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/36#issuecomment-7256369853)

**Exact integration.** Use a deterministic polygon with the [independent selection](graph.md) of $n$ links. Complete each selected link $e$ by its six staples; let $s_e$ be $\beta$ times the Euclidean length of their quaternion sum. The conditional Wilson density on $e$, translated to its mode $h_e$, is proportional to $\exp(s_e\operatorname{Re}g)$. The null case of zero staple sum can use any mode. Replacing selected links by modes, using inverse modes for backward traversals, gives a word $S$ measurable in the exterior. For spin $l/2$, integer $l\ge1$, set $C_l=l(l+2)$ in the unit-sphere metric, and $\tau_l=\chi_l/(l+1)$. Character orthogonality or the sine formula for $\chi_l$ then gives
$$
 \mathbb E[\tau_l(W)\mid\xi]=A_l\,\tau_l(S),\qquad
 A_l=\prod_{e}a_l(s_e),\quad a_l(s)=I_{l+1}(s)/I_1(s).
$$
Each link has central noise about its mode. Commuting this noise past exterior translations conjugates it by fixed elements and preserves its central law. Thus the conditional distribution of $WS^{-1}$ has scalar Fourier coefficients $A_l$ in each irrep. This conditions on one common exterior for the entire polygon. Integrating individual links in Wilson loops and the perimeter upper bound have classical precedents. [Parisi, Petronzio and Rapuano](https://doi.org/10.1016/0370-2693(83)90930-9) · [Simon and Yaffe](https://doi.org/10.1016/0370-2693(82)90815-2)

**What the local field contributes.** Write $D_e=6\beta-s_e\ge0$. Multiplying each staple into the same actual link gives six incident plaquette words based at its tail, oriented to traverse that link first in the same direction (inverse conventions give the same length). Write $F_i=\sqrt\beta\operatorname{Im}U_{p_i}$ in those signed orientations and $X_i=1-\operatorname{Re}U_{p_i}$. Then
$$
 s_e/\beta=\sqrt{(6-\sum_i X_i)^2+\beta^{-1}|\sum_i F_i|^2},
 \qquad 0\le D_e\le\beta\sum_i X_i .
$$
The pressure bound and Hölder give $\sup\mathbb E e^{cD_e}<\infty$ for some $c>0$. Taylor expansion at six, $\beta X_i=|F_i|^2/2+\beta X_i^2/2$, and joint moment convergence give the local limit
$$
 Y_e=\tfrac12\left(\sum_{i=1}^6|F_i^{\rm M}|^2
                -\tfrac16|\sum_{i=1}^6 F_i^{\rm M}|^2\right)
$$
in distribution and moments. The superscript denotes the signed Maxwell limit. The bad Taylor region has exponentially small probability by the pressure bound on the six actions. The projection onto curls has diagonal $1/2$ per colour. The six signed faces are the coefficients of $d\mathbf1_e$, a curl with squared norm six. Thus the expected two squared terms before the factor $1/6$ are respectively $9$ and $18$ and $\mathbb E Y_e=3$.

Each star quadratic is invariant under conjugating all its faces by the same colour rotation. For a finite set of base sites, first transport each entire star into the common root frame of the fixed-window theorem. This preserves each quadratic exactly and gives their joint moments.

For any diverging straight segment of selected successive links, $\overline D=n^{-1}\sum D_e\to3$ in $L^2$. To see this, divide into consecutive blocks of fixed length $b$, apply the $L^2$ triangle inequality and stationarity, and bound the remainder by $O(b/n)$ using the one-link moment bound. At fixed $b$ the block second moment around three converges to the Maxwell value. The Fourier symbol of its curvature covariance is integrable, so the cross-covariances of two fixed stars tend to zero along the line by Riemann–Lebesgue. Wick's identity gives the same decay for their quadratic observables. The Cesàro variance of the length-$b$ Maxwell average tends to zero. Send $b$ to infinity last. This gives no rate in $n$ or $\beta$. The result also holds for a fixed number of such sides, with a bounded number of links trimmed and lengths tending to infinity.

**Control at almost cancelling staples.** Fix the other links except one private link in a single staple of the star (sides at least five). The variable staple is a Haar translation or inverted translation of that link. The conditional density is at most $C(1+\beta)^{3/2}$ relative to Haar, by the uniform quadratic cap about a one-link maximum. Intersection of a Euclidean ball of radius $r\le1$ with the unit three-sphere has Haar mass at most $C r^3$, uniformly in its center. For $\beta\ge1$, $t\ge0$, this gives $\Pr(s_e<e^{-t})\le C\beta^{-3/2}e^{-3t}$. Also $\Pr(s_e<3\beta)\le C e^{-c\beta}$. Using the geometric mean of these two bounds to integrate powers of $(-\log s_e)_+$ controls every fixed log moment on $s_e<3\beta$ by $C_j e^{-c'\beta}$. The small-argument Bessel series gives $-\log a_l(s)=O_l(1+|\log s|)$ there for $s\le1$; the logarithm stays bounded on $s\ge1$. [Small argument](https://dlmf.nist.gov/10.30)

**Fixed spin and growing perimeter.** In the good region $s_e\ge3\beta$, the fixed-order large-argument expansion gives
$$
 -\log a_l(s)=C_l/(2s)+C_l/(4s^2)+O_l(s^{-3}).
$$
Expanding the reciprocal at $6\beta$, using the exponential moment of $D_e$ and the preceding bound on the bad region, gives in $L^2$, uniformly in $e$,
$$
 -\log a_l(s_e)=\frac{C_l}{12\beta}
       +\frac{C_l(2D_e+1)}{144\beta^2}+O_{L^2,l}(\beta^{-3}).
$$
The triangle inequality for the remainders and the block argument therefore prove
$$
 \frac{\beta^2}{n}\left[-\log A_l-\frac{C_l n}{12\beta}\right]
      \ \longrightarrow\ \frac{7 C_l}{144}\quad\text{in }L^2.
$$
This includes $n$ proportional to $1/a$ on logarithmic refinement. The result is for the random conditional multiplier and an averaged logarithm. Estimating the mean of $A_l\tau_l(S)$ to relative accuracy at physical length would also require the residual word, its dependence on $A_l$, and control of exponential rather than log errors. [NIST large-argument expansion](https://dlmf.nist.gov/10.40)

**Crossover.** When $n/\beta\to\lambda\in(0,\infty)$ the conditional law of $WS^{-1}$ tends in expected uniform density difference to group heat time $\lambda/12$ for generator $\Delta$. For each fixed $l$ the first-order estimate gives $A_l\to e^{-\lambda C_l/12}$ in probability and mean. For the Fourier tail use the Casimir bound in [the graph proof](graph.md). For any sufficiently large fixed $\beta_0$, monotonicity of $(1+x/\beta)^\beta$ for $\beta\ge\beta_0$ dominates the coefficients by $(1+c C_l/\beta_0)^{-\lambda\beta_0/4}$ for all sufficiently large meshes, summable with weights $(l+1)^2$ when $\beta_0$ is large. If $n=o(\beta)$ the fundamental coefficient tends to one, so the relative quaternion tends weakly to the identity (its mean squared chordal distance is $2(1-\mathbb E A_1)$). If $n/\beta\to\infty$, the conditional relative density tends uniformly to Haar for every exterior. Heat time here measures integrated conditional rotations along the line. It is distinct from physical transfer time.
