"""Finite Galerkin check of a common rotor, its Cartan projection, and a neutral factor."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import math,json
import numpy as np


def check():
    N,L,I=8,1.,1.
    angles=2*np.pi*np.arange(7)/7
    rotor=(2*np.eye(7)-np.roll(np.eye(7),1,axis=0)-np.roll(np.eye(7),-1,axis=0))/(2*I*(2*np.pi/7)**2)
    states=[(i,j) for i in range(4) for j in range(4-i)]
    inds={state:k for k,state in enumerate(states)}
    generator=np.zeros((len(states),len(states)),dtype=complex)
    for k,(i,j) in enumerate(states):
        if i:
            generator[inds[i-1,j+1],k]=1j*math.sqrt(i*(j+1))
        if j:
            generator[inds[i+1,j-1],k]=-1j*math.sqrt((i+1)*j)
    charges,U=np.linalg.eigh(generator)
    neutral=U[:,abs(charges)<1e-9]
    base=2*N*math.sin(2*np.pi/N)/L
    H=np.kron(rotor,np.eye(len(states)))
    for a,theta in enumerate(angles):
        alpha=(1+math.sin(theta))/4
        w=2*N*math.sin(np.pi*(2+alpha)/N)/L
        pair=np.zeros((len(states),len(states)))
        for k,(i,j) in enumerate(states):
            pair[k,k]=((base+w*w/base)/2)*(i+j+1)-w
            for axis,m in enumerate((i,j)):
                raised=(i+2,j) if axis==0 else (i,j+2)
                if raised in inds:
                    v=(w*w/base-base)/4*math.sqrt((m+1)*(m+2))
                    pair[inds[raised],k]=pair[k,inds[raised]]=v
        assert np.linalg.norm(pair@generator-generator@pair)<1e-12
        K=slice(a*len(states),(a+1)*len(states));H[K,K]+=pair
    U0=np.kron(np.eye(7),neutral)
    rem=U0.conj().T@H@U0
    hard=np.diag(base*np.arange(4))
    total=np.kron(H,np.eye(4))+np.kron(np.eye(H.shape[0]),hard)
    Uall=np.kron(U0,np.eye(4));tot=Uall.conj().T@total@Uall
    e0,en,et=map(np.linalg.eigvalsh,(rem,hard,tot))
    def trace(e,s):return np.exp(-s*e).sum()
    T=.2
    quot=[]
    for s in (T,2*T):
        ratio=trace(et,s)/(trace(e0,s)*trace(en,s))
        assert abs(ratio-1)<2e-13
        quot.append(float(ratio))
    def gamma(e):return trace(e,T)**2/trace(e,2*T)
    assert abs(gamma(et)-gamma(en)*gamma(e0))<2e-12
    # For a finite oscillator truncation use its own inverse purity.
    return dict(nonphysical_control="7 rotor angles, charged Cartesian occupations of total degree <=3, four neutral levels",
                cutoff=N,angle_sites=7,intact_neutral_dimension=int(neutral.shape[1]),
                trace_factorization_at_two_periods=quot,neutral_gamma=float(gamma(en)),
                projected_gamma=float(gamma(et)),remainder_gamma=float(gamma(e0)))


if __name__=="__main__":
    print(json.dumps(check(),indent=2))
