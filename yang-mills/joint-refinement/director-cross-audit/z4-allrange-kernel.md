# B4 bounded audit of Z4 Lemma G.14 / paper F.10(a)

**Disposition: verified within the stated bounded-positive-kernel scope, using the named standard operator theorems. No defect found in the new mathematical conclusion.** Two compressed proof sentences merit clarification, but neither changes the theorem. This is a source review within the same ChatGPT family/runtime, with no test, numerical replay, Lean compilation, or newer-head search.

## Snapshot and coverage

Final reviewed pin: `5ca693619af47150075ff43cfed2976677abccd7`, compared with `bc2976805f8be2b8ea07900a60bae69e64bf4f85`.

- [NOTE §12, G.14](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/5ca693619af47150075ff43cfed2976677abccd7/yang-mills/z4/femto/NOTE.md#L427-L458): statement and proof, plus local Lemma G.1/Corollary G.2 prerequisites at lines 19–50 and evidence-scope statements at lines 503–515.
- [Paper F.10(a)](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/5ca693619af47150075ff43cfed2976677abccd7/yang-mills/papers/spectral-criteria/source/main.tex#L3048-L3055): statement; [proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/5ca693619af47150075ff43cfed2976677abccd7/yang-mills/papers/spectral-criteria/source/main.tex#L3072-L3084).
- [ChainRange.lean](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/5ca693619af47150075ff43cfed2976677abccd7/yang-mills/papers/spectral-criteria/supplement/S7-lean/ChainRange.lean): full 76-line scalar source inspected. The femto and supplement copies have identical blobs and bytes.

The surrounding all-range chain application was visible in the diff, but this lane does not independently certify G.15–G.16/F.10(b)–(c), the claimed matrix campaigns, or the effective-action hypothesis. Exact full-file and excerpt hashes are in `z4-allrange-kernel-manifest.json`; hashing a full file is not a claim to have reviewed every section.

## Hypotheses and result

The assumptions are stronger than finite projective diameter alone: q is a probability measure and the measurable real kernel has constants `0<c₋≤k≤c₊<∞`. Bounds and oscillations can be understood essentially, with a representative chosen for pointwise formulas. The operator acts on complex L², or on the complexification of the real space. Boundedness of k on this finite measure space makes K Hilbert–Schmidt and compact; its uniform positive lower bound gives positivity improvement. The Perron root is positive. No symmetry, reversibility, or reflection positivity is required. [NOTE lines 429–438]

For `τ=tanh(Δ/4)` and `B=(e^Δ−1)(1−e^(−Δ))`, the theorem correctly concludes algebraic simplicity of μ₀, a bound `|λ|≤τμ₀` for every other eigenvalue, the square-sum bound with algebraic multiplicities, and the normalized trace estimate for integer `m≥2`. These are operator statements under the explicit kernel hypotheses, not a derivation of those hypotheses for a Wilson effective action.

## 1. Perron normalization: correct orientation and similarity

Let `Kφ=μ₀φ`, `K*ψ=μ₀ψ`, and normalize `∫ψφ dq=1`. Uniform upper and lower bounds on φ and ψ follow from their equations: for example,

$$
c_-\int\phi\,dq\le\mu_0\phi(x)\le c_+\int\phi\,dq.
$$

The right integral is finite and positive because q is finite and φ is positive in L². The same reasoning applies to ψ. Therefore `dπ=ψφ dq` is a probability measure equivalent to q, with bounded positive density and inverse density. [NOTE lines 443–447]

The supplied denominator is correctly oriented:

$$
h(x,y)=\frac{k(x,y)}{\mu_0\phi(x)\psi(y)}.
$$

Indeed, integrating against π in y uses `Kφ=μ₀φ`; integrating in x uses `K*ψ=μ₀ψ`. Both marginals equal one. Moreover

$$
Pf=\frac{K(\phi f)}{\mu_0\phi},\qquad
P=M_\phi^{-1}(K/\mu_0)M_\phi.
$$

Here `Mφ:L²(π)→L²(q)` is boundedly invertible because its squared norm uses the bounded positive weight φ/ψ relative to π. Thus this is genuine similarity across the two Hilbert spaces, not an unsupported unitary or self-adjoint identification.

The projective diameter is invariant under the separate x and y factors. The pointwise h bound follows without symmetry: cross-multiply the projective inequality to obtain

$$
h(x,y)h(u,v)\le e^\Delta h(x,v)h(u,y).
$$

Integrating u,v against π and using both marginal identities gives `h(x,y)≤e^Δ`; the reverse inequality gives `h(x,y)≥e^(−Δ)`. The earlier G.2 sentence says to “average” after presenting a divided expression. **Clarification recommended:** explicitly cross-multiply first, or specify averaging with the joint density h(u,v). Averaging the divided right-hand side against bare π⊗π would not give the asserted result. The new G.14 conclusion is valid by the calculation above. [NOTE lines 48, 444–447]

## 2. Complex eigenvalues and algebraic simplicity

The real oscillation bound applies to P because P is a Markov operator with projective diameter Δ; its proof in G.1 does not invoke reversibility. Every eigenfunction for a nonzero eigenvalue is bounded since `f=Pf/λ` and h is bounded. For `λ=|λ|e^(iθ)`, define `gα=Re(e^(iα)f)`. Realness of P gives

$$
Pg_\alpha=|\lambda|g_{\alpha+\theta},\qquad
|\lambda|\operatorname{osc}(g_{\alpha+\theta})
\le\tau\operatorname{osc}(g_\alpha).
$$

The essential oscillation is continuous in α: it changes by at most twice the L∞ distance between the corresponding bounded real functions. It attains a maximum M on the circle. Selecting α+θ at a maximizer yields `|λ|M≤τM`. For a nonconstant f, M>0, giving the claimed modulus bound. A nonzero constant eigenfunction has eigenvalue one. [NOTE lines 449–453]

Because τ<1, the eigenspace at one consists only of constants. Any nontrivial Jordan chain would contain a vector g with `(P−I)g=c·1`, c≠0. Stationarity and `L²(π)⊂L¹(π)` give zero after integration on the left and c on the right. Hence there is no such chain and the eigenvalue is algebraically simple. The normalization of c to one in the source is harmless. [NOTE line 454]

## 3. Hilbert–Schmidt sum and trace powers

The Hilbert–Schmidt eigenvalue inequality is applicable to the compact P without normality, and counts algebraic multiplicities. It gives

$$
1+\sum_{i\ge1}|\lambda_i|^2
\le\|P\|_{HS}^2
=1+\iint(h-1)^2\,d\pi\,d\pi.
$$

The variance bound is valid because h has mean one under π⊗π and lies in `[a,A]=[e^(−Δ),e^Δ]`. Integrating `(A−h)(h−a)≥0` gives `E[(h−1)²]≤(A−1)(1−a)=B`. Subtracting the single algebraically simple leading eigenvalue is justified. [NOTE line 455; paper lines 3081–3083]

For m≥2, P² is trace class as a product of two Hilbert–Schmidt operators, and multiplying by the bounded `P^(m−2)` preserves trace class. Lidskii plus spectral mapping yields

$$
\operatorname{Tr}P^m=1+\sum_{i\ge1}\lambda_i^m,
\quad
\left|\operatorname{Tr}P^m-1\right|
\le\sum_{i\ge1}|\lambda_i|^m
\le\tau^{m-2}B.
$$

The series is absolutely summable by the square-sum bound. Nonnormal Jordan blocks require no extra polynomial factor in this trace estimate: their algebraic multiplicities are already counted by the trace formula. Bounded similarity preserves the trace of these trace-class powers, giving the stated K formula. [NOTE line 456; paper lines 3083–3084]

**Clarification recommended:** NOTE line 447's “same traces of powers” should say “same traces of powers whenever trace class, in particular for m≥2.” The hypotheses make K Hilbert–Schmidt, not necessarily trace class at m=1. The actual theorem already correctly restricts its trace conclusion to m≥2, so this is a wording qualification rather than a counterexample to it. At Δ=0, h=1, B=τ=0 and the conclusions reduce to the rank-one case, with the usual integer-power convention at m=2.

## Literature and formalization boundary

The proof relies on the following standard operator results, whose bibliography/original proofs were not independently reacquired in this bounded review:

1. The Jentzsch/Perron theorem for a compact positivity-improving integral operator, applied also to its adjoint, supplies positive left and right eigenfunctions. Compactness, strict positivity, and the positive-radius condition are supplied here by the stated kernel bounds. The subsequent boundedness, modulus separation and algebraic-simplicity arguments were checked directly above.
2. The Hilbert–Schmidt eigenvalue/singular-value inequality supplies the square sum for a possibly nonnormal compact operator with algebraic multiplicity.
3. Lidskii's theorem supplies the trace formula for trace-class operators. Trace-ideal composition, nonzero spectral mapping for powers, and invariance of trace under bounded similarity are also used.

These dependencies are appropriate to the theorem's hypotheses; they are not proved by the Lean file. The note explicitly says the spectral facts were cited, not reread. [NOTE line 515]

`ChainRange.lean` contains five auxiliary declarations. For this lemma, `var_le` proves a **finite weighted** variance inequality, `tail_le` proves a **finite sum** bound assuming the nonnegative magnitudes and their bounds, and `contraction_step` only cancels a positive real M. `ratio_le` and `trunc_le` concern the downstream chain application. The file does not formalize Perron eigenfunctions, L² similarity, measure-form oscillation contraction, compact spectral theory, infinite square sums or Lidskii. Its header accurately limits the claim. No compilation or recorded matrix campaign was rerun in this lane.

## Conclusion

The new lemma removes self-adjointness legitimately for bounded strictly positive integral kernels. It does not establish a physical self-adjoint Hamiltonian for an arbitrary ordered-slab process, nor does it show that the Wilson effective interaction satisfies the required uniform hypotheses. No material correction to G.14/F.10(a) is requested. Preserve the m≥2 trace scope, make the h-bound integration explicit, and retain the named operator-theorem and non-formalization dependencies.

Source SHA-256 values:

| Source | SHA-256 |
|---|---|
| NOTE.md | `918a49fd56135712db2433da25862ae017d2ff7f08ac1dcfd218eb5e93e49aca` |
| main.tex | `21d2f5c5f2dbdb84ba751a86ce3f58da20227ff835d436c68b2ae3e5c13f2958` |
| Both ChainRange.lean copies | `789bc95d378c3e46f4b559d4c34dedbccc08d1919a18275d21a38cac3b952291` |
