"""Replay the same Wilson fields for the flowed autocorrelation and one off-graph heatbath bank."""
import argparse
import json
import numpy as np
import matched
from matched import original, ym


def redraw_x_links(U, t, rng, beta):
    n=U.shape[2]
    # One entrance time, x direction, y even and z odd. No plaquette contains
    # two selected links, and none is on the graph of 2-link blocked edges.
    assert n%2==0
    mask=np.zeros((n,n,n),dtype=bool)
    mask[:,0::2,1::2]=True
    staples=ym.staple(U,1,range(4))[t][mask]
    norms=np.linalg.norm(staples,axis=-1)
    positive=norms>0
    values=np.empty_like(staples)
    if np.any(positive):
        new=ym.random_su2_from_x0(ym.sample_x0(beta*norms[positive],rng),rng)
        values[positive]=ym.qmul(new,ym.qdag(staples[positive]/norms[positive,None]))
    if not np.all(positive):
        haar=rng.normal(size=(np.count_nonzero(~positive),4))
        values[~positive]=haar/np.linalg.norm(haar,axis=-1,keepdims=True)
    one=U[:,t:t+1].copy()
    one[1,0][mask]=values
    return one


def diagnostics(rng):
    def measure(U,side,beta):
        flowed=matched.lines_of(ym.flow(U,[side**2/16],1/32)[2],side)
        fs={k:matched.square_from_lines(flowed,*k,side) for k in matched.PLANES}
        result=dict(flow=float(np.mean([x.mean() for x in fs.values()])),
                    flowed_drop=float(np.mean([((x-1)*(original.sym_shift(x,side)
                                             -original.sym_shift(x,2*side))).mean() for x in fs.values()])))
        if side==2:
            t=int(rng.integers(U.shape[1]))
            outputs=[]
            for _ in range(2):
                single=redraw_x_links(U,t,rng,beta)
                lns=matched.lines_of(ym.flow(single,[side**2/16],1/32)[2],side)
                outputs.append({k:matched.square_from_lines(lns,*k,side)[0,::2,::2,::2] for k in matched.PLANES})
            thin=matched.lines_of(U,side)
            res2,orth=[],[]
            for k in matched.PLANES:
                change=outputs[0][k]-outputs[1][k]
                q=matched.square_from_lines(thin,*k,side)
                dq=(original.sym_shift(q,side)-original.sym_shift(q,2*side))[t,::2,::2,::2]
                res2.append(np.mean(change**2)/2)
                orth.append(np.mean(change*dq))
            result.update(bank_half_square=float(np.mean(res2)),bank_mixed_null=float(np.mean(orth)))
        return result
    return measure


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("side",type=int)
    parser.add_argument("period",type=int)
    parser.add_argument("start",choices=("cold","hot"))
    args=parser.parse_args()
    bank_seed=530000+1000*args.side+10*args.period+(args.start=="hot")
    data=matched.stream(args.side,args.period,args.start,measurement=diagnostics(np.random.default_rng(bank_seed)))
    data["bank_seed"]=bank_seed
    print(json.dumps(data,indent=2))
