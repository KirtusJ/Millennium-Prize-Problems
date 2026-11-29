# The conditional law of the translated squares

Let the entrance time be zero. Work before gauge fixing in the four-dimensional periodic isotropic Wilson probability measure for $SU(2)$, with weight $\exp(\beta\sum_p\operatorname{Re}\operatorname{Tr}U_p/2)$ relative to product Haar. Each unoriented plaquette occurs once. Fix the physical square side $R$, $a=R/m$, and a period $T>12R$. Write a spatial lattice displacement as $a(i,j,h)$. The two in-plane axes are oriented so the square occupies $[i,i+m]\times[j,j+m]$. Relabel them so the connector traverses $x$ before $y$. It may traverse the third axis at any of the three positions. These conventions also cover rotations, reflections and signed steps. The support patch and the square sides lift into a single coordinate chart.

In a common color frame put $v_z=\operatorname{Ad}_{P_z}\operatorname{Im}U_z$, using the connector and oriented square of the [original observation](../README.md). Write $c_z=a^3w(z)$, $Y=\sum c_z v_z$, $\sigma^2=\sum c_z^2$, $b=\mathbb E|Y|^2$. The compact, smooth, nonzero physical weight gives
$$
 \sigma^2/a^3\longrightarrow\int w^2>0,\qquad
 \sum_z |c_z|=O(1),\quad \max_z |c_z|/\sigma=O(m^{-3/2}),\quad
 \max_h\sum_{z:\,z_3=ah}c_z^2/\sigma^2=O(m^{-1}).
$$
Indeed each layer has $O(m^2)$ marks, the whole patch $O(m^3)$, and $|c_z|=O(m^{-3})$. The constants may depend on the fixed physical weight and $R$.

Let $\mathcal E$ contain **all links other than the spatial links at time zero**. In particular all temporal links, including those touching that slice, remain in the exterior. Let $\mathcal F$ also contain the $x,y$ links in the entrance layer $h=0$. We use the finite Gibbs conditional distributions. Their densities are positive at every exterior. “Uniform” below means uniform over exterior configurations. The needed cutoff condition is
$$
 m/[(1+4\beta_m)\log m]\ \longrightarrow\ \infty .
 \tag{1}
$$

## Integrating one private side

Consider $m$ consecutive links along a straight square side. No elementary plaquette contains two distinct links of this set. Conditioning on its complement therefore gives a product of single-link laws, even when all adjacent links belong to other square sides. Every link has at most six unit-quaternion staples. Its density, up to translation and inversion, is proportional to $\exp(k t)$, where $t=\operatorname{Re}\operatorname{Tr}U/2$ and $0\le k\le6\beta_m$.

In the degree-$d$ irreducible representation of $SU(2)$, the central one-link mean is $r_d(k)I$, with $r_d(k)=I_{d+1}(k)/I_1(k)$ for $k>0$. Indeed class Haar gives $2\sin^2\theta\,d\theta/\pi$ and the normalized character is $\sin((d+1)\theta)/((d+1)\sin\theta)$. Integrating and applying the modified-Bessel recurrence gives the stated ratio. At $k=0$ all nontrivial coefficients vanish. For $k>0$, $I_{\nu+1}/I_\nu$ is the mean of $t$ under the density proportional to $e^{kt}(1-t^2)^{\nu-1/2}$. It lies in $[0,1)$ for the orders here, so $r_d\le r_1$ for all $d\ge1$. For $\nu=1$ integration of the derivative of $e^{kt}(1-t^2)^{3/2}$ gives $k\mathbb E(1-t^2)=3\mathbb E t$. Since $1-t^2\le2(1-t)$,
$$
 r_d(k)\le r_1(k)\le\frac{2k}{2k+3}
 \le 1-\frac1{1+4\beta_m}.
