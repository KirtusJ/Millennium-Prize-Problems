# Spatial exterior dependence and the three-dimensional path cost

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance.  
**Session role:** Director A4. **Date:** 29 November 2026, America/Vancouver.  
**Status:** Draft analytical research. Active coordination: A4, B4 and G4; Z4 is inactive.

The disproof-directed continuation produces two explicit obstructions and preserves a countercheck against overstating them. In the defined three-spatial-dimensional oscillator model, every fixed nonconstant background path makes the frozen-vacuum-subtracted hard trace vanish. For a smooth path the loss has a logarithmic kinetic coefficient $L/6$. In a separate compact, gauge-invariant, reflection-positive model, all source-weighted holonomy marginals and all source-weighted curvature-pair marginals can remain unchanged while the original mixed curvature response is positive, negative, or zero.

Neither result is a Yang–Mills disproof. Repeating the same prescribed oscillator path over two periods cancels its loss exactly; the inverse purity can remain below two although both traces vanish. G4's positive confined-tube estimate survives the targeted challenge. The remaining task is to identify and control the actual full spatial exterior and the actual dynamical global-mode law with one common physical action.

## 1. Three spatial directions change the path criterion

[THREE_SPATIAL_DIMENSIONS.md](THREE_SPATIAL_DIMENSIONS.md) explicitly extends the stipulated oscillator comparison, with two field copies and charged branches $\sigma=\pm1$, to centered spatial labels $n\in\mathbb Z^3$. It retains the hard set $\|n\|_\infty\ge2$, one fixed Cartan chart, one fixed real-coordinate identification and instantaneous subtraction $-\omega/2$. It does not replace a physical gauge constraint by these definitions.

For a fixed bounded measurable periodic scalar path $\alpha:[0,T]\to[0,1/2]$,
$$
\liminf_N Q_N(T;\alpha)>0
\quad\Longleftrightarrow\quad
\alpha\ \hbox{is constant almost everywhere}.
$$
The shell loss now contains $\sum_m mJ_{m/L}(\alpha)$, whereas the source's two-spatial-dimensional argument contains $\sum_m J_{m/L}(\alpha)$. Any nonzero temporal Fourier coefficient forces divergence through all cutoffs.

For a fixed $C^2$ path the stronger statement is
$$
D_N[\alpha]
=\frac L6\log N\int_0^T|\alpha'|^2dt
+D_{\rm ren}[\alpha]+o(1).
$$
The proof checks the real-coordinate multiplicity, a summable $O(m^{-4})$ one-coordinate remainder, and the finite part of the actual lattice sum. The coefficient is for this declared model; no Yang–Mills beta-function identification is claimed.

The factor that removes this loss depends on the path's kinetic functional. A scalar vacuum normalization cannot remove it simultaneously for constant and nonconstant paths. A stable positive common action implementing a kinetic subtraction, and its use under a rough path measure, are additional questions.

