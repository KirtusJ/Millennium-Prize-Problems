"""Bounded FFT calibration of the Gaussian mean on the same spatial groups."""
import json
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[4]))
from controls import np, wave
from witness import band


def derivative(f,axis=0):
    return f-np.roll(f,-1,axis=axis)


def tensor(rows):
    a,b,c=rows
    return a[:,None,None]*b[None,:,None]*c[None,None,:]


def split_check(ell,n,period,k,r):
    assert n%2 == ell%2 == period%2 == 0 and ell<=r<n//2 and 0<k<(period-1)/2
    s=(n+ell)//2
    raw=wave(ell,n)
    modes=band(ell,n)
    mask=np.zeros(n)
    mask[modes]=1
    lam=4*np.sin(np.pi*np.arange(n)/n)**2
    projected=np.fft.ifft(np.fft.fft(raw)*mask).real
    ell_symbol=lam[:,None,None]+lam[None,:,None]+lam[None,None,:]
    w=2*np.arcsinh(np.sqrt(ell_symbol)/2)
    w[0,0,0]=1  # the constant part is killed by each spatial difference
    gain=(np.exp(-k*w)*(-np.expm1(-w))*(-np.expm1(-(period-2*k-1)*w))
          /(2*np.sinh(w)*(-np.expm1(-period*w))))
    shat=np.fft.fftn(tensor(raw))
    mean=np.fft.ifftn(shat*gain).real
    test=tensor(projected)
    per_site=sum(derivative(test,i)*derivative(mean,i) for i in (1,2))
    b=per_site.sum()
    transverse=lam[None,:,None]+lam[None,None,:]
    spectral=(abs(shat)**2*gain*transverse*tensor([mask]*3)).sum()/n**3
    assert b>0 and abs(spectral-b)<2e-14
    left=per_site[:s].sum()
    right=per_site[s:].sum()
    assert abs(left-right-per_site[:ell].sum())<2e-14
    assert left**2+right**2 >= b*b/2-1e-15
    quadrant=per_site[:,:s,:s].sum()
    assert quadrant>=b/4-1e-14
    # Keep both near sides on x, only the forward side on y,z in the two largest groups.
    x=np.arange(n)
    keep=(x<=r)|(x>=n-r)
    bulk=[per_site[sl,:r+1,:r+1].sum() for sl in (slice(0,r+1),slice(n-r,n))]
    y_groups=per_site[keep,n-r:,:r+1].sum(axis=(1,2))
    z_groups=per_site[keep][:,keep,n-r:].sum(axis=2)
    local_gain=np.dot(bulk,bulk)+np.sum(y_groups**2)+np.sum(z_groups**2)
    # Independent 4D inversion of the omitted temporal sheet at -1 on the smallest case.
    hodge=None
    if n<=18:
        source=np.zeros((period,n,n,n))
        source[0]=tensor(raw)
        source[-1]=-tensor(raw)
        lap=(4*np.sin(np.pi*np.arange(period)/period)**2)[:,None,None,None]+ell_symbol
        lap[0,0,0,0]=np.inf
        direct=np.fft.ifftn(np.fft.fftn(source)/lap).real[k]
        hodge=max(float(np.max(abs(derivative(direct,i)-derivative(mean,i)))) for i in (1,2))
        assert hodge<2e-13

    # Separate one-dimensional reflection identities, including the antipodal node.
    f=raw[1]
    g=projected[1]
    pos=np.arange(n)
    max_identity_error=0.
    for tau in [0.,.3,1.,ell**2/4,n**2/8]:
        smooth=np.fft.ifft(np.fft.fft(f)*np.exp(-tau*lam)).real
        for a,beta,cell in [(g,smooth,False),(derivative(g),derivative(smooth),True)]:
            h=a*beta
            surplus=h[:ell].sum() if cell else h[:ell+1].sum()-h[s]
            err=abs(2*h[:s].sum()-h.sum()-surplus)
            max_identity_error=max(max_identity_error,float(err))
            assert err<2e-13 and surplus>=-1e-13 and h.sum()>=-1e-13
    return dict(ell=ell,n=n,period=period,k=k,radius=r,coherent_overlap=float(b),
                two_square_gain_over_b2=float((left**2+right**2)/b**2),
                quadrant_over_b=float(quadrant/b),truncated_bulk_over_b=float(sum(bulk)/b),
                local_gain_over_b2=float(local_gain/b**2),direct_curl_error=hodge,
                reflection_error=max_identity_error)


if __name__=="__main__":
    print(json.dumps([split_check(*args) for args in
                     [(2,16,12,1,5),(4,32,24,2,10),(6,48,36,3,15),(8,64,48,4,20),
                      (4,64,40,4,20)]],indent=2))
