/* Pseudo-spectral DNS of unforced incompressible Navier-Stokes on [0,2pi]^3 (rotational form, 2/3 dealiasing,
 * integrating factor + classical RK4).  Non-rigorous; used for exploration and for cross-checking the certificate field.
 * usage: dns N nu dt T ic every */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <complex.h>
typedef void* fftw_plan; typedef double _Complex C;
fftw_plan fftw_plan_dft_r2c_3d(int,int,int,double*,C*,unsigned); fftw_plan fftw_plan_dft_c2r_3d(int,int,int,C*,double*,unsigned);
void fftw_execute_dft_r2c(fftw_plan,double*,C*); void fftw_execute_dft_c2r(fftw_plan,C*,double*); void* fftw_malloc(size_t);
#define MEASURE 0U
static int N,M; static size_t nr,nc; static double nu; static fftw_plan pf,pb; static double *ur[3],*wr[3]; static C *tmp; static int*kk; static int kmax;
#define LOOP for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<M;k++)
#define ID ((size_t)(i*N+j)*M+k)
static void rhs(C*u[3],C*r[3]){ double inv=1.0/((double)N*N*N);
  for(int c=0;c<3;c++){ memcpy(tmp,u[c],nc*sizeof(C)); fftw_execute_dft_c2r(pb,tmp,ur[c]); int a=(c+1)%3,b=(c+2)%3; LOOP{ double q[3]={kk[i],kk[j],k}; tmp[ID]=I*(q[a]*u[b][ID]-q[b]*u[a][ID]); } fftw_execute_dft_c2r(pb,tmp,wr[c]); }
  for(size_t x=0;x<nr;x++){ double a=ur[0][x],b=ur[1][x],c=ur[2][x],d=wr[0][x],e=wr[1][x],f=wr[2][x]; ur[0][x]=(b*f-c*e)*inv; ur[1][x]=(c*d-a*f)*inv; ur[2][x]=(a*e-b*d)*inv; }
  for(int c=0;c<3;c++) fftw_execute_dft_r2c(pf,ur[c],r[c]);
  LOOP{ double x=kk[i],y=kk[j],z=k; double k2=x*x+y*y+z*z; if(abs(kk[i])>kmax||abs(kk[j])>kmax||k>kmax||k2==0){r[0][ID]=r[1][ID]=r[2][ID]=0;continue;} C d=(x*r[0][ID]+y*r[1][ID]+z*r[2][ID])/k2; r[0][ID]-=x*d;r[1][ID]-=y*d;r[2][ID]-=z*d; } }