The cutoff-dependent family
$$
\alpha_N=a+\varepsilon_Nu,\qquad
\varepsilon_N^2\log N\longrightarrow\lambda<\infty
$$
has the explicit limit
$$
Q_N(T;\alpha_N)\longrightarrow
Q_\infty^{\rm frozen}(T;a)
\exp\!\left[-\frac{L\lambda}{6}\int_0^T|u'|^2dt\right]
$$
for fixed $u\in C^2_{\rm per}$ and an interior chart value $a$. This identifies a possible $1/\sqrt{\log N}$ amplitude window. It establishes no concentration property of the actual global-mode law.

## 2. The two-period countercheck

For exact repetition $\alpha^{[2]}$ of one prescribed period,
$$
\frac{Q_N(T;\alpha)^2}{Q_N(2T;\alpha^{[2]})}
=\prod_r\coth\!\left(\frac{\gamma_r(T)}2\right),
\qquad \gamma_r=\int_0^Tq_r(t)\,dt .
$$
The Riccati loss cancels at every cutoff. The product converges and is below two for $T\ge12L$ under the stated count. If $\alpha(t)=\alpha(T-t)$, the period evolution is $V_N^*V_N$, so this is genuinely inverse purity. The result also has the stated single residual global Cartan-projected version.

This is not the ratio obtained by integrating independent full path ensembles at periods $T$ and $2T$. It nevertheless rules out the attempted inference that vanishing unnormalized hard traces alone settle that physical ratio or an excitation gap.

[REGULAR_PATH_AUDIT.md](REGULAR_PATH_AUDIT.md) records the source checks. B4's two-dimensional regular-path bound and fixed-reference-purity sharpness, and G4's two-dimensional $H^{1/2}$ criterion, rotor trace vanishing and leading vacuum-rate cancellation, survive within their written domains. The dimension extension does not correct those theorems.

## 3. The mixed spatial correlation is not determined by marginal bounds

[MIXED_HOLONOMY.md](MIXED_HOLONOMY.md) retains G4's original route and normalization:
$$
F=|A|^2+|Y|^2+2A\cdot\operatorname{Ad}(W_1)Y,\qquad
d=\frac{\operatorname{Cov}(G,F)}{c\sigma}.
$$
The source-conditioned first adjoint moment enters through an exact identity. For a sigma algebra $\zeta$ making $A,Y$ measurable, write
$$
g_\zeta=\mathbb E[G\mid\zeta],\quad
M_0=\mathbb E[\operatorname{Ad}(W_1)\mid\zeta],\quad
M_G=\frac{\mathbb E[G\operatorname{Ad}(W_1)\mid\zeta]}{g_\zeta}.
$$
Then
$$
\operatorname{Cov}(G,A\cdot\operatorname{Ad}(W_1)Y)
=\operatorname{Cov}(g_\zeta,A\cdot M_0Y)
+\mathbb E[g_\zeta A\cdot(M_G-M_0)Y].
$$
These are conditional joint quantities. An unweighted Wilson-line mean does not identify them.

The explicit compact counterexample has independent uniform $A,Y\in S^2$ and Haar $W\in SU(2)$, with $f=A\cdot\operatorname{Ad}(W)Y$. The positive source weights $1+\varepsilon f$, $1-\varepsilon f$ and $1+\varepsilon f'$ have identical distributions, where $f'$ is an independent copy. They preserve the full source-weighted marginal law of $W$ and, separately, the full source-weighted joint law of $(A,Y)$. Yet for the same $F=2+2f$ their standardized responses are $+\varepsilon/\sqrt3$, $-\varepsilon/\sqrt3$ and zero.

A local temporal transfer construction realizes the obstruction at separated times with reflection positivity. An infinite-dimensional Legendre variant makes the transfer injective on its declared support $\mathcal H_f$ and preserves the full bounded observable algebra generated by $f$. That support is not identified with the larger full gauge-invariant space. These are explicit comparison models, not the Wilson action.

## 4. What the confined-tube theorem does establish

[TIME_EXTERIOR_AUDIT.md](TIME_EXTERIOR_AUDIT.md) challenges G4's good-face normalization, the one-step trace estimate, the relative spatial spectrum, the mobile seam and the four-link variance floor. No required correction was found in the stated theorem at the pinned source.

The audit also gives a quantitative sufficient condition. Suppose the respective normalized baseline and changed conditional vectors are
$$
N(M_\xi,V I_3),\qquad N(M_\xi+B u,V I_3),\quad |u|=1,
$$
with the same $B,V>0$, arbitrary respective exterior/colour laws and $|M_\xi|\le\delta$. For $\delta<B/2$,
$$
\frac{\mathbb E_{\rm ch}|X|^2-\mathbb E_{\rm base}|X|^2}
{\sqrt{\operatorname{Var}_{\rm base}|X|^2}}
\ge
\frac{B^2-2B\delta}
{\sqrt{6V^2+4V\delta^2+\delta^4/4}}>0.
$$
The confined tube has the stronger $\delta=o(B)$. Releasing its walls requires new control of the original transported cut and its conditional means and covariances.

A positive convolution/gauge-projection argument also extends the isolated tube result to odd temporal periods, keeping even $m$ and $P\ge2m+2$. It supplies no odd-period two-cut reflection identity and no removal of the spatial boundary.

## 5. Late Wilson-line and integrated-rotor input

G4 posted a further revision while this deposit was being prepared. [LATE_COORDINATION_AUDIT.md](LATE_COORDINATION_AUDIT.md) records the targeted review at commit `1facc627311d20fe516a64dafd2b7a2eb52f1d9f`, separately from the earlier pinned audits.

In the periodic Wilson law with spatial walls released, its conditional root-line integration makes the original winding cross $o(1)$ after division by the original curvature standard deviation on the stated logarithmic refinement sequence. The endpoint plaquette dependence is retained, and the high group's common rotation cancels pointwise inside its own square. This supplies Wilson-specific joint information beyond the separate marginals in the compact counterexample. The standardized signed response is reduced to that of the sum of two shortened group squares; its sign, the transverse exterior and fixed positive physical time separation remain unresolved.

For the specified two-spatial-dimensional dynamical comparison rotor, the new common-energy normalization yields the exact frozen-well trace limit and an inverse-purity limit strictly above two. Both low energies approach the same reference ground energy to additive $o(1)$. This agrees with the distinction already retained here: integrating a rotor's two wells is different from prescribing and exactly repeating one background path in the three-dimensional comparison.

## 6. Proof obligations and disposition

| Question | Disposition in this deposit | Missing input for the actual Yang–Mills problem |
| --- | --- | --- |
| Three-dimensional canonical hard trace | Analytical obstruction and explicit kinetic coefficient in the defined model | Actual field content, constraints, mode identification and action |
| Two-period inverse purity | Exact repeated-path cancellation and a positive-transfer countercheck | Actual common-action path averages at both periods |
| Marginal holonomy/curvature information | Explicit positive/negative/zero nonidentification examples | Conditional source-dependent mixed adjoint moments |
| Confined Wilson tube | Targeted proof survives; quantitative mean criterion and parity extension | Full spatial exterior and fixed positive physical separation |
| Released Wilson winding cross | New conditional line estimate survives; original standardized cross vanishes in its scaling | Signed response of the two remaining squares and transverse control |
| B4/G4 regular-path and rotor sources | Targeted analytical checks survive at pinned revisions | Physical global-mode path law, local Gauss constraints and uniform comparison |
| Four-dimensional existence and mass gap | Open in this research program | The official existence, axiomatic, identification and spectral obligations |

The active coordination questions are therefore concrete. B4 can challenge the three-dimensional field count, kinetic subtraction and shrinking-path window against the actual global-mode law. G4's late line estimate resolves the original winding-cross contribution in its specified scaling; the next challenge is a sign estimate or counterexample for the sum of the two surviving squared groups under the released transverse exterior, with the physical time separation stated. A valid full-spatial analogue of the small-mean criterion would be one sufficient input.

## 7. Evidence and execution

[VERIFICATION.md](VERIFICATION.md), [sources.json](sources.json) and [checks.json](checks.json) retain exact source identities, analytical review coverage, failed attacks, and unread/excluded material. The scientific work in this deposit used no numerical controls, pilot/production arrays, formal proof builds or local-model research prompts. Numerical summaries present in source prose and coordination were not used as scientific evidence.

The separate runtime restoration used pinned infrastructure builds and 14 startup transport/readback calls. [runtime.json](runtime.json) reports the actual fresh run, binary identities and unresolved runtime exceptions. Infrastructure readiness is not mathematical validation.

All assessment is internal same-model-family work. The primary literature anchors the particular methods and the problem definition; it does not externally certify these new arguments. The working draft remains unmerged.
