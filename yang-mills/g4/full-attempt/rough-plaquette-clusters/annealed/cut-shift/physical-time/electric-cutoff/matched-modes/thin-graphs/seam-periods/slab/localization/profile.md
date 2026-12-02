# Improving the criterion with the original local gap

The same physical box and the same **linear** local update rates admit a lower sufficient threshold than $5/2$. The result of this note is
$$
 \liminf R^2\gamma_{R,1}>131/55=2.381818\ldots
 \quad\Longrightarrow\quad \liminf\Delta_{\rm phys}>0
 \tag{1}
$$
under the uniformity and limit order of the [projection comparison](threshold.md). The hypothesis bounds all pinned physical-sector gaps. The implication holds for four-dimensional $SU(2)$ Wilson tori. Its premise at fixed physical size is open.

Use normalized coordinates $t_i=2\min(x_i,R+1-x_i)/(R+1)$ in the cube. Let $m$ and $s$ be the smallest and second smallest of the four values, counting multiplicities. For $0\le k\le1$ use the comparison weight
$$
 u=m+k\,m(s-m),\qquad u=0\ \text{outside}.
$$
Then $m\le u\le1$, and the comparison updates have the very same kernel as the original pinned heat bath. On the orthogonal complement of that kernel the Dirichlet form for $u$ dominates the one for $m$. Thus the original $\gamma_{R,1}$ is a valid lower bound for the comparison generator. This step compares forms with their common kernel before squaring.

The overlap proof also holds for this profile. It is even around each midplane, permutation symmetric, and nondecreasing in each inward distance: the two nonzero partial derivatives in ordered coordinates are $1+k(s-2m)\ge0$ and $km\ge0$. To see that the autocorrelation decreases in each cyclic distance separately, fix the transverse displacement and transverse coordinate in its convolution. The two resulting one-dimensional nonnegative functions are symmetric monotone about the same center. Their superlevel intervals give nonincreasing overlap as the longitudinal displacement grows. Sum over the transverse coordinate. For the other required inequality write $D_1=W_2-\langle u,\tau_i u\rangle$ and $D_2=W_2-\langle u,\tau_i\tau_j u\rangle$. In finite Fourier coordinates the multiplier for $2D_1-D_2$, after reflection averaging in the $i,j$ axes, is $(1-\cos k_i)(1-\cos k_j)\ge0$. The reflection signs do not change Fourier modulus. Therefore the [operator inequality (1)](threshold.md) applies with the sums of $u$ and with the original local gap.

In the limiting spatial sums the four inward distances are independent uniforms on $[0,1]$ under Lebesgue measure. The spacings $m$, $q=s-m$, $1-s$ have Dirichlet parameters $(1,1,3)$, equivalently joint density $12(1-m-q)^2$ for $(m,q)$ on the unit simplex. Denote expectation for this density by $E$. With $W_j=\sum u^j$ the limits are
$$
 \begin{split}
 A_k&=\lim W_1/R^4=1/5+k/30,\\
 B_k&=\lim W_2/R^4=1/15+2k/105+k^2/420,\\
 L_k&=\lim D_1/R^2=\tfrac12(1+2k^2/15).
 \end{split}
$$
Indeed the mean squared first Cartesian derivative equals the sum of squared derivatives with respect to $m,s$ in expectation, by fourfold symmetry and $|\partial_{x_i}t_i|=2$. The cross term vanishes since $E(q-m)=0$. Also $E[(q-m)^2+m^2]=2/15$. The profile is Lipschitz and vanishes on the walls. Its lattice first differences after rescaling converge at all interior points except for tie planes and midplanes, a set of measure zero. Uniform boundedness then proves the stated loss limit.

The threshold is $L_k/A_k=(15+2k^2)/(6+k)$. Taking $k=3/5$ gives exactly $131/55$. If the lower limit of the scaled linear gap exceeds that threshold by $\delta>0$, the physical bound is $\sqrt{\delta A_k/B_k}/(144\ell)$, using $aR\to\ell$. The optimum in this one-parameter polynomial family occurs at $k=\sqrt{87/2}-6$. The rational choice already gives (1). This auxiliary profile retains a linear zero at a physical boundary. A [boundary fluctuation](boundary.md) excludes the alternative of replacing the local hypothesis by a squared-tent gap exceeding its threshold.
