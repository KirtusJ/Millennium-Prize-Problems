"""Independent checks for the single-cut squared spatial-curvature witness."""
from itertools import combinations
import json
from controls import np, wave, spatial_formula


def band(ell, n):
    spatial = 2*np.pi*np.fft.fftfreq(n)
    keep = (ell*abs(spatial) >= .5) & (ell*abs(spatial) <= 1.)
    idx = np.flatnonzero(keep)
    assert len(idx) > 0
    return idx


def reading(ell, m, n, period, direct=False):
    assert m % 2 == 0
    k = m // 2
    idx = band(ell, n)
    si = np.fft.fft(wave(ell,n))
    S = si[0,idx][:,None,None]*si[1,idx][None,:,None]*si[2,idx][None,None,:]
    angles = 2*np.pi*np.fft.fftfreq(n)[idx]
    lam_i = 4*np.sin(angles/2)**2
    transverse = lam_i[None,:,None]+lam_i[None,None,:]
    lam = lam_i[:,None,None]+transverse
    omega = 2*np.arcsinh(np.sqrt(lam)/2)
    def green(t):
        return (np.exp(-omega*t)+np.exp(-omega*(period-t)))/(2*np.sinh(omega)*-np.expm1(-omega*period))
    power = abs(S)**2*transverse/n**3
    b = (power*(green(k)-green(k+1))).sum()
    v = (power*lam*green(0)).sum()
    lower = b**4/(6*v*v)
    c, _ = spatial_formula(ell,m,n,period)
    excess = np.sinh(c)/c-1
    assert 0 < lower <= excess
    result = dict(ell=ell,m=m,n=n,period=period,band_modes=len(idx)**3,b=float(b),v=float(v),
                  witness_lower=float(lower),full_excess=float(excess))
    if direct:
        shape = (period,n,n,n)
        f1,f2,f3 = wave(ell,n)
        uncut = f1[:,None,None]*f2[None,:,None]*f3[None,None,:]
        hat = np.fft.fftn(uncut)
        selected = np.zeros_like(hat)
        wh = np.ix_(idx,idx,idx)
        selected[wh] = hat[wh]
        psi = np.fft.ifftn(selected).real
        pairs = list(combinations(range(4),2))
        q,h = [{ij:np.zeros(shape) for ij in pairs} for _ in range(2)]
        h[0,1][0] = -uncut
        for j in (2,3):
            q[1,j][k] = psi-np.roll(psi,-1,axis=j-1)
            h[1,j][0] = uncut-np.roll(uncut,-1,axis=j-1)
        def divergence(field):
            res = [np.zeros(shape) for _ in shape]
            for (i,j),a in field.items():
                res[i] -= np.roll(a,1,axis=j)-a
                res[j] += np.roll(a,1,axis=i)-a
            return [np.fft.fftn(a) for a in res]
        dq,dh = divergence(q),divergence(h)
        lap = sum(4*np.sin(np.pi*grid/length)**2 for grid,length in
                  zip(np.ogrid[tuple(slice(0,s) for s in shape)],shape))
        lap[(0,)*4] = np.inf
        def inner(a,b):
            return float(sum(np.sum(x.conj()*y/lap).real for x,y in zip(a,b))/np.prod(shape))
        assert abs(inner(dq,dq)-v) < 1e-13 and abs(inner(dq,dh)+b) < 1e-13
        result.update(direct_variance=inner(dq,dq),direct_signed_overlap=inner(dq,dh))
    return result


if __name__ == "__main__":
    print(json.dumps([reading(ell,j*ell,8*ell,16*ell,direct=(ell==2)) for ell in (2,4,8,16)
                      for j in (1,2)],indent=2))
