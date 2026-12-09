/* Adaptación de parches/grilla.c de Javier Gutierrez para la portada.
 * Conserva reclutamiento, dispersión y contorno periódico del original.
 * Requiere aleatorios.h del autor (no se redistribuye aquí).
 * Salida: t, D, población media/K, orden de fase y poblaciones instantáneas.
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include "aleatorios.h"
#define N 128
#define WINDOW 20
#define FINAL_STEPS 30000
void reparto(int);
int n1,n2,n3,n4;
long int seed=-43;
int main(void) {
    int x[N+2][N+2]={0};
    int left[N+2][N+2]={0},right[N+2][N+2]={0};
    int up[N+2][N+2]={0},down[N+2][N+2]={0};
    double phase[N+2][N+2]={0};
    const float r=3.2f,K=200.f;
    const float levels[]={0,.05,.10,.15,.20,.25,.30,.40,.50,.60};
    const int dwell=600;
    double order=0;
    for(int i=1;i<=N;i++)for(int j=1;j<=N;j++)x[i][j]=K*ran1(&seed);
    for(int t=0;t<9*dwell+FINAL_STEPS;t++) {
        float D=levels[t/dwell<9 ? t/dwell : 9];
        for(int i=1;i<=N;i++)for(int j=1;j<=N;j++) {
            float rate=r*x[i][j]*(1.f-x[i][j]/K);
            /* poidev original devuelve 0 para tasas negativas. Se hace explícito. */
            x[i][j]=rate>0 ? poidev(rate,&seed) : 0;
            int n=bnldev(D,x[i][j],&seed);if(n>x[i][j])n=x[i][j];
            reparto(n);left[i][j]=n1;right[i][j]=n2;up[i][j]=n3;down[i][j]=n4;
        }
        for(int j=1;j<=N;j++){down[0][j]=down[N][j];up[N+1][j]=up[1][j];}
        for(int i=1;i<=N;i++){right[i][0]=right[i][N];left[i][N+1]=left[i][1];}
        long before=0,after=0;
        for(int i=1;i<=N;i++)for(int j=1;j<=N;j++)before+=x[i][j];
        for(int i=1;i<=N;i++)for(int j=1;j<=N;j++) {
            x[i][j]+=right[i][j-1]+left[i][j+1]+down[i-1][j]+up[i+1][j]
                    -left[i][j]-right[i][j]-up[i][j]-down[i][j];
            if(x[i][j]<0)return 2;
            after+=x[i][j];
            phase[i][j]+=(t%2 ? -1:1)*(x[i][j]/K-(1.-1./r));
        }
        if(before!=after)return 3;
        if((t+1)%WINDOW==0) {
            int sum=0;
            for(int i=1;i<=N;i++)for(int j=1;j<=N;j++) {
                sum+=(phase[i][j]>0)-(phase[i][j]<0);
                phase[i][j]=0;
            }
            order=fabs(sum/(double)(N*N));
        }
        if(t>=9*dwell && (t+1)%3000==0)fprintf(stderr,"Paso %d; coherencia %.4f\n",t+1,order);
        /* Fragmentos consecutivos: conservan explícitamente ambas paridades. */
        int show=(t<9*dwell ? t%dwell>=dwell-12 : t>=9*dwell+FINAL_STEPS-24);
        if(show) {
            printf("%d %.2f %.8f %.8f ",t+1,D,after/(K*N*N),order);
            for(int i=1;i<=N;i++)for(int j=1;j<=N;j++)printf("%d ",x[i][j]);
            printf("\n");
        }
    }
    return 0;
}
void reparto(int n) {
#ifdef FAST_DISPERSAL
    /* La misma multinomial equiprobable, mediante binomiales condicionales. */
    n1=bnldev(.25f,n,&seed); n-=n1;
    n2=bnldev(1.f/3.f,n,&seed); n-=n2;
    n3=bnldev(.5f,n,&seed); n4=n-n3;
#else
    n1=n2=n3=n4=0;
    for(int j=1;j<=n;j++){
        double v=ran2(&seed);
        if(v<.25)n1++;else if(v<.5)n2++;else if(v<.75)n3++;else n4++;
    }
#endif
}
