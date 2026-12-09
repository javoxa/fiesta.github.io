"""Renderizar la salida de grilla_portada.c: python3 generar_mapas_acoplados.py salida.txt."""
from pathlib import Path
import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFont
parser=argparse.ArgumentParser();parser.add_argument('datos',type=Path);args=parser.parse_args()
root=Path(__file__).resolve().parents[1]
a=np.loadtxt(args.datos); n=int(np.sqrt(a.shape[1]-4));assert n*n==a.shape[1]-4
colors=['#173b35','#fcfcf8','#dcb55a','#37766b','#e7eee4','#53645e','#ffffff','#c7d4c2']
palette=Image.new('P',(1,1));palette.putpalette([v for c in colors for v in tuple(bytes.fromhex(c[1:]))]+[0]* (768-len(colors)*3))
fontfile='/System/Library/Fonts/Supplemental/Arial.ttf'
font=lambda size:ImageFont.truetype(fontfile,size)
frames=[];orders=[]
for row in a:
  t,D,mean,order=row[:4];population=row[4:].reshape(n,n);orders.append(order)
  im=Image.new('RGB',(640,560),colors[4]);draw=ImageDraw.Draw(im)
  draw.text((24,17),'Sincronización colectiva',font=font(25),fill=colors[0])
  draw.text((24,60),f'Difusividad D = {D:.2f}',font=font(20),fill=colors[0])
  draw.rectangle((260,67,611,74),fill=colors[7]);draw.rectangle((260,67,260+351*D/.6,74),fill=colors[3])
  rgb=np.where((population>=200*(1-1/3.2))[...,None],np.array([55,118,107]),np.array([220,181,90])).astype('uint8')
  tile=Image.fromarray(rgb).resize((384,384),Image.Resampling.NEAREST);im.paste(tile,(24,100))
  draw.text((432,104),'Población local',font=font(19),fill=colors[0])
  for y,c,label in [(143,colors[3],'Alta'),(182,colors[2],'Baja')]:
   draw.rectangle((432,y,452,y+20),fill=c);draw.text((463,y),label,font=font(17),fill=colors[0])
  draw.text((432,240),'Coherencia de fase',font=font(18),fill=colors[0])
  draw.text((432,268),f'{order:.3f}',font=font(34),fill=colors[0])
  draw.rectangle((432,316,608,326),fill=colors[7]);draw.rectangle((432,316,432+176*order,326),fill=colors[3])
  label=('Sin coordinación' if D<.3 else 'Dominios locales') if order<.8 else 'Oscilación en fase'
  draw.text((432,354),label,font=font(17),fill=colors[0])
  draw.text((432,399),f'Paso {int(t)}',font=font(16),fill=colors[5])
  draw.text((432,426),f'Red {n} × {n}',font=font(16),fill=colors[5])
  draw.text((24,503),'Cada celda cambia entre población alta y baja.',font=font(17),fill=colors[0])
  draw.text((24,531),'Con mayor dispersión, las oscilaciones se sincronizan.',font=font(17),fill=colors[0])
  frames.append(im.quantize(palette=palette,dither=Image.Dither.NONE))
assets=root/'assets';frames[0].convert('RGB').save(assets/'mapas-acoplados-estatico.png')
frames[len(frames)//2].convert('RGB').save(root.parent / 'mapas-acoplados-dominios.png')
frames[-1].convert('RGB').save(root.parent / 'mapas-acoplados-sincronizados.png')
durations=[300]*len(frames);durations[-1]=1800
frames[0].save(assets/'mapas-acoplados.gif',save_all=True,append_images=frames[1:],duration=durations,loop=0,optimize=False,disposal=1)
print(f'{len(frames)} cuadros; {(assets/"mapas-acoplados.gif").stat().st_size/1024**2:.2f} MiB; orden inicial {orders[0]:.3f}, final {orders[-1]:.3f}')
