import mpmath as mp
mp.mp.dps=30
w=mp.mpf(39)/50; cw=(4*mp.pi*mp.sqrt(w))**(-mp.mpf(1)/2)
c1=mp.mpf(50)/3; c1s=mp.sqrt(mp.mpf(50)/3); c2=mp.sqrt(1000*mp.mpf(50)/3); c0=mp.sqrt(mp.mpf(50)/3*400*(1+mp.mpf(2)**-18))
print("w*=39/50 cw=",mp.nstr(cw,8)); print("c0>=",mp.nstr(c0,8)," paper: >81.64"); print("c2>=",mp.nstr(c2,8)," paper: >129"); print("cL>=c1+c0 with c1>=50/3:",mp.nstr(c1+c0,8)," paper: >98.3")
cL=c1+c0; M=1/(2*cL*cw); eps=M*mp.sqrt(w)/2
print("M <",mp.nstr(M,8)," paper: <0.01695"); print("eps <",mp.nstr(eps,8)," paper: <0.0075"); print("implied residual bound delta <= eps/c1 <",mp.nstr(eps/c1,6),"in L2 over one period")
# control: reading w*=50 or 50/3 (PDF text-extraction ambiguity)
for ww in (50,mp.mpf(50)/3): 
    c=(4*mp.pi*mp.sqrt(ww))**(-mp.mpf(1)/2); print("control w*=",mp.nstr(ww,5),"-> M<",mp.nstr(1/(2*cL*c),6),"(does not reproduce the paper)")
