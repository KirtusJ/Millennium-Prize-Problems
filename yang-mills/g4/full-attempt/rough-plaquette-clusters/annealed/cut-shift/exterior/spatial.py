"""Exact finite-band power distribution, using the separable wave without an N³ array."""
from math import pi
from cut_average import np
from refinement import wave
from witness import band
import json


def profile(ell,n):
    assert (n-ell)%2==0
    modes=band(ell,n)
    cut=[]
    for dim in wave(ell,n):
        h=np.fft.fft(dim);c=np.zeros_like(h);c[modes]=h[modes]
        cut.append(np.fft.ifft(c).real)
    f,sy,sz=cut;dy=sy-np.roll(sy,-1);dz=sz-np.roll(sz,-1)
    power=lambda v:float(v@v)
    full=power(f)*(power(dy)*power(sz)+power(sy)*power(dz))
    inside=power(f[:ell])*(power(dy[:ell])*power(sz[:ell+1])+power(sy[:ell+1])*power(dz[:ell]))
    rear=power(f[(n+ell)//2:])/power(f)
    bound=ell**2*(ell+1)*(len(modes)/n)**3
    lo=(1-ell*len(modes)/n)/2
    assert inside/full<=bound+1e-12 and lo-1e-13<=rear<=.5
    assert abs(rear-(1-power(f[:ell])/power(f))/2)<1e-13
    return dict(ell=ell,n=n,modes_per_axis=len(modes),inside_fraction=inside/full,inside_ceiling=bound,
                long_path_fraction=rear,long_path_floor=lo)


if __name__=="__main__":
    print(json.dumps([profile(e,n) for e,n in [(2,14),(4,28),(8,512),(16,2048),(32,8192)]],indent=2))
