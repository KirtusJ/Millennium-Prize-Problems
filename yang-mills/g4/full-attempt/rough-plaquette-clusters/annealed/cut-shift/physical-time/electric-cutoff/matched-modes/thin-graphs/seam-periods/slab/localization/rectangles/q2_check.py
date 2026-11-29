"""Recompute the three public seam outputs from the pinned git objects; no Monte Carlo rerun."""
import json
import math
import re
import subprocess


def main():
    # Pin the source objects independently of the current PR head. A fresh clone needs PR 36.
    rev='6c09a18b7ba4b032691259e52770662c2d278d58'
    names=['v2_meas_d3L4n4b4Q10','v2_meas_d3L4n4b4Q16','v3_meas_d3L4n4b4Q16s2032']
    runs=[]
    for tag in names:
        path='yang-mills/z4/femto/seamratio_'+tag+'_result.txt'
        raw=subprocess.check_output(['git','cat-file','blob',rev+':'+path])
        rows=[tuple(map(float,m)) for m in re.findall(rb'a=([.0-9]+) w=([.0-9]+) <dS>=([+.0-9-]+) \+- ([.0-9]+)',raw)]
        assert len(rows)==(10 if tag==names[0] else 16)
        mean=-4*sum(w*x for a,w,x,s in rows)
        er=4*math.sqrt(sum((w*s)**2 for a,w,x,s in rows))
        official=re.search(rb'log Gamma = ([.0-9]+) \+- ([.0-9]+)',raw)
        assert abs(mean-float(official[1]))<0.00016 and abs(er-float(official[2]))<0.00002
        runs.append((mean,er,rows))
    n,q,r=runs
    q2=abs(r[0]-n[0])
    tol=4*math.hypot(n[1],r[1])
    assert q2<tol and math.exp(r[0]+4*r[1])>2
    diff=[-4*a[1]*(a[2]-b[2]) for a,b in zip(r[2],q[2])]
    assert abs(sum(diff)-(r[0]-q[0]))<1e-12
    z=(r[0]-q[0])/math.hypot(r[1],q[1])
    print(json.dumps(dict(source=rev,node_counts=[len(k[2]) for k in runs],
        log_and_binned_errors=[k[:2] for k in runs],Q2_difference=q2,Q2_threshold=tol,
        same_order_seed_difference=sum(diff),nominal_difference_in_binned_errors=z,
        signed_seed_changes_by_node=diff,independent_run_M1=math.exp(r[0]+4*r[1]))))
if __name__=='__main__':
    main()
