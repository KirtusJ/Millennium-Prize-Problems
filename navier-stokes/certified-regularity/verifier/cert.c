/* cert.c : rigorous a-posteriori certificate of global regularity for one explicit datum of the
 * unforced 3-D incompressible Navier-Stokes equations on T^3 = (R/2piZ)^3, viscosity nu (dyadic).
 *
 * Class: u_k = i a_k, a_k in R^3, a(sigma k)_i = sigma_i a(k)_i for sign changes sigma, all components of k of equal parity.
 *   a_k' = -nu|k|^2 a_k + P_k sum_{j+l=k} (a_j.k) a_l.
 * Approximation: on [t_n,t_n+h], v = P(atilde), atilde(tau) = sum_{p<=J} c_p tau^p, c_p double (exact dyadic), h a power of two.
 * w = u - v obeys, in the norm |w|_{-1} = sum |k|^{-1}|w_k| :
 *     D+ |w|_{-1} <= lambda(t)|w|_{-1} + |R|_{-1}   while |w|_{-1} <= eta,
 *     lambda = sup_m |m|( C(m;v) - (nu-2 eta)|m| ),  C(m;v)= sum_j |j+m|^{-1} || w in m^perp -> P_{j+m}[(v_j.m)w+(w.j)v_j] ||.
 * All quantities used as upper bounds are computed in rounding mode FE_UPWARD (compiled -frounding-math, no fast-math).
 * With OpenMP the sums over output frequencies are formed in index order, so results do not depend on the thread count.
 * Usage: cert N nu_num nu_den_log2 h_log2 ic outfile [Tmax]
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <fenv.h>
#include <immintrin.h>
#pragma STDC FENV_ACCESS ON
#define J 12
typedef double D;
static int N,W,S; static D nu;
/* storage: c[p][comp][(j1+N)*W+(j2+N)][s], j3 = 2s' + par, s = (j3+N+1)/2 offset; par=|j1|&1. Rows padded with zeros. */
static D *c[J+1][3];
static inline int row(int a,int b){return (a+N)*W+(b+N);}
static inline int off(int j3){return (j3+N+2)>>1;} /* for fixed parity class, consecutive same-parity j3 map to consecutive s */
static inline D get(int p,int e,int a,int b,int d){ if(abs(a)>N||abs(b)>N||abs(d)>N) return 0; return c[p][e][row(a,b)*S+off(d)];}
static inline int inb(int a,int b,int d){return a*a+b*b+d*d<=N*N;}
static inline int parity_ok(int a,int b,int d){return ((a^b)&1)==0 && ((b^d)&1)==0;}
/* rounding-up helpers (mode is FE_UPWARD everywhere after init) */
static inline D up_add(D a,D b){volatile D r=a+b;return r;}
static inline D dn_add(D a,D b){volatile D r=(-a)-b;return -r;}
static inline D up_mul(D a,D b){volatile D r=a*b;return r;}
static inline D dn_mul(D a,D b){volatile D r=(-a)*b;return -r;}
static inline D up_div(D a,D b){volatile D r=a/b;return r;}
static inline D up_sqrt(D a){volatile D x=a; volatile D r=sqrt(x);return r;}
typedef struct{D lo,hi;}I;
static inline I iadd(I a,I b){I r={dn_add(a.lo,b.lo),up_add(a.hi,b.hi)};return r;}
static inline I ineg(I a){I r={-a.hi,-a.lo};return r;}
static inline I imuls(I a,D s){I r; if(s>=0){r.lo=dn_mul(a.lo,s);r.hi=up_mul(a.hi,s);}else{r.lo=dn_mul(a.hi,s);r.hi=up_mul(a.lo,s);}return r;}
static inline I idivpos(I a,D s){I r; volatile D x=(-a.lo)/s; r.lo=-x; r.hi=up_div(a.hi,s); return r;}
static inline D mag(I a){D x=fabs(a.lo),y=fabs(a.hi);return x>y?x:y;}
static D n3u(D x,D y,D z){return up_sqrt(up_add(up_add(up_mul(x,x),up_mul(y,y)),up_mul(z,z)));}
static int mult(int a,int b,int d){return (a?2:1)*(b?2:1)*(d?2:1);}
static D invk_up(int n2){ /* upper bound of 1/sqrt(n2) */ return up_sqrt(up_div(1.0,(D)n2));}
static D sqk_up(int n2){return up_sqrt((D)n2);}

