"""Evaluate the SU(2) orbit kernel with a deterministic Taylor error bound."""
import math
import numpy as np


def orbit_kernel(q, p, degree=16):
    """Rows are matching rooted cotree holonomies as unit real quaternions."""
    q=np.asarray(q,dtype=float)
    p=np.asarray(p,dtype=float)
    if q.shape!=p.shape or q.ndim!=2 or q.shape[1]!=4 or not len(q):
        raise ValueError("Expected two nonempty matching arrays of quaternions")
    if degree<0 or not isinstance(degree,int):
        raise ValueError("The Taylor degree must be a nonnegative integer")
    for a in (q,p):
        if not np.allclose(np.sum(a*a,axis=1),1,atol=1e-12,rtol=0):
            raise ValueError("Each holonomy must have norm one")
    b=len(q)
    scalar=q[:,0]@p[:,0]/b
    M=q[:,1:].T@p[:,1:]/b
    cross=np.cross(p[:,1:],q[:,1:]).mean(axis=0)
    # Quaternion rotation of p into q's frame. The auxiliary quaternion ranges over S³.
    A=np.zeros((4,4))
    A[0,0]=np.trace(M)
    A[0,1:]=A[1:,0]=cross
    A[1:,1:]=M+M.T-np.trace(M)*np.eye(3)
    eigen=np.linalg.eigvalsh(A)+scalar
    assert np.max(abs(eigen))<=1+2e-12
    traces=[0.]+[float(np.sum(eigen**k)) for k in range(1,degree+1)]
    h=[1.]
    value=1.
    for n in range(1,degree+1):
        h.append(sum(traces[k]*h[n-k] for k in range(1,n+1))/(2*n))
        value+=h[n]/math.factorial(n+1)
    # Truncation bound in exact arithmetic. Floating point adds roundoff.
    return value, math.e/math.factorial(degree+1)
