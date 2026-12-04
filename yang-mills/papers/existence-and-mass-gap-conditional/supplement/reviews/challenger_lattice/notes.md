# Challenger notes (lattice / sections 3.1, 4, 6, 7, summaries)

## CONTROL (answered first, before reading targets in detail)
Positions 0 and 1/2 at spacing a=1/64 are |j-k| = (1/2)/(1/64) = 32 lattice steps apart.
- rho = 1/4: Cov = (1/4)^32 = 2^(-64)  (~5.42e-20).
- rho = exp(-3a): Cov = exp(-3a*32) = exp(-3/2) = 0.223130 (6 s.f.).
Point: fixed lattice-unit decay gives a covariance that vanishes at fixed physical separation as a->0; decay scaled with a gives a finite physical rate (3).

## Run 1: rp_lattice.py quick
Command: python3 rp_lattice.py run_rp_quick/rp_quick.json quick   (exit 0, 65 s)
Predicates fixed in the docstring before the run.
- S0 24/24, R1 24/24 (worst min/max eig -2.4e-15), R1r 24/24, R2 24/24 (blocks rank one, as the proof's |I(U0)|^2 says).
- NC1 15/15 violate (min/max = -1.000): test can fail.
- NC2 9/12: FAILED PREDICATE KEPT. The three failures are Z3 on the 4x1 torus: with spatial period 1 and an
  abelian group the plaquette U_t U_s(t+1) U_t^-1 U_s(t)^-1 does not depend on the time-like edge, so dropping
  the inversion changes nothing. Defect of my control, not evidence about the lemma. On Z3 2x2, S3 2x2, S3 4x1
  the control does fail positivity (min/max from -0.04 to -0.50), so "orientation carried along" is needed.
- NC3 9/9 violate.
- X1 5/5: site reflection is PSD also at beta=-1 (the proof never uses beta>=0; only w_p>0).
- X2a 18/18 link reflection PSD for beta>=0; X2b: at beta=-1 link reflection is NOT PSD on S3 4x1, Z3 4x1 (min/max -0.48).

## Run 2: rp_lattice.py full (exit 0, 443 s)
Command: python3 rp_lattice.py run_rp_full/rp_full.json full
S0 30/30, R1 30/30, R1r 30/30, R2 30/30 (adds Z2 2x2x2, 16.7M configs, and Z3 4x2, 43M configs). NC1 15/15, NC2 9/12 (same 3 failures of the control, kept), NC3 9/9, X1 5/5, X2a 18/18, X2b 4/6.

## Run 3: gauss_limit.py (exit 0, 369 s)
Command: python3 gauss_limit.py run_gauss_1/gauss.json
All predicates hold: G0, G1 (1422 checks of (5.4)), G2 (rel err at n=9 <= 7e-7, rate ~a^2), (6.1) with g=M, G3 (gamma_n/a_n -> M from below; eff masses >= M), G4 (fixed lattice mass: limit = product of constants, B(f,f)-|B(1,f)|^2 ~ 1e-193 at n=9), G5a (mixture: gamma=0 witnessed), G5b ((6.1) with g=M violated in mixture, as expected with g=0), G5c (MIXFX: L5 holds, D constant in t, H=0 on 2-dim space, Delta=+inf: L5 alone does not give finite mass).
Note: the G4 sub-check on D_n(k) is vacuous in effect (D_n(0) itself is ~1e-193); the content is D_n(0)->0.

## Resume after usage limit; coordinator says paper changed; current sources in .../existence-and-mass-gap-conditional/source/
