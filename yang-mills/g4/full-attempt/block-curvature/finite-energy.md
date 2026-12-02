# What can be deleted from a finite-energy Wilson state at fixed physical time?

Use the vacuum ground-state representation, time spacing $a$, single-link projections and \(\gamma_\beta\) in the [short-time comparison](temporal-innovation.md). The following statements concern the actual interacting Hamiltonian at each finite regulator. They control the transfer and its coupling between retained and removed degrees of freedom.

**All states on one missing link.** For $t>0$,
$$
 \| e^{-tH}(I-E_e)\|^2 \le \frac{a}{\exp(1)\,t\,\gamma_\beta}.
 \tag{2}
$$
To see this, sandwich the form inequality $\gamma_\beta(I-E_e)\preceq I-e^{-2aH}$ between two $e^{-tH}$. The norm of the resulting left-hand operator is $\gamma_\beta\|e^{-tH}(I-E_e)\|^2$ by idempotence. On the right $(1-e^{-2aE})e^{-2tE}\le2aE e^{-2tE}\le a/(\exp(1)t)$. No commutation of the projection with the Hamiltonian is used. Both the fine-to-coarse matrix element in operator norm and the error of replacing the transfer by $E_e e^{-tH}E_e$ are consequently small, the latter bounded by twice the square root in (2). At the specified bare slope this error is summable on dyadic refinements at fixed physical time. This projection uses the vacuum marginal at that same cutoff. Comparing it with a different cutoff's Wilson action or a prescribed blocked edge map still requires a separate argument.

**Up to five jointly omitted links in a momentum sector.** Let $J$ be a set of at most five spatial links, no two belonging to the same spatial plaquette, and let $Q_J=I-\mathbb E_\pi[\,\cdot\mid U_{\notin J}]$. This is now the *entire* conditional complement for those links, allowing arbitrary joint dependence. Fix $E_*<\infty$. Uniformly in any one spatial momentum sector, including the rest sector, and any unit $f$ in that sector with physical energies in $[0,E_*]$,
$$
 \|Q_J f\|^2 \longrightarrow 0
$$
as $a\to0$, $\beta/\log(1/a)\to 11/(3\pi^2)$ on cubic spatial boxes with the volume bound below. For general superpositions of momenta, the same conclusion holds for the mean of these squared norms over spatial translates of $J$. The placements can vary with cutoff. The constants use the cardinality and the plaquette incidences. Here is a proof retaining the influence of exceptional configurations.

Write $h_e$ for the dimensionless sum of the four spatial staples, so the spatial tilt is $\beta h_e$. Put $h_0=39/10$. Good retained configurations satisfy $|h_e|\ge h_0$ for every $e\in J$. Because of the incidence condition all four staples for each $e$ depend only on retained links. Given also the time neighbors and the temporal transports, the missing links have product densities. For any tilt vector $w=\beta h_e+t$, $|t|\le2\beta$, the deficit at the fixed direction $n=h_e/|h_e|$ satisfies
$$
 |w|-w\cdot n\ \le\ \frac{2\beta}{|h_e|}.
$$
Indeed put $H=\beta |h_e|$, $R=2\beta$, $u=t\cdot n$. Maximize $\sqrt{H^2+2Hu+R^2}-H-u$ over $[-R,R]$. Its maximum is $R^2/(2H)$ when $H\ge R/2$ (the zero-coupling case is immediate). The product of angular balls of radius $(1+6\beta)^{-1}$ around the $n$'s is common to every hidden component. For $k=|J|\ge1$ the pairwise common mass on good exteriors is at least
$$
 d_k=\left[\frac{8}{3\pi^3\exp(1)}(1+6\beta)^{-3}e^{-2\beta/h_0}\right]^k .
$$
The same variance proof as for one link now controls $\|\mathbf1_{\rm good}Q_J f\|^2$ by $(2+d_k)(1-e^{-2aE_*})/d_k$. This tends to zero: even at $k=5$ the exponent $2k[11/(3\pi^2)]/h_0$ is strictly less than one. The constants can converge slowly. The proof keeps the possibly correlated hidden orientations in the mixture.

**A uniform bound on roughness in normalized low-energy states.** Small vacuum probability of an event cannot by itself control its probability under $|f|^2\pi$. Instead use the actual transfer kernel. Write $V_s=N^3$, and normalize the transfer exactly with probability Haar and plaquette weights $\exp[-\beta(1-\operatorname{ReTr}U_p/2)]$. Its pointwise kernel satisfies $0\le T(U,V)\le\exp[-\beta S_{\rm sp}(U)/2]$. For $\beta\ge2$ its top eigenvalue obeys $\lambda_0\ge\exp[-C V_s(1+\log\beta)]$ uniformly in $N$: the Rayleigh quotient of the constant Haar-normalized function is a lower bound, and restricting all spatial and temporal links in that one integral to a ball of radius $\beta^{-1/2}$ gives the estimate. For $\psi=\Omega f$ with energy cutoff $E_*$, write $\psi=T v$ with $\|v\|_2\le e^{aE_*}/\lambda_0$ by spectral calculus on the indicated band. Integration against probability Haar and Cauchy–Schwarz give
$$
 |\psi(U)|^2 \le \exp[2aE_*+2C V_s(1+\log\beta)-\beta S_{\rm sp}(U)] .
$$
Integrating the tail bound for $S_{\rm sp}$ above $[2aE_*+2C V_s(1+\log\beta)]/\beta$ yields
$$
 \frac{\mathbb E_{|\psi|^2} S_{\rm sp}}{V_s}
 \le \frac{2C(1+\log\beta)}{\beta}+\frac{2aE_*+1}{\beta V_s}.
$$
This holds for every normalized vector in the energy band, including superpositions, without a vacuum-occupation bound. It controls *average spatial action per site*. If a link fails the good condition, the sum of its four incident spatial actions is $4-U_e\cdot h_e\ge4-|h_e|>4-h_0$, independently of its value. Incidence counting bounds the mean bad probability over the translates of $J$ by a fixed multiple of $k\mathbb E_{|\psi|^2}S_{\rm sp}/[(4-h_0)V_s]$. In a definite momentum sector $|\psi|^2$ is translation invariant, and this applies to each fixed placement of $J$. Finally $\mathbf1_{\rm bad}$ is measurable in the retained variables, so $\|\mathbf1_{\rm bad} Q_J f\|^2\le\|\mathbf1_{\rm bad} f\|^2$. This proves the claim in both versions.

Writing $\Pi_{p,E_*}$ for the joint momentum and energy projection also gives $\|\Pi_{p,E_*}Q_J\|\to0$ by adjunction, uniformly in $p$. Splitting the semigroup at a fixed $E_*$ and then sending $E_*\to\infty$ gives $\|\Pi_p e^{-tH}Q_J\|\to0$ at each $t>0$. One cannot sum the squared bounds over all momenta without controlling multiplicity. A local full-complement estimate for five links is stronger than a five-term single-coordinate sum, but it still leaves the growing simultaneous fine block and the change of vacuum measure between cutoff levels open. The exceptional-set rate from this proof, $O(\log\beta/\beta)$ for fixed $k$, is insufficient by itself for a summable dyadic comparison.
