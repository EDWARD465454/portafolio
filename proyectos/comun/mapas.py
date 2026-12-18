"""Mapas 2D del Perú y de Apurímac con el distrito señalado (límites oficiales simplificados, repositorio juaneladio/peru-geojson a partir de INEI/IGN)."""
import os, sys, json
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.collections import PatchCollection
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from estilo import *
aplicar()
dep = json.load(open(os.path.join(AQUI, 'datos', 'peru_departamentos.geojson')))['features']
dis = json.load(open(os.path.join(AQUI, 'datos', 'apurimac_distritos.geojson')))['features']

def anillos(g):
    polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    for p in polys:
        yield p[0]

def dibujar(ax, feats, color, edge='white', lw=.5, z=1):
    ps = [Polygon(r, closed=True) for f in feats for r in anillos(f['geometry'])]
    ax.add_collection(PatchCollection(ps, facecolor=color, edgecolor=edge, linewidth=lw, zorder=z))

def caja(feats):
    xs = [x for f in feats for r in anillos(f['geometry']) for x, y in r]; ys = [y for f in feats for r in anillos(f['geometry']) for x, y in r]
    return min(xs), max(xs), min(ys), max(ys)

def centro(f):
    xs = [x for r in anillos(f['geometry']) for x, y in r]; ys = [y for r in anillos(f['geometry']) for x, y in r]
    return (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2

def mapa(nombre, distrito, provincia, titulo):
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.4, 4.1), gridspec_kw={'width_ratios': [1, 1.25]})
    dibujar(a, [f for f in dep if f['properties']['NOMBDEP'] != 'APURIMAC'], '#dfe3ea')
    dibujar(a, [f for f in dep if f['properties']['NOMBDEP'] == 'APURIMAC'], AZUL, lw=.6, z=2)
    x0, x1, y0, y1 = caja(dep); a.set_xlim(x0 - .3, x1 + .3); a.set_ylim(y0 - .3, y1 + .3); a.set_aspect('equal'); a.axis('off')
    a.set_title('Perú: región Apurímac', fontsize=10.5, color=INK)
    ap = [f for f in dep if f['properties']['NOMBDEP'] == 'APURIMAC'][0]; cx, cy = centro(ap)
    a.annotate('Apurímac', (cx, cy), (cx - 5.2, cy - 2.2), fontsize=10, color=AZUL, arrowprops=dict(arrowstyle='-', color=AZUL, lw=.8))
    prov = [f for f in dis if f['properties']['NOMBPROV'] == provincia]
    dibujar(b, [f for f in dis if f['properties']['NOMBPROV'] != provincia], '#e8eaef')
    dibujar(b, prov, '#8b97ac', lw=.6, z=2)
    d = [f for f in dis if f['properties']['NOMBDIST'] == distrito][0]
    dibujar(b, [d], COBRE, lw=.8, z=3)
    x0, x1, y0, y1 = caja(dis); b.set_xlim(x0 - .05, x1 + .05); b.set_ylim(y0 - .05, y1 + .05); b.set_aspect('equal'); b.axis('off')
    b.set_title('Apurímac por distritos', fontsize=10.5, color=INK)
    cx, cy = centro(d)
    b.annotate(f'Distrito de {distrito.title()}\n(provincia de {provincia.title()})', (cx, cy), (x0 + .02, y0 + .05) if cx > (x0 + x1) / 2 else (x1 - .55, y0 + .05), fontsize=10, color=COBRE, arrowprops=dict(arrowstyle='-', color=COBRE, lw=.8))
    fig.suptitle(titulo, fontsize=13, color=INK, y=.98)
    fig.tight_layout(rect=(0, .05, 1, .94))
    guardar(fig, nombre, 'Límites: INEI/IGN, versión simplificada (repositorio juaneladio/peru-geojson). Gris azulado: provincia; cobre: distrito.')

if __name__ == '__main__':
    mapa('mapa-grau', 'PROGRESO', 'GRAU', 'Dónde: distrito de Progreso, provincia de Grau')
    mapa('mapa-willakuy', 'CURAHUASI', 'ABANCAY', 'Dónde: distrito de Curahuasi, provincia de Abancay')
