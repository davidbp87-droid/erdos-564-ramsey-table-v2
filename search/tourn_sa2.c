#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
static int m,fa,fb; static unsigned char *col;
static int C3(int a,int b,int c){int t;if(a>b){t=a;a=b;b=t;}if(b>c){t=b;b=c;c=t;}if(a>b){t=a;a=b;b=t;}return col[(a*m+b)*m+c];}
static unsigned char *T; static long SZ[13][13];
static unsigned long long rngs; static unsigned rnd(){rngs^=rngs<<13;rngs^=rngs>>7;rngs^=rngs<<17;return rngs>>32;}
static double PEN4=1.0,PEN3=0.01;
// returns c, counts n3,n4 directed mono sets containing i
static int cval(int i,int q,long*n3,long*n4){
  int cap=q==0?fa-1:fb-1; *n3=0;*n4=0;
  int P[200],np=0;
  for(int j=0;j<m;j++){if(j==i)continue; if(q==0?T[i*m+j]:T[j*m+i])P[np++]=j;}
  if(np==0)return 1;
  for(int a=0;a<np;a++)for(int b=a+1;b<np;b++)if(C3(i,P[a],P[b])==q)(*n3)++;
  if(*n3==0)return 2;
  if(cap==3)return 3;
  for(int a=0;a<np;a++)for(int b=a+1;b<np;b++){if(C3(i,P[a],P[b])!=q)continue;
    for(int c=b+1;c<np;c++){if(C3(i,P[a],P[c])!=q||C3(i,P[b],P[c])!=q)continue;
      if(C3(P[a],P[b],P[c])==q)(*n4)++;}}
  return *n4?4:3;
}
static double contrib_i(int i,int A,int B,long*raw){
  long n30,n40,n31,n41; int c0=cval(i,0,&n30,&n40),c1=cval(i,1,&n31,&n41);
  int a=A-c0+1,b=B-c1+1; if(a<2)a=2;if(b<2)b=2; *raw=SZ[a][b];
  return SZ[a][b]-PEN4*(n40+n41)-PEN3*(n30+n31);
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); if(fscanf(f,"%d %d %d",&m,&fa,&fb)!=3)return 1;
  char*s=malloc(m*m*m+10); if(fscanf(f,"%s",s)!=1)return 1; fclose(f);
  col=malloc(m*m*m); int idx=0;
  for(int k=0;k<m;k++)for(int j=0;j<k;j++)for(int i=0;i<j;i++)col[(i*m+j)*m+k]=s[idx++]-'0';
  int A=atoi(argv[2]),B=atoi(argv[3]); double secs=atof(argv[4]); rngs=strtoull(argv[5],0,10)|1;
  if(argc>6)PEN4=atof(argv[6]); if(argc>7)PEN3=atof(argv[7]);
  struct{int a,b;long v;} L[]={{2,2,1},{2,3,1},{2,4,1},{2,5,1},{2,6,1},{2,7,1},{2,8,1},{2,9,1},{2,10,1},{2,11,1},{2,12,1},
  {3,3,2},{3,4,3},{3,5,4},{3,6,5},{3,7,6},{3,8,7},{3,9,8},{3,10,9},{3,11,10},{3,12,11},
  {4,4,12},{4,5,37},{4,6,70},{4,7,107},{4,8,163},{4,9,171},{4,10,180},{4,11,190},{4,12,201},
  {5,5,130},{5,6,200},{5,7,341},{5,8,535},{5,9,706},{5,10,886},{5,11,1076},{5,12,1277},
  {6,6,474},{6,7,1147},{6,8,2554},{6,9,3317},{6,10,5053},{6,11,7490},{6,12,11449},
  {7,7,4030},{7,8,7174},{7,9,10571},{7,10,16585},{7,11,24075},{7,12,37450},
  {8,8,20169},{8,9,35557},{8,10,79174},{8,11,103249},{8,12,178780},
  {9,9,124930},{9,10,222394},{9,11,332020},{9,12,514135},
  {10,10,625239},{10,11,1102267},{10,12,2454394},{11,11,3872830},{11,12,6894214},{12,12,19382409}};
  for(int i=0;i<sizeof(L)/sizeof(L[0]);i++){SZ[L[i].a][L[i].b]=L[i].v;SZ[L[i].b][L[i].a]=L[i].v;}
  T=malloc(m*m); long bestraw=0; unsigned char*bestT=malloc(m*m);
  double start=time(NULL);
  for(int restart=0;;restart++){
    for(int i=0;i<m;i++)T[i*m+i]=0; for(int i=0;i<m;i++)for(int j=i+1;j<m;j++){int v=rnd()&1;T[i*m+j]=v;T[j*m+i]=!v;}
    double *contrib=malloc(m*sizeof(double)); long *rawc=malloc(m*sizeof(long));
    double cur=0; long curraw=0;
    for(int i=0;i<m;i++){contrib[i]=contrib_i(i,A,B,&rawc[i]);cur+=contrib[i];curraw+=rawc[i];}
    double T0=fabs(cur)*0.005+5;
    long rsteps=300000;
    for(long step=0;step<rsteps;step++){
      double temp=T0*pow(0.0005,(double)step/rsteps);
      int i=rnd()%m,j=rnd()%m; if(i==j)continue;
      T[i*m+j]^=1;T[j*m+i]^=1;
      long ri,rj; double ci=contrib_i(i,A,B,&ri),cj=contrib_i(j,A,B,&rj);
      double nw=cur-contrib[i]-contrib[j]+ci+cj;
      long nwraw=curraw-rawc[i]-rawc[j]+ri+rj;
      if(nw>=cur || (rnd()%1000000)/1000000.0<exp((nw-cur)/temp)){
        cur=nw;curraw=nwraw;contrib[i]=ci;contrib[j]=cj;rawc[i]=ri;rawc[j]=rj;
        if(curraw>bestraw){bestraw=curraw;memcpy(bestT,T,m*m);printf("restart %d step %ld raw %ld score %.1f\n",restart,step,bestraw,cur);fflush(stdout);}
      } else {T[i*m+j]^=1;T[j*m+i]^=1;}
      if(step%20000==0 && time(NULL)-start>secs) goto done;
    }
    printf("restart %d done raw %ld best %ld\n",restart,curraw,bestraw);fflush(stdout);
    free(contrib);free(rawc);
    if(time(NULL)-start>secs)break;
  }
 done:;
  memcpy(T,bestT,m*m);
  long tot=0; printf("BESTRAW %ld\nbeats=\n",bestraw);
  for(int i=0;i<m;i++){for(int j=0;j<m;j++)printf("%d",T[i*m+j]);printf("\n");}
  printf("cs="); for(int i=0;i<m;i++){long a,b,c,d;int c0=cval(i,0,&a,&b),c1=cval(i,1,&c,&d);printf("%d%d ",c0,c1);
    int aa=A-c0+1,bb=B-c1+1;if(aa<2)aa=2;if(bb<2)bb=2;tot+=SZ[aa][bb];}
  printf("\nrecomputed %ld\n",tot);
  return 0;
}
