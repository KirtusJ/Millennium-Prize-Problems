# Challenge report: section 12 (Lemma G.14, Thm G.15, BZ', Cor G.16)
Control: control.txt = 0.272341 (-ln tanh 1).

## 1. Verdict table
| Item | Verdict | Evidence |
|---|---|---|
| G.14(a) |λ_i|<=τμ0 | STANDS | 6000 random/near-cyclic/circulant/Jordan-like instances (n 2..12, nonuniform q) + 63 hill-climbs + child's 63,000: max ratio 1.000000000000 only at the symmetric equality case; mp(40) gives 0.99999999999999909. Rotation argument g_α=Re(e^{iα}f), P g_α=|λ|g_{α+θ}, re-derived by hand: correct. |
| G.14(a) simple μ0 | STANDS | No Jordan chain at 1 (integrate (P-1)g=1 against π); 0 non-simple cases numerically. |
| G.14(b) Σ|λ|²<=B | STANDS | Best ratio 0.067 (mine), 0.072 (child): very slack. Weyl/Schur Σ|λ|²<=‖P‖²_HS valid after similarity (same spectrum); e^-Δ<=h<=e^Δ re-derived: integrate the cross-ratio inequality over x' (left marginal) then y' (right marginal): both identities are used and suffice. Variance bound (b-1)(1-a) correct. |
| G.14(c) m=2..20 | STANDS | Max |Tr-1|/(τ^(m-2)B) = 0.070 over 6000 + 63 climbs incl. near-degenerate pairs. |
| G.15 truncation M·W_r | STANDS | 420 cases (M=3..2n, incl. wrapped M<diam), 0 failures. |
| G.15 "diam J anchors cross a cut" | STANDS | 106 shape checks programmatic, 0 failures (needs diam J<r, which truncation gives). |
| G.15 Δ(K)<=2 osc V<=2C | STANDS | 60/60 exact block kernels. |
| G.15 Ξ_r(jr)=Tr K^j | STANDS | 120/120. |
| G.15 final inequality | STANDS | 50 qualifying chains (s_2m<1), 0 failures; max(lhs-rhs)=-0.59 (large room). I did not run an adversarial climb on it. |
| √5-2 threshold | STANDS | (1+ω)²/(1-ω)<2 <=> ω²+4ω-1<0 <=> ω<√5-2. |
| Cor G.16 logic (m then r) | DEFECT (minor) | BZ' gives ω(n) only for EVEN n; the corollary takes any n=rm. n=rm must be even (choose m or r even); not stated. Easily repaired, but as written the step is a gap. Also R_mesh is not defined in the section. |
| "Two hypotheses of G.7 drop out" | NOT CHECKED | Theorem G.7 is not in the input. |
| BZ' vs "positive kernel of finite Δ" | see §2 | incomparable, not simply weaker. |

## 2. Hypotheses used and where stated
- G.14: k measurable, 0<c-<=k<=c+, q probability (stated in Setting). Jentzsch, Weyl, Lidskii are cited, not reread by author nor by me. Hypothesis of G.1 (Δ<∞) used for h; bounds on h derived.
- G.15: Φ_J bounded real; W_0<∞; C<∞; periodisation property |log Ξ(M)-log Ξ_r(M)|<=M W_r (shown to hold pointwise, I tested it); m>=2; s_2m<1; n=rm; uniform q on S (compact S, bounded block kernel). Implicit: shapes have offsets >=0 and finite diameter; spin law q is the same at all sites.
- BZ': compact S, uniform bounds C̄, M̄, κ, ω<√5-2, EVEN n, Z=e^{nc}Ξ(1+ω). Relation of Z (box×nu) to the periodic chain Ξ is assumed, not tested.
- Comparison: a positive kernel with c-<=k<=c+ and finite Δ is a G.15 chain with one shape {0,1}: write log k=a(x)+b(y)+V with V(x0,.)=V(.,y0)=0, |V|<=Δ, so C<=2Δ, W_r=0 (r>=2). So BZ' covers every kernel of G.14's own setting (BZ' is the weaker, more general hypothesis there). But a kernel with only Δ<∞ and unbounded a(x),b(y) (no c±) is not covered by BZ' (W_0<∞ fails) and G.14 does not treat it either. So: BZ' is weaker than "bounded positive kernel of finite Δ" and incomparable with "only finite Δ". Quantitative constants differ (C̄ vs 2Δ̄).

## 3. Failed predicates
- p1_matrix.py v1 (result_p1.txt kept): P3 and r1 reported inf/violations (99). Cause: MY implementation error (the docstring's absolute slack 1e-12 was not coded; τ^(m-2) fell below double roundoff, and Δ=0 gave 0/0). Not a defect of the target. Fixed in p1b_matrix.py (result_p1b.txt): 0 violations. PCP register records K1 as unmet expectation.
- Child search_v1: exit 1 because two mp-40 rechecks gave 1+2.4e-12 with Δ≈400 (entries spanning e^190); at 100 and 300 digits 0.99999999999999995. Precision artifact of my/its 40-digit instruction, not a target defect (I reran recheck.py).
- Cor G.16 evenness: my own expectation was wrong? No: it is a real (minor) gap of the text.

## 4. Not checked
Theorem G.7/Remark G.9; Proposition G.5 and Hypothesis Z; Lean items (contraction_step, var_le, tail_le, trunc_le, ratio_le) not run; Jentzsch/Lidskii in infinite dimension (only finite S tested; q uniform in chains); continuous S; adversarial optimisation of the G.15 inequality; any derivation of BZ' itself (author says open); chains with ω perturbation. Large-Δ regime is vacuous (τ→1, B huge).

## 5. Delegated question
To child/: "find a positive non-symmetric matrix (n 2..12, any q>0) with |λ2|/μ0 > tanh(Δ/4) or Σ|λ/μ0|² > B". Control 0.272341 correct; 2x2 control tanh(1), Δ=4 passed. Returned: no counterexample in 63,000 instances; best 1.0000000000000098 in doubles = equality/roundoff, 0.99999999999999995 at 100/300 digits; sum ratio best 0.0716. I reread control.txt and reran recheck.py (same numbers); child's verify: PASS.

## 6. Counts
Met, failed, measured only: matrix claims (a),(b),(c): 3 stand, 0 fail; chain checks T0-T6: 1,016 met, 0 failed (p2); p1 v1 predicate failure 1 (own error); measured only: G.16 evenness gap (analysis), BZ' comparison (analysis).

## 7. Rerun
cd C:/Users/donke/z4-workers/r12-chal; export PYTHONUTF8=1
python C:/Users/donke/pcp-os/PCP_OS_Python/pcp_os.py check --ws pcp --name p1b_matrix --expect-exit 0 -- python p1b_matrix.py   (delete result_p1b.txt first; the script refuses to overwrite)
python C:/Users/donke/pcp-os/PCP_OS_Python/pcp_os.py check --ws pcp --name p2_chain --expect-exit 0 -- python p2_chain.py   (delete result_p2.txt first)
python C:/Users/donke/pcp-os/PCP_OS_Python/pcp_os.py verify --ws pcp
Last verify line: "result: PASS (a local fact about these files; it authenticates nobody and says nothing about whether a finding is right)"
Child: cd child; python recheck.py
