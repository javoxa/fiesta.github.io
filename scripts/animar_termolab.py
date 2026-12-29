"""Recrea el escenario en L con el solver CPU de YoguiCuentas.

Uso: python3 scripts/animar_termolab.py --yoguicuentas /ruta/a/YoguiCuentas
Requiere NumPy, Matplotlib y Pillow; no modifica el proyecto del simulador.
"""
import argparse
import io
from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--yoguicuentas', type=Path, required=True)
args = parser.parse_args()
sys.path.insert(0, str(args.yoguicuentas))
from yoguicuentas.config.scenarios import Scenario
from yoguicuentas.compute.scheduler import CpuScheduler
from yoguicuentas.model.domain import active_mask
from yoguicuentas.model.regions import face_fields
from yoguicuentas.numerics.visual_fields import visual_fields

root = Path(__file__).resolve().parents[1]
scenario = Scenario.load(root / 'docs/termolab-pieza-L.json')
solver = CpuScheduler(scenario)
mask = active_mask(scenario)
faces = np.stack(face_fields(scenario)[0], axis=-1)
g = scenario.grid
x, y = np.linspace(0, g.lx, g.nx), np.linspace(0, g.ly, g.ny)
xx, yy = np.meshgrid(x, y)
frames = []
for seconds in np.linspace(0, 1800, 61):
    target = round(seconds / scenario.timestep)
    solver.submit_steps(target - solver.steps)
    field = solver.snapshot()
    assert np.isfinite(field[mask]).all()
    assert field[mask].min() >= 25 - 1e-8 and field[mask].max() <= 100 + 1e-8
    temperature = np.ma.array(field, mask=~mask)
    _, _, qx, qy = visual_fields(field, g, faces, mask, scenario.domain.boundary,
                                np.full(g.shape, scenario.conductivity))
    magnitude = np.hypot(qx, qy)
    ux = np.divide(qx, magnitude, out=np.zeros_like(qx), where=magnitude > 1e-6)
    uy = np.divide(qy, magnitude, out=np.zeros_like(qy), where=magnitude > 1e-6)
    fig = plt.figure(figsize=(6.4, 4.8), dpi=100, facecolor='#080a0d')
    ax = fig.add_axes([.03, .03, .94, .94], facecolor='#080a0d')
    cmap = matplotlib.colormaps['turbo'].copy(); cmap.set_bad('#080a0d')
    ax.pcolormesh(xx, yy, temperature, cmap=cmap, vmin=25, vmax=110,
                  shading='gouraud', rasterized=True)
    # El recorte conserva la esquina y el contorno del escenario original.
    ax.fill([.25,.5,.5,.25], [.25,.25,.5,.5], color='#080a0d', zorder=3)
    if seconds:
        contours = ax.contour(xx, yy, temperature, levels=np.arange(30, 100, 10),
                              colors='#f5f4e8', linewidths=.85, zorder=4)
        ax.clabel(contours, inline=True, fontsize=7, fmt=lambda v: f'{v:.0f}°')
    sl = (slice(2, -1, 5), slice(2, -1, 4))
    valid = mask[sl] & (magnitude[sl] > 1e-6)
    ax.quiver(xx[sl][valid], yy[sl][valid], ux[sl][valid], uy[sl][valid],
              color='#141b20', edgecolor='#b8bfc1', linewidth=.25,
              angles='xy', scale_units='xy', scale=48, width=.0035, zorder=5)
    ax.text(.385, .445, 'CONDUCCIÓN EN L', ha='center', color='#dce9e1', fontsize=9)
    ax.text(.385, .405, f't = {solver.steps * scenario.timestep:.0f} s', ha='center',
            color='white', fontsize=14)
    ax.text(.385, .35, 'Isotermas cada 10 °C\nIzquierda: 100 °C · Derecha: 25 °C',
            ha='center', va='center', color='#bccac3', fontsize=7.5, linespacing=1.8)
    ax.set(xlim=(0,.5), ylim=(0,.5)); ax.set_axis_off()
    buf=io.BytesIO(); fig.savefig(buf, format='png', facecolor=fig.get_facecolor())
    plt.close(fig); buf.seek(0); frames.append(Image.open(buf).convert('RGB'))
frames[-1].save(root / 'assets/simulacion-termica-isotermas.png')
frames[0].save(root / 'assets/simulacion-termica-isotermas.webp', save_all=True,
               append_images=frames[1:], duration=[180]*60+[1500], loop=0, quality=82,
               method=6)
print('61 cuadros, 0–1800 s; rango de temperaturas verificado: 25–100 °C.')
