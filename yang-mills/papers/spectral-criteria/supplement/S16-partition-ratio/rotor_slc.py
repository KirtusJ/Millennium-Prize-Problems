"""Semi-log-concavity of a compact ground state: single U(1) rotor H = -(1/(2 beta)) d^2/dtheta^2 + beta (1 - cos theta)
on the circle (Fourier basis, |m| <= M). Reported: max over theta of (log Omega)''(theta) / beta, and where; the value
at theta = pi against the two-branch WKB estimate (log Omega)''(pi) ~ beta^2 Phi'(pi)^2 = 4 beta^2 (Phi = Agmon
distance, Phi'(pi) = sqrt(2 * 2)).
PREDICATES (fixed before the first run).
 R0 control: beta -> small (beta = 1e-3): Omega nearly constant, |max (log Omega)''| < 1e-2.
 Expectation (stipulated, either outcome kept): max (log Omega)''/beta grows with beta (at least x 4 from beta 4 to 16),
 attained at theta = pi, i.e. pointwise semi-log-concavity with constant O(beta) fails at large field.
Usage: python3 rotor_slc.py OUT"""
import sys, numpy as np
def ground(beta,M=400):
    m=np.arange(-M,M+1); H=np.diag(m**2/(2*beta)+beta).astype(float)
    for i in range(len(m)-1): H[i,i+1]=H[i+1,i]=-beta/2       # -beta cos theta couples m, m+1 with -beta/2
    w,V=np.linalg.eigh(H); c=V[:,0]; c*=np.sign(c[M])
    th=np.linspace(-np.pi,np.pi,4001); E=np.exp(1j*np.outer(th,m)); Om=(E@c).real
    d1=(E*(1j*m))@c; d2=(E*(-(m**2)))@c
    L2=(d2.real/Om)-(d1.real/Om)**2
    return th,Om,L2
out=[]
th,Om,L2=ground(1e-3,M=40); ok=np.abs(L2).max()<1e-2; out.append("R0 beta 1e-3: max|(log Om)''| %.2e %s"%(np.abs(L2).max(),"MET" if ok else "FAILED"))
res={}
for beta in (1.,4.,16.,32.):
    th,Om,L2=ground(beta); i=np.argmax(L2); res[beta]=L2[i]/beta
    out.append("beta %4.0f: min Omega %.2e  max (log Om)''/beta = %.3f at theta = %.4f ; at pi: %.3f ; WKB 4 beta^2/beta = %.1f ; min (log Om)''/beta = %.3f"%(beta,Om.min(),L2[i]/beta,th[i],L2[-1]/beta,4*beta,L2.min()/beta))
e=res[16.]>=4*res[4.]; out.append("expectation: %s"%("held" if e else "did NOT hold"))
print("\n".join(out)); open(sys.argv[1],'x').write("\n".join(out)+"\n")