int main(int ac,char**av){ N=atoi(av[1]); nu=atof(av[2]); double dt=atof(av[3]),T=atof(av[4]); int ic=atoi(av[5]),every=atoi(av[6]); M=N/2+1; nr=(size_t)N*N*N; nc=(size_t)N*N*M; kmax=N/3; kk=malloc(N*sizeof(int)); for(int i=0;i<N;i++)kk[i]=i<=N/2?i:i-N;
  for(int c=0;c<3;c++){ur[c]=fftw_malloc(nr*8);wr[c]=fftw_malloc(nr*8);} tmp=fftw_malloc(nc*16); C*u[3],*k1[3],*s[3],*v[3]; for(int c=0;c<3;c++){u[c]=fftw_malloc(nc*16);k1[c]=fftw_malloc(nc*16);s[c]=fftw_malloc(nc*16);v[c]=fftw_malloc(nc*16);} 
  pf=fftw_plan_dft_r2c_3d(N,N,N,ur[0],tmp,MEASURE); pb=fftw_plan_dft_c2r_3d(N,N,N,tmp,ur[0],MEASURE);
  double h=2*M_PI/N,inv=1.0/((double)N*N*N); for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<N;k++){size_t q=((size_t)i*N+j)*N+k; double x=i*h,y=j*h,z=k*h; if(ic==0){ur[0][q]=sin(x)*cos(y)*cos(z);ur[1][q]=-cos(x)*sin(y)*cos(z);ur[2][q]=0;} else {ur[0][q]=sin(x)*(cos(3*y)*cos(z)-cos(y)*cos(3*z));ur[1][q]=sin(y)*(cos(3*z)*cos(x)-cos(z)*cos(3*x));ur[2][q]=sin(z)*(cos(3*x)*cos(y)-cos(x)*cos(3*y));} for(int c=0;c<3;c++)ur[c][q]*=inv;}
  for(int c=0;c<3;c++)fftw_execute_dft_r2c(pf,ur[c],u[c]); double*e1=malloc(nc*8),*e2=malloc(nc*8); LOOP{double k2=(double)kk[i]*kk[i]+(double)kk[j]*kk[j]+(double)k*k; e1[ID]=exp(-nu*k2*dt/2); e2[ID]=e1[ID]*e1[ID];}
  double V=pow(2*M_PI,3),K=3/(128*M_PI*M_PI)/pow(nu,3); int ns=(int)(T/dt+.5); double wmaxint=0;
  printf("# N=%d nu=%g dt=%g ic=%d K=%g\n# t e y dy/dt ratio=dy/dt/(K y^3) palin X-1 wmax tail_frac y*e*K/nu\n",N,nu,dt,ic,K);
  for(int n=0;n<=ns;n++){ rhs(u,k1);
    if(n%every==0){ double e=0,y=0,p=0,tr=0,X=0,tl=0; LOOP{ double w=(k==0||k==N/2)?1:2; double k2=(double)kk[i]*kk[i]+(double)kk[j]*kk[j]+(double)k*k; if(k2==0)continue; double a=0,b=0; for(int c=0;c<3;c++){a+=creal(u[c][ID]*conj(u[c][ID]));b+=creal(conj(u[c][ID])*k1[c][ID]);} e+=w*a/2;y+=w*k2*a;p+=w*k2*k2*a;tr+=w*k2*b;X+=w*sqrt(a/k2);if(sqrt(k2)>0.9*kmax)tl+=w*k2*a;}
      double wm=0; for(int c=0;c<3;c++){int a=(c+1)%3,b=(c+2)%3; LOOP{double q[3]={kk[i],kk[j],k};tmp[ID]=I*(q[a]*u[b][ID]-q[b]*u[a][ID]);} fftw_execute_dft_c2r(pb,tmp,wr[c]);} for(size_t x=0;x<nr;x++){double q=wr[0][x]*wr[0][x]+wr[1][x]*wr[1][x]+wr[2][x]*wr[2][x];if(q>wm)wm=q;}
      e*=V;y*=V;p*=V;tr*=V; double dy=2*(tr-nu*p); printf("%.4f %.10g %.10g %.6g %.4e %.6g %.6g %.6g %.2e %.4g\n",n*dt,e,y,dy,dy/(K*y*y*y),p,X,sqrt(wm),tl/y,y*e*K/nu); fflush(stdout);} (void)wmaxint;
    if(n==ns)break;
    /* RK4 with integrating factor */
    for(int c=0;c<3;c++)for(size_t q=0;q<nc;q++){ s[c][q]=e2[q]*(u[c][q]+dt/6*k1[c][q]); v[c][q]=e1[q]*(u[c][q]+dt/2*k1[c][q]); }
    rhs(v,k1); for(int c=0;c<3;c++)for(size_t q=0;q<nc;q++){ s[c][q]+=dt/3*e1[q]*k1[c][q]; v[c][q]=e1[q]*u[c][q]+dt/2*k1[c][q]; }
    rhs(v,k1); for(int c=0;c<3;c++)for(size_t q=0;q<nc;q++){ s[c][q]+=dt/3*e1[q]*k1[c][q]; v[c][q]=e2[q]*u[c][q]+dt*e1[q]*k1[c][q]; }
    rhs(v,k1); for(int c=0;c<3;c++)for(size_t q=0;q<nc;q++) u[c][q]=s[c][q]+dt/6*k1[c][q]; }
}
