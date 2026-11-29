# The side-ten trial at fixed temporal coupling

Fix $b=3.493705679$ in the temporal bonds. Let $s$ be the spatial plaquette coupling. For the original twice-averaged squared-shape difference $g$ and every $0\le s\le1/14000$,
$$
 \|g\|_\nu^2-\|g-L_\nu g/128\|_\nu^2
 -2\,\mathbb E_\nu J_X(\nabla g)/128^2 >5\times10^{-6}.
$$
The field, coefficient and Haar metric are those of the side-ten matched experiment. Its isotropic spatial coupling is $s=b$, outside this interval. The earlier isotropic result for $s=b\le1/3$ and the matched $1/1024$ result use a different comparison. [Isotropic bounds and exact Haar moments](../vacuum-moments/README.md)

At $s=0$, $h$ and $\Omega$ are constant for all $b$. Let $B_0=\mathbb E_0|\nabla g|^2=623575/25165824$ and $A_0=\|\Delta g\|_0^2$ in product Haar. The exact ratio is $A_0/B_0=37961852/623575$. In the aligned lift each outgoing link has density $k_b$ and the links are conditionally independent. Thus the raw score charge satisfies $\mathbb E J_X(\nabla g)=b r_1 B_0$. Ordinary Haar descent at $1/128$ gives the exact fractional reduction $30418337/46472704$, independent of $b$. [Haar contraction](../vacuum-moments/moment-hierarchy.md)

For $s>0$ let $D=\max_e\operatorname{osc}_e\log h$, varying just the indicated spatial link in the positive eigenfunction equation. Iterate that equation $m$ times. Drop the four face weights containing $e$ at each of the $m-1$ intermediate slices. This changes the positive integral by factors between $\exp(\pm4(m-1)s)$. In the modified integral the intermediate $e$ path separates, producing $k_b^{*m}(x_e,y_e)$. The other paths can have arbitrary interactions. They enter a positive terminal message with log oscillation in $y_e$ bounded by $8s+D$, since only $e^{sV}h$ on the terminal slice still depends on $y_e$. With $d_m$ as in the [convolution bound](column-proof.md),
$$
 D\le 8(m-1)s+d_m(8s+D).
$$
For clarity, the bare map $F\mapsto\log K_b^m e^F$ contracts oscillation by $d_m$ whenever $d_m<1$. Interpolate from $0$ to $F$. The derivative is the expectation of $F$ under the commonly tilted rows, whose TV distance is at most $d_m$ because their untilted kernel lies between $1-d_m$ and $1+d_m$. This explains the coefficient of the endpoint oscillation. At $m=6$ the rational Bessel estimate gives $D<55s$ for $s>0$.

A one-step derivative of $\log h$ on link $e$ is a mean of $b v_e\cdot Y_e$ for unit tangent $v_e$. The bare mean vanishes. The terminal tilt after the other coordinates are integrated has log oscillation at most $8s+D$. The expectation difference is at most $2b\tanh((8s+D)/4)$. Therefore $\|\nabla_e\log p\|\le4s+4b\tanh((8s+D)/4)\le(4+63b)s$, with $p=e^{sV}h^2$ up to its constant. This calculation uses $\exp(b x\cdot y)$ per temporal bond.

Put $n=156$ for the active link count. Their marginal density relative to Haar has ratio at most $e^H$ with $H=n(8s+2D)$, by telescoping the coordinate oscillations. The two nonnegative moments of $\Delta g$ and $|\nabla g|$ therefore satisfy $\|\Delta g\|_\nu/\sqrt{B_\nu}\le e^{H/2}\sqrt{A_0/B_0}$, and $B_\nu\ge e^{-H}B_0$. For the entire marginal drift, Cauchy–Schwarz gives
$$
 \frac{\|L_\nu g\|_\nu}{\sqrt{B_\nu}}
 \le e^{H/2}\sqrt{A_0/B_0}+\sqrt n\,(4+63b)s .
$$
At fixed full $X$ the marginal of the same $n$ outgoing links relative to their product bare bond law has ratio at most $e^{H_t}$, $H_t=n(8s+D)$. Subtract the zero bare mean of the tangent mark before bounding the true variance by its second moment. This gives $\mathbb E_\nu J_X(\nabla g)\le e^{H_t}b r_1 B_\nu$.

At the stated upper endpoint the rational checks give $\|L_\nu g\|^2/B_\nu+2\mathbb E J_X(\nabla g)/B_\nu<241.933$ and $B_\nu>0.0066533$. All bounds used are monotone in $s$. Expanding the residual with $\langle g,L_\nu g\rangle=B_\nu$ proves the gain, including the temporal charge. The endpoint and the analytic bounds were selected as a sufficient parameter range. No estimate here interpolates across the unresolved interval up to the matched spatial coupling. [Rational replay](certificates.py) · [Computed enclosures](certificates.json)
