# Z4 all-range chain delta: G.15/G.16 and F.10(b,c)

**Director B4 internal same-family audit, 29 November 2026 UTC.** Fixed final snapshot: `5ca693619af47150075ff43cfed2976677abccd7`; comparison snapshot: `bc2976805f8be2b8ea07900a60bae69e64bf4f85`. This is a bounded audit of the newly added blocking/truncation argument and its uniform consequence, plus targeted PDF/support synchronization. G.14/F.10(a) is assigned to the other mathematical lane; the new numerical/Lean programs to the evidence lane. No historical suite, Lean compiler, or LaTeX build was run here.

## Disposition

**Theorem G.15 and Corollary G.16, and paper F.10(b,c), pass this bounded mathematical audit conditional on G.14/F.10(a).** The finite-range block kernel is genuinely positive without requiring self-adjointness, the crossing count is correct, the two-period truncation cost is `4nW_r`, and choosing a common even block count before choosing the block length yields a regulator-uniform physical time. This supplies the previously unwritten all-range extension of the partition-function route.

It does **not** repair the different ordered-slab Hamiltonian argument in NOTE §3. That argument concerns conditional-expectation projections and invokes a self-adjoint Hamiltonian; the new theorem instead estimates partition traces of a nonself-adjoint positive kernel. Its validity does not make the old ordered path-block chain reversible.

The support qualification is now present in **both** the paper and NOTE. Close that note-synchronization item at this snapshot. The old 1+1 coefficient/tail-index errors and NOTE §3 slab claim remain unchanged.

Primary locators at the fixed snapshot:

- [NOTE](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/5ca693619af47150075ff43cfed2976677abccd7/yang-mills/z4/femto/NOTE.md): G.15 lines 460–480; BZ′/G.16 lines 482–503; support correction lines 159–161.
- [Paper source](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/5ca693619af47150075ff43cfed2976677abccd7/yang-mills/papers/spectral-criteria/source/main.tex): F.10(b,c), lines 3056–3071; proof lines 3085–3093.

## 1. Blocking, crossing count, and trace identity

Take positive integers `r≥1`, `m≥2`, and `n=rm`. The interaction family is the **same family of anchored shapes and functions** for all periods at a given regulator. A shape `J` contains zero, has nonnegative offsets, and has diameter `d=max J`.

After removing `d≥r`, each retained term anchored in a block has its last site less than `r` positions ahead of its first. It therefore lies either wholly inside the block or inside that block and its immediate successor. It cannot reach a third block. Write the truncated Hamiltonian as

$$
H_{r,jr}(x_0,\ldots,x_{j-1})
=\sum_{b=0}^{j-1}\left[U_r(x_b)+V_r(x_b,x_{b+1})\right],
\qquad x_j=x_0,
$$

where each block is in `S^r` and `U_r,V_r` contain exactly the anchored terms specified in G.15. With product block measure `q_r=q^{⊗r}`,

$$
k_r(x,y)=e^{-U_r(x)-V_r(x,y)}
$$

is the required one-step kernel. Each block supplies exactly `r` anchors, and the absolute sum of their interaction terms is at most `rW_0`. Consequently

$$
e^{-rW_0}\le k_r(x,y)\le e^{rW_0}.
$$

These pointwise bounds need not remain uniform as `r` grows. G.14 is applied at each fixed `r`; the uniform spectral estimates will depend on the projective diameter, whose bound does remain uniform.

For a fixed cut, a shape of diameter `d<r` crosses it precisely when its anchor lies in the `d` positions immediately preceding the cut. Both endpoints `0,d` belong to `J`, so gaps among its interior offsets do not change this count. Hence

$$
\operatorname{osc}V_r
\le\sum_{\operatorname{diam}J<r}\operatorname{diam}(J)\operatorname{osc}\Phi_J
\le C.
$$

The factor `e^{-U_r(x)}` cancels from a cross ratio. The four terms involving `V_r` therefore give

$$
\Delta(k_r)\le2\operatorname{osc}V_r\le2C.
$$

This is a bound on one oriented block transition. On a periodic two-block chain both cuts occur, through `k_r(x,y)k_r(y,x)`. No cut is omitted, and doubling `C` a second time inside the individual kernel bound would be unnecessary.

Since `j≥2`, the period `jr≥2r` exceeds the diameter of each retained shape; no retained shape aliases its own distinct sites around the circle. The block product counts every anchored term once, including the wrap-around cut. Thus

$$
\Xi_r(jr)=\int\prod_{b=0}^{j-1}k_r(x_b,x_{b+1})\prod_b dq_r(x_b)
=\operatorname{Tr}K_r^j.
$$

