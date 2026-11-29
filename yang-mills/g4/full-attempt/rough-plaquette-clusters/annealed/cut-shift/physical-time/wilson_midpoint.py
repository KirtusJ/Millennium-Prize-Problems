"""Direct finite four-dimensional Wilson midpoint measurement using independent replicas."""
from pathlib import Path
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pilot import np,ym,mul,dag,ID
from singlet import orbit_kernel


def cycles(links):
    _,n,_,_,_=links.shape
    tree=np.empty_like(links[0]);tree[0,0,0]=ID
    for x in range(1,n):tree[x,0,0]=mul(tree[x-1,0,0],links[0,x-1,0,0])
    for y in range(1,n):tree[:,y,0]=mul(tree[:,y-1,0],links[1,:,y-1,0])
    for z in range(1,n):tree[:,:,z]=mul(tree[:,:,z-1],links[2,:,:,z-1])
    mask=np.ones((3,n,n,n),dtype=bool)
    mask[0,:-1,0,0]=False;mask[1,:,:-1,0]=False;mask[2,:,:,:-1]=False
    frames=np.stack([mul(mul(tree,links[i]),dag(np.roll(tree,-1,axis=i))) for i in range(3)])
    assert np.max(abs(frames[~mask]-ID))<2e-12
    return frames[mask]


def read(U,V):
    seq=[[cycles(x[1:,t]) for t in range(x.shape[1])] for x in (U,V)]
    period=U.shape[1];k=period//2
    raw=baseline=0.
    for t in range(period):
        s=(t+k)%period
        for i in range(2):
            raw+=orbit_kernel(seq[i][t],seq[i][s])[0]
            baseline+=orbit_kernel(seq[i][t],seq[1-i][s])[0]
    return np.array([raw,baseline])/(2*period)


def gauged(U,rng):
    g=rng.normal(size=U.shape[1:]);g/=np.linalg.norm(g,axis=-1,keepdims=True)
    return np.stack([mul(mul(g,U[i]),dag(np.roll(g,-1,axis=i))) for i in range(4)])


def sample(k,start):
    n=4;period=2*k
    shape=(period,n,n,n);beta=2.3
    seeds=[910025+100*k+10*(start=="hot")+i for i in range(2)]
    gen=[np.random.default_rng(seed) for seed in seeds]
    fields=[]
    for rng in gen:
        U=rng.normal(size=(4,*shape,4)) if start=="hot" else np.broadcast_to(ID,(4,*shape,4)).copy()
        U/=np.linalg.norm(U,axis=-1,keepdims=True)
        fields.append(U)
    parity=np.indices(shape).sum(0)%2
    rows=[];gauge_error=None
    for sweep in range(1,193):
        for U,rng in zip(fields,gen):ym.sweep(U,beta,rng,[parity==0,parity==1],0)
        if sweep<=64 or sweep%4:continue
        raw,baseline=read(*fields)
        if gauge_error is None:
            cg=np.random.default_rng(41414)
            gauge_error=float(np.max(abs(read(*(gauged(U,cg) for U in fields))-[raw,baseline])))
            assert gauge_error<1e-12
        rows.append([sweep,float(raw),float(baseline)])
    delta=np.array([a-b for _,a,b in rows])
    return dict(k=k,spatial=n,period=period,beta=beta,start=start,seeds=seeds,burn=64,stride=4,
                gauge_error=gauge_error,mean=float(delta.mean()),batch_means=delta.reshape(4,-1).mean(axis=1).tolist(),
                readings=rows)


if __name__=="__main__":
    result=sample(int(sys.argv[1]),sys.argv[2])
    Path(sys.argv[3]).write_bytes((json.dumps(result,indent=2)+"\n").encode())