$$
Fixed rotations and inversion preserve these operator-norm bounds. The mean of a product crossing this side once has norm at most $e_m=\exp[-m/(1+4\beta_m)]$ in each nontrivial representation, by independence conditioned on all other links. In particular $e_m$ beats every inverse power of $m$ under (1). Single-link integration is also the underlying mechanism of the rigorous perimeter upper bound for Wilson loops. Our application below needs conditional estimates on several intersecting translated contours. [Simon and Yaffe](https://doi.org/10.1016/0370-2693(82)90815-2) · [Bessel integrals](https://dlmf.nist.gov/10.32) · [Bessel recurrences](https://dlmf.nist.gov/10.29)

Call a side private if no marked connector or distinct marked square uses any of its links. Its own square crosses it once. Conditioning on its complement then gives two useful estimates. For a component of one word $v_\alpha$ the conditional mean is $O(e_m)$. For a product of two components of the *same* word it is $\delta_{\alpha\lambda}/4+O(e_m)$. Each component is linear in the matrix entries of the defining representation, including after a fixed conjugation. Its quadratic products are coefficients of degrees zero and two by the tensor-square decomposition. The constant part is the Haar average of two components of a unit quaternion, $\delta_{\alpha\lambda}/4$. Only a finite set of coefficient norms enters these two bounds. All constants are independent of the fixed other links.

Importantly, a private side can share plaquettes with another private side. For a product $J$ of the remaining marked components, $|J|\le1$, every factor of $J$ is measurable on the complement of the selected side. If $\mathcal A$ fixes no selected link and is contained in that complement, the tower property gives
$$
 \left|\mathbb E[Jv_\alpha v_\lambda\mid\mathcal A]
  -\tfrac14\delta_{\alpha\lambda}\mathbb E[J\mid\mathcal A]\right|\le C e_m.
 \tag{2}
$$
There is an $O(e_m)$ bound for a single occurrence by the same argument. Each use of (2) leaves an expectation of a shorter product under the **original law** and the same $\mathcal A$. Iteration adds at most $C_k e_m$ for $k$ marks. The [interacting two-side control](controls.md) detects the error from multiplying adjacent-side means.

## Which tuples can contribute?

An $x$-directed connector segment has $y=0$. A $y$-directed connector segment has $x=i$ of its target. Each such segment lies either in $h=0$ or in its own target layer. Transverse segments share no planar links. Crossings at vertices are immaterial.

* In a nonroot layer where the residue $i\bmod m$ occurs once among the marked occurrences, the side at $x=i+m$ is private. Other square boundaries have $x=i'$ or $i'+m$, and every relevant $y$-connector has $x=i'$. A unique residue $j\bmod m$ instead supplies a side on $y=j$ or $y=j+m$. Choose the row different from zero to miss all $x$-connectors.
* With just two distinct marks in one nonroot layer, take the side at the larger $i$ plus $m$ if their $i$'s differ. If the $i$'s agree, use the top row of the larger $j$ or the bottom row of the smaller $j$, choosing an extreme different from zero. Both are extreme for this pair. This also works if the entire tuple consists of two marks in the root layer, since no third connector is present.
* With two copies of the same mark and no other mark in its nonroot layer, the far side $x=i+m$ is private to the repeated word. For estimates with only two occurrences in the whole tuple, this is true at the root as well. For two marks in different layers take the far side in a nonroot layer.

This proves the full two-mark estimate conditional on $\mathcal E$. Summing it with the original weights yields, componentwise,
$$
 \mathbb E[Y_\alpha Y_\lambda\mid\mathcal E]
 =\tfrac14\delta_{\alpha\lambda}\sigma^2+
 O(e_m\|c\|_1^2),\qquad b/\sigma^2\longrightarrow3/4.
 \tag{3}
$$
For the root-layer sum $Y_0$, the same estimate gives
$\mathbb E[|Y_0|^2\mid\mathcal E]=O(m^{-4}+e_m m^{-2})=o(\sigma^2)$.
Here the root layer has $O(m^2)$ marks of size $O(m^{-3})$. This step averages the root links. Freezing those links while making this estimate would be unjustified.

Now discard the root layer and compute a fixed mixed moment of order $k$ of $(Y-Y_0)/\sigma$ conditional on $\mathcal F$. Expand over ordered $k$-tuples, retaining multiplicities. If one of the two in-plane residues is a singleton in its layer, its private side kills that term up to $C_k e_m$. All these errors summed with absolute normalized weights are $O_k(m^{3k/2}e_m)$.

For each remaining tuple write $\ell$ for the number of occupied layers and $k_j$ for their multiplicities. Then $k_j\ge2$ and $\sum_j k_j=k$. Within layer $j$, each in-plane axis has at most $\lfloor k_j/2\rfloor$ different residues, since every residue appears at least twice. There are finitely many slot and equality patterns at fixed $k$. Each layer or new residue has $O(m)$ choices. Each lift of a residue to the patch has $O(1)$ choices at fixed $R$. Consequently the number of these tuples at fixed pattern is at most
$$
 C_k m^{\ell+2\sum_j\lfloor k_j/2\rfloor}\le C_k m^{\ell+k}.
$$
The absolute normalized weight of a tuple is $O_k(m^{-3k/2})$. Every pattern with $\ell<k/2$ therefore vanishes after summation. This count allows four or more distinct nearby translates to have **no** private full side.

Only even $k$ and $k/2$ layers of two occurrences can survive. A layer containing two distinct positions has a private extremal side, so its entire contribution vanishes by the original one-occurrence bound. On each remaining layer there are two copies of the *same* word. Use (2) successively. For each pairing of the labeled slots, the sum of the squared weights divided by $\sigma^k$, with all paired positions in distinct nonroot layers, tends to one. In fact independent draws with probabilities $c_z^2/\sigma^2$ have root or colliding layers with probability $O_k(m^{-1})$ by the layer mass bound. On the surviving tuples the pairing is unique. The conditional mixed moments thus tend uniformly to the Wick moments of $G\sim N(0,I_3/4)$.

For completeness, these moment bounds imply uniform weak convergence for each fixed bounded continuous test. Otherwise choose a subsequence of exteriors on which the test fails. Second moments give tightness. Higher even moments give uniform integrability of each fixed polynomial, so any subsequential weak limit has the Gaussian moments. The Gaussian is moment determinate, as are all its one-dimensional projections. This contradicts failure of the test. No bound simultaneous in the moment order is required. Averaging over the additional frozen root links and restoring $Y_0$ using its uniform conditional $L^2$ estimate yields
$$
 \mathcal L(Y/\sigma\mid\mathcal E)\ \Longrightarrow\ N(0,I_3/4)
$$
uniformly in the same sense. The actual second moment used for the normalization was computed in (3).

## What the root trace adds

Let $Q_0$ be the normalized defining trace of the rooted entrance square. It is measurable with respect to $\mathcal F$. Conditional on $\mathcal E$, its distribution tends uniformly weakly to the defining Haar trace. In fact the long-side estimate bounds the mean of each fixed nonconstant irreducible character by $O_d(e_m)$, and the span of the characters uniformly approximates continuous functions of the trace on $[-1,1]$. The limiting trace density is $2\sqrt{1-q^2}/\pi$.

Conditional on $\mathcal F$ the nonroot sum tends uniformly to the *same* Gaussian. Multiply a bounded continuous test of that sum by any bounded function of $Q_0$, then take the conditional mean on $\mathcal E$. This proves convergence for product tests with continuous trace factor. Tightness and the root $L^2$ bound give joint conditional weak convergence of $(Y/\sigma,Q_0)$ to independent Gaussian and Haar-trace variables. With (3), the joint limit of $(B/b,Q_0)$ is $(\chi_3^2/3,q_{\rm Haar})$.

For the four events cut out by $B\ge b$ and $Q_0>z$, joint weak convergence controls conditional probabilities for each fixed $z$, since the limiting boundaries have zero mass. A finite grid of trace thresholds with arbitrarily small Haar mass between successive grid points and monotonicity give uniform convergence even in $z$. The unconditional probabilities have the same limits, hence
$$
 \epsilon_m=\sup_{z,C}\|\mathbb P(C\mid\mathcal E)-\mathbb P(C)\|_\infty\to0 .
$$
The [time-cut argument](README.md) converts this to a bound relative to the original renormalized mirror pair even when a cell becomes rare.
