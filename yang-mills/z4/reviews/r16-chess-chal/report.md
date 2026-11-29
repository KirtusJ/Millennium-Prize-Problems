# Challenger report: Lemma G.18 / Corollary G.19 (r16-chess-chal)
Control: control.txt = 0.272341.

## Verdict table
| Item | Verdict | Evidence |
|---|---|---|
| C1 reflection positivity through site planes (Step 1) | STANDS, with a wording defect | 2D 4x2 Z_3 torus: Gram matrices of <F thetaF-bar> PSD (min eig/max ~ -1e-15) for 6 subsets, 200 random complex F real and >=0. The control without inversion of normal links is NOT PSD (-0.35). Defect: a torus needs TWO planes (a and a+N/2) to split it. The text says "a lattice plane". |
| C2 orbit (V/2 plaquettes, each hit by 2 blocks) | STANDS | Combinatorial count on 2x2x2, 4x4x4, 4x4x6, 4x2x2: V/2 distinct images, multiplicity 2 in every case. |
| C2 chessboard inequality <f> <= <prod f^(t)>^(1/V) | STANDS (tested, not proved) | 0 violations in 369 tests: 41 f (plaquette indicator + 40 random) x 3 beta x 3 cases (2x2 Z_4, 4x2 Z_3, 2x2x2 Z_2). Max lhs/rhs 0.999. The control (product over V/2 cubes only) violates, so the test is sensitive. Not tested: any 3D torus with a side >= 4 (state space too large), and non-abelian groups. |
| C3 Steps 4-6 bound, c=3/16, C | STANDS | v >= v_low on a 2000-point grid; argmin c = 0.187500; b <= C beta^4.5 e^{-beta eta/2} with max ratio 1 at beta=1 (equality). I re-derived each step by hand. |
| C3 table: eta=0.2, gamma=1 -> N=170 | STANDS | Own program and the delegated child both give 170 (tau=1). eta=0.1: 369, which is odd, so the smallest even N is 370. eta=0.5: 61, so 62 even. |
| C4 threshold K > 15/4 | STANDS | Exponent 3+9/2-2K; numeric slope at K=4 is -0.5000. |
| C4 identity 1+R = (1+R^sm)(1-p_2n)/(1-p_n)^2 | DEFECT (conditional) | R is not defined in this section. With the natural 1+R = Z(2n)/Z(n)^2 and Z^sm = Z(1-p), one gets 1+R = (1+R^sm)(1-p_n)^2/(1-p_2n). The factor is inverted. The stated form held in 0 of 1000 random draws and the derived form in 1000. If R is defined as the inverse ratio, the statement is right. The statement does not say. The factors still tend to 1, so the qualitative conclusion is unaffected. |
| C4 3+1 claim | STANDS | beta = (11/(3 pi^2)) ln N + b0 checked by hand (beta_0 = 11/(24 pi^2) for SU(2)). The exponent beta*eta/4 follows from four sharing blocks (V/4 orbit plaquettes) and v^-4 from 4V links. At eta=2 the bound is >= e^30 for N in [2,1e12], b0 in {0,1,2,4,8,12,20}, and for every c scanned. "Never below 1" holds, more strongly than stated. |
| C5 summary sentences | STANDS with caveat | See below. |

## Hypotheses each statement uses (and where stated)
- Lemma: sides even (Setting); beta >= 1 (Lemma, so rho<=1 and the sin bound applies); eta in (0,2].
- Step 1 needs a real, reflection-invariant action. This holds for Re Tr, but is not stated.
- Step 2 needs the chessboard estimate for link variables with site reflections. It is cited from spin-system sources, "not reread" and "not written out".
- Step 3 needs f^2 = f.
- Corollary: union bound; the Lemma applied to boxes N x N x n and N x N x 2n (both even).
- The identity needs a definition of R, which is absent from this section.

## Failed predicates
- P3f (identity as written). Cause: a defect of the target, or an undefined R; not my expectation.
- P1b/P2c controls were expected to fail and did, which is what they are for.
- Child P4 (max ratio <= 1) failed at 1+4e-15. This is roundoff, because equality holds at beta=1. My own P3c used a 1e-12 tolerance.
- No predicate of mine failed because of my own expectation.

## Not checked
- Step 2 for SU(2) itself, and any 3D torus with a side >= 4. The only 3D exact case is the degenerate 2x2x2, where the cube is the whole torus.
- Non-abelian reflection positivity. The sign and conjugation argument is group-independent, but only abelian cases were run.
- Proposition G.17 and the Lean names LargeField.ratio_identity / ratio_bounds. I had no access.
- Whether tau=1 is the intended case for the table. tau=1/2, gamma=2 was covered only by the child.

## C5: summary sentences
- The section header says "proved, given the chessboard estimate". That is honest, because Step 2 is only cited and the iteration for link variables with site reflections is not written out. The cited sources are for spin systems and were not reread.
- "Reflection positivity through planes between sites ... not used" is fine.
- On a torus the iteration needs the double-plane structure. It is silent on this, and it is the only gap I found in Step 1.
- The Lemma label "Lemma G.18" carries "proved" in the heading even though its Step 2 is cited. The heading qualifier covers this.

## Delegated question and outcome
I delegated an independent recompute of b, the v >= v_low bound, the argmin of c, the constant C and the N tables. The control (integral of the Haar density = 1) was answered first. The child returned 6 pass, 1 fail (the roundoff above) and N=170, 369, 61. I reran the numbers in p3 and got the same values. Its register's `pcp verify` ended with PASS.

## Counts
Met 16, failed 1 (P3f), measured only 5.

## Rerun (PYTHONUTF8=1, from this directory; result files must not exist)
python C:/Users/donke/pcp-os/PCP_OS_Python/pcp_os.py check --ws pcp --name p1 --expect-exit 0 -- python p1_reflection_positivity.py
python C:/Users/donke/pcp-os/PCP_OS_Python/pcp_os.py check --ws pcp --name p2 --expect-exit 0 -- python p2_chessboard.py
python C:/Users/donke/pcp-os/PCP_OS_Python/pcp_os.py check --ws pcp --name p3 --expect-exit 0 -- python p3_bounds.py
python C:/Users/donke/pcp-os/PCP_OS_Python/pcp_os.py verify --ws pcp