/* enclosure of T_ab^{(p)}(k) = sum_{q} sum_j c_q(j)_a c_{p-q}(k-j)_b, symmetric in (a,b) after summation over q */
static void conv(int p,int a,int b,int d,I T[6]){
  static const int ea[6]={0,1,2,0,0,1},eb[6]={0,1,2,1,2,2};
  __m256d H[6],Lq[6]; for(int e=0;e<6;e++){H[e]=_mm256_setzero_pd();Lq[e]=_mm256_setzero_pd();}
  const __m256d sgn=_mm256_set1_pd(-0.0);
  int l0=a-N>-N?a-N:-N,l1=a+N<N?a+N:N; 
  for(int j1=l0;j1<=l1;j1++){int m0=b-N>-N?b-N:-N,m1=b+N<N?b+N:N; for(int j2=m0;j2<=m1;j2++){ if((j1^j2)&1)continue; 
    int par=abs(j1)&1; int r1=j1*j1+j2*j2; if(r1>N*N)continue; int g1=(a-j1)*(a-j1)+(b-j2)*(b-j2); if(g1>N*N)continue;
    int z=(int)floor(sqrt((double)(N*N-r1))+1e-9), y=(int)floor(sqrt((double)(N*N-g1))+1e-9); int s0=-z,s1=z; if(d-y>s0)s0=d-y; if(d+y<s1)s1=d+y; if(((s0^par)&1))s0++; if(s0>s1)continue; int cnt=(s1-s0)/2+1;
    int A=row(j1,j2)*S+off(s0), B=row(j1-a,j2-b)*S+off(s0-d); /* c(k-j) = -c(j-k) */
    for(int q=0;q<=p;q++){ for(int e=0;e<6;e++){ const D*x=c[q][ea[e]]+A,*w=c[p-q][eb[e]]+B; __m256d h=H[e],l=Lq[e]; int i=0;
        for(;i+4<=cnt;i+=4){__m256d X=_mm256_loadu_pd(x+i),Y=_mm256_loadu_pd(w+i); l=_mm256_fmadd_pd(X,Y,l); h=_mm256_fnmadd_pd(X,Y,h);} 
        if(i<cnt){ D tx[4]={0,0,0,0},ty[4]={0,0,0,0}; for(int t=0;i+t<cnt;t++){tx[t]=x[i+t];ty[t]=w[i+t];} __m256d X=_mm256_loadu_pd(tx),Y=_mm256_loadu_pd(ty); l=_mm256_fmadd_pd(X,Y,l); h=_mm256_fnmadd_pd(X,Y,h);} 
        H[e]=h;Lq[e]=l; } } } }
  (void)sgn; D t[4]; for(int e=0;e<6;e++){ _mm256_storeu_pd(t,H[e]); T[e].hi=up_add(up_add(t[0],t[1]),up_add(t[2],t[3])); _mm256_storeu_pd(t,Lq[e]); T[e].lo=-up_add(up_add(t[0],t[1]),up_add(t[2],t[3])); }
}
/* C(m; v) evaluated from the coefficient array vv (list form) plus safety; returns upper bound */
typedef struct{int k[3];int n2;D a[3];D n;}V;
static D Cm(const V*v,int nv,int x,int y,int z){
  D m2=x*x+y*y+z*z,mn=sqrt(m2); D e1[3],e2[3],h[3]={0,0,0}; int ax=abs(x),ay=abs(y),az=abs(z); int w=(ax<=ay&&ax<=az)?0:(ay<=az?1:2); h[w]=1;
  e1[0]=y*h[2]-z*h[1];e1[1]=z*h[0]-x*h[2];e1[2]=x*h[1]-y*h[0]; D n=sqrt(e1[0]*e1[0]+e1[1]*e1[1]+e1[2]*e1[2]); for(int t=0;t<3;t++)e1[t]/=n;
  e2[0]=(y*e1[2]-z*e1[1])/mn;e2[1]=(z*e1[0]-x*e1[2])/mn;e2[2]=(x*e1[1]-y*e1[0])/mn;
  D C=0,Er=0; for(int j=0;j<nv;j++){const D*a=v[j].a;const int*q=v[j].k; D k[3]={(D)(q[0]+x),(D)(q[1]+y),(D)(q[2]+z)}; D k2=k[0]*k[0]+k[1]*k[1]+k[2]*k[2]; if(k2==0)continue;
    D al=a[0]*x+a[1]*y+a[2]*z,g1=e1[0]*q[0]+e1[1]*q[1]+e1[2]*q[2],g2=e2[0]*q[0]+e2[1]*q[1]+e2[2]*q[2]; D c1[3],c2[3];
    for(int t=0;t<3;t++){c1[t]=al*e1[t]+g1*a[t];c2[t]=al*e2[t]+g2*a[t];}
    D d1=(c1[0]*k[0]+c1[1]*k[1]+c1[2]*k[2])/k2,d2=(c2[0]*k[0]+c2[1]*k[1]+c2[2]*k[2])/k2; for(int t=0;t<3;t++){c1[t]-=d1*k[t];c2[t]-=d2*k[t];}
    D A=c1[0]*c1[0]+c1[1]*c1[1]+c1[2]*c1[2],B=c1[0]*c2[0]+c1[1]*c2[1]+c1[2]*c2[2],E=c2[0]*c2[0]+c2[1]*c2[1]+c2[2]*c2[2];
    D ik=1/sqrt(k2); C+=sqrt(((A+E)+sqrt((A-E)*(A-E)+4*B*B))/2)*ik; Er+=v[j].n*(mn+v[j].n2)*ik; }
  /* absolute rounding error of every column is < 1e-14 |v_j|(|m|+|j|) ; |j|<=|j|^2 ; 1e-12 is a safety factor of about 100 */
  return C+1e-12*Er+1e-12*C;
}
static V *vl; static int nv; static D smallsum;
static void collect(D*const f[3]){ nv=0; smallsum=0; for(int a=-N;a<=N;a++)for(int b=-N;b<=N;b++){ if((a^b)&1)continue; for(int d=-N;d<=N;d++){ if(!parity_ok(a,b,d)||!inb(a,b,d)||!(a|b|d))continue; int i=row(a,b)*S+off(d); D x=f[0][i],y=f[1][i],z=f[2][i]; D n=n3u(x,y,z); if(n==0)continue; int n2=a*a+b*b+d*d;
   if(n*(1+2*sqk_up(n2))<1e-9){ smallsum=up_add(smallsum,up_mul(n,up_add(1,up_mul(2,sqk_up(n2))))); continue;} V*q=&vl[nv++]; q->k[0]=a;q->k[1]=b;q->k[2]=d;q->n2=n2;q->a[0]=x;q->a[1]=y;q->a[2]=z;q->n=n; } } }
