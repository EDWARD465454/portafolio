"""Puente Salud Grau · contexto de salud con datos del Banco Mundial (médicos por 1,000 habitantes y gasto de bolsillo).
Salida: datos/contexto_salud_bm.csv y figura grau-4-contexto. Descarga: api.worldbank.org (SH.MED.PHYS.ZS, SH.XPD.OOPC.CH.ZS)."""
import os, sys, json, urllib.request
import pandas as pd
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'comun'))
from estilo import *
aplicar()
IND = {'SH.MED.PHYS.ZS': 'Médicos por 1,000 habitantes', 'SH.XPD.OOPC.CH.ZS': 'Gasto de bolsillo (% del gasto en salud)'}
RUTA = os.path.join(AQUI, '..', 'datos', 'contexto_salud_bm.csv')
if not os.path.exists(RUTA):
    filas = []
    for i in IND:
        d = json.load(urllib.request.urlopen(f'https://api.worldbank.org/v2/country/PER;COL;LCN/indicator/{i}?format=json&per_page=400&date=2000:2025', timeout=100))
        for x in d[1]:
            if x['value'] is not None: filas.append(dict(indicador=i, pais=x['countryiso3code'], anio=int(x['date']), valor=x['value']))
    pd.DataFrame(filas).to_csv(RUTA, index=False)
d = pd.read_csv(RUTA)
NOM = {'PER': 'Perú', 'COL': 'Colombia', 'LCN': 'América Latina y el Caribe'}
fig, axs = plt.subplots(1, 2, figsize=(11, 4.4))
for ax, (i, t) in zip(axs, IND.items()):
    v = {p: d[(d.indicador == i) & (d.pais == p)].sort_values('anio').iloc[-1] for p in NOM}
    ys = list(range(3))[::-1]
    for y, p in zip(ys, NOM):
        ax.barh(y, v[p].valor, color=COBRE if p == 'PER' else ARENA, height=.55)
        ax.text(v[p].valor + max(x.valor for x in v.values()) * .02, y, f"{v[p].valor:.1f} ({int(v[p].anio)})", va='center', fontsize=10.5)
    ax.set_yticks(ys); ax.set_yticklabels([NOM[p] for p in NOM], fontsize=10.5); ax.set_title(t.replace(' del gasto en salud', ''), pad=12, fontsize=12)
    ax.set_xlim(0, max(x.valor for x in v.values()) * 1.35); ax.grid(False); ax.spines[['top', 'right']].set_visible(False)
fig.tight_layout(rect=(0, .06, 1, 1)); guardar(fig, 'grau-4-contexto', 'Fuente: Banco Mundial (OMS y cuentas nacionales de salud), último año disponible. Cifras nacionales.')
print(d.groupby(['indicador', 'pais']).tail(1).to_string())
