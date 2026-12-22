import matplotlib; matplotlib.use('pdf')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'serif','font.size':8.5,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#8a8a85','xtick.color':'#52514e','ytick.color':'#52514e','axes.labelcolor':'#52514e'})
runs=[("Taylor–Green, ν = 3/32","../verifier/tables/TaylorGreen_3_32.txt",3/32,(2/3)**.5,'#257de0'),("Kida–Murakami, ν = 1/4","../verifier/tables/KidaMurakami_1_4.txt",1/4,(18/11)**.5,'#f47230')]
f,ax=plt.subplots(1,2,figsize=(6.3,2.5),constrained_layout=True)
for lab,fn,nu,x0,c in runs:
    T=[0];X=[x0/nu];E=[];TE=[]
    for ln in open(fn):
        if ln[0] in '#P': continue
        q=ln.split(); T.append(float(q[1])); X.append(float(q[8])/nu); TE.append(float(q[1])); E.append(float(q[7])/(nu/512))
    ax[0].plot([t/T[-1] for t in T],X,color=c,lw=1.8,label=lab); ax[1].plot([t/T[-1] for t in TE],E,color=c,lw=1.8,label=lab)
for a,ttl,yl in ((ax[0],"Weighted norm of the computed field","norm / ν"),(ax[1],"Bound for the distance to the solution","error bound / η")):
    a.set_yscale('log'); a.axhline(1,color='#52514e',lw=0.9,ls=(0,(4,3))); a.set_title(ttl,fontsize=8.5,loc='left',color='#0b0b0b'); a.set_xlabel("time / final time"); a.set_ylabel(yl); a.grid(axis='y',color='#e6e5e0',lw=.6); a.set_xlim(0,1); a.set_axisbelow(True)
ax[0].text(.02,1.06,"closing condition: below 1",fontsize=7.5,color='#52514e',va='bottom'); ax[1].text(.02,.62,"requirement: below 1",fontsize=7.5,color='#52514e',va='top')
ax[0].set_ylim(.8,14); ax[1].set_ylim(1e-9,4); ax[0].legend(frameon=False,fontsize=7.5,loc='upper right')
f.savefig('fig_certificates.pdf')