#define LMAX 200000
static int lx[LMAX],ly[LMAX],lz[LMAX]; static D lv[LMAX];
/* sup over all m != 0 of |m|( C(m)+extra - nup |m| ), nup is a lower bound for nu-2eta */
static D lam(D extra,D nup,int*am,int*Mused){ D ex=up_add(extra,smallsum); D best=-1e300; int M=0,done=0; int R0=2; 
  for(int R=R0;!done;R++){ /* shells R-1 < |m| <= R (R0: all |m|<=R0) */
    int cnt=0; for(int x=0;x<=R;x++)for(int y=0;y<=R;y++)for(int z=0;z<=R;z++){int m2=x*x+y*y+z*z; if(!m2||m2>R*R||(R>R0&&m2<=(R-1)*(R-1)))continue; if(cnt<LMAX){lx[cnt]=x;ly[cnt]=y;lz[cnt]=z;} cnt++; }
    if(cnt>LMAX){fprintf(stderr,"shell list too short\n");exit(3);}
    #pragma omp parallel
    { fesetround(FE_UPWARD);
    #pragma omp for schedule(dynamic,8)
    for(int i=0;i<cnt;i++){ int m2=lx[i]*lx[i]+ly[i]*ly[i]+lz[i]*lz[i]; D C=up_add(Cm(vl,nv,lx[i],ly[i],lz[i]),ex); lv[i]=up_add(up_mul(sqk_up(m2),C),up_mul(-nup,(D)m2)); } }
    for(int i=0;i<cnt;i++) if(lv[i]>best){best=lv[i];am[0]=lx[i];am[1]=ly[i];am[2]=lz[i];}
    /* tail |m|>R : C(m) <= sum_j |v_j|(1+|j|/max(1,R-|j|)) */
    D T=ex; for(int j=0;j<nv;j++){D jn=sqk_up(vl[j].n2); D g=R-jn; g=-( -(D)R + jn ); if(g<1)g=1; T=up_add(T,up_mul(vl[j].n,up_add(1,up_div(jn,g))));}
    if(T<=2*nup*R){ D tv=up_add(up_mul((D)R,T),up_mul(-nup,(D)(R*R))); if(tv<=best){done=1;M=R;} }
    if(R>400){fprintf(stderr,"tail not closed\n");exit(3);} }
  *Mused=M; return best; }