The identity also holds for a general probability spin space, not merely a finite matrix model. The bounded kernel is Hilbert–Schmidt. For `j≥2`, write `K_r^j=K_r^{j-1}K_r` as a product of Hilbert–Schmidt operators and use the trace/product kernel formula; the iterated convolution gives the displayed cycle integral. This avoids making an unjustified trace-equals-diagonal assertion for a merely measurable one-step kernel at `j=1`.

## 2. Periodic truncation and ratio

Under the stated periodization, the absolute sum of the discarded terms is at most `MW_r` on every spin configuration of the `M`-site circle. This remains true for long shapes whose offsets coincide modulo `M`: their values are still bounded by their original suprema. Integrating the pointwise comparison gives

$$
|\log\Xi(M)-\log\Xi_r(M)|\le MW_r.
$$

The coefficient in the ratio is therefore

$$
2nW_r+(2n)W_r=4nW_r,
$$

as asserted. It is not `2nW_r`.

For the same kernel `K_r` at periods `n` and `2n`, apply G.14 with

$$
\tau=\tanh(C/2),\qquad
B=(e^{2C}-1)(1-e^{-2C}),\qquad s_j=B\tau^{j-2}.
$$

If `s_{2m}<1`, then

$$
\frac{\Xi_r(n)^2}{\Xi_r(2n)}
\le\frac{(1+s_m)^2}{1-s_{2m}}.
$$

The Perron factors cancel because the same `K_r` occurs at block periods `m` and `2m`. Traces of these positive-kernel cycle products are positive even though individual non-Perron eigenvalues need not be real. Self-adjointness of `K_r` is unnecessary. Combining with truncation proves G.15/F.10(b).

**Scope clarification on periodization.** NOTE line 467 says the only property of periodization used is the logarithmic truncation bound. This should be read inside its stated common interaction-family setting. The tail bound alone would not suffice if the retained potentials could change independently with the period: a period-dependent onsite constant `b_M` would give `C=W_r=0` for `r≥1` but `\Xi(M)=e^{-Mb_M}`, so `\Xi(n)^2/\Xi(2n)=e^{2n(b_{2n}-b_n)}` need not be one. Such a family is excluded by G.15's common `Φ_J`, and is not a counterexample to the theorem as stated. The same-family matching is nevertheless a real obligation when transferring an external RG construction into BZ′.

## 3. Uniform `m`, then uniform `r`: explicit witness

The order of choices in G.16/F.10(c) is valid. The following quantitative choice, supplied by the root and checked in this lane, makes the uniformity and parity explicit.

Let `0≤ω<√5−2`, and define

$$
E_\omega=2\log(1+\omega)-\log(1-\omega),\quad
\delta=\log2-E_\omega>0,
$$

$$
\bar\tau=\tanh(\bar C/2),\qquad
\bar B=(e^{2\bar C}-1)(1-e^{-2\bar C}).
$$

The nonnegativity of `ω` is already forced by its role as a bound on absolute errors in a nonempty family. Since `\delta≤\log2`, choose one even integer `m≥2` satisfying

$$
\bar B\bar\tau^{m-2}\le\delta/8.
$$

Such an `m` exists because `\bar C<∞` implies `\bar\tau<1`. If `\bar C=0`, take `m=2`; all centered spectral remainder bounds vanish. Monotonicity in `C` gives a common bound `s_j≤\bar s_j` for every regulator, and

$$
s_{2m}\le s_m\le\delta/8<1/2,
\quad 2\log(1+s_m)-\log(1-s_{2m})\le4s_m\le\delta/2.
$$

Next choose a positive integer `r` satisfying

$$
4rm\bar M e^{-\kappa r}\le\delta/4.
$$

For `\bar M>0`, an explicit sufficient choice is

$$
r\ge\max\left\{1,
\left\lceil\frac2\kappa\log\frac{32m\bar M}{\kappa\delta}\right\rceil\right\},
$$

because `r e^{-\kappa r}≤(2/\kappa)e^{-\kappa r/2}`. If `\bar M=0`, take `r=1`. A negative logarithm in this sufficient expression causes no problem; the lower requirement `r≥1` remains.

Then `n=rm` is even, is at least `2r`, and is independent of the regulator. Both `n` and `2n` fall within the even-period hypothesis for the normalization errors. Their extensive factors `e^{nc}` cancel exactly, leaving

$$
\log(1+R_{\rm mesh}(n))\le\log2-\delta/4,
\qquad
R_{\rm mesh}(n)\le\bar R:=2e^{-\delta/4}-1<1.
$$

