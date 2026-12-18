"""PRONABEC · evidencia publicada: deserción de becarios (cifras de PRONABEC, nota de Andina, feb 2024)."""
import os, sys
import pandas as pd
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'comun'))
from estilo import *
aplicar()
d = pd.DataFrame({'anio': [2012, 2015, 2018, 2024], 'desercion_pct': [38, 26, 9, 0.1]})
d.to_csv(os.path.join(AQUI, '..', 'datos', 'desercion_pronabec.csv'), index=False)
fig, ax = plt.subplots(figsize=(8, 4.2))
cols = [ARENA, ARENA, ARENA, AZUL]
b = ax.bar([str(x) for x in d.anio], d.desercion_pct, color=cols, width=.55)
for r, v in zip(b, d.desercion_pct):
    ax.text(r.get_x() + r.get_width() / 2, v + 1, f"{v:g} %", ha='center', fontsize=11, color=INK)
ax.set_axisbelow(True); ax.xaxis.grid(False); ax.set_ylim(0, 46); ax.set_ylabel('becarios que abandonan (%)'); ax.set_title('Deserción de becarios de PRONABEC', pad=12)
fig.tight_layout(rect=(0, .06, 1, 1)); guardar(fig, 'pronabec-5-desercion', 'Fuente: PRONABEC, citado por Andina (feb. 2024). Cifras oficiales de la institución, sin verificación independiente.')

# Promedio del grupo (≈10 becarios), escala vigesimal, dato declarado por el mentor.
pd.DataFrame({'momento': ['antes', 'despues'], 'promedio_grupo_0a20': [11, 16]}).to_csv(os.path.join(AQUI, '..', 'datos', 'promedio_grupo.csv'), index=False)
fig, ax = plt.subplots(figsize=(8, 4.2))
b = ax.bar(['Antes de la mentoría', 'Después de la mentoría'], [11, 16], color=[ARENA, AZUL], width=.5)
ax.axhline(11, color=GRIS, lw=.8, ls=(0, (4, 3)))
for r, v in zip(b, [11, 16]):
    ax.text(r.get_x() + r.get_width() / 2, v + .4, str(v), ha='center', fontsize=13, color=INK)
ax.annotate('', xy=(1, 16), xytext=(1, 11), arrowprops=dict(arrowstyle='<->', color=COBRE, lw=1.4), annotation_clip=False)
ax.text(1.32, 13.5, '+5 puntos\n(≈ +45 %)', color=COBRE, fontsize=11.5, va='center')
ax.set_axisbelow(True); ax.xaxis.grid(False); ax.set_xlim(-.5, 1.9); ax.set_ylim(0, 20); ax.set_ylabel('promedio del grupo (escala 0 a 20)'); ax.set_title('Promedio académico del grupo, antes y después', pad=12)
fig.tight_layout(rect=(0, .06, 1, 1)); guardar(fig, 'pronabec-6-promedio', 'Promedio del grupo (≈10 becarios), escala vigesimal; dato aportado por el mentor. Grupo pequeño y sin grupo de comparación.')
