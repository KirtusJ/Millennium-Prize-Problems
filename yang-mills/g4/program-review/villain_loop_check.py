"""Small controls for charge-sector Fourier normalization and the rectangle tail."""
from math import asinh, hypot, pi
import numpy as np


def finite_torus(n):
    face = np.zeros((n,n,n))
    face[1:3,1:4,1] = 1
    modes = 2*pi*np.fft.fftfreq(n)
    deriv = [np.exp(1j*v)-1 for v in np.ix_(modes,modes,modes)]
    eig = sum(abs(d)**2 for d in deriv)
    inv = np.zeros_like(eig)
    np.divide(1, eig, out=inv, where=eig>0)
    # For a sheet in the xy plane, its boundary has components -d_y*, d_x*.
    j = [face-np.roll(face,1,axis=1),
         np.roll(face,1,axis=0)-face]
    jfft = [np.fft.fftn(v) for v in j]
    from_link = sum(np.sum(np.abs(v)**2*inv) for v in jfft)/n**3
    pdiag = (abs(deriv[0])**2+abs(deriv[1])**2)*inv
    from_face = np.sum(np.abs(np.fft.fftn(face))**2*pdiag)/n**3
    assert abs(from_link-from_face)<1e-11
    assert abs(pdiag.mean()-2*(n**3-1)/(3*n**3))<1e-12
    return float(from_link)


def line(length, dist):
    return 2*(length*asinh(length/dist)-length**2/(hypot(dist,length)+dist))


def rectangle(x,y,t):
    return (line(x,t)-line(x,hypot(t,y))+line(y,t)-line(y,hypot(t,x)))/(2*pi)


if __name__ == '__main__':
    for n in (6,9):
        print(f'side {n}: Hodge self energy {finite_torus(n):.9f}')
    x,y = 1.,2.
    ratios = [rectangle(x,y,t)*2*pi*t**3/(x*y)**2 for t in (5,10,20,40)]
    assert 0 < ratios[0] < ratios[1] < ratios[2] < ratios[3] < 1
    assert abs(ratios[-1]-1)<.005
    print('scaled rectangle tail:', ', '.join(f'{z:.8f}' for z in ratios))
