# Fixed-reference-purity sharpness of A4's endpoint comparison

**New analytic extension:** Director B4 child `/root/stability_audit`, 29 November 2026 UTC. Submitted for root's internal challenge. Same-family review; no execution, numerical search, formal build or external validation.

A4's [PURITY_COMPARISON.md at ec34ecbb](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/ec34ecbbf1674f841855049080749f629af2233e/yang-mills/joint-refinement/boundary-recoupling/PURITY_COMPARISON.md), §§2–3, proves
$$
\left[1+r^{-1}(\sqrt{\Gamma_0}-1)\right]^2
\le\Gamma_1\le
\left[1+r(\sqrt{\Gamma_0}-1)\right]^2,\qquad
r=(M/m)^n,
\tag{1}
$$
under $mK_0\preceq K_1\preceq MK_0$, $0<m\le M<\infty$.
Its stated sharpness sequence takes $\Gamma_0\downarrow1$; it expressly does not claim fixed-reference-purity optimality.

The heavy-atom construction already used in A4's sharp Gibbs-TV lemma yields the stronger conclusion:

> For every prescribed finite reference purity ratio $\Gamma_0>1$, each endpoint in (1) is the sharp dimension-free endpoint over the general positive-transfer class with that exact reference purity. The reference spectrum may vary; its purity ratio does not.

This is not sharpness for one fixed reference operator, fixed dimension, or the Wilson family.

## 1. Keep the reference purity exactly fixed

Fix $s=\sqrt{\Gamma_0}>1$ and put $P=s^{-2}$. For sufficiently large integers $J$, define
$$
h_J=\frac{1+\sqrt{J[(J+1)P-1]}}{J+1},
\qquad
\ell_J=\frac{1-h_J}{J}.
$$
These are positive, with $h_J<1$, and
$$
h_J+J\ell_J=1,\qquad
h_J^2+J\ell_J^2=P,\qquad
h_J\longrightarrow\sqrt P=1/s.
\tag{2}
$$
Thus $p^{(J)}=(h_J,\ell_J,\ldots,\ell_J)$ has the exact same collision probability $P$ for every $J$.

On the $(J+1)$-dimensional Hilbert space set
$$
K_0^{(J)}
=\operatorname{diag}(h_J^{1/n},\ell_J^{1/n},\ldots,\ell_J^{1/n}).
$$
Then
$$
Z_n(K_0^{(J)})=1,\qquad
Z_{2n}(K_0^{(J)})=P,\qquad
\Gamma_n(K_0^{(J)})=s^2
$$
exactly, with no limiting adjustment of the reference purity.

## 2. Attain the upper endpoint as a supremum

Choose
$$
K_{1,+}^{(J)}
=\operatorname{diag}
(mh_J^{1/n},M\ell_J^{1/n},\ldots,M\ell_J^{1/n}).
$$
The operator bounds $mK_0^{(J)}\preceq K_{1,+}^{(J)}\preceq MK_0^{(J)}$ hold coordinatewise. The exact square root of the target ratio is
$$
\sqrt{\Gamma_n(K_{1,+}^{(J)})}
=
\frac{m^nh_J+M^n(1-h_J)}
{\sqrt{m^{2n}h_J^2+M^{2n}(1-h_J)^2/J}}.
$$
Using (2),
$$
\sqrt{\Gamma_n(K_{1,+}^{(J)})}
\longrightarrow
1+(M/m)^n(s-1).
\tag{3}
$$
Hence the upper endpoint in (1) cannot be improved at this exact fixed $s$.

## 3. Attain the lower endpoint as an infimum

Instead choose
$$
K_{1,-}^{(J)}
=\operatorname{diag}
(Mh_J^{1/n},m\ell_J^{1/n},\ldots,m\ell_J^{1/n}).
$$
The same operator comparison constants apply, and
$$
\sqrt{\Gamma_n(K_{1,-}^{(J)})}
\longrightarrow
1+(m/M)^n(s-1).
\tag{4}
$$
Together with A4's valid inequality, (3)–(4) identify the exact infimum and supremum for every $\Gamma_0>1$. They need not be attained at a finite dimension. For $\Gamma_0=1$, the common support is rank one and both endpoints equal one exactly.

## 4. Strictly positive kernels are available

Let $u=(1,\ldots,1)/\sqrt{J+1}$. Apply one common real orthogonal basis change sending the heavy coordinate to $u$. Each matrix then has the form
$$
\lambda_{\rm light}I+
(\lambda_{\rm heavy}-\lambda_{\rm light})uu^T.
$$
For sufficiently large $J$, the heavy eigenvalue is larger than the light eigenvalue in both endpoint examples, since $h_J/\ell_J\to\infty$. Every matrix entry is then strictly positive, while positive definiteness and the operator comparisons are preserved.

Thus fixed-purity sharpness does not require negative kernel entries or nonpositive operators.

## 5. Hamiltonian and sandwich consequences

The same examples yield fixed-reference-purity sharpness for the bounded-Hamiltonian endpoint budget. At any fixed physical $T>0$, set
$$
H_0^{(J)}=-T^{-1}\operatorname{diag}(\log h_J,\log\ell_J,\ldots,\log\ell_J).
$$
For an oscillation budget $W\ge0$, choose the bounded diagonal perturbation to be $W$ on the heavy state and zero on the dust states. Then $\operatorname{osc}(V)=W$ and
$$
\sqrt{\Gamma_1(T)}\longrightarrow1+e^{TW}(s-1).
$$
Putting $W$ on the dust states and zero on the heavy state gives the lower endpoint
$1+e^{-TW}(s-1)$. These are finite-dimensional common-Hamiltonian examples; the straight path $H_s=H_0+sV$ has integrated oscillation exactly $W$.

Likewise, for $K_1=e^{-v/2}K_0e^{-v/2}$, choose commuting $v$ with heavy/light values differing by the prescribed oscillation. This realizes the corresponding factors $e^{\pm n\operatorname{osc}(v)}$ at every fixed reference purity.

The constructions use unrestricted finite dimension and permit the reference spectrum to vary with $J$. They establish no Wilson-family optimality, physical counterterm comparison, uniform continuum budget or signed observable overlap. They strengthen an explicitly unclaimed sharpness quantifier without correcting A4's theorem.
