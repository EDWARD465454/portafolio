"""Puente Salud Grau · tendencias y brechas con datos del Banco Mundial (datos/contexto_salud_bm.csv).
Figuras: grau-5-tendencias (series 2000-2023) y grau-6-brecha (primer y último año). Tabla resumen: datos/tabla_resumen.csv."""
import os, sys
import pandas as pd
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'comun'))
from estilo import *
aplicar()
d = pd.read_csv(os.path.join(AQUI, '..', 'datos', 'contexto_salud_bm.csv'))
IND = {'SH.MED.PHYS.ZS': 'Médicos por 1,000 habitantes', 'SH.XPD.OOPC.CH.ZS': 'Gasto de bolsillo (% del gasto en salud)'}
NOM = {'PER': 'Perú', 'COL': 'Colombia', 'LCN': 'América Latina y el Caribe'}
COL = {'PER': COBRE, 'COL': AZUL, 'LCN': ORO}
fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
for k, (ax, (i, t)) in enumerate(zip(axs, IND.items())):
    for p in NOM:
        s = d[(d.indicador == i) & (d.pais == p)].sort_values('anio')
        ax.plot(s.anio, s.valor, color=COL[p], lw=2.4 if p == 'PER' else 1.6, marker='o', ms=4.5, label=NOM[p] if k == 0 else None)
        r = s.iloc[-1]; ax.annotate(f"{r.valor:.1f}", (r.anio, r.valor), (6, 0), textcoords='offset points', va='center', fontsize=9.5, color=COL[p])
    ax.set_title(t.replace(' del gasto en salud', ''), fontsize=12); ax.set_xlabel('año'); ax.set_ylim(0, None); ax.set_xlim(1999, 2026)
axs[0].set_ylabel('valor del indicador'); axs[0].legend(loc='lower right')
fig.tight_layout(rect=(0, .06, 1, 1)); guardar(fig, 'grau-5-tendencias', 'Fuente: Banco Mundial (OMS y cuentas nacionales de salud). Cifras nacionales; los puntos son años con dato.')

fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
filas = []
for ax, (i, t) in zip(axs, IND.items()):
    ys = {'PER': 2, 'COL': 1, 'LCN': 0}
    for p, y in ys.items():
        s = d[(d.indicador == i) & (d.pais == p)].sort_values('anio'); a, b = s.iloc[0], s.iloc[-1]
        ax.plot([a.valor, b.valor], [y, y], color=ARENA, lw=2.2, zorder=1)
        ax.scatter([a.valor], [y], s=60, facecolor='white', edgecolor=COL[p], lw=1.8, zorder=2)
        ax.scatter([b.valor], [y], s=70, color=COL[p], zorder=3)
        ax.text(max(a.valor, b.valor) + (ax.get_xlim()[1] if False else 0), y + .22, f"{a.valor:.1f} ({int(a.anio)}) → {b.valor:.1f} ({int(b.anio)})", fontsize=9.3, color=COL[p], ha='left' if False else 'center', transform=ax.transData) if False else ax.annotate(f"{a.valor:.1f} ({int(a.anio)}) → {b.valor:.1f} ({int(b.anio)})", ((a.valor + b.valor) / 2, y), (0, 11), textcoords='offset points', ha='center', fontsize=9.3, color=COL[p])
        filas.append(dict(indicador=t, pais=NOM[p], primer_anio=int(a.anio), primer_valor=round(a.valor, 1), ultimo_anio=int(b.anio), ultimo_valor=round(b.valor, 1)))
    ax.set_yticks(list(ys.values())); ax.set_yticklabels([NOM[p] for p in ys], fontsize=10); ax.set_ylim(-.6, 2.7); ax.set_title(t.replace(' del gasto en salud', ''), fontsize=12); ax.set_xlabel('valor del indicador'); ax.grid(axis='y', visible=False)
    ax.set_xlim(0, ax.get_xlim()[1] * 1.08)
fig.tight_layout(rect=(0, .06, 1, 1)); guardar(fig, 'grau-6-brecha', 'Círculo vacío: primer año con dato; círculo lleno: último año. Fuente: Banco Mundial; cifras nacionales.')
pd.DataFrame(filas).to_csv(os.path.join(AQUI, '..', 'datos', 'tabla_resumen.csv'), index=False)
print(pd.DataFrame(filas).to_string())
