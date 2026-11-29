"""VERSION 2 of rotor_slc.py (kept, with its result): there the ground state at theta = pi underflowed for beta >= 16
(it is ~ e^{-8 beta}) and the reported curvature was NaN, so its expectation 'did NOT hold' for a numerical reason.
Here the curvature at theta = pi is taken from the exact Riccati identity: with q = (log Omega)', the ground-state
equation -(1/(2 beta)) Omega'' + V Omega = E Omega gives q' = 2 beta (V - E) - q^2, and q(pi) = 0 by the symmetry
theta -> -theta (Omega even, 2 pi periodic), so (log Omega)''(pi) = 2 beta (2 beta - E), V = beta (1 - cos theta).
E (ground energy) is computed in the Fourier basis, which is stable.
PREDICATES (fixed before the first run).
 R1 control: at beta = 1 and 4 the identity reproduces the direct values of rotor_slc_result.txt (3.070, 15.016 in units
    of beta) to 1e-3 relative.
 Expectation (stipulated, either outcome kept): (log Omega)''(pi)/beta grows linearly in beta (= 4 beta - 2E, E -> 1/2).
Usage: python3 rotor_slc_v2.py OUT"""
import sys, numpy as np
def E0(beta,M=400):
    m=np.arange(-M,M+1); H=np.diag(m**2/(2*beta)+beta).astype(float)
    for i in range(len(m)-1): H[i,i+1]=H[i+1,i]=-beta/2
    return np.linalg.eigvalsh(H)[0]
out=[]; ref={1.:3.070,4.:15.016}; ok=True
for beta in (1.,4.,16.,32.,64.,128.):
    E=E0(beta); val=2*beta*(2*beta-E)/beta
    line="beta %5.0f: E %.6f  (log Om)''(pi)/beta = %.4f  (4 beta - 1 = %.1f)"%(beta,E,val,4*beta-1)
    if beta in ref: r=abs(val/ref[beta]-1); ok&=r<1e-3; line+="  R1 rel %.1e"%r
    out.append(line)
out.append("R1 %s"%("MET" if ok else "FAILED"))
print("\n".join(out)); open(sys.argv[1],'x').write("\n".join(out)+"\n")
