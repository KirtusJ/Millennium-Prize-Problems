# Micro-review of SECTION13 (Prop. G.17) — report
Control: control.txt = 0.272341. Counts: STANDS 22, DEFECT 1, NOT CHECKED 2. Predicates: met 13, failed 1 (own numerics, rerun met), measured only 4.

## 1. Verdict table
| Item | Verdict | Evidence |
|---|---|---|
| B1 two-sided G.17: log(1+R) <= log(1+R0)+4 δ n0 | STANDS | By hand: 2L(n0)−L(2n0) = [same for Z0] + 2d_{n0} − d_{2n0}; the c-terms cancel (2cn0−2cn0); 2d_{n0}<=2δn0, −d_{2n0}<=2δn0. Tests P1 20000/20000, P2 (random spectra, minimal δ, c up to 1e12) 5000/5000 |
| B1 factor 4 is sharp | STANDS | P1b: d_{n0}=δn0, d_{2n0}=−2δn0 gives equality (2000/2000) |
| B1 one-sided form, factor 2 | STANDS | By hand 2log(1+E1)−log(1+E2) <= 2ε since E2>=0. P3 20000/20000, incl. E=0, E at bound, E_{2n0} up to 1e6. Child confirmed independently (see 5) |
| B1 "nothing else assumed" | STANDS | Used: Z, Z0 > 0 and the two inequalities. Not used: n0 even, positivity/self-adjointness, R>=0 (R>=0 held in all 5000 spectral cases, measured). c cancels (P1c) |
| B1 criterion (1+r0)e^{4δn0}<2 ⇒ R<1 | STANDS | Immediate (1+R <= (1+R0)e^{4δn0}<2); P4 35 qualifying of 5000 random spectra, 35/35 hold. "Hypothesis Z = R<1" is taken from §11, not from G.17 |
| B2 Z=GΘ·M, 1<=M<=1+E | STANDS | §11 Corollary: m=0 term is 1 and all other terms >=0 (M>=1); θ(c,s)<=θ(c,0) and (m,Δ⁺m)>=|m|²/12 give M<=1+E |
| B2 1+R <= (1+R0)(1+E_{n0})² from one-sided form, ε=log(1+E_{n0}) | STANDS | Z0=GΘ, E_{2n0}>=0 from M>=1. P5a 20000/20000 including the lower half (1+R0)/(1+E_{2n0}) |
| B2 2log(1+E_{n0}) <= 4τN³e^{−u}/(1−e^{−3u}) | STANDS | 2τN³logθ(u,0), logθ<=θ−1=2Σe^{−uk²}<=2e^{−u}/(1−e^{−3u}). P5b v2 160/160 |
| B3 torus, unit volume, spacing L^{−N}; d=3 | STANDS (SUPPORTED) | text l.4, 12, 25–27 |
| B3 Wilson fermions, background mass m̄>0, small e, "fix gauge", mass and energy-density counterterms, K−<=Z_N(e)/Z_N(0)<=K+ uniform in N | SUPPORTED | l.28–30 (Wilson, Eq. 3), l.45–46, l.59–62, l.759–760. Caveat: gauge is a hierarchical axial gauge "more or less complete" (l.150–152) |
| B3 K± not explicit | SUPPORTED | l.61 "for some constants K±"; nothing else. No statement whether they depend on e or tend to 1 |
| B3 Theorem 2 informal | SUPPORTED | l.708 "looks something like the following" |
| B3 remainder bound e_k^{1/4}e^{−κ d_M(X)} | **DEFECT (OVERSTATED)** | l.719–722: it is a norm bound ‖E_k(X)‖_{h_k} with h_k = e_k^{−1/4} (extraction garbled: "hk = e − 1 4 k"), not a bound on the polymer itself. Section 13 drops the norm |
| B3 |ε_k|<=e_k^{1/4}, |m_k|<=e_k^{3/4} | SUPPORTED | l.713–718 |
| B3 formula e_k = L^{−(N−k)/2} e | SUPPORTED | l.532 (l.711 is garbled by the extraction: "e−(N−k))/2e") |
| B3 "global small-field region" | SUPPORTED | l.231, l.726–729 |
| B3 "works equally well for any finite volume" | SUPPORTED | l.74–78 ("not just unit volume"; infinite volume "new difficulties") |
| B3 large fields treated in cited papers, "complicated" | SUPPORTED | l.748–760 ("Things get rather complicated... can be overcome"). Not exactly "described as complicated" for the large-field treatment in the cited papers, only for the programme |
| B3 Bałaban YM d=3,4 cited, not read | SUPPORTED | l.67 |
| B3 full proofs in arXiv:2009.01156 | SUPPORTED | l.63, 811 (also refs [21],[22]) |
| B4 S1 (two tori, same box, same bare action) | STANDS as open | Text: tori cubic, T^{N'}_{−N}=(L^{−N}Z/L^{N'}Z)³ (l.25) and unit volume; "any finite volume" (l.74) suggests larger cubes, not T×2T boxes; nothing on counterterms across volumes. Not answered either way |
| B4 S2 (small constant per unit time) | STANDS as open | Thm 2 gives e_k^{1/4}-size remainders (consistent in form) but Thm 1 gives only constants K±; N−K=O(1) so e_K is O(e), not tending to 0. Not answered |
| B4 S3 (trace) | STANDS as open | Text: non-compact real A (l.29, 53), Grassmann fermions, hierarchical axial gauge delta-functions over the whole torus (l.128, 150). Fermion boundary conditions: NOT IN TEXT. No transfer operator. Leans against an easy trace identification |
| B4 S4 (reference satisfying Z) | STANDS as open; partial | Text l.758: the divisor is the free partition function Z_N(0), supporting "free reference for QED". Nothing on photon zero modes or on torons for SU(2) |
| Lean names Stability.ratio_shift / criterion / one_sided | NOT CHECKED | No Lean files in input |
| Proposition G.5 and definition of Hypothesis Z | NOT CHECKED | Not in input; R<1 taken from §11 |