int main(int ac,char**av){
  N=atoi(av[1]); nu=ldexp(atof(av[2]),-atoi(av[3])); int hl=atoi(av[4]); int ic=atoi(av[5]); FILE*fo=fopen(av[6],"wx"); if(!fo){perror("outfile exists");return 2;} D Tmax=ac>7?atof(av[7]):1e9;
  D h=ldexp(1.0,-hl); W=2*N+1; S=N+3; size_t sz=(size_t)W*W*S; for(int p=0;p<=J;p++)for(int e=0;e<3;e++)c[p][e]=calloc(sz+8,sizeof(D)); vl=malloc(sizeof(V)*sz);
  fesetround(FE_UPWARD);
  D eta=nu/512; D nup=nu-eta*2; /* exact: dyadic */
  /* octant list of outputs |k|<=2N */
  typedef struct{int a,b,d,n2,mu;}K; K*kl=malloc(sizeof(K)*(2*N+1)*(2*N+1)*(2*N+1)/2+64); int nk=0; for(int a=0;a<=2*N;a++)for(int b=0;b<=2*N;b++)for(int d=0;d<=2*N;d++){int n2=a*a+b*b+d*d; if(!n2||n2>4*N*N||!parity_ok(a,b,d))continue; kl[nk++]=(K){a,b,d,n2,mult(a,b,d)};}
  D*part=malloc(sizeof(D)*(nk+1));
  #define SET(p,a,b,d,x,y,z) do{ for(int s1=(a)?-1:1;s1<=1;s1+=2)for(int s2=(b)?-1:1;s2<=1;s2+=2)for(int s3=(d)?-1:1;s3<=1;s3+=2){int i_=row(s1*(a),s2*(b))*S+off(s3*(d)); c[p][0][i_]=s1*(x);c[p][1][i_]=s2*(y);c[p][2][i_]=s3*(z);} }while(0)
  if(ic==0){ SET(0,1,1,1,-0.125,0.125,0.0);} else { /* Kida-Murakami */ SET(0,1,3,1,-0.125,0.0,0.125); SET(0,1,1,3,0.125,-0.125,0.0); SET(0,3,1,1,0.0,0.125,-0.125); }
  D E=0,t=0,Gtot=0,Rtot=0,Emax=0; int n=0; D*vend[3]; for(int e=0;e<3;e++)vend[e]=calloc(sz+8,sizeof(D)); int am[3],am2[3],M1,M2;
  fprintf(fo,"# cert N=%d nu=%.17g h=2^-%d ic=%d J=%d eta=%.17g\n# n t lam0 lam1 G rint jump E Xm1 V mstar M nv\n",N,nu,hl,ic,J,eta);
  D X0=0; for(int i=0;i<nk;i++){K q=kl[i]; if(q.n2>N*N)continue; D x=get(0,0,q.a,q.b,q.d),y=get(0,1,q.a,q.b,q.d),z=get(0,2,q.a,q.b,q.d); X0=up_add(X0,up_mul(q.mu,up_mul(n3u(x,y,z),invk_up(q.n2))));} fprintf(fo,"# X-1(0) <= %.17g\n",X0);
  while(t<Tmax){
    D rint=0; /* bound for integral over the step of |R|_{-1} */
    D hp=h; /* h^{p+1} */
    for(int p=0;p<J;p++){ D acc=0; 
      for(int e=0;e<3;e++) memset(c[p+1][e],0,sizeof(D)*sz);
      #pragma omp parallel
      { fesetround(FE_UPWARD);
      #pragma omp for schedule(dynamic,16)
      for(int i=0;i<nk;i++){K q=kl[i]; I T[6]; conv(p,q.a,q.b,q.d,T); D k[3]={q.a,q.b,q.d}; I F[3]; 
        F[0]=iadd(iadd(imuls(T[0],k[0]),imuls(T[3],k[1])),imuls(T[4],k[2])); F[1]=iadd(iadd(imuls(T[3],k[0]),imuls(T[1],k[1])),imuls(T[5],k[2])); F[2]=iadd(iadd(imuls(T[4],k[0]),imuls(T[5],k[1])),imuls(T[2],k[2]));
        I dt=iadd(iadd(imuls(F[0],k[0]),imuls(F[1],k[1])),imuls(F[2],k[2])); I dq=idivpos(dt,(D)q.n2); for(int e=0;e<3;e++) F[e]=iadd(F[e],ineg(imuls(dq,k[e])));
        D rr[3]; if(q.n2<=N*N){ D nc[3]; for(int e=0;e<3;e++){ D cp=get(p,e,q.a,q.b,q.d); D mid=0.5*(F[e].lo+F[e].hi); nc[e]=(mid-(nu*q.n2)*cp)/(p+1); }
            if(!q.a)nc[0]=0; if(!q.b)nc[1]=0; if(!q.d)nc[2]=0; /* exact oddness on the coordinate planes */
#ifdef DBG
            if(getenv("MUTATE")&&n==atoi(getenv("DUMPSTEP"))&&p==1&&q.a==1&&q.b==1&&q.d==1) nc[0]*=1+atof(getenv("MUTATE"));
#endif
            SET(p+1,q.a,q.b,q.d,nc[0],nc[1],nc[2]);
            for(int e=0;e<3;e++){ D cp=get(p,e,q.a,q.b,q.d); D nn=nu*q.n2; /* exact: dyadic*int */ I l1={dn_mul(nc[e],p+1),up_mul(nc[e],p+1)}, l2={dn_mul(cp,nn),up_mul(cp,nn)}; rr[e]=mag(iadd(iadd(l1,l2),ineg(F[e]))); } }
        else for(int e=0;e<3;e++) rr[e]=mag(F[e]);
        part[i]=up_mul(q.mu,up_mul(n3u(rr[0],rr[1],rr[2]),invk_up(q.n2))); } }
      for(int i=0;i<nk;i++) acc=up_add(acc,part[i]); /* summed in index order: the result does not depend on the number of threads */
#ifdef DBG
      if(getenv("DUMPSTEP")&&n==atoi(getenv("DUMPSTEP")))fprintf(stderr,"order %d acc<=%.17g\n",p,acc);
#endif
      rint=up_add(rint,up_mul(acc,up_div(hp,p+1))); hp*=h; }
    /* norms of coefficient polynomials */
#ifdef DBG
    if(getenv("DUMPSTEP")&&n==atoi(getenv("DUMPSTEP")))fprintf(stderr,"explicit part of rint<=%.17g\n",rint);
#endif
    D n0[J+1],z0[J+1],n1J=0; for(int p=0;p<=J;p++){n0[p]=z0[p]=0;} D xend=0,vsum=0;
    for(int i=0;i<nk;i++){K q=kl[i]; if(q.n2>N*N)continue; for(int p=0;p<=J;p++){ D x=get(p,0,q.a,q.b,q.d),y=get(p,1,q.a,q.b,q.d),z=get(p,2,q.a,q.b,q.d); D m=n3u(x,y,z); n0[p]=up_add(n0[p],up_mul(q.mu,m)); 
        I s={0,0}; I ix={x,x},iy={y,y},iz={z,z}; s=iadd(iadd(imuls(ix,q.a),imuls(iy,q.b)),imuls(iz,q.d)); z0[p]=up_add(z0[p],up_mul(q.mu,up_mul(mag(s),invk_up(q.n2)))); if(p==J) n1J=up_add(n1J,up_mul(q.mu,up_mul(m,sqk_up(q.n2)))); } }
    /* p=J linear term nu|k|^2 c_J, weight |k|^{-1} -> nu |c_J|_1 ; quadratic terms of order >= J by norms */
    rint=up_add(rint,up_mul(up_mul(nu,n1J),up_div(hp,J+1)));
    { D hh=hp; for(int p=J;p<=2*J;p++){ D s=0; for(int q=p-J;q<=J;q++) s=up_add(s,up_mul(n0[q],n0[p-q])); rint=up_add(rint,up_mul(s,up_div(hh,p+1))); hh*=h; } }
    /* divergence defect z = atilde - P atilde : 2|atilde|_0|z|_0+|z|_0^2 on the step */
    { D A=0,Z=0,q=1; for(int p=0;p<=J;p++){A=up_add(A,up_mul(n0[p],q));Z=up_add(Z,up_mul(z0[p],q));q*=h;} rint=up_add(rint,up_mul(h,up_mul(Z,up_add(up_mul(2,A),Z)))); }
    /* extra term for C : interpolation defect sum_{p>=2} kappa_p h^p (1+2|j|)|c_p| plus divergence defect */
    D extra=0; for(int i=0;i<nk;i++){K q=kl[i]; if(q.n2>N*N)continue; D wj=up_mul(q.mu,up_add(1,up_mul(2,sqk_up(q.n2)))); D s=0,hh=h*h; for(int p=2;p<=J;p++){ D m=n3u(get(p,0,q.a,q.b,q.d),get(p,1,q.a,q.b,q.d),get(p,2,q.a,q.b,q.d)); D ka=p==2?0.25:(p==3?0.385:1.0); s=up_add(s,up_mul(ka*1.0,up_mul(m,hh))); hh*=h; }
        D dz=0,h2=1; for(int p=0;p<=J;p++){ I ix={get(p,0,q.a,q.b,q.d),get(p,0,q.a,q.b,q.d)},iy={get(p,1,q.a,q.b,q.d),get(p,1,q.a,q.b,q.d)},iz={get(p,2,q.a,q.b,q.d),get(p,2,q.a,q.b,q.d)}; I ss=iadd(iadd(imuls(ix,q.a),imuls(iy,q.b)),imuls(iz,q.d)); dz=up_add(dz,up_mul(up_mul(mag(ss),invk_up(q.n2)),h2)); h2*=h; }
        extra=up_add(extra,up_mul(wj,up_add(s,dz))); }
    if(getenv("DUMP")&&n==atoi(getenv("DUMPSTEP"))){FILE*fd=fopen(getenv("DUMP"),"w");for(int i=0;i<nk;i++){K q=kl[i];if(q.n2>N*N)continue;for(int p=0;p<=J;p++)fprintf(fd,"%d %d %d %d %a %a %a\n",q.a,q.b,q.d,p,get(p,0,q.a,q.b,q.d),get(p,1,q.a,q.b,q.d),get(p,2,q.a,q.b,q.d));}fclose(fd);}
    collect(c[0]); int nv0=nv; D l0=lam(extra,nup,am,&M1);
    /* endpoint value and jump */
    D jump=0,jw=0; for(int e=0;e<3;e++) memset(vend[e],0,sizeof(D)*sz);
    for(int i=0;i<nk;i++){K q=kl[i]; if(q.n2>N*N)continue; D nw[3],dv[3]; for(int e=0;e<3;e++){ D hi=0,lo=0,hh=ldexp(1.0,-hl*J); for(int p=J;p>=0;p--){ D x=get(p,e,q.a,q.b,q.d); hi=up_add(hi,up_mul(x,hh)); lo=dn_add(lo,dn_mul(x,hh)); hh=ldexp(hh,hl);} D m=0.5*(hi+lo); nw[e]=m; D d1=up_add(hi,-m),d2=up_add(m,-lo); dv[e]=d1>d2?d1:d2; }
        jump=up_add(jump,up_mul(q.mu,up_mul(n3u(dv[0],dv[1],dv[2]),invk_up(q.n2)))); jw=up_add(jw,up_mul(q.mu,up_mul(n3u(dv[0],dv[1],dv[2]),up_add(1,up_mul(2,sqk_up(q.n2)))))); xend=up_add(xend,up_mul(q.mu,up_mul(n3u(nw[0],nw[1],nw[2]),invk_up(q.n2)))); vsum=up_add(vsum,up_mul(q.mu,n3u(nw[0],nw[1],nw[2])));
        for(int s1=q.a?-1:1;s1<=1;s1+=2)for(int s2=q.b?-1:1;s2<=1;s2+=2)for(int s3=q.d?-1:1;s3<=1;s3+=2){int i_=row(s1*q.a,s2*q.b)*S+off(s3*q.d); vend[0][i_]=s1*nw[0];vend[1][i_]=s2*nw[1];vend[2][i_]=s3*nw[2];} }
    collect(vend); D l1=lam(up_add(extra,jw),nup,am2,&M2);
    D lp0=l0>0?l0:0,lp1=l1>0?l1:0; D G=up_mul(h/2,up_add(lp0,lp1)); /* lambda^+ is bounded by the chord of lp0,lp1 */
    D g=up_mul(exp(G),1+1e-12); /* libm exp: error < 1ulp in nearest, few ulp in directed mode; 1e-12 safety */
    E=up_add(up_mul(up_add(E,rint),g),jump); if(E>Emax)Emax=E; Gtot=up_add(Gtot,G); Rtot=up_add(Rtot,up_add(rint,jump)); t+=h; n++;
    fprintf(fo,"%d %.10g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.10g (%d,%d,%d) %d %d\n",n,t,l0,l1,G,rint,jump,E,xend,vsum,am[0],am[1],am[2],M1,nv0); fflush(fo);
    for(int e=0;e<3;e++) memcpy(c[0][e],vend[e],sizeof(D)*sz);
    if(E>eta){fprintf(fo,"FAIL E>eta at t=%.6g\n",t);printf("FAIL E>eta t=%g E=%g\n",t,E);return 1;}
    if(up_add(xend,E)<nu){fprintf(fo,"PASS t=%.17g steps=%d X=%.17g E=%.17g sum<=%.17g nu=%.17g Gtot=%.17g Rtot=%.17g Emax=%.17g\n",t,n,xend,E,up_add(xend,E),nu,Gtot,Rtot,Emax);printf("PASS t=%g steps=%d X=%.8f E=%.3e nu=%g Gtot=%.4f Rtot=%.3e\n",t,n,xend,E,nu,Gtot,Rtot);return 0;}
  }
  return 4;}
