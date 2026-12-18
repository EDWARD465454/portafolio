"""PRONABEC · contexto: matrícula bruta en educación superior del Perú (Banco Mundial, SE.TER.ENRR; datos de cies/datos/bm.csv)."""
import os, sys
import pandas as pd
import matplotlib.pyplot as plt
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'comun'))
from estilo import *
aplicar()
d = pd.read_csv(os.path.join(AQUI, '..', '..', 'cies', 'datos', 'bm.csv'))
e = d[(d.indicador == 'SE.TER.ENRR')].dropna()
e.to_csv(os.path.join(AQUI, '..', 'datos', 'matricula_superior_bm.csv'), index=False)
fig, ax = plt.subplots(figsize=(10, 4.6))
for p, col, n in (('PER', COBRE, 'Perú'), ('COL', AZUL, 'Colombia')):
    s = e[e.pais == p].sort_values('anio'); ax.plot(s.anio, s.valor, color=col, lw=2.4 if p == 'COL' else 1.4, ls='-' if p == 'COL' else (0, (4, 3)), marker='o', ms=6, label=n)
    for r in (s.iloc[0], s.iloc[-1]): ax.annotate(f"{r.valor:.0f} %", (r.anio, r.valor), (0, 9 if p == 'PER' else -18), textcoords='offset points', ha='center', fontsize=10.5, color=col)
ax.set_ylabel('matrícula bruta en educación superior (%)'); ax.set_ylim(0, 100); ax.legend(loc='lower right'); ax.set_title('Cada vez más jóvenes llegan a la educación superior', pad=12)
fig.tight_layout(rect=(0, .05, 1, 1)); guardar(fig, 'pronabec-4-matricula', 'Fuente: Banco Mundial (UNESCO), años con dato disponible; en Perú, la línea punteada une años con dato. La matrícula bruta puede pasar de 100 %.')
