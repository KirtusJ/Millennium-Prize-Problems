# A volume-uniform energy bound for every violation of Gauss's law

Use the [thin-winding calculation](thin-windings.md) along **physical time** in the ordinary four-dimensional Wilson model. At spatial side lengths at least three, take the transfer $\widetilde T$ on product Haar of spatial links *before* gauge averaging. Its kinetic kernel is the product of the temporal single-link kernels in temporal gauge, multiplied by the two half spatial plaquette weights. It commutes with the local spatial gauge group $SU(2)^{V_s}$. Its strictly positive top vector is gauge invariant by uniqueness. Normalize physical energy with that same top eigenvalue $\lambda_0$ and time spacing $a$.

Label an isotypic component of this full Hilbert space by its local representation dimensions $d_x=2j_x+1$. For any independent set $S$ in the spatial nearest-neighbor graph, every energy in that component obeys
$$
 E\ \ge\ \frac{-\log r}{a}\sum_{x\in S}(d_x-1),
 \qquad r=\frac{I_2(6\kappa)}{I_1(6\kappa)},\quad\kappa>0 .
 \tag{1}
$$
Here $\kappa$ is the mixed plaquette coupling, and the spatial Wilson coupling is arbitrary and nonnegative. In particular every gauge-violating state costs at least $-\log(r)/a\sim 1/(4a\kappa)$ at large $\kappa$. This is a lower bound on the static bare charge energy in the unprojected regulator. A pair of nonadjacent fundamental charges costs at least twice that bound. Local gauge-invariant states, including neutral glueballs and gauge-invariant global electric-flux states, have $d_x=1$ everywhere; (1) gives them zero lower bound.

## Isolating the representation before taking the time limit

At fixed spatial lattice and $M$ temporal steps, temporal axial gauge leaves a Haar winding $g_x$ at each site. If all $g_x$ are prescribed the remaining spatial partition integral is $\operatorname{Tr}[U(g)\widetilde T^M]$, up to replacing $g$ by its inverse by the seam convention. Ordinary Haar integration gives $Z_{\rm phys}=\operatorname{Tr}[\Pi_{\rm Gauss}\widetilde T^M]$, the trace on gauge-invariant states. Setting all $g_x=I$ gives the unprojected trace. These equalities use the same probability-Haar normalization, so no gauge-group volume appears. Positivity and trace class follow from the central Wilson convolution's positive Bessel multipliers and the bounded spatial multiplication factors at finite cutoff; the continuous strictly positive kernel gives the simple top eigenvector. [Lüscher's transfer construction](https://bib-pubdb1.desy.de/record/396349?ln=en)

Decompose the local compact-group representation into irreducibles times multiplicity spaces. On an isotypic summand $\widetilde T=I_{\rm rep}\otimes T_{\boldsymbol d}$. Character orthogonality identifies the exact Wilson expectation
$$
 \mathbb E_{\rm Wilson}\prod_x\overline{\chi_{d_x}(P_x)}
 =\frac{\operatorname{Tr}_{\rm mult}(T_{\boldsymbol d}^M)}{Z_{\rm phys}} .
$$
Characters of $SU(2)$ are real and inversion invariant. This coefficient uses the multiplicity-space trace, without an extra factor $\prod_xd_x$. Condition on all links except temporal columns based in $S$. Distinct selected columns do not share a plaquette because the selected sites are nonadjacent. Within each column the links are independent given that exterior. The conditional mean of its character has modulus at most $d_x r^{M(d_x-1)}$ by the one-column Fourier calculation, uniformly in that exterior. Use $|\chi_{d_x}|\le d_x$ elsewhere. The displayed coefficient is therefore at most $(\prod_x d_x)\,r^{M\sum_{x\in S}(d_x-1)}$. For each fixed regulator and sector, send $M\to\infty$ and take $M$-th roots. Trace class and positivity give $\|T_{\boldsymbol d}\|/\lambda_0$ on the left whenever the multiplicity space is nonzero. This proves (1). In an even periodic box one of the two parity classes carries at least half the sum of the charge weights, and on any of these graphs a seven-color greedy coloring gives at least a seventh. A one-site choice already proves the volume-independent bound on the entire unphysical complement.

## What a two-period computation between raw traces measures

In finite physical boxes where $V_s\delta_M\to0$, evaluation of the joint winding density at the identity gives
$$
 1\le \operatorname{Tr}(\widetilde T^M)/Z_{\rm phys}\le (1+\delta_M)^{V_s},
 \qquad \delta_M=(1+r^M)/(1-r^M)^3-1 .
$$
The lower inequality follows from a trace on a larger space and transfer positivity. The upper uses the continuous joint density from temporal axial gauge, so evaluation at this particular point is legitimate. Applying it at $M$ and $2M$ bounds the absolute logarithmic difference of the two inverse purities by $2V_s\log(1+\delta_M)+V_s\log(1+\delta_{2M})$. On the standard logarithmic trajectory at fixed positive physical periods this error is superpolynomially small. The result concerns the **ordinary Wilson transfer and its gauge projector**. Removing noncompact harmonic torons in another gauge-fixed theory changes a different integral and requires its own comparison. The absolute size of the physical two-period trace ratio, and hence its neutral infrared content, remains open.
