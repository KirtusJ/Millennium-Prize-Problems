"""Energy balance of a dns.c output file: usage energy_balance.py file nu"""
import sys, numpy as np
d=np.array([[float(x) for x in l.split()] for l in open(sys.argv[1]) if l[0]!='#']); nu=float(sys.argv[2])
t,e,y,dy=d[:,0],d[:,1],d[:,2],d[:,3]; h=t[1]-t[0]
I=np.sum((y[1:]+y[:-1])/2*h-(dy[1:]-dy[:-1])*h*h/12)
print("relative defect",abs(e[0]-e[-1]-nu*I)/(e[0]-e[-1]),"peak y / y0",y.max()/y[0],"max dy/dt / (K y^3)",d[:,4].max())