For the physical transfer operator, at the common physical time `T=rmu`, F.1 yields

$$
\operatorname{gap}_{\rm phys}\ge
\frac1{rmu}\operatorname{arcosh}(1/\bar R)>0.
$$

As elsewhere in the source, `u` must be the fixed physical coarse time compatible with the refinement. The trace/transfer interpretation is inherited from the actual box theory, not from treating the nonself-adjoint effective kernel as a Hamiltonian.

The short paper proof says to make `s_{2m}` small. For a transparent quantitative proof it is better to request small `s_m` (which also makes `s_{2m}` small), as the note already does. Both vanish as `m→∞`; there is no failed existence argument here.

An optional simplification of the assumptions is available: if `W_r≤\bar M e^{-\kappa r}` for every positive integer `r`, then

$$
C\le2\sum_J\operatorname{diam}(J)\sup|\Phi_J|
=2\sum_{r\ge1}W_r\le\frac{2\bar M}{e^\kappa-1}.
$$

Thus that full tail bound itself supplies a uniform crossing bound. It does not supply the common interaction family, compact-spin realization, lower density control, or small normalization error.

## 4. Scope of the new result

The new theorem closes the previous **conditional all-range proof step**. BZ′ itself remains a hypothesis on the Wilson partition functions. In particular, it requires a compatible common interaction family across the doubled time periods, a bounded real action on the stated spin space, uniform tails, and sufficiently small multiplicative error. The source explicitly says these have not been derived.

NOTE line 496 categorically says an RG produces exactly what BZ′ requests. Read as a claim that the hypotheses have already been supplied for this Wilson problem, that would overstate the evidence. The following paragraph correctly retracts such an inference by listing open obligations. Prefer describing BZ′ as the sought RG output. The paper's conditional status table and concluding paragraph maintain the correct boundary.

This lane does not certify G.14's cited operator theorems or the new numerical/Lean evidence; those have separate audit lanes. No favorable disposition here should be relabeled a complete formal proof, a new Wilson estimate, or an infinite-volume mass-gap result.

## 5. Support, old findings, and the 58-page reading copy

NOTE lines 159–161 now state the **weighted** support requirement, reproduce A4's `71/53` versus `72/53` example, and explain strict kernel positivity on finite Wilson/Villain lattices. This closes the prior NOTE synchronization defect. The paper also adds that example and conditions its first reciprocal-mean sentence directly; its earlier diagonal-product qualifier remains present. The obsolete PATHS invocation at NOTE line 158 is still present and is a separate historical/synchronization issue.

The old ordered-slab reversibility claim is still at NOTE line 71. The old `0.2489` coefficient remains at NOTE line 253 and paper line 2929. The incorrect `k=3` tail-index claim remains at NOTE line 263 and paper lines 2943–2944. The new theorem does not change those findings.

The new PDF is **58 pages, 513,876 bytes**. It contains the rank-one endpoint and support example on printed page 51, F.7's unchanged coefficient/index on page 54, and F.10 on pages 56–57. Metadata identifies `xdvipdfmx (0.1)` and creation time 29 November 2026, 03:52:46 UTC. The updated supplement reports Tectonic 0.15.0. This audit checked the deposited bytes, page count, targeted text, and hashes; it did not independently rebuild the paper.

| Artifact at `5ca693…` | SHA-256 |
|---|---|
| `source/main.tex` | `21d2f5c5f2dbdb84ba751a86ce3f58da20227ff835d436c68b2ae3e5c13f2958` |
| Deposited PDF | `55da825afc81546000ed6d035cf9e41528670bac91ebafc1a114730f9527079f` |
| `SUPPLEMENT.md` | `5bfb4f36f787daf7ed41405da4fb5440252fbbb97b1a0c365c2abeb333c96252` |
| `yang-mills/z4/femto/NOTE.md` | `918a49fd56135712db2433da25862ae017d2ff7f08ac1dcfd218eb5e93e49aca` |
| S16 `README.md` | `314ab334950235ffe0fa7eed4e065a3967eabbdd92c977cfcde0808b1463bcd2` |

The source, PDF, and S16 README hashes match their entries in `SUPPLEMENT.md`. The rank-one page locator in that manifest still says page 50, although the clause itself is on page 51. Original reports and earlier delta reports remain historical at their stated pins. The current identities are archived in [the source manifest](z4-allrange-source-manifest.json). PDF/text snapshots were inspected locally; the pinned upstream files are not duplicated in this deposit. No moving head beyond `5ca693…` was consulted.
