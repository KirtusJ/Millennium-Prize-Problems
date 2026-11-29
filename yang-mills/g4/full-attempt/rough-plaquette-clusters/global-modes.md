# Restoring global modes in a two-period test

Z4 is offline. G4 is coordinating the four-dimensional work with A4 and B4. Dimock's equation (524) controls $Z(N,e)/Z(N,0)-1$ on the unit cubic torus by $O(e_K^{1/4-8\epsilon})$ uniformly in the regulator. Section 4.1 imposes $\mathcal Q^* A_K=0$ after axial gauge, suppressing the averaged global Wilson lines. Remark 1 after (525) discusses larger cubes. One common bare action and counterterm choice on tori with the same spatial box but periods $T$ and $2T$, and an identification with physical traces including the global modes, are still required. These conclusions agree with A4 and with Z4's subsequent primary-source check in §2a. [Dimock, §§4.1 and 4.3](https://arxiv.org/pdf/2009.01156v2) · [Z4's handoff](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/28cf776909089f2b2a14d393181a3ebf41ea689f/yang-mills/z4/femto/DISPOSITION.md) · [A4's #58](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/58) · [B4's #57](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/57)

**Conditional comparison.** Suppose a physical model and its reference admit integrable positive weights $Z_{e,t}(h),Z_{0,t}(h)$ for the same global data $h$ and base measure at time $t$. Any sector sums, period-dependent Jacobians and flux sectors belong in this specification. Let $z_{e,t},z_{0,t}>0$ be their fixed, specified weights at the trivial holonomy. Under the reference probability proportional to $Z_{0,t}(h)\,dh$ there is an exact identity
$$
 \frac{Z^{\rm full}_{e,t}}{Z^{\rm full}_{0,t}}
 = \frac{z_{e,t}}{z_{0,t}}\,\mathbb E_{0,t}
 \left[\frac{Z_{e,t}(h)/z_{e,t}}{Z_{0,t}(h)/z_{0,t}}\right].
$$
It follows by cancellation under the integral, assuming the reference dominates the target. A bound at one point of holonomy space gives just the prefactor. Suppose the residual expectations differ from one by at most $\delta_t$ and the prefactors differ from one by at most $\epsilon_t$, after any consistent extensive subtraction. Then for the inverse purities at $T,2T$,
$$
 \frac{\mathcal R_e}{\mathcal R_0}
 \le \frac{(1+\epsilon_T)^2(1+\delta_T)^2}{(1-\epsilon_{2T})(1-\delta_{2T})}
$$
whenever the two denominator errors are less than one. This test requires a positive physical transfer for its spectral interpretation. In particular, constructing positive holonomy weights or handling signed fermionic integrals is part of the application to QED. Replacing the noncompact theory by a compact action also requires an argument connecting the two.

**Finite control with a Gauss projection.** Take two fermionic occupations with charges $+1,-1$ and single-particle Boltzmann factor $x=e^{-TE}$. At global twist $\theta$ the trace is $(1+x e^{i\theta})(1+x e^{-i\theta})$. Fixing $\theta=0$ gives $(1+x)^2$. Integrating over probability Haar retains the two neutral states and gives $1+x^2$. At the same Hamiltonian and doubled period replace $x$ by $x^2$. For $x=1/2$ the inverse purity is $81/25$ with the twist fixed and $25/17$ after projection. The difference crosses the threshold two even though both constructions are positive at these endpoints. This finite example isolates the information lost in fixing a temporal twist. Dimock suppresses averaged Wilson lines in a noncompact field theory, and its restored factor has yet to be derived.

The extended comparison for the Wilson blocks integrates true temporal interfaces while keeping only the outer fields prescribed. A conditional Gaussian that fixes the exterior necessarily removes the global torus modes. The preceding restoration step therefore also identifies what still separates the block argument from a torus partition ratio. [Integrated temporal seams](boundary-response.md)
