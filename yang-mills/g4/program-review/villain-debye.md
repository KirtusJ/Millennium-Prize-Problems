# The 1982 Göpfert–Mack limit and the fate of the zero-monopole sector

The supplied 62-page journal copy is Göpfert and Mack, *Communications in Mathematical Physics* **82**, 545–606 (1982), DOI 10.1007/BF01961240. The other scan is its July 1981 DESY preprint. In the journal version Eq. (1.3) fixes the dual spin normalization, Eqs. (1.7)–(1.9), Theorem 1 and Corollary 2 concern the infinite-volume string tension of three-dimensional compact $U(1)$ with Villain action. Theorem 4 on p. 551 gives the massive free scalar limit for the specified rescaled spin field at fixed physical Debye mass. Page 552 separately labels ordinary free electrodynamics for Wilson loops at fixed unrenormalized charge as a conjecture. The paper uses heat-bath boundary conditions in its spin formulation. Z4's G.22 and our curvature-field calculation concern periodic finite physical boxes at fixed charge. [Published article](https://doi.org/10.1007/BF01961240) · [DESY original](https://bib-pubdb1.desy.de/record/397063/files/8108189.pdf) · [G.22](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/dd211c8565a7c4499faa78252829812e5545d213/yang-mills/z4/femto/NOTE.md) · [Finite-torus curvature](../full-attempt/rest-spectrum/villain-curvature.md)

There is a direct test of whether G.22's zero-charge approximation could be used on the massive trajectory. On a fixed physical cubic three-torus, the probability of having **no integer monopoles tends to zero** under that tuning. The same probability tends to one on G.22's fixed-charge trajectory. Here monopoles are the cube charges of the integer sheet in the joint Villain representation.

## Matching units

Use the dimensionless Villain inverse coupling $B=1/(ag^2)$ and write $\beta_D=4\pi^2/g^2=4\pi^2 aB$ for the dimensionful parameter in Eq. (1.3). With $v_0=a\,v_{\rm Cb}(0)$ for the infinite cubic lattice and $u=2\pi^2v_0B$, the paper's Eq. (1.8a) reads
$$
 (a m_D)^2=\frac4{v_0}u e^{-u}.
$$
At fixed $g^2$ it gives $m_D\to0$. At fixed $m_D=m>0$ take the weak-coupling branch $u\to\infty$. Then $u-\log u=2\log(1/(am))+\log(4/v_0)$. For $N=L/a$ with $L$ fixed, $B/\log N\to1/(\pi^2v_0)$. The other branch of the scalar equation is outside this application.

## A lower bound using only nearest-neighbor neutral dipoles

Put $V=N^3$, $N\ge3$, on a periodic cubic lattice. Let $P$ project in unweighted real face-cochain norm onto exact two-forms. In the zero-charge sector $dn=0$, the lifted Villain field $F=d\theta-2\pi n$ has law $B^{-1/2}PZ+2\pi h$, with $Z$ standard Gaussian and $h$ an independent symmetric discrete harmonic flux (the sign convention for $h$ is immaterial). This follows by unfolding integer coboundaries at fixed cohomology class. For a single unit face cochain $e$, translation $n\mapsto n+e$ is a bijection onto the sector $dn=de$. In particular it keeps the harmonic sectors in the comparison. Dividing by the zero-charge partition function gives
$$
 \frac{Z_{de}}{Z_0}=e^{-2\pi^2B}\mathbb E_0 e^{2\pi B\langle F,e\rangle}
 \ \ge\ \exp[-2\pi^2B(1-\langle e,Pe\rangle)] .
$$
The Gaussian contributes the factor $\exp(2\pi^2B\langle e,Pe\rangle)$. The discrete harmonic factor is at least one by symmetry and convexity. At every nonzero torus momentum the exact two-form projection has rank two, and at zero it vanishes. Symmetry makes its diagonal constant across all $3V$ faces. Thus $1-\langle e,Pe\rangle=(V+2)/(3V)$. The $6V$ choices of signed faces have distinct charges, since they are oriented nearest-neighbor dipoles on the dual torus. Keeping just these sectors gives
$$
 \mathbb P(dn=0)\ \le\
 \left[1+6V\exp\!\left(-2\pi^2 B\frac{V+2}{3V}\right)\right]^{-1}.
$$
No independence or gas expansion enters the inequality. On the massive trajectory the added term is $N^{3-2/(3v_0)+o(1)}$. The exponent is positive. For a verification independent of the quoted decimal $v_0\simeq0.2527$, use $v_0=\frac16\sum_{j\ge0}\mathbb P(S_j=0)$ for simple cubic random walk from zero (expand the inverse of $6(I-P_{\rm walk})$ via its Green series). An explicit positive partial sum already exceeds $2/9$; the [exact integer check](dipole_check.py) gives the first such even cutoff. A physically fixed mass scale therefore changes the charge-sector conclusion even before an infinite-volume limit. This does not prove convergence of a periodic massive spin field, the distribution of the number of dipoles, or a four-dimensional mass gap.
