"""Modelo de parches/grilla.c mediante adelgazamiento y superposición de Poisson.

Condicionado al estado previo, la producción Poisson seguida por dispersión
multinomial equivale exactamente a Poisson independientes con las medias
acopladas. Misma ley de transición; no la misma trayectoria pseudoaleatoria.
"""
from pathlib import Path
import argparse
import numpy as np
p=argparse.ArgumentParser();p.add_argument('salida',type=Path);args=p.parse_args()
N,K,R=128,200,3.2
DWELL,FINAL=600,30000
levels=[0,.05,.1,.15,.2,.25,.3,.4,.5,.6]
rng=np.random.default_rng(43)
x=rng.integers(0,K,size=(N,N));phase=np.zeros((N,N));order=0
with args.salida.open('w') as f:
 for t in range(9*DWELL+FINAL):
  D=levels[min(t//DWELL,9)]
  rate=np.maximum(R*x*(1-x/K),0)
  coupled=(1-D)*rate+(D/4)*(np.roll(rate,1,0)+np.roll(rate,-1,0)+np.roll(rate,1,1)+np.roll(rate,-1,1))
  if t%600==0:assert np.isclose(rate.sum(),coupled.sum(),rtol=1e-12)
  x=rng.poisson(coupled)
  phase+=(1 if t%2==0 else -1)*(x/K-(1-1/R))
  if (t+1)%20==0:order=abs(np.sign(phase).mean());phase.fill(0)
  if t>=9*DWELL and (t+1)%3000==0:print(f'Paso {t+1}; coherencia {order:.4f}',flush=True)
  if (t<9*DWELL and t%DWELL>=DWELL-12) or t>=9*DWELL+FINAL-24:
   f.write(f'{t+1} {D:.2f} {x.mean()/K:.8f} {order:.8f} '+' '.join(map(str,x.flat))+'\n')
