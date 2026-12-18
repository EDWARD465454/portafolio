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
ax.set_ylim(0, 46); ax.set_ylabel('becarios que abandonan (%)'); ax.set_title('Deserción de becarios de PRONABEC', pad=12)
fig.tight_layout(rect=(0, .06, 1, 1)); guardar(fig, 'pronabec-5-desercion', 'Fuente: PRONABEC, citado por Andina (feb. 2024). Cifras oficiales de la institución, sin verificación independiente.')
