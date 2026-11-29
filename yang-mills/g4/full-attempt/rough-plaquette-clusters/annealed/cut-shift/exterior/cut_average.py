"""Integrate disjoint spatial cut links in the original rooted curvature square."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from refinement import np, ID, mul, dag, product3, ym, bands, cut_vector, source
import math
import json


def rotation_moments(staples, beta):
    concentration = beta * np.linalg.norm(staples, axis=-1)
    pole = beta * dag(staples) / np.where(concentration > 0, concentration, 1)[:, None]
    # a = z'(t)/(t z(t)). The two positive Taylor series are adequate at t <= 6 beta.
    term = np.ones_like(concentration)
    mass, deriv = term.copy(), term.copy() / 4
    for k in range(1, 61):
        term = term * concentration**2 / (4*k*(k+1))
        mass += term
        deriv += term / (2*(k+2))
    a = deriv / mass
    m = concentration * a
    return pole, m, a


def cut_data(U, anchor, ell, q, beta, staples, parity=0):
    t, *root = anchor
    time = (t + ell//2) % U.shape[1]
    def local(field):
        return np.roll(field, tuple(-int(v) for v in root), axis=(0,1,2))
    spatial = [local(U[mu,time]) for mu in (1,2,3)]
    n = len(spatial[0])
    assert n % 2 == 0 and ell//2 < U.shape[1]
    g = np.zeros_like(spatial[0])
    g[0,0,0] = ID
    for x in range(1,n):
        g[x,0,0] = mul(g[x-1,0,0],spatial[0][x-1,0,0])
    for y in range(1,n):
        g[:,y,0] = mul(g[:,y-1,0],spatial[1][:,y-1,0])
    for z in range(1,n):
        g[:,:,z] = mul(g[:,:,z-1],spatial[2][:,:,z-1])
    x,y,z = np.indices((n,n,n))
    chosen = ((y+z)%2==parity) & ((y!=0)|(z!=0))
    if (time-t)%U.shape[1] in (1,U.shape[1]-1):
        chosen &= ~((x<ell)&(y>0)&(y<ell)&(z>0)&(z<ell))
    idx = np.nonzero(chosen)
    fixed = np.zeros(3)
    long_region = x >= (n+ell+1)//2
    long_fixed = np.zeros(3)
    mats = np.zeros((len(idx[0]),3,4))
    for j in (1,2):
        side = spatial[j]
        other = np.roll(spatial[0],-1,axis=j)
        side_x = np.roll(side,-1,axis=0)
        after = product3(side_x,dag(other),dag(side))
        curls = product3(g,mul(spatial[0],after),dag(g))[...,1:]
        coeff = q[j-1]
        summands = coeff[...,None]*curls
        fixed += np.sum(summands.reshape(-1,3),axis=0)
        long_fixed += np.sum(summands[long_region],axis=0)
        # At the two plaquettes incident on this selected link, it occurs
        # respectively as U and U*. The other links and both tree frames are fixed.
        prev = list(idx)
        prev[j] = (prev[j]-1)%n
        prev = tuple(prev)
        fwd_left = g[idx] * coeff[idx][:,None]
        fwd_right = mul(after[idx],dag(g[idx]))
        back_left = product3(g[prev],spatial[0][prev],side_x[prev]) * coeff[prev][:,None]
        back_right = dag(mul(g[prev],side[prev]))
        for a, basis in enumerate(np.eye(4)):
            mats[:,:,a] += (product3(fwd_left,basis,fwd_right)
                            +product3(back_left,dag(basis),back_right))[:,1:]
    actual = spatial[0][idx]
    intercept = fixed - np.einsum("ija,ia->j",mats,actual)
    pole, m, a = rotation_moments(local(staples[time])[idx],beta)
    axis_image = np.einsum("ija,ia->ij",mats,pole)
    mean = intercept + m @ axis_image
    noise = a @ np.sum(mats**2,axis=(1,2)) + (1-4*a-m**2) @ np.sum(axis_image**2,axis=1)
    assert noise >= -1e-13
    # Every cut plaquette touched by this direction-1 link has the same x coordinate.
    # Consequently the two longitudinal groups use disjoint conditional noises.
    hi = long_region[idx]
    correction = m[:,None]*axis_image-np.einsum("ija,ia->ij",mats,actual)
    long_mean = long_fixed + correction[hi].sum(axis=0)
    rest = mean-long_mean
    link_noise = a*np.sum(mats**2,axis=(1,2))+(1-4*a-m**2)*np.sum(axis_image**2,axis=1)
    line = mul(g[-1,0,0],spatial[0][-1,0,0])
    shortcut = product3(dag(line),np.r_[0.,long_mean],line)[1:]
    parts = dict(rest=beta*float(rest@rest+link_noise[~hi].sum()),
                 long=beta*float(long_mean@long_mean+link_noise[hi].sum()),
                 cross=2*beta*float(rest@long_mean),short_cross=2*beta*float(rest@shortcut),
                 winding_trace=float(line[0]))
    assert abs(parts["rest"]+parts["long"]+parts["cross"]-beta*(mean@mean+noise))<1e-10
    return dict(F=beta*float(fixed@fixed),mean2=beta*float(mean@mean),
                noise=beta*float(noise),**parts), (idx, intercept, mats, pole)


def run(ell,start,fresh=False):
    n, nt = 7*ell, 2*ell
    beta = {2:3.196581051,4:3.493705679}[ell]
    seed = (810192 if fresh else 494074)+10*ell+int(start=="hot")
    burn, readings, origin_count = (32,10,16) if fresh else (20,6,12)
    rng, obs = np.random.default_rng(seed),np.random.default_rng(seed+10000)
    shape = (nt,n,n,n)
    U = rng.normal(size=(4,*shape,4)) if start=="hot" else np.broadcast_to(ID,(4,*shape,4)).copy()
    U /= np.linalg.norm(U,axis=-1,keepdims=True)
    parity = np.indices(shape).sum(0)%2
    q = bands(ell,n)
    rows = []
    for sweep in range(1,burn+4*readings+1):
        ym.sweep(U,beta,rng,[parity==0,parity==1],0)
        if sweep<=burn or sweep%4:
            continue
        anchors = obs.integers(shape,size=(origin_count,4))
        dirs = obs.normal(size=(len(anchors),5,3))
        dirs /= np.linalg.norm(dirs,axis=-1,keepdims=True)
        dirs = np.concatenate((dirs,-dirs),axis=1)
        G = source(U,anchors,beta,dirs,ell)[1].mean(axis=1)
        st = ym.staple(U,1,range(4))
        origins = []
        for i,anchor in enumerate(anchors):
            stats,_ = cut_data(U,anchor,ell,q,beta,st)
            origins.append(dict(anchor=anchor.tolist(),g=float(G[i]),**stats))
        rows.append(dict(sweep=sweep,origins=origins))
    return dict(ell=ell,n=n,nt=nt,start=start,beta=beta,seed=seed,burn=burn,
                stride=4,origins_per_reading=origin_count,fresh=fresh,readings=rows)


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ell",type=int,choices=(2,4))
    parser.add_argument("start",choices=("hot","cold"))
    parser.add_argument("output",type=Path)
    parser.add_argument("--fresh",action="store_true")
    args=parser.parse_args()
    output=run(args.ell,args.start,args.fresh)
    args.output.write_text(json.dumps(output,indent=2)+"\n",encoding="utf8")
