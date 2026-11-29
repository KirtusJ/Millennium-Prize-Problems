"""Completion of the three-site run of convexstep.py. The run of 28 November (log convexstep_run2_log_stopped.txt,
command `python3 convexstep.py convexstep_result.txt`, 2 BLAS threads) was stopped by the harness's two-hour limit
after system B, a = 0.5, case "cosh"; it writes its result file only at the end, so none was written.
This program computes ONLY the three missing cases (system B, a = 0.5: (phi1-phi2)^4, (phi1+phi2)^4, |phi1|+|phi2|)
with the functions of convexstep.py unchanged (imported by text), writing each line as soon as it is computed, and then
evaluates the predicates D1, D2, D3 and X1 of convexstep.py (unchanged) over the stopped log plus these lines.
Usage: python3 convexstep_complete.py STOPPED_LOG OUT   (run in a directory containing convexstep.py)"""
import sys, re, os, numpy as np
LOG,OUT=sys.argv[1],sys.argv[2]; sys.argv=['convexstep.py','/dev/null']
src=open('convexstep.py').read(); src=src.split("out=[]; D1=D2=D3=True")[0]; exec(src)
fd=os.open(OUT,os.O_CREAT|os.O_EXCL|os.O_WRONLY); f=os.fdopen(fd,'w')
def emit(s): f.write(s+"\n"); f.flush(); print(s,flush=True)
S=setup('B',22,4.6,0.5); emit("system B, a = 0.5: gamma_0 = %.8f (recomputed; must equal the stopped log)"%S['g0'])
names=["(phi1-phi2)^4","(phi1+phi2)^4","|phi1|+|phi2|"]
for name,Vf,convex in cases:
    if name not in names: continue
    g,full=gamma_opt(S,Vf(S['phis'])); emit("  %-26s gamma_opt %.8f  ratio to gamma_0 %.6f  (1 - lambda_1^2 = %.6f)"%(name,g,g/S['g0'],full))
lines=open(LOG).read().splitlines()+open(OUT).read().splitlines()
D1=D2=D3=True; X1=True; cur=None; g0=None; nB05=0
for ln in lines:
    m=re.match(r"system (\w), a = ([\d.]+): gamma_0 = ([\d.]+)",ln)
    if m: cur=(m.group(1),float(m.group(2))); g0=float(m.group(3)); continue
    m=re.match(r"\s+(.+?)\s+gamma_opt ([\d.]+)\s+ratio",ln)
    if not m or cur is None: continue
    name=m.group(1).strip(); g=float(m.group(2)); tol=1e-5 if cur[0]=='A' else 5e-3
    if cur==('B',0.5): nB05+=1
    if name=="free":
        ok=abs(g/g0-1)<tol
        if cur[0]=='A': D1&=ok
        else: D2&=ok
    elif name.startswith("fine double well"): X1&=g<g0
    else: D3&=g>=g0*(1-tol)
emit("cases of system B, a = 0.5 counted: %d (expected 8)"%nB05)
for nm,v in (("D1",D1),("D2",D2),("D3",D3)): emit("%s %s"%(nm,"MET" if v else "FAILED"))
emit("X1 %s"%("as expected" if X1 else "NOT as expected")); f.close()
