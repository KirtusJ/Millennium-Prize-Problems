# Challenger report (lattice route, Sections 3.1, 4, 6, 7, summaries)
Same model family as the author; not independent review. Checked against the CURRENT sources
(.../existence-and-mass-gap-conditional/source/, read 4 Dec 2026 after the resume), after a first pass on the staged copy.
No patch file written: findings are for the director to place.

CONTROL: 32 lattice steps. rho=1/4: 2^-64. rho=exp(-3a): exp(-3/2) = 0.223130.

## Verdicts
1. Lemma 3.1: STANDS. Exact Gram-matrix test (all F in A_+, not samples) PSD in 30/30 cases, blocks rank one as the proof says. Negative controls violate.
   - WORDING: for L=1 the edge joining the two fixed hyperplanes is not literally covered by "in the open slab or joining it to a fixed hyperplane".
   - Positive: beta>=0 is not used (X1: PSD at beta=-1); it is needed only for the between-sites reflection (X2b fails at beta=-1).
   Lemma 3.2: STANDS. WORDING: "lattice state at coupling beta" is defined by properties that do not mention beta (product Haar measure qualifies for every beta). Theorems A, C only use RP and symmetry, but Sec. 8.3 "gamma(beta)" and L1 "at coupling beta_n" then carry no content.
2. Definition 4.1: STANDS (support claim, B, (P2)). WORDING: Def 4.1 asks for a countable label set with involution, Sec. 7.1 uses words over all of F; a *-stable countable basis containing the label Theta should be fixed. Theta is both a label and the reflection in F_h. L8 refers to itself ("L1 to L8 hold for every G").
   L4 vs L4w: L4 implies L4w only given L1-L3 (K_f = B(f,f)-|B(1,f)|^2); not stated. L4 is stronger than needed: by Prop 6.3, limsup gamma_n/a_n >= m already gives Theorem 6.4(ii).
3. Lemma 6.1, Lemma 6.2(a)-(d), Prop 6.3, Theorem 6.4(i)-(iii), Theorem 6.6, Cor 8.1: STANDS (each step checked; cases g=0, g=inf, gamma_n=inf with k_n>=1 fine; factorisation and induction correct; c_i real by reality of S).
   - Theorem 6.6 can be sharpened: limsup gamma_n/a_n <= inf spec(H restricted to Omega-perp), which is 0 when the vacuum is degenerate (then gamma_n/a_n -> 0), whereas Delta=+inf is possible there.
   - Cor 6.7 WORDING: "gamma_n/a_n is bounded" should be "limsup < inf" (finitely many gamma_n may be +inf, e.g. beta_n=0).
   - Theorem 6.4(iv): the revised proof closes the density gap. Residual GAP (small): if the positivity space of [OS1] is the time-ordered one, equality of its Hilbert space with H needs one more line; the spectral conclusion does not depend on it.
   - Remark 6.5(2): for fields odd under theta the form (4.1) itself must change, not only Lemma 6.2(b),(c).
4. Lemma 7.1, Theorem 7.2(i)-(v): STANDS given E1, E2, E4-E8 and (3.4). The E2 omission for (v) that I found in the staged copy is already corrected in the current sources. (i): E6 is used only for the "if" direction. Lemma 7.1(b) WORDING: "every class in H^s" should be "every class [f], f in V_+".
   Remark 7.7 WORDING: "without loss" is false in one direction: Sigma(m) for the selected phase does not give Sigma_mix or a gap of H^mix, and a gap of H^mix gives a.e. phase, not xi_* (Remark 7.6 says so).
5. SUMMARIES (all still present in the current sources):
   a. Table 1, R2 lattice route lists "L1-L3, L6, L7" but R2 includes a unique vacuum, which Theorem 6.4(iv) takes from (ii), i.e. L4 or L4w. GAP in the table.
   b. Table 1, R7 "L5 (Theorem A(iii))": L5 alone does not give finite mass. Counterexample computed (G5c): two-phase mixture, L5 holds, H=0 on a 2-dimensional space, Delta=+inf. Needs L4/L4w with it.
   c. Theorem A (Sec. 1.4) hypotheses: "reflection-positive, translation-invariant states" omits invariance under the hypercubic point group, which conclusion (i) and Lemma 6.2(c) use; fields must also be point-symmetric.
   d. Sec. 1.4: "m a_n <= gamma_n" should be "(m-o(1)) a_n <= gamma_n" (L4 is a liminf; Cor 6.7 has m-eps).
   e. Sec. 1.4 "exponentially small in the inverse coupling", Sec. 9(2) "inverse bare coupling": the paper calls beta the coupling (L1, G3) and the bare coupling (G4); the quantity is exponentially small in beta.
   f. Sec. 9(2): "Sigma(m) ... in any of the forms of Table 2" and "By Section 8 a proof must ...": the a.e.-phase form does not give Sigma; L4/L4w are not forms of Sigma; the window and the lattice-unit obstruction are proved for L4 on Z^4 with a joint limit only (Sec. 8.2 says so itself).
   g. Sec. 1.3 "The lattice route has eight [stipulations], L1 to L8": L1, L2 are choices (Sec. 4.2, Appendix C). "If any of the nine fails ... nothing else in the paper changes": Sec. 8.2 and Tables 1, 3 use E3, E9.
   h. Sec. 3.3: "cannot hold with a constant that survives a_n -> 0" should add "along a sequence with a non-trivial limit" (it can hold, with a trivial limit).
   i. Abstract: "the stipulation" met "at a fixed lattice coupling only" is by grammar Sigma, but the record concerns the lattice gap (L4).
   Abstract items First/Second/Third, Theorem B, Theorem C, Table 2, Table 3: agree with the proved statements.

## Hypotheses used and where stated
point symmetry of mu_n and O_i: L1/L2 (statement by reference), missing in Theorem A's own sentence (GAP c). E2 for 7.2(v): now in the statement. Antilinearity of the label conjugation: nowhere (GAP, minor). Uniform rate over all local functions for gamma>0 in G3: now in the text.

## Computed
rp_lattice.py: Z2, Z3, Z5, S3 on tori 2x2, 4x1, 4x2, 4x3, 2x2x2, up to 4.3e7 configurations, beta 0.3, 1, 2.5.
gauss_limit.py: 1-d Gaussian chains (two masses), fixed-mass chain, two-phase mixtures; (5.4) 1422 checks, convergence error 7e-7 at a=1/512, (6.1), effective masses, triviality, degenerate vacuum.
FAILED PREDICATES KEPT: NC2 3/12 (Z3 on 4x1: defect of my control, plaquette independent of time-like edges); X2b 2/6 (recorded exploration). G4 sub-check on D_n(k) is vacuous (D_n(0) ~ 1e-193).

## Not checked
Section 5 (given). OS/Wightman sources. Gauge group proper (continuous G); dimension 4; 2-d Gaussian field; tori version of Remark 6.5(1) numerically; Section 8.3 literature claims; the second run of gauss_limit.py in a fresh directory (byte comparison not done).

## Rerun (from the working directory, fresh output directory each time)
python3 rp_lattice.py <newdir>/rp_quick.json quick     (65 s)
python3 rp_lattice.py <newdir>/rp_full.json full       (443 s)
python3 gauss_limit.py <newdir>/gauss.json             (369 s)