## 2. Hypotheses each statement uses (and where stated)
- G.17 two-sided: the inequality at n0 and 2n0 for the same c (G.17 "Hypothesis"); δ>=0; Z, Z0>0 (implicit, needed for log; not stated in G.17). "n0 even" is stated but unused.
- G.17 one-sided: 0<=E_n<=e^{ε_n}−1 at n0 and 2n0 (stated); E_{2n0}>=0 is essential (P3b: with E_{2n0} in [−0.5,0) the bound failed in 5000/5000 trials; child gave eps=1, E1=e−1, E2=−0.5: 2.693>2).
- Criterion sentence: R0<=r0 uniformly, (1+r0)e^{4δn0}<2, and the §11 definition of Hypothesis Z as R<1 (stated in G.13, not in §13).
- Instance: Corollary of §11 (two-sided bound), Lemma G.12 decomposition; V=τN³ for the box N×N×τN (needs τN integer, unstated).
- Section 13 uses "E_{n0}" for the §11 E of the lattice with n0 time steps; E depends on the lattice (V), so E_{n0}, E_{2n0} differ; consistent with §11.

## 3. Failed predicates
- P5b (b1b2.py), 4 of 160 grid points (N=8, γ=0.1, all four τ), u=131.6, e^{−u}~1e−57: I computed log(1+2S) as log of a 60-digit sum, which rounds S away. Cause: **my own numerics**, not the target. Rerun b5b_v2.py with log1p: 160/160 met. Both result files kept.
- Not failures but expectations falsified, measured only: I expected δ could not be halved (P2 "half-delta"): 41 of 5000 random spectral cases exceed the bound with δ/2, as expected, so factor 4 is not improvable by this argument. P3b: negative E_{2n0} breaks the bound (5000/5000), as expected.

## 4. What I did not check
Proposition G.5; Lean files; the claim that the monopole term tends to zero (relies on §11's monotonicity for N>=18γ/π²; only the inequality to the quoted term was checked); §11's own proof of the Corollary beyond reading signs; the full QED papers (only the overview text); whether the extracted text omits equations (extraction is garbled in places: h_k, e_k). Literature checks are against the extracted text only, so "NOT IN TEXT" means not in the overview.

## 5. Delegated question and outcome
Delegated: Claim A (one-sided, log((1+E1)²/(1+E2)) <= 2ε for 0<=E1<=e^ε−1, E2>=0) and Claim B (two-sided algebra, 4δn0 attained), with control −ln tanh 1 and a question whether A survives E2<0. Returned (child/answer.md): both hold, A fails for E2<0 (counterexample above), 200016 and 200000 cases, 0 violations; child control 0.272341; child verify PASS. I read prog.py's predicates, reran it as rerun/prog.py (output file differs only in name; diff of result text: identical) and matched my own P1/P3/P3b. Its "pass" agrees with mine, but the same model family wrote both, so this is not independent review.

## 6. Commands to rerun (from this directory, PYTHONUTF8=1)
python C:/Users/donke/pcp-os/PCP_OS_Python/pcp_os.py check --ws pcp --name b1b2 --expect-exit 0 -- python b1b2.py   (result file must not already exist; ~33 s)
python C:/Users/donke/pcp-os/PCP_OS_Python/pcp_os.py check --ws pcp --name b5b_v2 --expect-exit 0 -- python b5b_v2.py
cd child && python prog.py   (writes result.txt only if absent; rerun/ copy writes result_rerun.txt)
python C:/Users/donke/pcp-os/PCP_OS_Python/pcp_os.py verify --ws pcp
Last verify line: "result: PASS (a local fact about these files; it authenticates nobody and says nothing about whether a finding is right)"
