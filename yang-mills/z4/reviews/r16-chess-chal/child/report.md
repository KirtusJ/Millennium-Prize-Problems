# Report
Control: control.txt = 1.000000 (midpoint rule, control.py).
Program: prog.py (predicates in docstring, fixed before running). Raw output: out_run2.txt (out.txt is the pcp-wrapped run's capture, empty because check captures stdout).

(a) P1 PASS: v(rho) >= v_low on 20000-pt grid in (0,1], 0 violations (min diff 4e-17 near small rho). P2 PASS: argmin of 24c-4.5 ln c = 0.1875, f=12.032894.
(b) Smallest N with 6*tau*N^3*b <= 0.01 (inequality also holds for all larger N up to 1e5):
- gamma=1,tau=1,eta=0.2: smallest any N=170 (even); smallest even 170
- eta=0.1: smallest any N=369 (ODD); smallest even 370
- eta=0.5: smallest any N=61 (ODD); smallest even 62
- gamma=2,tau=1/2,eta=0.2 (beta=2N, box side N, n=N/2 interpretation): smallest any 347 (ODD); smallest even 348 (n=174)
  (interpretation of "n=N/2" is mine: N is the side, n=N/2 reported.)
(c) P4 FAILED as strictly predicated (max ratio <= 1): max ratio = 1.0000000000000036. This is float roundoff: exact ratio = ((1-3/80)/(1-rho^2/5))^3 which equals exactly 1 at beta=1 (rho^2=c, 1-c/5=1-3/80) and is <1 for beta>1. So bound holds with equality at beta=1. C=19739703.4962974.
Counts: 6 pass, 1 fail (P4, roundoff-level, mathematically equality). Predicates: P1,P2, P3 x4 (tail holds), P4.

Rerun (from child/, PYTHONUTF8=1):
python C:/Users/donke/pcp-os/PCP_OS_Python/pcp_os.py check --ws pcp --name main --expect-exit 0 -- python prog.py
python C:/Users/donke/pcp-os/PCP_OS_Python/pcp_os.py verify --ws pcp
Last verify line: "result: PASS (a local fact about these files; it authenticates nobody and says nothing about whether a finding is right)"
(pcp ACR note at init: "ACR is not in use"; register is plain pcp log.)
